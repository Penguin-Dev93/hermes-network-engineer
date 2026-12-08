# Primary-source index

Inspected December8,2026. These references establish concepts and syntax; they do not certify arbitrary hardware, releases or a live network. Check the relevant current/vendor-specific material for operational changes. No vendor manuals, proprietary images or upstream source code are redistributed here; linked sources retain their own licenses.

| Source | Inspected location | Scope |
| --- | --- | --- |
| [Cisco — Understand Administrative Distance](https://www.cisco.com/c/en/us/support/docs/ip/border-gateway-protocol-bgp/15986-admin-distance.html) | RIB Route Comparison; Route Installation; Longest Prefix Match (Forwarding) | Same-prefix installation versus forwarding, next-hop resolution; page reports update July20,2026. |
| [Cisco — IP Routing Configuration Guide, Cisco IOS XE17.x: Basic IP Routing](https://www.cisco.com/c/en/us/td/docs/routers/ios/config/17-x/ip-routing/b-ip-routing/m_iri-iprouting.html) | Static Routes; routing-table display commands | IOS XE static-route/no-form and read-only route diagnostics. Feature/platform support must still be checked. |
| [OpenWrt firewall4 — ruleset.uc](https://github.com/openwrt/firewall4/blob/master/root/usr/share/firewall4/templates/ruleset.uc) | input/forward/output chains; inspected file blob f5be6bebd36f58b35340333b5116d77f758d6f27 | Actual upstream hook separation and state handling. Master is mutable; this is not a pinned release compatibility claim. |
| [OpenWrt firewall4 — fw4](https://github.com/openwrt/firewall4/blob/master/root/sbin/fw4) | print/start/reload functions; inspected file blob d9ac8a19fb6247661b5b8bc73e8c73fb91c6b826 | Rendering versus applying rules. |
| [ip-route(8) — Linux manual page](https://man7.org/linux/man-pages/man8/ip-route.8.html) | SYNOPSIS; ip route get | Destination/source/ingress/mark/VRF lookup, no test-packet transmission. |
| [ip-rule(8) — Linux manual page](https://man7.org/linux/man-pages/man8/ip-rule.8.html) | DESCRIPTION; priority PREFERENCE | Rule selection before route-table lookup; smaller numeric priorities first. |
| [IP Sysctl — Linux Kernel documentation](https://docs.kernel.org/networking/ip-sysctl.html) | ip_forward; rp_filter; src_valid_mark | Forwarding and reverse-path validation; consult actual per-interface settings. |

The OpenWrt wiki firewall_configuration page returned an Anubis Access Denied error during this review. It was not treated as inspected evidence; the accessible official firewall4 source was inspected instead. No access-control bypass was attempted.

Larger local manuals may be indexed under `/knowledge/documentation/network-engineer/` using title, source, platform/version, date, license/access restrictions and relevant sections. Do not publish private/nonredistributable manuals or invent a local library that is not present.
