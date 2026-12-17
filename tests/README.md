# Test plan

## Phase 1 — DNS connectivity (completed)

- [x] Create a NextDNS profile and save its Linked IP.
- [x] Configure the profile's IPv4 DNS addresses on the Xbox 360 Slim.
- [x] Run the console's network / Xbox Live connection test successfully (user-reported).

**Result:** ordinary DNS-backed console connectivity works through the selected NextDNS profile. This is not evidence of DNS rewriting, an exploit trigger, or code execution.

## Phase 2 — DNS behavior

- [ ] Confirm Xbox requests appear in the intended NextDNS profile query log.
- [x] Add a harmless rewrite for `dns-test.example.com` to `192.0.2.123`.
- [x] Query the hostname through the profile-specific NextDNS JSON endpoint and independently inspect the returned answer.
- [ ] Confirm unrelated names continue to resolve normally.
- [x] Record the result below.

**Verified rewrite result (2026-12-16):** the profile-specific lookup returned `Status: 0` and an A record for `dns-test.example.com` with data `192.0.2.123` (TTL 300). This confirms that the NextDNS profile rewrite works for the test hostname. It does not show that the Xbox 360 requested this hostname, that any Xbox service is redirected, or that an exploit trigger or code execution exists.

## Phase 3 — Console network observations

- [ ] Record the Xbox network configuration before further testing.
- [ ] Change only the DNS setting for a controlled observation.
- [x] Run ordinary, user-initiated dashboard/network connection testing and capture a batch of DNS log entries (2026-12-16).
- [ ] Confirm the logged requests are attributable to the Xbox 360 rather than another device sharing the public IP.
- [ ] Record whether the console resolves the harmless test hostname.
- [ ] Restore the original DNS setting after testing if needed.

**Observed log batch (2026-12-16, user-provided):** NextDNS showed requests for `notice.xbox.com`, `xetgs.xboxlive.com`, `xeas.xboxlive.com`, `xexds.xboxlive.com`, `www.msftncsi.com`, `settings.xboxlive.com`, `download-ssl.xbox.com`, `download-ssl.xboxlive.com`, `cms-assets.xboxservices.com`, `manifest.xboxlive.com`, `eplists.xboxlive.com`, `roamingprofile.xboxlive.com`, and `login.live.com`. Entries displayed public IP `47.25.153.221`. This is evidence that these names were queried through the linked public connection/profile at that time; a shared public IP alone does not identify the originating device. The test hostname was not among the supplied entries.

## Phase 4 — Candidate validation

- [ ] Identify a documented network-facing component.
- [ ] Verify exact dashboard applicability (target dashboard: 17559).
- [ ] Establish a safe, non-destructive reproduction plan before attempting any trigger.

No test in this plan currently demonstrates code execution.
