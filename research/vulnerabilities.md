# Vulnerability research tracker

This file separates documented facts from ideas that still need evidence.

| Candidate area | Current status | Evidence needed |
| --- | --- | --- |
| Dashboard update/network services | Unverified research lead | Identify exact endpoints, parsers, and dashboard-specific behavior |
| IPTV-related functionality | Unverified research lead | Verify service availability, affected builds, reachability, and technical write-up |
| Dashboard web/content components | Unverified research lead | Identify a real component and demonstrate externally controlled input handling |

## Required validation

A candidate is relevant only if all of the following are supported:

1. The service exists on the target dashboard and console configuration.
2. The console can reach it through a hostname that can be redirected by the configured DNS resolver.
3. The response or subsequent connection reaches a vulnerable parser on the console.
4. A documented vulnerability affects the exact target build.
5. The proposed test is non-destructive and reproducible.

## Do not assume

- A hostname redirect is not arbitrary code execution.
- A vulnerability in another dashboard version is not automatically present in 17559.
- A local USB or game-based exploit is not a DNS-only exploit.
- A service being reachable does not mean its parser is vulnerable.
