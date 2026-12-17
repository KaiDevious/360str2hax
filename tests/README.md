# Test plan

## Phase 1 — DNS connectivity (completed)

- [x] Create a NextDNS profile and save its Linked IP.
- [x] Configure the profile's IPv4 DNS addresses on the Xbox 360 Slim.
- [x] Run the console's network / Xbox Live connection test successfully (user-reported).

**Result:** ordinary DNS-backed console connectivity works through the selected NextDNS profile. This is not evidence of DNS rewriting, an exploit trigger, or code execution.

## Phase 2 — DNS behavior

- [ ] Confirm unrelated names continue to resolve normally.
- [x] Add a harmless rewrite for `dns-test.example.com` to `192.0.2.123`.
- [x] Query the hostname through the profile-specific NextDNS JSON endpoint and inspect the returned answer.
- [x] Add a second harmless rewrite for `dns-check.example.com` to `192.0.2.200`.
- [x] Query the second hostname through the same profile-specific endpoint and inspect the returned answer.

**Verified rewrite results (2026-12-16):**
- `dns-test.example.com` returned `Status: 0` and A record `192.0.2.123` (TTL 300).
- `dns-check.example.com` returned `Status: 0` and A record `192.0.2.200` (TTL 300).

These independently confirm that two distinct rewrites work in the configured NextDNS profile. They do not show that the Xbox 360 requested either test hostname, that any Xbox service is redirected, or that an exploit trigger or code execution exists.

## Phase 3 — Console network observations

- [ ] Record the Xbox network configuration before further testing.
- [ ] Change only the DNS setting for a controlled observation.
- [x] Run ordinary, user-initiated dashboard/network connection testing and capture a batch of DNS log entries (2026-12-16).
- [ ] Confirm the logged requests are attributable to the Xbox 360 rather than another device sharing the public IP.
- [ ] Record whether the console resolves either harmless test hostname.
- [ ] Restore the original DNS setting after testing if needed.

**Observed log batch (2026-12-16, user-provided):** NextDNS showed requests for `notice.xbox.com`, `xetgs.xboxlive.com`, `xeas.xboxlive.com`, `xexds.xboxlive.com`, `www.msftncsi.com`, `settings.xboxlive.com`, `download-ssl.xbox.com`, `download-ssl.xboxlive.com`, `cms-assets.xboxservices.com`, `manifest.xboxlive.com`, `eplists.xboxlive.com`, `roamingprofile.xboxlive.com`, and `login.live.com`. Entries displayed public IP `47.25.153.221`. User reported the Xbox Series X was powered off during this observation, making the Xbox 360 the likely source, although a shared public IP alone cannot identify an individual device. The user also confirmed that `xetgs.xboxlive.com`, `xeas.xboxlive.com`, `xexds.xboxlive.com`, `settings.xboxlive.com`, and `manifest.xboxlive.com` appear in NextDNS Analytics. Neither test hostname appeared in the supplied log batch.

## Phase 4 — Candidate validation

- [ ] Identify a documented network-facing component.
- [ ] Verify exact dashboard applicability (target dashboard: 17559).
- [ ] Establish a safe, non-destructive reproduction plan before attempting any trigger.

No test in this plan currently demonstrates code execution.
