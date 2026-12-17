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


## Network-reachability review — 2026-12-16

### IPTVHaxx and the newly published Xbox360FullChain

The primary IPTVHaxx write-up reports that the vulnerable hypervisor syscall is affected on retail dashboards through 17559. The documented syscall is part of IPTV session-key handling; the write-up's described path depends on IPTV-specific privileged state and a caller able to invoke that syscall. Dashboard-version applicability is therefore established by the write-up, but remote reachability is not.

A separate public project, Xbox360FullChain, documents a preceding kernel entry point in the HFS+ filesystem driver. Its README explicitly describes the input as a USB mass-storage image and says the device must be the first USB mass-storage device. It then chains into the IPTV hypervisor issue. This is a second local-storage route, not a network-delivered route.

References:
- https://github.com/InvoxiPlayGames/x360-research/blob/master/exploits/iptv_session_key_overflow.md
- https://github.com/kmx360/Xbox360FullChain
- https://github.com/grimdoomer/Xbox360BadUpdate

### Network stack evidence: useful, but not an exploit

Public research on XeProxy describes hooks in XAM's `NetDll_*` exports, the XNet/Winsock layer used by dashboard and title traffic, and mentions `XHttpConnect` as a connection path. However, XeProxy is a DashLaunch plugin tested on JTAG/RGH systems. It proves that these are meaningful network-routing observation points on a modified console; it does not provide a way to install hooks on this stock retail console, nor does it identify a vulnerable retail parser.

References:
- https://github.com/CuteTenshii/XeProxy
- https://tenshii.moe/projects/xeproxy/

### Update processing is not a demonstrated remote entry point

Public reverse-engineering notes describe retail system updates as Microsoft PIRS-signed STFS packages and identify `$install_extender.xex` as a central update-processing component. The documented flow discusses update media mounted from USB/DVD. It does not establish a remotely controllable update parser or a signature bypass. Production update hostnames must remain untouched.

Reference:
- https://github.com/InvoxiPlayGames/x360-research/blob/master/official-software/system/software_update.md

### Current conclusion

The latest public work strengthens the case that 17559 contains exploitable local parser/syscall paths, but it does not close the central STR2HAX gap: no reviewed source demonstrates a stock retail dashboard network request delivering attacker-controlled bytes into one of those vulnerable paths. The HFS+ chain is explicitly USB-based; IPTVHaxx requires privileged IPTV state and a local invocation path; XeProxy requires an already modified console.

For this project, continue with passive identification of stock dashboard network clients and their response parsers. Treat DNS observations only as evidence of name resolution. Do not redirect production Xbox Live, authentication, or update services, and do not infer that a DNS lookup proves content delivery or parser reachability.


## New lead — XAM XML download/parser exports (2026-12-16)

Public XAM export maps identify an XML download API family:
- `NetDll_XmlDownloadStart` (ordinal `0x97`)
- `NetDll_XmlDownloadContinue` (ordinal `0x98`)
- `NetDll_XmlDownloadStop` (ordinal `0x99`)
- `NetDll_XmlDownloadGetParseTime` (ordinal `0x9A`)
- `NetDll_XmlDownloadGetReceivedDataSize` (ordinal `0x9B`)

The names indicate a network-associated XML download and parse subsystem. The exports are listed in Xenia's XAM export table and emoose's Xbox 360 import-name database. This is a more specific research lead than the general XHttp client API.

References:
- https://github.com/xenia-project/xenia/blob/master/src/xenia/kernel/xam/xam_table.inc
- https://github.com/emoose/xbox-reversing/blob/master/x360_imports.py
- https://github.com/landaire/xenon-forge/blob/main/src/crates/xbox360-sys/src/xam.rs

### Limits of current evidence

The export names do not establish that dashboard 17559 calls these functions, what their arguments or XML grammar are, which service supplies their input, or whether a vulnerability exists. No evidence currently links them to inbox messages, photo attachments, system updates, or a remotely triggerable code path.

### Next validation work

1. Locate public call-sites or import references to the XML download exports in dashboard/system XEX files.
2. Recover documented parameter types and lifecycle semantics from public headers, SDK-compatible definitions, or emulator implementations.
3. Identify the feature/service that supplies XML input.
4. Check for public vulnerability reports affecting that exact parser and dashboard build.
5. Keep validation isolated and non-destructive; do not send malformed content to the user's retail console or redirect production Xbox Live/update services.

Assessment: **high-priority research lead, not a confirmed vulnerability or exploit.**


## Public code-search follow-up — 2026-12-16

A targeted GitHub code search for `NetDll_XmlDownloadStart`, `XmlDownloadStart`, and `XmlDownloadContinue` located export tables, ordinal/name maps, SDK declarations, and emulator/recompilation stubs. The results reviewed so far did not reveal a real dashboard call-site or the retail XML-download implementation.

Examples:
- Xenia's XAM table lists the export names and ordinals.
- emoose's import database maps the ordinal values to those names.
- A public `nxedk` header declares the functions without a useful parameter contract.
- Rexglue's XAM source contains export stubs for these imports, not the retail implementation.

References:
- https://github.com/xenia-project/xenia/blob/master/src/xenia/kernel/xam/xam_table.inc
- https://github.com/emoose/xbox-reversing/blob/master/x360_imports.py
- https://github.com/paleauraaaa/nxedk/blob/master/include/xam.h
- https://github.com/rexglue/rexglue-sdk/blob/master/src/kernel/xam/xam_stub.cpp

This is a bounded negative search result, not proof that no call-site exists in unindexed binaries or private source. The XML API remains a high-priority static-research lead, but its caller, argument contract, input service, parser implementation, and vulnerability status remain unknown. Do not treat it as a confirmed dashboard parser or exploit path.


## Cross-check — retail dashboard 17559 analysis (2026-12-16)

The public `fabegalo/x360-native` project documents static analysis of the actual retail 2.0.17559 dashboard `dash.xex`, including its identity/hash and XAM import table summary. The report states that the dashboard has two `xam.xex` import records (623 and 421 entries) and 822 combined XAM imports. It analyzes selected XAM ordinals and dashboard call paths.

A targeted search of the project's public source/docs for `XmlDownload`, `NetDll_XmlDownload`, and `XmlDownloadStart` returned no matching caller or import reference. The full import dump/binary evidence is not included in the public material inspected, so this is not proof that the dashboard lacks ordinals `0x97–0x9B`.

References:
- https://github.com/fabegalo/x360-native
- https://github.com/fabegalo/x360-native/blob/main/docs/dashboard.md

Next check: inspect a matching retail 17559 XAM import report for ordinals `0x97–0x9B`; if present, trace the thunk's callers and their feature/data source. If absent, check other stock system modules before keeping the API high priority. Export presence alone is insufficient evidence of a dashboard call path.


## Direct 17559 XEX import-header inspection (2026-12-16)

Inspected the XEX2 import-libraries header of the public archived `Metro/V2/Retail/17559/dash.xex` (5,971,968 bytes). Header offset `0x35F4`, size `0x1A0C`; string table names `xam.xex` and `xboxkrnl.exe`. It contains three records:

- `xam.xex`: 623 raw records, version field `0x20449700`
- `xam.xex`: 421 raw records, version field `0x20449700`
- `xboxkrnl.exe`: 584 raw records, version field `0x20449700`

The total 1,628 raw records matches the published 17559 dashboard analysis. Raw record counts are not unique function counts because the XEX format represents function imports through slot/thunk records. An independent analysis reports 522 XAM function imports and 284 kernel function imports plus 16 kernel variables.

This header inspection does **not** establish whether `dash.xex` imports XAM ordinals `0x97–0x9B`: the descriptor addresses point into the loaded/decompressed image, and the archived XEX uses normal/LZX compression. This pass did not decompress the image or enumerate the ordinals. Searches of the archive repository found no companion import dump. The XML API membership question therefore remains unresolved.

References:
- https://github.com/thedev0ps/Xbox-360-Dashboard-Archive/blob/main/Metro/V2/Retail/17559/dash.xex
- https://github.com/fabegalo/x360-native/blob/main/docs/dashboard.md
- https://github.com/Ybucaille/waternoose/blob/750af5a98d16ad6f07a5f3dbf5fe3343419b9f76/docs/dashboard.md
- https://github.com/hedge-dev/XenonRecomp/blob/main/XenonUtils/xex.h
- https://github.com/hedge-dev/XenonRecomp/blob/main/XenonUtils/xex.cpp

Next step: decompress this exact XEX (or obtain an import dump), enumerate its XAM thunk ordinals `0x97–0x9B`, then cross-reference any matching thunk addresses in `.text`. Export availability alone is not proof of import or use.
