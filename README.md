# 360str2hax

Research project exploring whether a DNS-only network entry point can be established on Xbox 360.

> **Status: Early research.** No working exploit or DNS-triggered code execution has been demonstrated.

## Target

- Console: Xbox 360 Slim
- Dashboard: 17559
- Desired entry point: DNS-only, configured through the console's network settings
- Constraints: $0 hosting budget; no USB trigger, game trigger, soldering, or hardware modification as the desired end state

## Important distinction

DNS can redirect a hostname to another address. That does **not** execute code on the console or bypass Xbox 360 signature enforcement. A viable chain would require a reachable console component that processes attacker-controlled network data and contains a separately verified vulnerability.

## Research plan

1. Document the target dashboard and relevant network services.
2. Build and test a harmless DNS response prototype independently of the console.
3. Identify a plausible, documented network-facing attack surface.
4. Validate whether the target component is reachable through ordinary network configuration.
5. Keep any proof-of-concept limited to a controlled, non-destructive test.

## Repository layout

- `research/` — target notes, hypotheses, and source tracking
- `dns/` — DNS design and configuration
- `tests/` — test plans and expected results
- `docs/` — project notes and milestones

## Hosting requirement

A public DNS endpoint must support **both UDP and TCP port 53** to act as a conventional authoritative DNS server. A static GitHub Pages site or a typical HTTPS-only server is not a substitute. Hosting options must be checked for actual inbound port support and free-tier limits before being selected.

## Safety and accuracy

This project is for console security research and interoperability testing. Do not describe an unverified hypothesis as an exploit, and do not test against systems you do not own or have permission to assess.
