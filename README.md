# Hermes Network Engineer

A reusable Hermes skill for evidence-led Cisco and Linux/OpenWrt troubleshooting and network design review. It traces forward and return paths, separates facts from hypotheses, diagnoses before changes, and explains verification, rollback and design tradeoffs.

**Status: experimental source; acceptance failed and the Sillygoose installation was rolled back.** Both actual three-case rounds scored0/3. The sole correction and six-case limit are exhausted. The verified calculator was not invoked by the agent; correct local arithmetic does not make its network recommendations reliable. See [tests/RESULTS.md](tests/RESULTS.md), the retained responses and the frozen [tests/ACCEPTANCE.md](tests/ACCEPTANCE.md). No live Cisco/OpenWrt lab is implied by synthetic transcript tests. This is not a senior-grade or production-ready release.

The skill contains Markdown references and one read-only Python-standard-library calculator. No runtime packages, network access, models, device images, plugins or configuration changes are installed. It works with existing tool access; it does not grant live-device authorization. Sillygoose keeps gpt-oss:20b as its main model and Gemma for vision.

## Use

For an explicitly reviewed experimental installation, start a fresh Hermes session. The failed tested candidate is not currently installed on Sillygoose:

```text
/network-engineer Diagnose this flow from the supplied observations: [source, destination, protocol/port, topology, platform/version and outputs]. Trace forward and reply paths. Diagnose first; propose a minimal correction with verification and rollback. Do not change a live device.
```

For design work, give requirements, trust zones, addressing, hardware constraints, failure tolerance and measured capacity. The skill loads only the relevant Cisco, Linux/OpenWrt or design reference. Precise device commands and compatibility still need version-specific verification. Vendor/reference links are indexed with inspection limits; upstream manuals and code are not bundled.

## Reproduce an experimental installation on the host

Clone the public project on the **host**, inspect its files and choose a complete 40-character commit SHA from the repository's history. The installer performs no network calls and copies only the six skill Markdown files and the read-only calculator. Tests and expected answers are not installed.

```sh
git clone https://github.com/Penguin-Dev93/hermes-network-engineer.git
cd hermes-network-engineer
git checkout --detach VERIFIED_COMMIT_SHA
python3 scripts/check.py
python3 scripts/install.py --revision VERIFIED_COMMIT_SHA --home "$HOME/.hermes"
```

The last command is a read-only preflight. To install after reviewing it:

```sh
python3 scripts/install.py --revision VERIFIED_COMMIT_SHA --home "$HOME/.hermes" --apply --receipt "$HOME/network-engineer-install.json"
```

Replace VERIFIED_COMMIT_SHA with the actual reviewed 40-character SHA; it is intentionally not a mutable branch/tag. The current checkout, committed skill-file hashes and release manifest must match. The existing `skills/sillygoose` parent must exist. The installer refuses an existing destination and symlink paths; it preserves mounted directory roots, unrelated files and configuration. Choose a new receipt path every time, outside the checkout and installed skill. Use physical absolute paths if your home directory is a symlink. It does not restart Hermes. Start a new session for skill discovery.

Sillygoose host destination: `~/.hermes/skills/sillygoose/network-engineer`; existing container view: `/root/.hermes/skills/sillygoose/network-engineer`. No new mount is needed. Keep skills, /input and /knowledge read-only; /scratch and /output retain their existing roles.

## Rollback

Keep the install receipt and the exact reviewed checkout. Preview rollback:

```sh
python3 scripts/install.py --revision VERIFIED_COMMIT_SHA --home "$HOME/.hermes" --rollback "$HOME/network-engineer-install.json"
```

Add `--apply` to remove only that matching installation. Rollback refuses changed files, symlinks or additional files, protecting later work. It never removes a parent skills directory or changes configuration/services. For an update, deliberately roll back the matching unchanged installation first, then inspect and install the new pinned revision with a new receipt. Do not overwrite a working skill in place.

## Checks and references

`python3 scripts/check.py` uses only the Python standard library. It checks the complete public file set and installable manifest, relative links, independent longest-prefix/forward-return fixture facts, input-versus-forward policy conditions and design address capacity/non-overlap. Nine calculator checks cover prefix choice/counterfactual removal, same-prefix retention, IPv6, missing routes, invalid numbers, endpoint capacity, overlap and undersized pools. `python3 scripts/test_install.py` checks temporary-profile installation, refusal and rollback after the repository has a commit. No device access or model call is made by either script.

The installed calculator takes JSON on stdin in `routes` or `subnets` mode and prints JSON. It performs no device/packet/file/network operations. Routes must already be installed; it does not simulate protocol convergence, hardware forwarding or live connectivity. Subnet sizing covers ordinary IPv4 LANs, reserves a gateway address by default and keeps total/usable/endpoint/spare counts separate. Correct arithmetic does not certify the model's diagnosis or recommendations.

The three actual Hermes tests use fresh sessions and evaluator-only expected outcomes. All three must pass; no fabricated execution, evidence or applied-fix claims are accepted. At most one correction batch and six case reservations are allowed for the initial Sillygoose acceptance. Failed evidence is retained; further features belong in a separate backlog.

Versioned notes live with the skill. Larger private/vendor manuals may remain in the existing read-only `/knowledge/documentation/network-engineer/` library if present, with title, source, version, date and sections indexed. Do not put private configurations, credentials or nonredistributable device images in this public repository.

MIT license for this original project; linked Cisco, Linux, iproute2 and OpenWrt material retains its own terms. No affiliation or endorsement is claimed.
