# LetterBomb-Style Network Entry Point Research

Status: early research; no working Xbox 360 exploit or DNS-only trigger established.

Target: retail Xbox 360 Slim, Trinity, dashboard 2.0.17559.
Project constraints: DNS-only; no USB, game, soldering, router changes, or local downloads.

## Goal

Investigate whether a retail Xbox 360 component receives remotely supplied content, parses it locally, and has a documented vulnerability that could provide a safe, reproducible entry point. The Wii LetterBomb analogy is architectural only: a remotely delivered or specially formatted item is processed by a vulnerable local component. It does not imply that the Wii exploit or its vulnerability applies to Xbox 360.

## Initial findings

### 1. Xbox Live messages

Microsoft's Xbox Live REST documentation describes inbox message summaries and message details. The documented message detail structure includes a message header, message type, sender, text, and boolean indicators for audio/photo attachments. The documented message text field is limited to 256 characters.

This establishes that Xbox Live has structured message data, but it does **not** establish:
- that the retail 17559 dashboard uses this exact REST implementation;
- that messages can carry arbitrary executable packages;
- that an attachment is parsed by a vulnerable native component;
- or that any remotely reachable message parser vulnerability exists.

Research references:
- https://github.com/MicrosoftDocs/xbox-live-docs/blob/docs/xbox-live-docs-pr/api-ref/xbox-live-rest/uri/users/uri-usersxuidinboxmessageidget.md
- https://learn.microsoft.com/en-us/gaming/gdk/docs/reference/live/rest/uri/users/uri-usersxuidinboxget?view=gdk-2510

### 2. XAM and notification APIs

The Xbox 360 boot-process documentation identifies `xam.xex` as a core executable loaded during dashboard startup. Public import mappings for Xbox 360 binaries identify notification-related exports including:
- `XNotifyRegisterArea`
- `XNotifyQueueUI`
- `XamNotifyCreateListenerInternal`
- `XNotifyUISetOptions`
- `XNotifyUIGetOptions`
- `XNotifyQueueUIEx`

This gives the research a concrete component and API family to investigate. However, notification queue APIs describe dashboard notification behavior; their existence does not prove that arbitrary incoming Xbox Live message content is passed to them unchanged, nor that they parse image attachments or expose a memory-corruption vulnerability.

A community XNotify utility also documents that the console renders notifications using its built-in system skin and that its notification call supplies text and an icon type rather than a custom image. This is useful context for distinguishing a toast notification from a message attachment viewer; it is not proof of the stock dashboard's entire message implementation.

Research references:
- https://free60.org/System-Software/Boot_Process/
- https://github.com/emoose/xbox-reversing/blob/master/x360_imports.py
- https://github.com/FreshLabs-Interactive/XNotify-Tweaks

### 3. Xbox data and profile formats

Free60's XDBF format documentation says XDBF databases are used for GPD profile data and SPA statistics/presence/achievement data, and notes that XAM's DataFile class handles operations on these files. This identifies a local data-format/parser surface, but it does not establish a remote message-to-XDBF path.

Research reference:
- https://free60.org/System-Software/Formats/XDBF/

### 4. STFS / XContent packages

Xbox 360 content packages use STFS/XContent. Common package types include:
- `CON `: console-signed content, including many saves and profiles;
- `LIVE`: Microsoft-signed marketplace content;
- `PIRS`: Microsoft-signed content used for certain offline/system packages.

The format includes metadata, hashes, and signatures. A DNS rewrite cannot create a valid Microsoft signature. A hypothetical network-delivered package would still need to pass the console's trust checks or reach a separately documented vulnerability in a parser before signature verification.

Research references:
- https://github.com/Free60Project/wiki/blob/master/docs/System-Software/Formats/STFS.md
- https://github.com/InvoxiPlayGames/x360-research/blob/master/official-software/system/software_update.md

### 5. System update path

Public research describes retail system updates as PIRS-signed STFS packages and identifies the update installer as responsible for update processing and flashing. The available write-up explicitly focuses on the core update process and says it does not yet document NXE content update behavior.

This is a research lead, not a demonstrated remote exploit. Do not redirect live Xbox update domains or interfere with system update traffic during testing.

Research reference:
- https://github.com/InvoxiPlayGames/x360-research/blob/master/official-software/system/software_update.md

## Candidate surfaces and current confidence

| Surface | Evidence | Current assessment |
|---|---|---|
| Xbox Live inbox/messages | Structured message fields and attachment flags are documented in Xbox Live REST docs | Worth investigating; not proof of the 17559 native message protocol or a parser vulnerability |
| XAM notifications | Core dashboard component and notification exports are identified | Concrete API family; no arbitrary content path or vulnerability established |
| Image attachments | API schema has photo-attachment metadata; notification APIs are not image viewers | Attachment reception/display remains unverified on this console |
| XDBF profile data | XAM DataFile class handles XDBF operations | Local parser surface; remote reachability unproven |
| STFS/XContent package handling | Package structure and signature model are documented | Strong local parser surface, but network delivery and a usable signature bypass are unproven |
| System update handling | PIRS package and update installer are documented | High trust barrier; no safe remote trigger established |
| Avatar/profile content | ABadAvatar demonstrates a local avatar parsing entry point | Known local-file path; not DNS-only as documented |

## DNS-only architecture: required proof

A viable LetterBomb-style Xbox 360 route would need evidence for every stage:

1. **Reachability:** a stock retail dashboard component makes a network request that can be influenced by the configured DNS resolver.
2. **Delivery:** the component retrieves attacker-controlled or test-controlled data over a protocol it already supports. DNS itself only resolves names; it does not upload files.
3. **Parsing:** the retrieved data reaches a specific local parser.
4. **Vulnerability:** a reproducible flaw in that parser is documented for dashboard 17559 / the relevant component version.
5. **Execution boundary:** research demonstrates how the flaw crosses from ordinary application context to useful code execution without relying on unsigned package acceptance by assumption.
6. **Safe validation:** testing can use harmless, non-persistent markers and avoid modifying NAND, keyvault, system update files, or live Xbox service traffic.

Until all six are demonstrated, the concept remains a research hypothesis.

## Safe next research steps

- Identify the exact retail 17559 inbox/message and notification code paths from public reverse-engineering sources.
- Determine whether message text, photo/audio attachments, and notification metadata are parsed by separate components.
- Search for published vulnerabilities affecting those exact components and dashboard versions.
- Map which stock dashboard services make HTTP(S) requests and whether DNS can influence only a test hostname without disrupting Xbox Live.
- Keep DNS observations read-only. Do not block or redirect authentication, update, or other production Xbox service domains.
- Do not treat an observed DNS lookup as proof that a payload was downloaded or parsed.

## Current conclusion

No public evidence found in this initial pass demonstrates an Xbox 360 equivalent of Wii LetterBomb that can be triggered using DNS alone on retail dashboard 17559. Xbox Live messages, XAM notifications, XDBF profile data, STFS content handling, and update processing are research surfaces, not confirmed exploit vectors.

The next milestone is to identify a specific remotely reachable parser and a published or independently reproducible vulnerability in the retail 17559 code path.


## 6. Important distinction: inbox messages vs. XNotify toasts

The public evidence supports XAM as a broad subsystem for gamer profiles and online interactivity, and supports the existence of XNotify APIs for displaying dashboard toasts. It does **not** show that the inbox message body or its image attachment bytes are passed directly into `XNotifyQueueUI` or `XNotifyQueueUIEx`.

A third-party XNotify utility demonstrates that homebrew can request a system toast with text and a built-in icon. Its documentation describes the toast skin and position, not the Xbox Live inbox parser. The utility requires an RGH/JTAG console and DashLaunch, so it is not an option for this stock retail target; it is only evidence about the notification API's role.

Therefore, the best-supported working model is:

- Xbox Live inbox/message synchronization and message viewing are one path to investigate.
- XAM notification APIs are a separate path for displaying event toasts.
- The toast appearing when a message arrives does not prove that the message body or attachment is parsed by the toast renderer.
- A Series X showing the 360's message in its own messaging experience is not, by itself, proof that the 360 received or parsed an image attachment.

Research references:
- https://free60.org/System-Software/360_System_Software/
- https://github.com/emoose/xbox-reversing/blob/master/x360_imports.py
- https://github.com/FreshLabs-Interactive/XNotify-Tweaks


## 7. December 2026 network-reachability review

### Newly published USB-to-hypervisor chain

The public `kmx360/Xbox360FullChain` project describes a kernel entry point in the HFS+ filesystem driver and then chains into the IPTV session-key hypervisor vulnerability. Its README explicitly requires a prepared USB mass-storage image and says the target must be the first USB mass-storage device. This is useful evidence that the IPTV hypervisor bug can be reached through a separate local filesystem path, but it is not a DNS or network entry point.

Reference:
- https://github.com/kmx360/Xbox360FullChain

### XAM network layer

Public XeProxy documentation identifies XAM's `NetDll_*` exports as the XNet/Winsock layer used by titles and dashboard traffic, and calls out `XHttpConnect` as an HTTP connection path. XeProxy itself is a DashLaunch plugin for JTAG/RGH consoles, tested on 17559. It is therefore useful as a map of network observation points, not a tool or entry path for this stock retail console.

References:
- https://github.com/CuteTenshii/XeProxy
- https://tenshii.moe/projects/xeproxy/

### System update path

Public update research describes retail system updates as PIRS-signed STFS packages and identifies `$install_extender.xex` as a core update-processing component. The described update-media flow is USB/DVD-based; no reviewed source demonstrates that a normal retail dashboard network download feeds untrusted bytes into this parser or bypasses signature validation.

Reference:
- https://github.com/InvoxiPlayGames/x360-research/blob/master/official-software/system/software_update.md

### Updated assessment

The new sources establish three distinct facts:
1. The 17559 hypervisor has a documented IPTV session-key vulnerability.
2. Published chains reach it through local entry points (game/save/USB or HFS+ USB filesystem handling).
3. The dashboard has identifiable network APIs, but no evidence currently connects their stock retail response handling to the vulnerable IPTV syscall or another demonstrated code-execution flaw.

The remaining research question is not whether the console has network code; it plainly does. The question is whether a stock retail network client on 17559 accepts externally controlled content and passes it into a vulnerable parser with a path across the relevant security boundary.

Do not treat the presence of `NetDll_*`, `XHttpConnect`, or an observed DNS query as proof of such a path. Keep tests passive and avoid production service redirects.


## 8. Newly identified XAM XML-download API family

A further pass through public XAM export maps identified a distinct XML download API family:

- `NetDll_XmlDownloadStart` (ordinal `0x97`)
- `NetDll_XmlDownloadContinue` (ordinal `0x98`)
- `NetDll_XmlDownloadStop` (ordinal `0x99`)
- `NetDll_XmlDownloadGetParseTime` (ordinal `0x9A`)
- `NetDll_XmlDownloadGetReceivedDataSize` (ordinal `0x9B`)

The names of the final two exports strongly suggest that the subsystem receives data and performs XML parsing. The exports appear in both Xenia's XAM export table and emoose's Xbox 360 import-name database. This is stronger than a generic HTTP-client lead because it points to a named XML download/parse subsystem.

References:
- https://github.com/xenia-project/xenia/blob/master/src/xenia/kernel/xam/xam_table.inc
- https://github.com/emoose/xbox-reversing/blob/master/x360_imports.py
- https://github.com/landaire/xenon-forge/blob/main/src/crates/xbox360-sys/src/xam.rs

### What is not established

- Public export maps establish that the functions are part of the XAM export surface; they do not prove that the retail 17559 dashboard itself calls them.
- No public call-site, parameter contract, XML grammar, size limit, parser implementation, or vulnerability has yet been identified.
- No evidence currently ties this API to inbox messages, photo attachments, update metadata, or any specific dashboard screen.
- An XML parser existing in XAM does not make it remotely reachable through DNS.

### Priority

This API family is now a high-priority static-research target. The next evidence needed is a caller/call-site in dashboard or system XEX imports, a documented parameter/streaming model, and a known input source. Only after those are established should parser robustness be assessed using harmless malformed-but-bounded test data in an isolated emulator or controlled research environment. Do not redirect production Xbox service hostnames or test malformed responses against the user's retail console.


## 9. Public code-search follow-up: no caller found yet

A targeted GitHub code search for `NetDll_XmlDownloadStart`, `XmlDownloadStart`, and `XmlDownloadContinue` returned the XAM export tables, import-name databases, SDK declarations, and emulator/recompilation stubs. The results located so far do not show a real dashboard call-site or the implementation of the XML download/parser itself. In particular:

- Xenia's `xam_table.inc` lists the five exports and ordinals.
- emoose's `x360_imports.py` maps the ordinal values to function names.
- The public `nxedk` header declares `NetDll_XmlDownloadStart` and `Continue` without useful parameter signatures.
- Rexglue's XAM stub source marks the XML-download imports as stubs; it is not an implementation of the retail parser.

References:
- https://github.com/xenia-project/xenia/blob/master/src/xenia/kernel/xam/xam_table.inc
- https://github.com/emoose/xbox-reversing/blob/master/x360_imports.py
- https://github.com/paleauraaaa/nxedk/blob/master/include/xam.h
- https://github.com/rexglue/rexglue-sdk/blob/master/src/kernel/xam/xam_stub.cpp

This is a negative search result, not proof that no call-site exists in private or unindexed binaries. The API remains a priority for static analysis, but current public source searches have not identified its caller, argument contract, input service, or any vulnerability. Do not promote it to a confirmed dashboard parser or exploit path without those missing pieces.


## 10. Cross-check against a public retail 17559 dashboard analysis

A newly located public project, `fabegalo/x360-native`, documents static analysis and recompilation of the original retail 2.0.17559 dashboard. Its dashboard report identifies the actual `dash.xex` as title ID `FFFE07D1`, version/base version `2.0.17559.0`, and records its SHA-256. It also reports the real XEX import table: two `xam.xex` records and one `xboxkrnl.exe` record, with 822 XAM imports when the two XAM records are combined.

The published report includes selected XAM ordinal findings and dashboard function-level analysis, but a targeted search of the project's public source/docs for `XmlDownload`, `NetDll_XmlDownload`, and `XmlDownloadStart` returned no matching call-site or import reference. This does **not** prove the binary lacks the import: the complete import dump and binary evidence are not included in the public material inspected. It does mean this source has not yet supplied the missing caller evidence.

References:
- https://github.com/fabegalo/x360-native
- https://github.com/fabegalo/x360-native/blob/main/docs/dashboard.md

### Updated next step

Obtain or inspect a legally held matching 17559 dashboard import report (or the relevant public analysis output, if the maintainers publish it) and check the XAM ordinal set for `0x97–0x9B`. If present, trace the import thunk into the dashboard's `.text` callers and identify the caller's feature and data source. If absent, deprioritize the XML API as a direct `dash.xex` import and check other stock system modules separately. Do not infer presence from the XAM export table alone.


## 11. Direct inspection of archived retail 17559 dash.xex import header

A public archive provides `Metro/V2/Retail/17559/dash.xex` (5,971,968 bytes). Its XEX2 header was inspected directly. The optional import-libraries header is at file offset `0x35F4`, has size `0x1A0C`, and contains a 24-byte string table naming `xam.xex` and `xboxkrnl.exe`. The three library records are:

| Library record | Raw import records | Version field |
|---|---:|---|
| `xam.xex` record 1 | 623 | `0x20449700` |
| `xam.xex` record 2 | 421 | `0x20449700` |
| `xboxkrnl.exe` | 584 | `0x20449700` |

The three record counts sum to 1,628 raw import records, matching the count reported by the independent 17559 dashboard analysis in `x360-native`. The two XAM records must be treated as parts of the same library; raw record counts are not the number of unique imported functions because XEX import records encode import slots/thunks. An independent analysis of the 17559 dashboard reports 522 XAM function imports and 284 kernel function imports plus 16 kernel variables.

**Important limit:** the XEX import header contains descriptor addresses, but determining whether XAM ordinals `0x97–0x9B` are actually imported requires reading the referenced thunk data from the loaded/decompressed image. The archived XEX uses normal/LZX compression, and this pass did not decompress its image or enumerate the ordinals. Therefore the specific XML-download import question remains **unresolved**. A public search of the archive repository did not find a companion import listing or IDA/XexTool report.

References:
- https://github.com/thedev0ps/Xbox-360-Dashboard-Archive/blob/main/Metro/V2/Retail/17559/dash.xex
- https://github.com/fabegalo/x360-native/blob/main/docs/dashboard.md
- https://github.com/Ybucaille/waternoose/blob/750af5a98d16ad6f07a5f3dbf5fe3343419b9f76/docs/dashboard.md
- XEX import format/parser reference: https://github.com/hedge-dev/XenonRecomp/blob/main/XenonUtils/xex.h and https://github.com/hedge-dev/XenonRecomp/blob/main/XenonUtils/xex.cpp

Next required evidence: decompress the matching XEX image (or obtain its import dump), read the XAM import thunk records, and test exact membership of ordinals `0x97`, `0x98`, `0x99`, `0x9A`, and `0x9B`. If present, cross-reference their thunk VAs in `.text`; if absent, test other stock modules separately. Do not infer presence from XAM export availability.
