# Packet-flow reasoning

Define one flow by address family, source, destination, protocol and ports. Identify which host initiates it and whether the destination is a router address or a remote endpoint. Keep the original tuple and any translated tuple distinct. A router-originated ping can take different policy and source-address paths from forwarded client traffic.

Build a hop ledger from observations: ingress interface and VLAN, bridge membership, route/VRF or policy-table lookup, filter decision, translation, egress and next-hop resolution. Track the reply separately using its actual post-translation addresses. If a packet is absent from a capture, distinguish a demonstrated absence from an unsuitable capture point/filter, hardware offload, missing permissions or an observation window that missed the flow.

Use a test that removes one uncertainty at a time. Destination-IP success with a hostname failure suggests investigating resolution, but does not prove a specific DNS fault. A route entry does not establish adjacency, policy permission or application availability. A timeout does not identify the dropping hop. Compare counters before and after a fresh controlled flow and correlate timestamps. Avoid broad captures of unrelated or sensitive traffic.

Preserve exact supplied values and distinguish fixture-derived reasoning from executed diagnostics. If observations conflict, retain the conflict and identify the next measurement rather than inventing an explanation. A change plan should include the currently observed state, intended delta, rollback state and success/failure criteria.
