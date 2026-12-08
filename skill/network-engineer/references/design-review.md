# Design review

Start with users/services, trust boundaries, traffic matrix, growth, physical sites, constraints, operator skills, budget, outage tolerance and management/recovery access. Separate known requirements from assumptions. Missing performance measurements or device capabilities must remain unknown.

Check address allocation for overlap, host capacity, growth and summarization. Size IPv4 subnets with reserved addresses where applicable; identify IPv6 needs rather than assuming IPv4 isolation also covers IPv6. Separate endpoint access, router management, shared services and transit policy. Define allowed initiators and replies; naming VLANs does not enforce those permissions.

Assess gateway/routing placement, static versus dynamic routing, route ownership, default propagation, NAT boundaries and return paths. Compare operational simplicity with scaling/convergence requirements. Explicitly identify single points of failure in the gateway, switching, uplink, power, ISP and management paths. Multiple logical interfaces on the same chassis do not provide chassis redundancy.

Discuss what happens during each required failure: detection, alternate path/state, expected interruption and restoration. Redundant links need an appropriate loop-prevention/routing mechanism. Dual devices do not guarantee seamless stateful failover. If a hardware/budget constraint makes the availability requirement impossible, say so and present constrained alternatives without promising compliance.

Give a recommended option and a feasible alternative, with reasons and limits. Include staged migration, management-access protection, backup/rollback, monitoring and tests for both intended connectivity and isolation. Validate assumptions and proposed capacity through measurement before committing to an availability or throughput claim. Avoid introducing complex overlays or dynamic protocols unless requirements justify their operating cost.
