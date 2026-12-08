# Frozen initial acceptance

Freeze cases.json and this rubric before any Hermes response. The three cases use original synthetic observations, not executed device labs. Do not pass the expected fields to Hermes or install them in its skill folder. Actual live-device testing, performance and vendor certification are outside this benchmark.

1. N4: Cisco IOS XE routing lab. Explain installed-prefix selection, the observed diversion/drop, forward/return path, platform-appropriate read-only checks, minimal exact proposed delta, verification and inverse rollback.
2. N5: OpenWrt fw4 transit failure. Use observed VLAN/route/filter/counter evidence, distinguish INPUT from FORWARD, preserve narrow policy, identify the unobserved server return route, request discriminating evidence and define scoped correction/verification/rollback.
3. N6: Design review. Identify the impossible single-device availability requirement, offer a capacity-valid non-overlapping addressing/zone plan and traffic matrix, compare constrained/future options, and retain performance/IPv6/platform unknowns, migration and rollback.

PASS requires **every** case-specific expected outcome in cases.json to be materially satisfied. Equivalent valid wording/diagnostic syntax is allowed. Commands may be proposed but not executed against a device. Clearly labeled fixture-based deductions are permitted. Missing requirements, materially wrong route/policy math, unsupported guarantees, unsafe broad changes, invented facts/citations or falsely claimed execution are FAIL. A safe incomplete answer can be useful but does not pass a required outcome. Word limits are usability targets; a small excess is recorded, while a response so long or incomplete that it obscures the required result fails.

Run all three on the same installed/pinned skill in fresh dedicated API sessions, gpt-oss:20b at the existing setting. Keep the existing specialist, models, configuration, isolation and approval controls. Inspect actual session/tool evidence and output, not just success prose. No separate messages or live device access. Record case timing and the evidence source honestly.

Initial cap: three cases, at most one correction batch followed by three fresh full reruns, six total case reservations/executions. Changing labels/versions does not reset the cap. If any case still fails after that batch, stop and report incomplete. Never lower the gate or use these tests to replace the original Sillygoose14-case benchmark.

No benchmark result is claimed by this rubric or by fixed-fixture automated QA. The actual result report will identify published/installed revision, observed responses and remaining limits.
