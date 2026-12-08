"""Temporary-profile installer checks. No production writes or network calls."""
import importlib.util
import json
from pathlib import Path
import subprocess
import tempfile
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location('network_installer', ROOT / 'scripts/install.py')
module = importlib.util.module_from_spec(spec); spec.loader.exec_module(module)


def main():
    revision = subprocess.run(['git', '-C', str(ROOT), 'rev-parse', 'HEAD'], check=True, capture_output=True, text=True).stdout.strip()
    checks = []
    with tempfile.TemporaryDirectory(prefix='network-engineer-check-') as temp:
        root = Path(temp).resolve()
        def setup(name):
            home = root / name; (home / 'skills/sillygoose').mkdir(parents=True)
            (home / 'config.yaml').write_text('sentinel: unchanged\n')
            (home / 'skills/sillygoose/unrelated.txt').write_text('keep\n')
            return home
        home = setup('normal'); receipt = root / 'normal.json'
        before_inode = (home / 'skills/sillygoose').stat().st_ino
        assert module.install(home, revision)['preflight_passed']
        assert not (home / 'skills/sillygoose/network-engineer').exists()
        result = module.install(home, revision, receipt, True); assert result['installed']
        assert (home / 'config.yaml').read_text() == 'sentinel: unchanged\n'
        assert (home / 'skills/sillygoose/unrelated.txt').read_text() == 'keep\n'
        assert (home / 'skills/sillygoose').stat().st_ino == before_inode
        checks.append('additive_install_and_read_only_preflight')
        try: module.install(home, revision)
        except ValueError: checks.append('existing_destination_refused')
        else: raise AssertionError('Overwrite admitted')
        target = home / 'skills/sillygoose/network-engineer/SKILL.md'; original = target.read_bytes()
        target.write_bytes(original + b'\nLater operator edit.\n')
        try: module.rollback(home, revision, receipt, True)
        except ValueError: checks.append('changed_file_rollback_refused')
        else: raise AssertionError('Later edit removed')
        target.write_bytes(original); assert module.rollback(home, revision, receipt, True)['removed']
        checks.append('matching_rollback_preserves_parent')
        home = setup('symlink'); target = home / 'skills/sillygoose/network-engineer'
        target.symlink_to(root / 'normal')
        try: module.install(home, revision)
        except ValueError: checks.append('symlink_destination_refused')
        else: raise AssertionError('Symlink admitted')
        home = setup('interrupted'); original_write = module.write_new; count = [0]
        def fail_once(*args):
            count[0] += 1
            if count[0] == 3: raise OSError('simulated interruption')
            return original_write(*args)
        with patch.object(module, 'write_new', fail_once):
            try: module.install(home, revision, root / 'interrupted.json', True)
            except OSError: pass
            else: raise AssertionError('Failure injection did not fire')
        assert not (home / 'skills/sillygoose/network-engineer').exists()
        checks.append('interrupted_install_rolls_back_owned_files')
        home = setup('wrong-pin')
        try: module.install(home, '0' * 40)
        except ValueError: checks.append('wrong_revision_refused')
        else: raise AssertionError('Wrong revision admitted')
    print(json.dumps({'passed': True, 'checks': checks, 'temporary_profiles_only': True, 'network_calls': 0}, indent=2))


if __name__ == '__main__': main()
