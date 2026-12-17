# Xbox 360 DNS-Only Modding Research

**Status:** Research archive — no DNS-only retail exploit demonstrated  
**Target:** Xbox 360 Slim, Trinity motherboard, dashboard 17559, retail/untouched  
**Research scope:** Whether DNS redirection alone can cause unsigned code execution on a retail console.

> This document records research and conclusions, not a working exploit. No physical-console exploit test has been completed. Reverse-engineered dashboard findings and historical research are identified as such.

## 1. Target and constraints

- Console: Xbox 360 Slim, Trinity motherboard, dashboard 17559.
- Starting state: retail, untouched.
- Desired capability: execute unsigned code using DNS redirection alone.
- Available client hardware: Xbox Series X only; no PC, phone, or Linux machine.
- Budget: $0.
- Excluded: soldering, modchips, hardware modification, USB, game-save exploits, and any other local exploit trigger.
- Practical limitation: Xbox Edge blocks downloads, so local file-based testing is not currently available.

These constraints matter: several known Xbox 360 software exploits are real, but they do not satisfy the DNS-only requirement.

## 2. Executive conclusion

**No DNS-only retail unsigned-code exploit has been found.** Public evidence points against a simple DNS softmod on stock 17559.

DNS can redirect a hostname to a different server. That does not, by itself:
- bypass HTTPS or console/service authentication;
- produce Microsoft-signed manifests or packages;
- change the console's executable-signature policy;
- make an unsigned XEX or Lua package trusted.

A viable DNS-only discovery would need a documented retail call path in which DNS-controlled network data reaches a vulnerable parser/loader or security-sensitive writable setting and then causes execution without Microsoft signatures. No such path has been demonstrated in the research below.

This is not a mathematical proof that no undiscovered bug exists. It is the current evidence-based assessment.

## 3. EPIX dashboard, ads, and remote Lua

### 3.1 Historical EPIX MITM research

Landairé's article, *MITMing the Xbox 360 Dashboard for Fun and RCE* (30 July 2024), documents EPIX manifests containing dynamic marketplace slots, image URLs, click actions, and references to LUAXZP `.lzp` Lua scripts.

The article reports that:
- manifests and referenced XUI Lua scripts (`.lzp`) were RSA-signed;
- the author's historical MITM work used alternate signed EPIX channels;
- image/display resources could be changed through a mirror;
- the result enabled arbitrary Lua scripting in a Preview Tool/staging context, not native unsigned XEX execution;
- staging mode alone did not make arbitrary unsigned content acceptable. The signature verifier's caller had to request the relevant untrusted-content behavior, and the retail dashboard did not appear to pass that flag.

**Interpretation:** EPIX is a real network-fed content surface, but the historical result is not a demonstrated retail DNS-only exploit. Image manipulation and Lua scripting in a special staging context are not equivalent to unsigned native code execution.

Source: https://landaire.net/mitming-the-xbox-360-dashboard-for-rce-and-fun/

### 3.2 17559 homepage manifest verification

The pinned `lizardpeter/x360-decomp` repository documents the 17559 EPIX homepage reader:
- dashboard EPIX reader address: `0x9232F518`;
- manifest open flags: `0x723`;
- bit `0x100` causes a signature check through `XamVerifyXSignerSignature`;
- the unsigned-file path fails with `800B0100`;
- the retail path does not set the `0x2000` flag that would allow unsigned content through.

The documented behavior is that an unsigned `dashhome.xml` is rejected and the dashboard falls back to built-in `dashhome-offline.xml`.

This is reverse-engineered/recompiled 17559 behavior, not a physical Trinity-console test.

Source: https://github.com/lizardpeter/x360-decomp/blob/652d0b8416981f9e44f8f7d5d0b4ea7a216022d0/docs/live-service.md

### 3.3 Experimental unsigned-EPIX patch

The same repository contains `enhanced/metro_unsigned_epix.hpp`, an opt-in patch for the reconstructed dashboard. It adds unsigned-content flag `0x2000` to EPIX homepage manifest downloads and adjusts digest handling for changed unsigned manifests. Its patch record is marked `in_review`.

This is a dashboard modification, **not** a retail exploit. It demonstrates that unsigned EPIX support requires changing dashboard behavior.

Sources:
- https://github.com/lizardpeter/x360-decomp/blob/652d0b8416981f9e44f8f7d5d0b4ea7a216022d0/enhanced/metro_unsigned_epix.hpp
- https://github.com/lizardpeter/x360-decomp/blob/652d0b8416981f9e44f8f7d5d0/services/live/epix.py

### 3.4 Remote `.lzp` loader: unresolved detail

Historical research explicitly says the EPIX Lua scripts were RSA-signed. The 17559 documentation also records `.lzp` assets in older EPIX layouts and a separate system online extension, `luaext.xex`, that provides the native Lua runtime and is authenticated through the system-online manifest/hash/signature chain.

A further source check sharpened (but did not close) this question:

- The pinned 17559 research service classifies `.lzp` as an opaque `application/octet-stream` asset and returns the staged bytes directly. It does not verify or transform the package. This is server-side behavior, not the console's loader.
- The 17559 dashboard captures show `luaext.xex` downloaded separately as a system online extension. The repository describes it as the Lua runtime; it is not the remote script package itself.
- The instrumentation notes identify dashboard content-package enumeration and `XamContentOpenPackageFile` paths, but do not establish a complete `.lzp` verification-to-execution call chain.

Historical research remains the strongest direct statement about the script packages: the author explicitly says the XUI Lua scripts referenced by EPIX manifests were RSA-signed. The same article explains that `XamVerifyXSignerSignature` governs dashboard manifests and Lua scripts, and that staging mode alone is insufficient unless the caller passes the flag allowing untrusted signatures in the devkit/staging case. The retail dashboard did not appear to pass that flag.

**Current conclusion:** there is no evidence that a stock 17559 retail dashboard accepts unsigned `.lzp` scripts. But we still cannot name the exact 17559 per-package loader function or prove whether its signature check precedes parsing/decompression. Homepage XML verification must not be used as a substitute for that missing trace.

Sources:
- https://github.com/lizardpeter/x360-decomp/blob/652d0b8416981f9e44f8f7d5d0b4ea7a216022d0/services/live/epix.py
- https://github.com/lizardpeter/x360-decomp/blob/652d0b8416981f9e44f8f7d5d0/tools/instrument_metro_profile.py
- https://github.com/lizardpeter/x360-decomp/blob/652d0b8416981f9e44f8f7d5d0/docs/live-service.md
- https://landaire.net/mitming-the-xbox-360-dashboard-for-rce-and-fun/

### 3.5 Advertising and recommendation slots

The 17559 research documentation identifies a historical Gold advertising placeholder using `Dashboard.Slot.Advertising.lzp`, described as the ad service. Some other dashboard layouts contain Sponsored tiles. This is a historical layout reference, not proof that the same ad path is active on the target retail console.

The recommendation-slot component `Dash.MP.ContentExplorer.lex` is identified as a system online extension. It is staged and pinned to a hash in project metadata; the system online manifest controls the expected extension set. This is not an obviously replaceable remote script.

**Assessment:** Network-fed images and metadata may affect dashboard presentation. Remote Lua assets are reported as signed, while the recommendation component is part of the authenticated system-extension chain. No unsigned code execution has been shown.

## 4. Marketplace and catalog responses

The dashboard's Marketplace components include `Dash.MP.Core.xex`. Catalog and purchase-history responses use Atom/XML feed structures with entries and item metadata. The documented purchase-history request includes:
- POST `/xbos/history.asmx/Query`;
- method `PurchaseHistory`;
- page size 250;
- Atom feed fields such as `feed`, `entry`, `totalItems`, and `numItems`.

Catalog metadata can influence what the dashboard displays or what content it requests. No evidence has been found that an arbitrary catalog entry can cause retail 17559 to load an unsigned XEX or Lua package. Gamer-picture packages are PIRS-signed content, and system extensions are pinned and authenticated.

Source: https://github.com/lizardpeter/x360-decomp/blob/652d0b8416981f9e44f8f7d5d0b4ea7a216022d0/docs/live-service.md

## 5. Live Hive and system online manifest

Live Hive is a key-value configuration store returned by GetLiveConfig. Documented values include:
- `EpixUriRoot`
- `EpixManifestUriPath`
- `CatalogCDNUriRoot`
- `CatalogUriRoot`
- `UpdateUriRoot1/2/3`
- `LiveHivePollFrequencyInMinutes`

These values can steer service traffic. XAM exposes query APIs such as `XamGetLiveHiveValueA/W` and `XamQueryLiveHiveA/W`. No ordinary retail API path allowing arbitrary network-originated Live Hive writes has been demonstrated.

### 5.1 GetLiveConfig response path (new protocol-level check)

The pinned decompilation's `services/live/liveinfo.py` documents the actual XON exchange:

- XAM sends `POST /liveinfo/GetLiveConfig.ashx` using XON service 19; the request contains a length-prefixed platform name (normally `xenon`).
- A successful response contains a total byte length, a block count, and length-prefixed data blocks.
- `CLiveHiveTable::ContinueDownload` joins those blocks (documented maximum 0x7530 bytes), NUL-terminates the result, and parses `name=value;` pairs, with `^` escaping `=`, `;`, and `^`.
- The parsed values become the console's Live Hive values read by `XamGetLiveHiveValue`.

Important distinction: this is a configuration parser, not a demonstrated write API exposed to arbitrary Internet hosts. In the same repository's service implementation, GetLiveConfig is handled as a request arriving over the Xbox Live gateway association; the hosted service code is an emulator/test harness and does not show that an ordinary DNS redirect can impersonate the authenticated gateway. The fact that the inner XON body is not separately described as signed does **not** establish that an unauthenticated DNS-controlled server can deliver it to a retail console.

The source search found the query exports and their use, but did not find a retail `XamSetLiveHiveValue` export or a network-triggered setter. This negative search is not proof that no internal writer exists; it narrows the next task to tracing the native Live Hive table's update/commit callers in the actual 17559 XAM binary.

Sources:
- https://github.com/lizardpeter/x360-decomp/blob/652d0b8416981f9e44f8f7d5d0b4ea7a216022d0/services/live/liveinfo.py
- https://github.com/lizardpeter/x360-decomp/blob/652d0b8416981f9e44f8f7d5d0/services/live/server.py
- https://github.com/lizardpeter/x360-decomp/blob/652d0b8416981f9e44f8f7d5d0/docs/live-service.md

The system online manifest is a separate and important trust boundary:
- XAM fetches `<UpdateUriRoot1>/fffe07d1/manifests/<revision>/system.online.manifest`;
- the manifest must be Microsoft-signed;
- Live Hive's `SOMRevision` selects the manifest;
- an empty `SOMRevision` can result in “A system update is required” (`0x8015192A`).

Changing a DNS answer may redirect the request, but it does not create a valid Microsoft signature. No route from DNS to an unauthenticated Live Hive write has been found.

Source: https://github.com/lizardpeter/x360-decomp/blob/652d0b8416981f9e44f8f7d5d0b4ea7a216022d0/docs/live-service.md

## 6. Demand-update loader and online system extensions

The 17559 dashboard uses online system extensions including:
- `luaext.xex`
- `Dash.Search.lex`
- `Dash.Social.lex`
- `Dash.MP.ContentExplorer.lex`
- `Dash.MP.Core.xex`

The system online manifest supplies expected hashes/URIs. XAM's demand-update mechanism checks the System Auxiliary Partition cache under `\\sap\\online\\<version>\\<name>`; missing modules can be downloaded using their hash-based paths. The demand-update fetcher is identified in the reverse-engineering notes at `0x817F5518`. A module may be downloaded in one session and only loaded when next requested.

The repository's research describes hash checking and executable signature validation. The manifest is Microsoft-signed, and the extensions are not simply arbitrary files selected by DNS.

Relevant sources:
- https://github.com/lizardpeter/x360-decomp/blob/652d0b8416981f9e44f8f7d5d0b4ea7a216022d0/tools/stage_system_aux_partition.py
- https://github.com/lizardpeter/x360-decomp/blob/652d0b8416981f9e44f8f7d5d0/tools/stage_system_ext_modules.py
- https://github.com/lizardpeter/x360-decomp/blob/652d0b8416981f9e44f8f7d5d0/target.toml
- https://github.com/lizardpeter/x360-decomp/blob/652d0b8416981f9e44f8f7d5d0/services/live/server.py
- https://github.com/lizardpeter/x360-decomp/blob/652d0b8416981f9e44f8f7d5d0/docs/live-service.md




#### 7.1 Additional read-only export identified

The XAM export table also names `XamGetLiveHiveValueDuringLogonAttemptA` at ordinal `0x70A`, alongside `XamGetLiveHiveValueA/W` (`0x708/0x709`) and `XamQueryLiveHiveA/W` (`0x70C/0x70D`). This adds a distinct logon-time read interface to the inventory; it is not a setter. The export list still contains no named Live Hive setter.

The 17559 XAM function inventory places the shared lookup helper at `0x8169AA48` (456 bytes), `XamQueryLiveHiveA` at `0x8169AD08` (156 bytes), and `XamGetLiveHiveValueA` at `0x8169AF50` (128 bytes). These are function-boundary records only; the published repository does not provide the instruction-level function bodies needed to trace the table insertion/update routine.

**Next evidence required:** obtain or inspect the actual 17559 XAM disassembly around the GetLiveConfig completion callback and identify the callee that inserts parsed name/value pairs into the table. Until then, the writer remains unresolved.

Sources:
- https://github.com/landaire/binja-xex2/blob/d8e02568029978560c7cf8c902a1a334fc07124d/xbox360_ordinal_exports.py
- https://github.com/lizardpeter/x360-decomp/blob/f6acaf6f17c9fc2fa4fb26d9a9298ef578e80d97/analysis/xam_17559/functions.tsv
- https://github.com/lizardpeter/x360-decomp/blob/f6acaf6f17c9fc2fa4fb26d9a9298ef578e80d97/tools/instrument_metro_profile.py

### 7. Live Hive read/write boundary follow-up

The 17559 instrumentation notes identify the shared Live Hive lookup reached by `XamQueryLiveHiveA/W` at `0x8169AA48`; the instrumented trace records which keys the signed-in dashboard reads from the GetLiveConfig table. This is a read-side observation, not evidence of a write API.

The XON response path is now documented more precisely: `_XLiveHiveGetConfig` (schema ordinal `0x1300`) is POSTed as `xon/19` to `/liveinfo/GetLiveConfig.ashx` over TCP established through the secure gateway association. The gateway is established with the console's Kerberos/service-ticket and key-exchange flow. A DNS answer can steer ordinary hostname resolution, but does not itself create this authenticated gateway association or let a DNS server inject a valid XON response into it.

The 17559 XAM export inventory and the public 17559 ordinal export catalogue expose Live Hive read/query functions (`XamGetLiveHiveValueA/W`, `XamQueryLiveHiveA/W`); no public `XamSetLiveHiveValue` export was found. The XAM imports table also shows kernel `ExSetXConfigSetting` and `ExGetXConfigSetting`, but these operate on XConfig settings and are not evidence of a Live Hive setter. Do not conflate the two stores.

**Updated assessment:** current public evidence supports a secure-gateway-delivered configuration response followed by in-memory Live Hive lookup. It does not demonstrate that a normal DNS-controlled response can mutate the Live Hive, nor does the absence of a named setter export prove that no private/internal table-update routine exists. The remaining proof gap is the instruction-level 17559 XAM path inside `CLiveHiveTable::ContinueDownload` and the internal table insertion/update routine it calls.

Sources:
- https://github.com/lizardpeter/x360-decomp/blob/f6acaf6f17c9fc2fa4fb26d9a9298ef578e80d97/docs/live-service.md
- https://github.com/lizardpeter/x360-decomp/blob/f6acaf6f17c9fc2fa4fb26d9a9298ef578e80d97/services/live/liveinfo.py
- https://github.com/lizardpeter/x360-decomp/blob/f6acaf6f17c9fc2fa4fb26d9a9298ef578e80d97/tools/instrument_metro_profile.py
- https://github.com/landaire/binja-xex2/blob/d8e02568029978560c7cf8c902a1a334fc07124d/xbox360_ordinal_exports.py

### 6.1 Cache-hit versus download-path check (follow-up)

A closer read of the current pinned 17559 research snapshot narrows the cache question:

- The demand-update entry identified at XAM address `0x817F5518` checks the expected cache path with `NtQueryFullAttributesFile`, then calls `XexLoadImage`. The observed cache path is `\\sap\\online\\20446700\\<name>`.
- On a cache miss, the console requests the extension from `download.xbox.com` using the SHA-1 named by the system online manifest. The reconstructed service's `system_online_file()` independently checks that the bytes served actually hash to the SHA-1 embedded in the URL. That server-side check is useful integrity hygiene, but it is not proof of the retail client's cache validation.
- The kernel's 2015 reference function map identifies `XexLoadImage`'s header-loading path (`XexLoadImageHeaders` / `XexpVerifyXexHeaders`) and separately identifies RSA/PIRS verification routines. This supports that a cache hit is not simply executed as raw bytes: it is passed into the native XEX loader. However, the available source notes do not yet trace the exact 17559 call/flag path proving which signature checks are applied to every online extension type, including the `.lex` files.
- The staged-cache tool verifies each pinned extension against the manifest's SHA-1 before placing it in the emulated partition. That is a property of the research harness, not evidence that retail XAM rehashes an existing cache file.

**Updated assessment:** no cache substitution flaw is demonstrated. A cache hit reaches the native XEX image loader, which has a header-verification stage; the exact retail 17559 signature-policy path for these online modules remains to be traced. Do not state that cache hits are unchecked, and do not state that this investigation has proved complete cache integrity. A useful next source target is the 17559 XAM body around `0x817F5518` and the exact `XexLoadImage` flags/loader path for the online modules. The repository's `analysis/xam_17559/functions.tsv` independently places `0x817F5518` at the start of a 268-byte PDATA function; this confirms the address boundary, but the committed function inventory does not include its instruction-level body.

Sources:
- https://github.com/lizardpeter/x360-decomp/blob/73f66eef79a343271323c8861920cff05268f142/tools/stage_system_aux_partition.py
- https://github.com/lizardpeter/x360-decomp/blob/73f66eef79a343271323c8861920cff05268f142/services/live/server.py
- https://github.com/lizardpeter/x360-decomp/blob/73f66eef79a343271323c8861920cff05268f142/docs/live-service.md
- https://github.com/lizardpeter/x360-decomp/blob/73f66eef79a343271323c8861920cff05268f142/analysis/references/ref_xboxkrnlc_20150422/functions.tsv

No cache-path mismatch or DNS-controlled cache write has been demonstrated.

## 7. Startup networking and pre-sign-in traffic

The reconstructed 17559 research capture documents:
- XAM startup and network-link initialization;
- DHCP lease acquisition;
- gratuitous ARP and IGMP joins;
- UPnP discovery;
- no Live traffic at that early stage;
- Live logon beginning when a Live-enabled user/session requests it;
- EPIX requests occurring after the Live connection is established.

The capture used a hosted/recompiled SDK environment and offline profiles, not a physical Trinity console. It is therefore useful for forming hypotheses, but it is not proof of every retail startup sequence.

No demonstrated pre-sign-in external HTTP request has been identified that can be redirected by DNS into an unsigned-code loader.

Source: https://github.com/lizardpeter/x360-decomp/blob/652d0b8416981f9e44f8f7d5d0b4ea7a216022d0/docs/live-service.md

## 8. Other network surfaces considered

### DHCP
Provides network configuration. No code-loading path from DHCP-controlled values has been demonstrated.

### DNS
Can redirect hostnames to other servers. DNS does not itself bypass TLS, application authentication, Microsoft signatures, or XEX validation.

### UPnP / SSDP
Discovers local network services. A separate vulnerable service interaction would be required; no DNS-only execution path has been found.

### System Link
Uses UDP broadcast discovery (port 3074) and protected packet contents (integrity/encryption). It is not a DNS-driven code-loading mechanism.

Source: https://github.com/InvoxiPlayGames/x360-research/blob/master/official-software/networking/system_link.md

## 9. Known exploits and why they do not meet the requirement

### BadUpdate
Repository: https://github.com/grimdoomer/Xbox360BadUpdate

The README describes a software-only, non-persistent hypervisor exploit for dashboard 17559. It requires a supported game/save trigger and USB. It patches hypervisor/kernel signature checks. It is not DNS-only and is excluded by the current constraints.

### IPTVHaxx
Research: https://github.com/InvoxiPlayGames/x360-research/blob/master/exploits/iptv_session_key_overflow.md

This is a separate IPTV/session-key overflow research path involving special keyvault/app conditions and a prepared local trigger. It is not a DNS-only entry point. This archive intentionally does not reproduce payload construction or exploit offsets.

### AutoDNS
AutoDNS changes DNS after another exploit has already run (for example, BadUpdate or BadAvatar). It is a networking convenience for an already-exploited console, not the exploit itself.

### Preview Tool / staging mode
Historical Preview Tool behavior involved a special delivery path, Live checks, expiration, and a call to `XamSetStagingMode`. Staging mode is not known to be activated on an untouched retail 17559 console by DNS alone. The signature verifier also requires a caller flag for accepting untrusted content in the relevant staging/devkit scenario.

### OpenPak KDC
Repository: https://github.com/openpak/x360-kdc

OpenPak implements an Xbox Live Security Gateway, but a drop-in DNS redirect is insufficient. The documented flow requires matching MACS/XMACS trust material, a console certificate signed by the expected CA, and corresponding firmware trust keys. Development keys are for the Wharf emulator. An untouched retail console will not trust an arbitrary replacement gateway simply because DNS points to it.

### Media Center Extender
Research: https://github.com/InvoxiPlayGames/x360-research/blob/master/official-software/networking/media_center_extender.md

The Extender flow uses SSDP discovery and a previously paired Windows Media Center PC. Pairing uses console-specific certificate/key material; the console validates the executable, and known Extender XEX files are retail signed. This requires a local paired PC and is not DNS-only.

### System software update
Research: https://github.com/InvoxiPlayGames/x360-research/blob/master/official-software/system/software_update.md

System update packages are signed (PIRS). Redirecting update hostnames cannot make a modified package pass retail signature checks. The update process also involves the signed bootloader/kernel update chain.

### PeerPressure
Research reference: https://github.com/grimdoomer/Xbox360PeerPressure

A research note in the InvoxiPlayGames repository claims a boot-time code-execution technique for some older motherboard revisions, potentially including Trinity, without soldering. The project is closed source and the referenced write-up was pending; the exact prerequisites and independent corroboration remain incomplete. It is not a DNS-only technique and should not be treated as a confirmed fit for this project.

## 10. What remains worth investigating

The most useful remaining research is at trust boundaries, not random DNS experimentation:

1. **Live Hive write path:** trace every caller and server response path that can mutate or refresh Live Hive values; establish whether any unauthenticated response can change a security-sensitive value.
2. **17559 `.lzp` loader:** trace the actual package loader from EPIX metadata through download, decompression, signature verification, and Lua execution. Keep this separate from homepage XML verification.
3. **XAM demand-update cache:** verify cache-hit and download paths use equivalent validation and that no network-controlled metadata can substitute a module or alter its expected hash.
4. **Pre-authentication network surface:** distinguish traffic that occurs before Live sign-in from traffic that only occurs after successful authentication.
5. **Physical-console confirmation:** any reverse-engineered/recompiled finding must be distinguished from a real test on the target Trinity retail console.

A promising result would need a concrete, reproducible trust-boundary flaw that satisfies all current constraints. Merely reaching a custom server, changing a dashboard tile, serving an image, or getting a response parsed is not enough.

## 11. Evidence ledger

| Area | What is established | What is not established |
|---|---|---|
| EPIX homepage XML | 17559 reverse-engineering notes show signature verification and offline fallback | Physical-console behavior independently tested |
| EPIX Lua scripts | Historical researcher says `.lzp` scripts were RSA-signed | Exact 17559 package-loader call chain |
| Ads/recommendations | Display metadata and remote assets exist; recommendation component is a system extension | Any unsigned code execution |
| Live Hive | Service roots and revision values exist | DNS-originated unauthenticated write path |
| System online manifest | Microsoft signature is required | DNS can forge or bypass it |
| Demand-update extensions | Hash-pinned/authenticated system modules | Cache bypass or substitution through DNS |
| Startup traffic | Reconstructed capture shows network initialization before Live traffic | Full physical retail startup trace |
| Known exploits | Several software exploits exist | Any of them being DNS-only |

## 12. Research rules and safety of conclusions

- Do not test random DNS values or malformed responses against the retail console.
- Do not call a dashboard visual change “code execution.”
- Do not call Lua scripting “native unsigned XEX execution.”
- Do not claim an exploit worked unless there is evidence from the actual target hardware.
- Keep documented facts, reverse-engineering inferences, historical reports, and open questions clearly separated.
- Reassess the conclusion if a new primary source or reproducible retail-console result appears.

---

## Primary references

1. Landairé, *MITMing the Xbox 360 Dashboard for Fun and RCE*: https://landaire.net/mitming-the-xbox-360-dashboard-for-rce-and-fun/
2. `lizardpeter/x360-decomp` (pinned research snapshot): https://github.com/lizardpeter/x360-decomp/tree/652d0b8416981f9e44f8f7d5d0b4ea7a216022d0
3. `taglocklar/360dashboards` learnings: https://github.com/taglocklar/360dashboards/blob/main/LEARNINGS.md
4. BadUpdate: https://github.com/grimdoomer/Xbox360BadUpdate
5. IPTVHaxx research: https://github.com/InvoxiPlayGames/x360-research/blob/master/exploits/iptv_session_key_overflow.md
6. OpenPak KDC: https://github.com/openpak/x360-kdc
7. Media Center Extender research: https://github.com/InvoxiPlayGames/x360-research/blob/master/official-software/networking/media_center_extender.md
8. System Link research: https://github.com/InvoxiPlayGames/x360-research/blob/master/official-software/networking/system_link.md
9. System update research: https://github.com/InvoxiPlayGames/x360-research/blob/master/official-software/system/software_update.md
10. PeerPressure project: https://github.com/grimdoomer/Xbox360PeerPressure


#### 7.2 Cross-reference check: Live Hive getter family

A broader ordinal cross-reference confirms the read-side family includes:
- `0x708` `XamGetLiveHiveValueA`
- `0x709` `XamGetLiveHiveValueW`
- `0x70A` `XamGetLiveHiveValueDuringLogonAttemptA`
- `0x70C/0x70D` `XamQueryLiveHiveA/W`
- `0x70E` `XamGetLiveHiveValueDuringLogonAttemptExA`

The extra `0x70E` export is another lead to account for in the read API inventory, but its name alone does not establish behavior or write access. `0x70B` is `XamSetUserPresetWindowsLiveCreds`, a different user-credentials API; it must not be mistaken for a Live Hive setter.

A separate community decompilation labels `XamQueryLiveHiveA` at `0x8169AD08` and records calls to `0x8169AA48`, with critical-region locking. However, that document's surrounding context identifies Kinect identity/configuration storage, and its notes describe a separate configuration store. It is therefore **not proof** that the Live Hive parser's table writer is at that location or that the store is writable from GetLiveConfig. The same numeric address/function names need build and semantic verification before merging such cross-project findings.

Xenia's implementation of the Live Hive exports is explicitly emulator stub behavior (it reports values unset or supplies emulator-specific dashboard roots); it is not evidence of retail XAM's implementation.

**Assessment unchanged:** no public Live Hive setter or demonstrated network-originated writer has been identified. The 17559 parser completion callback and private table update routine remain untraced.

Sources:
- https://github.com/IcyModz420/X360GameHack2025/blob/984626032d860464d6d317af038bfabcdce343f5/X360GameHack/Core/Formats/XexImportNames.cs
- https://github.com/davicarlos/kixenia/blob/20743b2bf58f62aeff68bdf628639384f32e1f97/docs/kixenia/xam/funcoes/XamQueryLiveHiveA-8169AD08.md
- https://github.com/xenios-jp/XeniOS/blob/175ddc3eb6387bfcb49268cfca606d1fcbc86612/src/xenia/kernel/xam/xam_info.cc


#### 7.3 Cross-project address collision / function identity warning

A second XAM decompilation project (`davicarlos/kixenia`, pinned at `20743b2bf58f62aeff68bdf628639384f32e1f97`) documents a function named `XamQueryLiveHiveA` at `0x8169AD08`. Its call list includes `FUN_81699FD8` and `FUN_8169AA48`, and its description says the routine reads a named text configuration value.

However, the same project's Kinect notes associate this query path with an internal configuration store (`0x1A)) and helper functions `XamCacheFetchFileByString` (`0x81679460`) / `XamCacheStoreFileByString` (`0x81679438`). The documented use case is lookup of `Nui...` identity parameters, with defaults when absent. This is a distinct store/use case; the call to `0x8169AA48` alone does not prove that it is the Live Hive table lookup or the GetLiveConfig writer.

This cross-reference is useful as a warning: matching function addresses/names across decompilation datasets is not enough to establish identical semantics, especially when build identity and call context differ. Do not merge the Kinect config-cache behavior into the Live Hive model without confirming exact binary/build provenance and the actual call graph.

The Xenia-derived `xam_info.cc` implementation in that project is also explicitly emulator stub behavior for Live Hive reads, not retail implementation.

**Net result:** no new evidence of an externally reachable Live Hive write path. The target remains the actual 17559 GetLiveConfig completion/parser call graph.

Sources:
- https://github.com/davicarlos/kixenia/blob/20743b2bf58f62aeff68bdf628639384f32e1f97/docs/kixenia/xam/funcoes/XamQueryLiveHiveA-8169AD08.md
- https://github.com/davicarlos/kixenia/blob/20743b2bf58f62aeff68bdf628639384f32e1f97/docs/kixenia/xam/funcoes/XamCacheFetchFileByString-81679460.md
- https://github.com/davicarlos/kixenia/blob/20743b2bf58f62aeff68bdf628639384f32e1f97/docs/kixenia/xam/funcoes/XamCacheStoreFileByString-81679438.md
- https://github.com/davicarlos/kixenia/blob/20743b2bf58f62aeff68bdf628639384f32e1f97/src/xenia/kernel/xam/xam_info.cc


#### 7.4 OpenPak replacement-Live path: important compatibility boundary

Reviewed OpenPak's `x360-kdc` protocol and deployment documentation (pinned repository revision `875636556296bf71cdeed291d7ba79636b10cc71`). This is a substantial reverse-engineering implementation of the 17559 MACS → XEAS → XETGS flow and the security-gateway transport. It documents DNS redirection of `xemacs.xboxlive.com`, `xeas.xboxlive.com`, and `xetgs.xboxlive.com`, followed by XRL service 25 for `GetLiveConfig.ashx`.

**Critical limitation for this project:** OpenPak's deployment guide explicitly says a real console must be provisioned with (1) a console certificate signed by the same CA trusted by that KDC and (2) firmware carrying the matching XMACS public key. It explicitly says the server does not accept Microsoft-signed certificates. Its development setup generates its own CA and console identity for Wharf; the Wharf test's `--console_ca_key` supplies the corresponding emulator identity. The guide's statement that a real 360 and Wharf hit the same endpoint is conditional on that matching provisioning, not evidence that an untouched retail console can authenticate to it.

The same docs describe the actual service-25 GetLiveConfig request as XRL 0x1300 carried through the security gateway after Live logon. Thus this is a useful confirmation of the secure-gateway dependency and a plausible replacement-Live architecture for specially provisioned consoles, but **not a DNS-only route for the stock Trinity/17559 console**. DNS redirection alone cannot replace the Microsoft-signed console certificate or the XMACS trust key embedded in stock firmware.

Additional protocol detail: a configured `SMRevision` must match the local 17559 revision (`126D69EB6CF3737C`) or XAM requests a system update; the OpenPak implementation therefore omits it unless deliberately configured. This is a configuration compatibility check, not a code-execution primitive.

Sources:
- https://github.com/openpak/x360-kdc/blob/875636556296bf71cdeed291d7ba79636b10cc71/docs/protocol.md
- https://github.com/openpak/x360-kdc/blob/875636556296bf71cdeed291d7ba79636b10cc71/docs/deploy.md
- https://github.com/openpak/x360-kdc/blob/875636556296bf71cdeed291d7ba79636b10cc71/example.env


## 12. New 2026 software entry-point research: ABadAvatar

A significant new lead changes the comparison of *known software entry points*, but does not satisfy the DNS-only constraint.

### 12.1 BadUpdate remains the privileged exploit, not the entry point

The upstream `grimdoomer/Xbox360BadUpdate` README confirms:
- the published retail build targets dashboard 17559;
- the current upstream trigger is Rock Band Blitz (Tony Hawk's American Wasteland is deprecated);
- the normal release requires a FAT32 USB drive containing the exploit files and payload;
- the exploit is non-persistent and its modified state ends at reboot or power-off.

The upstream repository is archived/read-only. This is a real 17559 software exploit, but it is not a network-triggered exploit and does not meet the user's no-USB/no-game-trigger constraints.

Source: https://github.com/grimdoomer/Xbox360BadUpdate

### 12.2 ABadAvatar removes the game requirement, not the local-data requirement

The original `shutterbug2000/ABadAvatar` README says the console must have the 17559 Avatar Update data and that the exploit payload is supplied separately in `BadUpdatePayload`. It uses dashboard avatar/profile handling as the entry point, rather than a game save. The README also warns to keep the console disconnected from Xbox Live while triggering it.

A later fork, `bibarub/Xbox360BadUpdate`, published `ABadAvatar v1.3-beta` on 29 August 2026 (updated 4 October 2026). Its release notes say:
- it ports the ABadAvatar entry point onto BadUpdate v1.3;
- Stage 1 searches local storage devices in order: USB, MU, then HDD;
- the release procedure initially unpacks the exploit to a FAT32 USB drive;
- the avatar profile and payload can subsequently be moved to HDD or a supported memory unit;
- the release remains beta, reports approximately 95% success in the author's testing, and warns that Kinect attachment at boot may reduce reliability;
- the maintainer explicitly instructs users to disconnect the console from the Internet before running it.

This is a meaningful advance for people who have local file-transfer/storage access: it removes the need to own a supported game and can eventually reside on HDD. But it does not show that an avatar exploit profile or its payload can be provisioned by DNS, Xbox messages, or ordinary network content. Its documented installation still begins with USB/local files. It is therefore **not currently testable under this project's constraints**.

Sources:
- https://github.com/shutterbug2000/ABadAvatar
- https://github.com/bibarub/Xbox360BadUpdate/releases/tag/avatar-v1.3-beta

### 12.3 Trinity compatibility and the misleading “softmod” impression

A 2026 technical write-up by dromzeh documents BadUpdate on a Trinity Xbox 360 S, but the author's console was dashboard 17526 and was updated to 17559 before using the exploit. This is useful real-world corroboration that Trinity hardware can run the 17559 chain after the required update; it is not evidence of DNS-only execution.

The write-up also explains why ABadAvatar can look like a boot-time softmod: the avatar/profile files persist on storage, but the patched kernel/hypervisor state is recreated at each boot. It remains a temporary runtime exploit, not a boot-chain replacement.

Source: https://dromzeh.dev/posts/xb360-exploit-chain/

### 12.4 What this means for the next DNS-only investigation

The newly identified avatar route makes one narrow question worth keeping open: can any *stock, authenticated, network-delivered* Xbox 360 profile/avatar mechanism cause the dashboard to ingest attacker-controlled avatar metadata in a way that reaches the ABadAvatar parser? The public ABadAvatar release documents local avatar/profile data and local payload lookup; it does not document an Xbox Live message, image, catalog, or DNS delivery route. Xbox 360 messages carrying ordinary images are not evidence that the dashboard treats those images as avatar profile packages.

Until a documented network-to-avatar-file import path is found, do not treat this as a viable DNS-only trigger. Do not test by sending malformed messages, changing DNS to arbitrary hosts, or connecting the console to Live with exploit files present. The release authors explicitly recommend disconnecting from the Internet during triggering.

**Updated conclusion:** There is now a game-free software entry point for 17559 (ABadAvatar), and Trinity has credible BadUpdate compatibility evidence. However, every documented working path still depends on locally provisioned avatar/profile data and a local payload. No DNS-only route, no-USB route, or remote-message-to-avatar exploit has been demonstrated.


## 13. ABadAvatar network-delivery audit: avatar update is not the exploit payload

This follow-up separates three different data classes that were easy to conflate:

1. **Official avatar runtime/update data.** The ConsoleMods Bad Update guide says the 17559 system update can supply the extra avatar data needed for ABadAvatar. It also says a console already on 17559 with working (non-gray) avatars already has this component, and that connecting to Xbox Live can install the normal system update. This means the *generic avatar runtime data* is not necessarily a permanent USB blocker.
2. **The exploit profile/avatar item.** The documented ABadAvatar setup separately installs a specially crafted profile under `Content/E0002FF78DFBDE7B/FFFE07D1/00010000/`. The 335,872-byte profile/avatar content is explicitly part of the prepared USB layout; the avatar item contains the injected Stage 0/1. The dashboard scans local profiles' avatars at the profile-selection screen. No source found documents Xbox Live, messages, Marketplace, or DNS as a way to deliver this crafted profile to the console.
3. **The exploit payload files.** Separate files under `BadUpdatePayload` are required, including stage binaries, `update_data.bin`, `xke_update.bin`, and a user-supplied `default.xex` (commonly FreeMyXe or XeUnshackle). The exploit's stage code reads these from the local payload path. The avatar item alone is not a complete all-in-one network payload.

The ConsoleMods filesystem documentation distinguishes the common public Marketplace download directory from per-profile directories. Public Marketplace downloads are normally Microsoft-signed LIVE/PIRS packages; per-profile files such as saves are commonly CON packages signed by the console. STFS documentation likewise describes LIVE/PIRS as Microsoft-signed and CON as console-signed. This creates a clear trust boundary: arbitrary DNS-hosted files cannot simply be substituted for the crafted profile or executable payload and accepted as trusted Marketplace content.

A normal Xbox Live profile download is not evidence that the ABadAvatar exploit profile can be delivered. The public instructions do not identify a profile-download endpoint or message attachment path that imports this specially crafted profile and its avatar data. Xbox 360 message image attachments are a separate media feature; no evidence was found that an image attachment is stored as a profile avatar item or parsed by the avatar update loader.

**New distinction for target testing:** if the user's existing 17559 dashboard already displays fully rendered avatars (not gray silhouettes), the generic avatar-update prerequisite is likely satisfied. That still does not install the crafted ABadAvatar profile or the separate stage/payload files. Thus it does not create a testable no-USB path.

Sources:
- https://consolemods.org/wiki/Xbox_360:Bad_Update
- https://consolemods.org/wiki/Xbox_360:Files_and_Directories
- https://github.com/EthanMeep/xboxwiki/blob/master/STFS.md
- https://github.com/shutterbug2000/ABadAvatar
- https://github.com/Yosyer21/USBadUpdate

### 13.1 Updated go/no-go

- Generic 17559 avatar data: may already be present or may be delivered by the official system update.
- Crafted ABadAvatar profile: documented as locally installed; no network delivery path demonstrated.
- Stage/payload binaries: documented as locally supplied; no stock dashboard network download path demonstrated.
- DNS-only execution on untouched Trinity 17559: still **NO-GO** on current public evidence.
- Safe, non-invasive check available on the console: inspect whether avatars render normally in the stock dashboard. This only establishes the generic avatar-data prerequisite; it does not test or activate the exploit.
