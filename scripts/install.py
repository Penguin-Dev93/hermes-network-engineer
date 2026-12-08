"""Host-only pinned, additive Markdown install; default is a read-only check."""
import argparse
import hashlib
import json
import os
from pathlib import Path
import re
import subprocess
import tempfile

ROOT = Path(__file__).resolve().parents[1]
REL = 'skill/network-engineer/'


def sha(data): return hashlib.sha256(data).hexdigest()
def require(condition, message='Installation invariant failed'):
    if not condition: raise ValueError(message)
def safe(p):
    require(p.is_absolute() and '..' not in p.parts, 'Use an absolute confined path')
    require(not any(q.is_symlink() for q in (p, *p.parents)), 'Symlink path refused')
def git(*args):
    return subprocess.run(['git', '-C', str(ROOT), *args], check=True, capture_output=True).stdout


def payload(revision):
    require(re.fullmatch(r'[0-9a-f]{40}', revision), 'Use a full reviewed 40-character commit SHA')
    require(git('rev-parse', 'HEAD').decode().strip() == revision, 'Checkout does not match pin')
    raw = git('show', revision + ':release-manifest.json')
    require(raw == (ROOT / 'release-manifest.json').read_bytes(), 'Manifest has uncommitted changes')
    manifest = json.loads(raw); require(manifest['name'] == 'network-engineer')
    expected = {'SKILL.md', 'references/packet-flow.md', 'references/cisco.md',
                'references/linux-openwrt.md', 'references/design-review.md', 'references/sources.md', 'scripts/network_math.py'}
    require(set(manifest['files']) == expected)
    result = {}
    for name, digest in manifest['files'].items():
        source = ROOT / REL / name; safe(source)
        data = git('show', revision + ':' + REL + name)
        require(data == source.read_bytes() and sha(data) == digest, 'Payload changed: ' + name)
        require(len(data) <= 65536 and data.decode('utf-8'))
        result[name] = data
    tree = git('ls-tree', '-r', revision, '--', REL).decode().splitlines()
    require(len(tree) == len(expected) and all(line.startswith('100644 blob ') for line in tree))
    return result


def write_new(path, data):
    fd, name = tempfile.mkstemp(prefix='.ne-stage-', dir=path.parent)
    temp = Path(name)
    try:
        with os.fdopen(fd, 'wb') as f: f.write(data); f.flush(); os.fsync(f.fileno())
        temp.chmod(0o644); os.link(temp, path)  # Exclusive; no partial destination.
    finally:
        temp.unlink(missing_ok=True)


def install(home, revision, receipt_path=None, apply=False):
    safe(home); parent = home / 'skills/sillygoose'; safe(parent)
    require(parent.is_dir(), 'Existing host skills/sillygoose directory is required')
    target = parent / 'network-engineer'; safe(target)
    require(not target.exists(), 'Destination exists; deliberate matching rollback required')
    data = payload(revision)
    report = {'installed': False, 'revision': revision, 'target': str(target),
              'files': {name: sha(raw) for name, raw in data.items()},
              'config_changed': False, 'services_restarted': False, 'network_calls': 0}
    if not apply: return {**report, 'preflight_passed': True, 'apply_required': True}
    require(receipt_path is not None and receipt_path.parent.is_dir() and not receipt_path.exists())
    safe(receipt_path); require(target not in receipt_path.parents)
    created = []; directories = []
    try:
        target.mkdir(); directories.append(target)
        for name, raw in data.items():
            dest = target / name
            if not dest.parent.exists(): dest.parent.mkdir(); directories.append(dest.parent)
            write_new(dest, raw); created.append((dest, sha(raw)))
        require(all(sha((target / name).read_bytes()) == digest for name, digest in report['files'].items()))
        report['installed'] = True
        with receipt_path.open('x') as f: json.dump(report, f, indent=2); f.write('\n')
        receipt_path.chmod(0o600)
    except BaseException:
        for dest, digest in reversed(created):
            if dest.is_file() and not dest.is_symlink() and sha(dest.read_bytes()) == digest: dest.unlink()
        for folder in reversed(directories):
            try: folder.rmdir()
            except OSError: pass  # Preserve any concurrent/unknown content.
        raise
    return report


def rollback(home, revision, receipt_path, apply=False):
    safe(home); safe(receipt_path); data = payload(revision)
    target = home / 'skills/sillygoose/network-engineer'; safe(target)
    report = json.loads(receipt_path.read_text())
    expected = {name: sha(raw) for name, raw in data.items()}
    require(report['installed'] and report['target'] == str(target) and report['revision'] == revision)
    require(report['files'] == expected)
    files = {str(p.relative_to(target)) for p in target.rglob('*') if p.is_file()}
    require(files == set(expected), 'Extra/missing files prevent rollback')
    require({str(p.relative_to(target)) for p in target.rglob('*') if p.is_dir()} == {'references', 'scripts'}, 'Extra directories prevent rollback')
    for name, digest in expected.items():
        p = target / name; safe(p); require(sha(p.read_bytes()) == digest, 'Changed file; preserve later edits')
    result = {'rollback_preflight_passed': True, 'removed': False, 'target': str(target), 'revision': revision}
    if apply:
        for name, digest in expected.items():
            p = target / name; safe(p); require(sha(p.read_bytes()) == digest); p.unlink()
        (target / 'references').rmdir(); (target / 'scripts').rmdir(); target.rmdir(); result['removed'] = True
    return result


if __name__ == '__main__':
    p = argparse.ArgumentParser(); p.add_argument('--revision', required=True)
    p.add_argument('--home', type=lambda s: Path(s).expanduser(), required=True)
    p.add_argument('--receipt', type=Path); p.add_argument('--rollback', type=Path)
    p.add_argument('--apply', action='store_true'); a = p.parse_args()
    result = (rollback(a.home, a.revision, a.rollback, a.apply) if a.rollback
              else install(a.home, a.revision, a.receipt, a.apply))
    print(json.dumps(result, indent=2))
