# Closed initial acceptance — FAILED

December8,2026. Both frozen three-case rounds scored **0/3**. The sole correction and six-case limit are exhausted; no further correction or favorable rerun is part of this experiment. The unaccepted skill was removed from Sillygoose through its hash-checked rollback. The original deployment was restored; no live devices were accessed or changed.

| Candidate | Tested published/installed revision | Cisco N4 | OpenWrt N5 | Design N6 | Accepted |
| --- | --- | --- | --- | --- | --- |
| rc1 | 54621c3db82f7761325e4de910491f5bb3980a67 | FAIL | FAIL | FAIL | No,0/3 |
| rc2 | 40156cdd59dbfa2fb97200667f3e7fbfc61dacbb | FAIL | FAIL | FAIL | No,0/3 |

These are original synthetic fixtures, not executed vendor labs or performance certification. Cases and grading were frozen before the first response and stayed unchanged. Fresh native-skill API sessions recorded gpt-oss:20b; requests used the existing low setting. Provider-side effort enforcement was not independently attested. Model roles, specialist configuration, approval controls and offline architecture were preserved. Actual session tools were only skill_view reference reads. The agent never invoked the read-only calculator or ran device commands.

## Findings

The initial Cisco answer changed the aggregate prefix, invented topology/reply paths and proposed a routing loop. The correction improved its selected prefix and exact static-route removal/rollback, but still invented ICMP routing, omitted the intended post-change reply path and checked the wrong egress. It failed.

The initial OpenWrt answer identified the outbound rejection but omitted destination zone lan and broadened router INPUT. The correction recognized the missing server return route but again omitted the destination zone, explicitly claimed it was unnecessary, and retained an ineffective committed-state rollback. It failed.

The initial design answer invented capacity and platform/ISP facts. The correction still calculated /16 as4096, conflated usable/reserved capacity, contradicted intended isolation and proposed single-router pseudo-redundancy while assuming unmeasured capabilities. It failed.

## What actually passed

Local fixture/package checks, native Hermes frontmatter parsing, seven temporary-profile install/refusal/rollback checks, nine calculator checks and two known-good examples of the installed helper in the existing offline container passed before the rerun. These validate package/mechanical behavior; they do not upgrade failed agent answers. The generic Codex quick validator could not run because PyYAML was absent; nothing was installed. The native Hermes parser and standard-library checks passed.

The original four Sillygoose skills and pre-test files/configuration were restored after the failed experiments. The failed workflow prototype is inactive, the unaccepted network skill is absent, and Signal/API health and model/isolation preservation were checked without further model tests. Private receipts, system prompts and runtime/profile data are not published. Retained orphaned bytecode is inactive and was not treated as a loaded plugin.

## Reproduction and retained output

The unchanged inputs and expected outcomes are in [cases.json](cases.json); grading is in [ACCEPTANCE.md](ACCEPTANCE.md). Full final responses, their hashes, timings, grades and observed tool names are retained in [rc1 responses](results-rc1.json) and [rc2 responses](results-rc2.json). These failed answers are evidence of limitations, not configuration recipes to deploy.

| Candidate | Case | Result | Observed duration |
| --- | --- | --- | --- |
| rc1 | N4 | FAIL | 52.309s |
| rc1 | N5 | FAIL | 42.229s |
| rc1 | N6 | FAIL | 70.364s |
| rc2 | N4 | FAIL | 68.413s |
| rc2 | N5 | FAIL | 52.292s |
| rc2 | N6 | FAIL | 76.498s |

No response-time SLA was agreed. The final report-only commit changes no installable skill payload; the tested payload remains exactly the rc2 revision above. Experimental installation/rollback instructions remain in README for reviewed reproduction. Do not interpret publication, the calculator's correctness or successful installation as senior-grade acceptance. These tests do not replace the separately failed original14-case Sillygoose benchmark.
