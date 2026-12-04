"""Deterministic validation of the common finding schema and evidence."""
from pathlib import Path
import json
import re
from jsonschema import Draft202012Validator, FormatChecker
from core.masking import mask_secret, mask_data

ROOT = Path(__file__).resolve().parents[1]
LAST_REJECTIONS = []
LAST_WARNINGS = []


def _catalogue():
    pairs = set()
    def walk(obj):
        if isinstance(obj,dict):
            identifier = obj.get('id')
            url = obj.get('source') or obj.get('url')
            if isinstance(identifier,str) and isinstance(url,str):
                pairs.add((identifier,url))
            for value in obj.values():
                walk(value)
        elif isinstance(obj,list):
            for value in obj:
                walk(value)
    for path in (ROOT/'knowledge').glob('*.json'):
        try:
            walk(json.loads(path.read_text(encoding='utf-8-sig')))
        except (OSError,ValueError):
            pass
    return pairs


def _normalize(s):
    return '\n'.join(line.strip() for line in s.strip().splitlines())


def _matches(evidence, actual):
    e, a = _normalize(evidence), _normalize(actual)
    if not e:
        return False
    if e in a:
        return True
    if _normalize(mask_secret(e)) in _normalize(mask_secret(a)):
        # Do not let a generic masked token alone pass as evidence.
        return len(e.replace('****','').strip()) >= 8
    # Full redaction as emitted by the OpenCode agents. Match within the cited lines only.
    if '[REDACTED]' in e and len(e.replace('[REDACTED]','').strip()) >= 8:
        pattern = re.escape(e).replace(re.escape('[REDACTED]'),r'[^\n"\']+')
        return re.search(pattern,a) is not None
    return False


def _asset_matches(path,evidence):
    # Shared contract: evidence is exactly "size_bytes: N" for whole-file size findings.
    m = re.fullmatch(r'\s*size_bytes\s*:\s*(\d+)\s*',evidence)
    return bool(m and int(m.group(1)) == path.stat().st_size)


def validate(repo: Path, findings: list) -> list:
    root = Path(repo).resolve()
    if not root.is_dir():
        raise ValueError('Repository not found')
    schema = json.loads((ROOT/'schemas/finding.schema.json').read_text(encoding='utf-8-sig'))
    checker = Draft202012Validator(schema,format_checker=FormatChecker())
    catalogue = _catalogue()
    LAST_REJECTIONS.clear()
    LAST_WARNINGS.clear()
    output, seen = [], {}
    osv_pairs = None
    for index, raw in enumerate(findings):
        def reject(reason):
            LAST_REJECTIONS.append({'index':index,'reason':reason})
        if not checker.is_valid(raw):
            reject('schema invalid'); continue
        item = dict(raw)
        item.pop('id',None)
        try:
            path = (root/item['file'].replace('\\','/')).resolve()
            if not path.is_relative_to(root) or not path.is_file():
                reject('file missing or outside repository'); continue
            item['file'] = path.relative_to(root).as_posix()
            start,end = item['line_start'],item['line_end']
            if start is None or end is None:
                if start is not None or end is not None or not _asset_matches(path,item['evidence']):
                    reject('unverified whole-file metric or missing line range'); continue
            else:
                if path.stat().st_size > 5_000_000:
                    reject('source too large for evidence check'); continue
                lines = path.read_text(encoding='utf-8-sig').splitlines()
                if not 1 <= start <= end <= len(lines):
                    reject('line range invalid'); continue
                if not _matches(item['evidence'],'\n'.join(lines[start-1:end])):
                    reject('evidence does not match cited source'); continue
        except (OSError,UnicodeError,ValueError):
            reject('cannot verify file'); continue
        ref = item['reference']
        if ref and (ref['id'],ref['url']) not in catalogue:
            verified = False
            if ref['url'].startswith('https://osv.dev/vulnerability/') and 'osv' in item['detected_by']:
                if osv_pairs is None:
                    try:
                        from tools.security_tools import check_dependencies
                        result = check_dependencies(root)
                        osv_pairs = {(v['file'],v['vulnerability_id'],v['reference'],v['package'],v['version']) for v in result['findings']}
                    except Exception:
                        osv_pairs = set()
                verified = any(f == item['file'] and i == ref['id'] and u == ref['url'] and p in item['evidence'] and v in item['evidence'] for f,i,u,p,v in osv_pairs)
            if not verified:
                item['reference'] = None
                LAST_WARNINGS.append({'index':index,'reason':'reference not independently verified; cleared'})
        key = (item['axis'],item['file'],start,end,item['title'].strip().casefold())
        if key in seen:
            existing = seen[key]
            existing['detected_by'] = sorted(set(existing['detected_by']+item['detected_by']))
            continue
        item = mask_data(item)
        seen[key] = item
        output.append(item)
    counts = {}
    for item in output:
        axis = item['axis']
        counts[axis] = counts.get(axis,0)+1
        item["id"] = {"security":"SEC","accessibility":"A11Y","green-it":"GREEN"}[axis] + f"-{counts[axis]:03d}"
    return output
