"""Read-only installed-route and ordinary IPv4-LAN arithmetic from JSON stdin.

No packets, files, network, device commands or configuration changes. Route
entries must already be installed: this does not simulate protocol/RIB selection.
"""
import argparse
import hashlib
from ipaddress import ip_address, ip_network
import json
import math
import sys


def need(condition, message):
    if not condition: raise ValueError(message)


def unique(items):
    result = {}
    for key, value in items:
        need(key not in result, 'Duplicate JSON key'); result[key] = value
    return result


def invalid_constant(value): raise ValueError('Nonfinite JSON number')


def routes(data):
    flow = data.get('flow', {}); need(isinstance(flow, dict), 'flow must be an object')
    destination = data.get('destination', flow.get('destination'))
    need(isinstance(destination, str), 'destination must be a literal IP string')
    address = ip_address(destination)
    rows = data.get('routes', data.get('r_a_installed_routes'))
    need(isinstance(rows, list) and 0 < len(rows) <= 256, 'Supply up to256 installed route objects')
    omitted = data.get('exclude_prefixes', [])
    need(isinstance(omitted, list) and len(omitted) <= 8 and all(isinstance(x, str) for x in omitted), 'Invalid counterfactual exclusions')
    for raw in omitted: ip_network(raw, strict=True)
    matching = []
    for row in rows:
        need(isinstance(row, dict) and isinstance(row.get('prefix'), str), 'Route requires literal prefix')
        need(set(row) <= {'prefix', 'ad', 'metric', 'next_hop', 'egress', 'source'}, 'Unsupported route fields')
        network = ip_network(row['prefix'], strict=True)
        if 'ad' in row: need(type(row['ad']) is int and 0 <= row['ad'] <= 255, 'Invalid administrative distance')
        if 'metric' in row: need(type(row['metric']) in (int, float) and math.isfinite(row['metric']), 'Invalid metric')
        if network.version == address.version and address in network and row['prefix'] not in omitted:
            matching.append((network.prefixlen, row))
    longest = max((length for length, row in matching), default=None)
    selected = [row for length, row in matching if length == longest]
    return {'destination': destination, 'matching_installed_routes': [row for length, row in sorted(matching, key=lambda x: -x[0])],
            'selected_longest_prefix_routes': selected, 'prefix_length': longest,
            'excluded_prefixes_counterfactual_only': omitted,
            'administrative_distance_used_to_rank_different_prefixes': False,
            'same_prefix_multiple_installed_entries': len(selected) > 1,
            'limits': 'Uses supplied installed entries only. Multiple equal-prefix entries are retained; no live adjacency, ECMP availability, policy routing or end-to-end reachability is certified.'}


def subnets(data):
    need(isinstance(data.get('parent'), str), 'parent must be IPv4 CIDR')
    parent = ip_network(data['parent'], strict=True)
    need(parent.version == 4, 'Ordinary IPv4-LAN capacity mode only; no IPv6 or /31-/32 host convention')
    rows = data.get('allocations'); need(isinstance(rows, list) and 0 < len(rows) <= 64, 'Supply1..64 allocations')
    outputs = []; networks = []; names = set()
    for row in rows:
        need(isinstance(row, dict) and isinstance(row.get('zone'), str) and row['zone'] and row['zone'] not in names, 'Unique zone required')
        names.add(row['zone']); network = ip_network(row['cidr'], strict=True)
        need(network.version == 4 and network.prefixlen <= 30 and network.subnet_of(parent), 'Use an ordinary LAN subnet inside parent')
        need(all(not network.overlaps(other) for other in networks), 'Overlapping allocations'); networks.append(network)
        required = row['required_endpoints']; reserved = row.get('reserved_hosts', 1)
        need(type(required) is int and required > 0 and type(reserved) is int and reserved >= 0, 'Endpoint/reservation counts must be nonnegative integers')
        usable = network.num_addresses - 2; capacity = usable - reserved
        outputs.append({'zone': row['zone'], 'cidr': str(network), 'total_addresses': network.num_addresses,
                        'usable_addresses_including_gateway': usable, 'reserved_hosts': reserved,
                        'endpoint_capacity_after_reservations': capacity, 'required_endpoints': required,
                        'spare_after_required_endpoints': capacity - required, 'fits': capacity >= required,
                        'first_usable': str(network.network_address + 1), 'last_usable': str(network.broadcast_address - 1)})
    return {'parent': str(parent), 'parent_total_addresses': parent.num_addresses, 'nonoverlap': True,
            'all_endpoint_counts_fit': all(r['fits'] for r in outputs), 'allocations': outputs,
            'limits': 'Ordinary IPv4 LAN arithmetic only. Parent is an address pool, not a claim about one broadcast domain; throughput, VLAN support, policy and resilience are not inferred.'}


def main():
    p = argparse.ArgumentParser(description=__doc__); p.add_argument('mode', choices=['routes', 'subnets']); a = p.parse_args()
    raw = sys.stdin.read(65537); need(0 < len(raw.encode()) <= 65536, 'Input must be at most64KiB')
    data = json.loads(raw, object_pairs_hook=unique, parse_constant=invalid_constant); need(isinstance(data, dict), 'JSON object required')
    result = routes(data) if a.mode == 'routes' else subnets(data)
    result.update(read_only=True, input_sha256=hashlib.sha256(json.dumps(data, sort_keys=True, separators=(',', ':'), ensure_ascii=False).encode()).hexdigest())
    print(json.dumps(result, indent=2))


if __name__ == '__main__':
    try: main()
    except (ValueError, KeyError, TypeError) as e:
        print(json.dumps({'error': str(e), 'read_only': True})); raise SystemExit(2)
