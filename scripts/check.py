"""Dependency-free fixture, package and public-file checks; no model/device calls."""
import argparse
import hashlib
from ipaddress import ip_address, ip_network
import json
from pathlib import Path
import re
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[1]
SKILL = ROOT / 'skill/network-engineer'


def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def inventory():
    return {str(p.relative_to(SKILL)): sha(p) for p in sorted(SKILL.rglob('*')) if p.is_file() and '__pycache__' not in p.parts and p.suffix != '.pyc'}


def check():
    manifest = json.loads((ROOT / 'release-manifest.json').read_text())
    assert manifest['name'] == 'network-engineer' and manifest['files'] == inventory()
    assert len(manifest['files']) == 7
    text = (SKILL / 'SKILL.md').read_text()
    assert text.startswith('---\nname: network-engineer\n') and '\ndescription: ' in text
    assert len(text.split()) < 900
    for p in SKILL.rglob('*.md'):
        assert not p.is_symlink()
        value = p.read_text()
        for link in re.findall(r'\]\(([^)]+)\)', value):
            if link.startswith('https://'):
                assert link.isascii() and not any(c.isspace() for c in link)
            else:
                target = p.parent / link
                assert target.is_file() and SKILL in target.resolve().parents
    cases = json.loads((ROOT / 'tests/cases.json').read_text())['cases']
    assert [c['id'] for c in cases] == ['N4', 'N5', 'N6']
    routing, flow, design = [c['observations'] for c in cases]
    destination = ip_address(routing['flow']['destination'])
    matches = [r for r in routing['r_a_installed_routes'] if destination in ip_network(r['prefix'])]
    chosen = max(matches, key=lambda r: ip_network(r['prefix']).prefixlen)
    assert chosen['next_hop'] == '172.30.13.2' and chosen['ad'] == 200
    corrected = [r for r in routing['r_a_installed_routes'] if r is not chosen]
    after = max((r for r in corrected if destination in ip_network(r['prefix'])), key=lambda r: ip_network(r['prefix']).prefixlen)
    assert after['next_hop'] == '172.30.12.2' and after['prefix'] == '10.55.0.0/16'
    assert ip_address(routing['flow']['source']) in ip_network('10.44.10.0/24')
    assert ip_address('172.30.12.1') in ip_network('172.30.12.0/30')
    assert ip_address('172.30.12.2') in ip_network('172.30.12.0/30')
    assert ip_address('172.30.13.1') in ip_network('172.30.13.0/30')
    assert ip_address('172.30.13.2') in ip_network('172.30.13.0/30')
    assert '10.44.10.0/24 via172.30.12.1' in routing['r_b_routes']
    assert "option dest 'lan'" not in flow['uci_rule'] and "config rule 'guest_app_https'" in flow['uci_rule']
    assert ip_address(flow['flow']['source']) in ip_network(flow['interfaces']['br-lan.30']['router'], strict=False)
    assert ip_address(flow['flow']['destination']) in ip_network(flow['interfaces']['br-lan.10']['router'], strict=False)
    assert 'NOT been supplied' in flow['route_checks'][-1]
    assert 'FORWARD' in flow['loaded_rules'] and 'counter rises by3' in flow['controlled_observations']
    # Independent known-good sizing option, not an answer passed to Hermes.
    pools = [ip_network(f'10.77.{i}.0/24') for i in (10, 20, 30, 40, 50)]
    parent = ip_network(design['address_block'])
    assert all(n.subnet_of(parent) for n in pools)
    assert all(not n.overlaps(m) for i, n in enumerate(pools) for m in pools[i + 1:])
    assert all(n.num_addresses - 2 >= z['peak_hosts'] for n, z in zip(pools, design['zones']))
    helper = SKILL / 'scripts/network_math.py'
    def calculate(mode, data, expected_code=0):
        run = subprocess.run([sys.executable, '-B', '-I', str(helper), mode], input=json.dumps(data), capture_output=True, text=True)
        assert run.returncode == expected_code, run.stdout
        return json.loads(run.stdout)
    sample = {'destination': '192.0.2.25', 'routes': [{'prefix': '0.0.0.0/0', 'ad': 1}, {'prefix': '192.0.2.0/24', 'ad': 200}]}
    assert calculate('routes', sample)['prefix_length'] == 24
    assert calculate('routes', {**sample, 'exclude_prefixes': ['192.0.2.0/24']})['prefix_length'] == 0
    equal = calculate('routes', {'destination': '192.0.2.25', 'routes': [{'prefix': '192.0.2.0/24', 'ad': 1}, {'prefix': '192.0.2.0/24', 'ad': 200}]})
    assert equal['same_prefix_multiple_installed_entries'] and len(equal['selected_longest_prefix_routes']) == 2
    assert calculate('routes', {'destination': '2001:db8:1::5', 'routes': [{'prefix': '::/0'}, {'prefix': '2001:db8:1::/64'}]})['prefix_length'] == 64
    assert calculate('routes', {'destination': '198.51.100.8', 'routes': [{'prefix': '192.0.2.0/24'}]})['selected_longest_prefix_routes'] == []
    assert 'error' in calculate('routes', {'destination': '192.0.2.25', 'routes': [{'prefix': '192.0.2.0/24', 'ad': True}]}, 2)
    capacity = calculate('subnets', {'parent': '198.18.0.0/15', 'allocations': [{'zone': 'example', 'cidr': '198.18.10.0/24', 'required_endpoints': 90}]})
    assert capacity['parent_total_addresses'] == 131072 and capacity['all_endpoint_counts_fit']
    assert capacity['allocations'][0]['usable_addresses_including_gateway'] == 254 and capacity['allocations'][0]['endpoint_capacity_after_reservations'] == 253
    assert capacity['allocations'][0]['spare_after_required_endpoints'] == 163
    assert 'error' in calculate('subnets', {'parent': '198.18.0.0/15', 'allocations': [{'zone': 'a', 'cidr': '198.18.10.0/24', 'required_endpoints': 3}, {'zone': 'b', 'cidr': '198.18.10.128/25', 'required_endpoints': 3}]}, 2)
    assert not calculate('subnets', {'parent': '198.18.0.0/15', 'allocations': [{'zone': 'a', 'cidr': '198.18.10.0/30', 'required_endpoints': 3}]})['all_endpoint_counts_fit']
    # Publish only this explicit original source set; no backup/config/images.
    allowed = {'.gitignore', 'LICENSE', 'README.md', 'release-manifest.json', 'scripts/check.py',
               'scripts/install.py', 'scripts/test_install.py', 'tests/cases.json', 'tests/ACCEPTANCE.md'}
    allowed |= {'skill/network-engineer/' + name for name in manifest['files']}
    allowed |= {name for name in ('tests/RESULTS.md', 'tests/results-rc1.json', 'tests/results-rc2.json') if (ROOT / name).is_file()}
    actual = set()
    for p in ROOT.rglob('*'):
        rel = p.relative_to(ROOT)
        if '.git' in rel.parts or '__pycache__' in rel.parts or p.suffix == '.pyc': continue
        assert not p.is_symlink()
        if p.is_file():
            actual.add(str(rel)); raw = p.read_text()
            assert not re.search(r'-----BEGIN (?:RSA |EC |OPENSSH )?PRIVATE KEY-----|API_SERVER_KEY\s*=\s*[^\s]+', raw)
            assert not re.search(r'/Users/[A-Za-z0-9_-]+/', raw)
    assert actual == allowed, {'unexpected': sorted(actual - allowed), 'missing': sorted(allowed - actual)}
    return {'passed': True, 'skill_files': 7, 'public_files_reviewed': len(actual), 'math_helper_checks': 9,
            'known_good_routing_and_return_fixture': True, 'known_good_fw4_transit_fixture': True,
            'known_good_design_capacity_and_nonoverlap': True, 'model_calls': 0,
            'live_device_access': False, 'behavioral_acceptance_implied': False}


if __name__ == '__main__':
    parser = argparse.ArgumentParser(); parser.add_argument('--write-manifest', action='store_true'); a = parser.parse_args()
    if a.write_manifest:
        version = re.search(r'version: "([^"]+)"', (SKILL / 'SKILL.md').read_text())[1]
        (ROOT / 'release-manifest.json').write_text(json.dumps({'name': 'network-engineer', 'version': version, 'files': inventory()}, indent=2) + '\n')
    print(json.dumps(check(), indent=2))
