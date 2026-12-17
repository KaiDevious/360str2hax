# Vulnerability research tracker

This file separates documented facts from ideas that still need evidence. The target is an Xbox 360 Slim on dashboard 2.0.17559. The project's required entry path remains DNS-only: no USB trigger, game requirement, soldering, hardware modification, local downloads, PC, or router changes.

| Candidate area | Current status | Evidence needed |
| --- | --- | --- |
| Dashboard update/network services | Unverified research lead | Identify exact endpoints, parsers, and dashboard-specific behavior |
| IPTV-related functionality | Documented hypervisor bug reported for 6683–17559; known published chains are not DNS-only | Verify primary implementation and determine whether any console-reachable network path can invoke it without a local app/game/USB trigger |
| Dashboard web/content components | Unverified research lead | Identify a real component and demonstrate externally controlled input handling |

## New research lead — IPTVHaxx (2026-12-16)

A public technical write-up updated 2026-12-15 describes a stack-buffer overflow in the hypervisor syscall `HvxIptvSetSessionKey`. The write-up reports applicability to retail dashboards 6683 through 17559, including the project's target dashboard.

Primary technical write-up:
- https://github.com/InvoxiPlayGames/x360-research/blob/master/exploits/iptv_session_key_overflow.md

The write-up's described exploitation path requires setting IPTV-related extended-keyvault keys under an IPTV setup privilege, loading an appropriately privileged signed IPTV setup application image, and invoking the vulnerable syscall. Its documented DaTArrest / Rock Band Blitz implementation uses a local game-save entry point and reads a XeLL payload from USB. A separate public full-chain project also describes a USB/HFS+ entry path before reaching the IPTV hypervisor bug.

Related public references:
- https://github.com/grimdoomer/Xbox360BadUpdate
- https://github.com/kmx360/Xbox360FullChain
- https://gbatemp.net/news/new-xbox-360-hypervisor-exploit-released-with-100-reliability.687535/

**Assessment for this project:** this is a credible, dashboard-relevant research lead, but it does not satisfy the DNS-only requirement. The IPTV syscall is not itself a DNS resolver feature or a demonstrated remotely reachable network endpoint. DNS rewriting alone cannot invoke a local hypervisor syscall, load a privileged XEX image, or supply the required exploit state. Do not present IPTVHaxx as a DNS-only exploit or as a working result on this user's console. Its published chains rely on local game/save and/or USB-based entry paths that conflict with the project's constraints.

## Required validation

A candidate is relevant only if all of the following are supported:

1. The service exists on the target dashboard and console configuration.
2. The console can reach it through a hostname that can be redirected by the configured DNS resolver.
3. The response or subsequent connection reaches a vulnerable parser on the console.
4. A documented vulnerability affects the exact target build.
5. The proposed test is non-destructive and reproducible.
6. The entry path does not violate the project's DNS-only constraints.

## Do not assume

- A hostname redirect is not arbitrary code execution.
- A vulnerability in another dashboard version is not automatically present in 17559.
- A local USB or game-based exploit is not a DNS-only exploit.
- A hypervisor syscall vulnerability is not automatically remotely reachable.
- A service being reachable does not mean its parser is vulnerable.
