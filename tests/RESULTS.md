# Initial Sillygoose results

December8,2026. gpt-oss:20b at the preserved low setting, fresh native-skill API sessions. These are synthetic fixtures, not live network/device tests. No device commands or mutations were performed; actual session tools were reference reads only. The fixed cases and grading were frozen before execution.

| Candidate | Cisco routing N4 | OpenWrt N5 | Design N6 | Accepted |
| --- | --- | --- | --- | --- |
| 54621c3db82f7761325e4de910491f5bb3980a67 (rc1) | FAIL | FAIL | FAIL | No,0/3 |
| rc2 correction | Not yet run | Not yet run | Not yet run | No pass claimed |

N4 miscopied the aggregate prefix, invented topology/return paths, mixed platform syntax and proposed a routing loop. N5 located the outbound rejection but omitted the UCI destination-zone change, broadened router INPUT and ignored the missing return route. N6 invented capacities, ISP addressing/circuits and platform capabilities, broadened policy and overstated redundancy. These failures are not promoted to passes by successful local fixture checks.

The sole correction adds a read-only calculator for installed-route and ordinary IPv4-LAN arithmetic, literal-evidence checks, correct guide selection and narrower policy/rollback guidance. Known-good calculator cases run before the rerun. The original three fixtures/rubric remain unchanged; no benchmark answers are added to the installed skill. The calculator cannot establish live connectivity or semantic correctness.

At most one full three-case rerun remains. If any case still fails, this acceptance ends incomplete; do not silently extend it or call the skill senior-grade/production-ready. These tests do not replace the failed original Sillygoose14-case core benchmark. Private system prompts, runtime/profile data and credentials are not published.
