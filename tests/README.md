# Test plan

## Phase 1 — DNS connectivity (completed)

- [x] Create a NextDNS profile and save its Linked IP.
- [x] Configure the profile's IPv4 DNS addresses on the Xbox 360 Slim.
- [x] Run the console's network / Xbox Live connection test successfully (user-reported).

**Result:** ordinary DNS-backed console connectivity works through the selected NextDNS profile. This is not evidence of DNS rewriting, an exploit trigger, or code execution.

## Phase 2 — DNS behavior

- [ ] Confirm Xbox requests appear in the intended NextDNS profile query log.
- [ ] Check whether a harmless, user-controlled test hostname can be rewritten by the profile.
- [ ] Verify the returned answer independently.
- [ ] Confirm unrelated names continue to resolve normally.
- [ ] Record results and timestamps.

## Phase 3 — Console network observations

- [ ] Record the Xbox network configuration before further testing.
- [ ] Change only the DNS setting for a controlled observation.
- [ ] Use ordinary, user-initiated dashboard network behavior.
- [ ] Record whether the console resolves the test hostname.
- [ ] Restore the original DNS setting after testing if needed.

## Phase 4 — Candidate validation

- [ ] Identify a documented network-facing component.
- [ ] Verify exact dashboard applicability (target dashboard: 17559).
- [ ] Establish a safe, non-destructive reproduction plan before attempting any trigger.

No test in this plan currently demonstrates code execution.
