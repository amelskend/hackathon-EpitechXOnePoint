"""Read-only npm audit of public registry dependencies in an isolated manifest."""
import json
import os
import re
import shutil
import subprocess
import tempfile
from pathlib import Path

NAME = re.compile(r'(?:@[a-z0-9._-]+/)?[a-z0-9._-]+', re.I)
RANGE = re.compile(r'[0-9xX*~^<>=|. +\-]+')


def scan_npm(repo):
    root = Path(repo).resolve()
    manifest = root / 'package.json'
    def result(status, limitations=(), errors=(), findings=()):
        return dict(status=status, findings=list(findings), limitations=list(limitations), errors=list(errors))
    if not manifest.is_file() or manifest.is_symlink():
        return result('unavailable', ['No root npm manifest'])
    try:
        data = json.loads(manifest.read_text(encoding='utf-8-sig'))
        clean = {'name':'auditai-temporary', 'version':'1.0.0', 'private':True}
        for section in ('dependencies','devDependencies','optionalDependencies','peerDependencies'):
            entries = data.get(section, {})
            if not isinstance(entries, dict) or any(not isinstance(v,str) or not NAME.fullmatch(k) or not RANGE.fullmatch(v) for k,v in entries.items()):
                return result('unavailable', ['Nonstandard dependency declaration; use OSV'])
            if entries: clean[section] = entries
        if any(k in data for k in ('workspaces','overrides','resolutions')):
            return result('unavailable', ['Complex dependency configuration; use OSV'])
        if os.name == 'nt':
            node, npm = shutil.which('node'), shutil.which('npm.cmd')
            if not node or not npm:
                return result('unavailable', ['Node/npm missing from PATH'])
            cli = Path(npm).parent / 'node_modules/npm/bin/npm-cli.js'
            if not cli.is_file():
                return result('unavailable', ['npm-cli.js not found; use OSV'])
            command = [node, str(cli)]
        else:
            npm = shutil.which('npm')
            if not npm: return result('unavailable', ['npm missing from PATH'])
            command = [npm]
        with tempfile.TemporaryDirectory(prefix='auditai-npm-') as tmp:
            p = Path(tmp)
            (p/'package.json').write_text(json.dumps(clean),encoding='utf-8')
            env = {k:v for k,v in os.environ.items() if not k.lower().startswith(('npm_config_', 'npm_token','node_auth_token','node_options'))}
            proc = subprocess.run(command+['audit','--json','--no-package-lock','--ignore-scripts','--registry=https://registry.npmjs.org/','--userconfig='+str(p/'empty-user-config'),'--globalconfig='+str(p/'empty-global-config')], cwd=p, env=env, capture_output=True, encoding='utf-8',errors='replace',timeout=75)
            report = json.loads(proc.stdout)
            if proc.returncode not in (0,1) or 'error' in report or not isinstance(report.get('vulnerabilities'),dict):
                return result('error', errors=['npm audit failed; use OSV'])
            findings=[]
            for name, info in report['vulnerabilities'].items():
                findings.append({'package':name,'severity':info.get('severity'),'range':info.get('range'),'direct':info.get('isDirect'),'advisories':[{'title':v.get('title'),'url':v.get('url'),'severity':v.get('severity'),'range':v.get('range')} for v in info.get('via',[]) if isinstance(v,dict)],'fix_available':info.get('fixAvailable')})
            return result('partial', ['Newly resolved hypothetical dependency tree; not installed versions; root manifest only.'], findings=findings)
    except (OSError,ValueError,TypeError,subprocess.TimeoutExpired) as exc:
        return result('error',errors=[type(exc).__name__])
