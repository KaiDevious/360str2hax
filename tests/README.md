# Test plan

## Phase 1 — DNS behavior

- [ ] Select a genuinely free host supporting inbound UDP and TCP port 53.
- [ ] Confirm authoritative DNS responses from an external test client.
- [ ] Confirm TCP fallback works.
- [ ] Confirm only explicitly configured test names are answered with test records.
- [ ] Record results, timestamps, and resolver used.

## Phase 2 — Console network observations

- [ ] Record the Xbox network configuration before testing.
- [ ] Change only the DNS setting for a controlled observation.
- [ ] Use ordinary, user-initiated dashboard network behavior.
- [ ] Record whether the console resolves the test hostname.
- [ ] Restore the original DNS setting after testing.

## Phase 3 — Candidate validation

- [ ] Identify a documented network-facing component.
- [ ] Verify exact dashboard applicability.
- [ ] Establish a safe, non-destructive reproduction plan before attempting any trigger.

No test in this plan currently demonstrates code execution.
