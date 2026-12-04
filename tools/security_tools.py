"""Read-only security helpers. Scanner output is evidence for investigation, not a verdict."""
from pathlib import Path
if __package__:
    from .npm_audit import scan_npm
else:
    from npm_audit import scan_npm
import argparse
import json
import os
import re
import shutil
import subprocess
import requests

ROOT = Path(__file__).resolve().parents[1]
VERSION = re.compile(r'^\d+\.\d+\.\d+(?:-[0-9A-Za-z.-]+)?(?:\+[0-9A-Za-z.-]+)?$')
SKIP = {'.git', 'node_modules', '.venv', '__pycache__'}


def files(repo):
    root = Path(repo).resolve()
    if not root.is_dir():
        raise ValueError('Repository not found')
    for directory, dirs, names in os.walk(root, followlinks=False):
        dirs[:] = sorted(d for d in dirs if d not in SKIP and not (Path(directory)/d).is_symlink())
        for name in sorted(names):
            p = Path(directory)/name
            if not p.is_symlink() and p.resolve().is_relative_to(root) and p.is_file():
                yield p


def scan_secrets(repo):
    root = Path(repo).resolve()
    exe = shutil.which('gitleaks')
    if not exe:
        return {'status':'unavailable','findings':[], 'errors':['Gitleaks missing from PATH']}
    try:
        # Never pass scanner excerpts or raw Secret/Match fields to the agent.
        proc = subprocess.run([exe,'dir',str(root),'--redact=100','--report-format','json',
                               '--report-path','-','--no-banner','--ignore-gitleaks-allow',
                               '--exit-code','10'], capture_output=True, encoding='utf-8',
                              errors='replace', timeout=120, cwd=ROOT)
        if proc.returncode not in (0,10):
            raise RuntimeError('scanner failed')
        raw = json.loads(proc.stdout) if proc.stdout.strip() else []
        if proc.returncode == 10 and not raw:
            raise RuntimeError('missing scanner results')
        findings = []
        for item in raw or []:
            p = Path(item['File'])
            p = (root/p).resolve() if not p.is_absolute() else p.resolve()
            if not p.is_relative_to(root):
                continue
            findings.append({'file':p.relative_to(root).as_posix(),
                             'line_start':item.get('StartLine'), 'line_end':item.get('EndLine'),
                             'rule':item.get('RuleID'), 'secret':'[REDACTED]'})
        return {'status':'completed','findings':findings,'errors':[]}
    except Exception as exc:
        return {'status':'error','findings':[],'errors':[type(exc).__name__]}


def check_dependencies(repo):
    root = Path(repo).resolve()
    queries = {}
    limitations, errors = [], []
    all_files = list(files(root))
    locks = {p.parent:p for p in all_files if p.name == 'package-lock.json'}
    manifests = {p.parent:p for p in all_files if p.name == 'package.json'}
    def add(name, version, path, mode):
        if isinstance(version,str) and VERSION.fullmatch(version):
            queries.setdefault((name,version),set()).add((path.relative_to(root).as_posix(),mode))
        else:
            limitations.append(f'{path.relative_to(root).as_posix()}: {name}: unresolved version range or non-registry dependency')
    for directory, path in locks.items():
        try:
            data = json.loads(path.read_text(encoding='utf-8-sig'))
            if 'packages' in data:
                for key, info in data['packages'].items():
                    if 'node_modules/' in key and not info.get('link'):
                        add(info.get('name') or key.rsplit('node_modules/',1)[-1],info.get('version'),path,'resolved')
            else:
                def walk(items):
                    for name, info in items.items():
                        add(name,info.get('version'),path,'resolved')
                        walk(info.get('dependencies',{}))
                walk(data.get('dependencies',{}))
        except Exception as exc:
            errors.append(f'{path.relative_to(root).as_posix()}: {type(exc).__name__}')
    for directory, path in manifests.items():
        if directory in locks:
            continue
        limitations.append(f'{path.relative_to(root).as_posix()}: no npm lockfile; installed and transitive versions unknown')
        try:
            data = json.loads(path.read_text(encoding='utf-8-sig'))
            for section in ('dependencies','devDependencies','optionalDependencies','peerDependencies'):
                for name, version in data.get(section,{}).items():
                    add(name,version,path,'declared_exact')
        except Exception as exc:
            errors.append(f'{path.relative_to(root).as_posix()}: {type(exc).__name__}')
    if not locks and not manifests:
        limitations.append('No npm manifest or lockfile found')
    findings, checked = [], 0
    keys = sorted(queries)
    for i in range(0,len(keys),100):
        batch = keys[i:i+100]
        try:
            response = requests.post('https://api.osv.dev/v1/querybatch',json={'queries':[
                {'package':{'name':name,'ecosystem':'npm'},'version':version} for name,version in batch]},timeout=(5,25))
            response.raise_for_status()
            results = response.json()['results']
            if len(results) != len(batch):
                raise ValueError('incomplete OSV response')
            for (name,version), result in zip(batch,results):
                if result.get('next_page_token'):
                    errors.append(f'{name}: OSV response incomplete (pagination)')
                    continue
                checked += 1
                for vuln in result.get('vulns',[]):
                    vid = vuln['id']
                    for file,mode in sorted(queries[name,version]):
                        findings.append({'package':name,'version':version,'file':file,
                                         'version_source':mode,'vulnerability_id':vid,
                                         'reference':f'https://osv.dev/vulnerability/{vid}'})
        except Exception as exc:
            errors.append(f'OSV batch failed: {type(exc).__name__}')
    status = 'partial' if errors or limitations else 'completed'
    if not checked:
        status = 'error' if errors else 'unavailable'
    return {'status':status,'dependencies_checked':checked,'findings':findings,
            'limitations':limitations,'errors':errors}


PATTERNS = {
    'express_route':r'\b(?:app|router)\s*\.\s*(?:get|post|put|patch|delete|all|use)\s*\(',
    'unescaped_ejs':r'<%-',
    'html_sink':r'\b(?:innerHTML|outerHTML|dangerouslySetInnerHTML|document\.write)\b',
    'command_sink':r'\b(?:exec|execSync|spawn|spawnSync)\s*\(',
    'sql_candidate':r'\b(?:SELECT|INSERT|UPDATE|DELETE)\b',
    'secret_assignment':r'(?i)\b[\w-]*(?:password|secret|token|api[_-]?key)[\w-]*\s*[:=]',
}


def scan_patterns(repo):
    root = Path(repo).resolve()
    hits = []
    for p in files(root):
        if 'dist' in p.relative_to(root).parts or p.stat().st_size > 500_000:
            continue
        if p.suffix.lower() not in {'.js','.jsx','.ts','.tsx','.ejs','.html','.json','.conf'} and not p.name.startswith('.env'):
            continue
        for number,line in enumerate(p.read_text(encoding='utf-8',errors='replace').splitlines(),1):
            for rule,pattern in PATTERNS.items():
                if re.search(pattern,line):
                    hits.append({'file':p.relative_to(root).as_posix(),'line':number,'rule':rule})
    return {'status':'completed','findings':hits,'limitations':['Heuristic indicators only; generated and large files skipped.']}


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('action',choices=['secrets', 'dependencies', 'patterns', 'npm', 'all'])
    parser.add_argument('repo')
    args = parser.parse_args()
    repo = Path(args.repo).resolve()
    targets = (ROOT/'targets').resolve()
    if not repo.is_dir() or not repo.is_relative_to(targets) or repo == targets:
        parser.error('Choose a repository inside targets/')
    actions = {
        'secrets': scan_secrets,
        'dependencies': check_dependencies,
        'patterns': scan_patterns,
        'npm': scan_npm
    }
    result = {k:f(repo) for k,f in actions.items() if args.action in (k,'all')}
    print(json.dumps(result,ensure_ascii=True,indent=2))
