# Current research status

**Last consolidated:** 2026-12-19

## Target and constraints

- Xbox 360 Slim Model 1439, Trinity.
- Dashboard 17559.
- DNS-only; no USB, game/save trigger, soldering, modchip, or local file-loading.
- No confirmed DNS-only arbitrary code execution.

## Best current lead: Marketplace ContentExplorer/catalog path

- **New direct console observation (report 57):** NextDNS logs show `marketplace-xb.xboxlive.com`; temporarily denying that hostname prevented the user from opening/clicking Marketplace games. After removing the denylist entry, the user opened a listing and confirmed a fresh lookup for the same hostname. This ties the hostname to the tested game-selection flow. It confirms DNS-level dependency/correlation, not the exact HTTP request, response body, or retail parser.
- Independent preservation code documents `http://marketplace-xb.xboxlive.com/marketplacecatalog/v1/product/<locale>` returning XML product entries. This is a stronger candidate than assuming the older `catalog.xboxlive.com` Atom `FindGames` route is the active request. Exact retail request/response linkage remains to be traced.
- See [57 — Live Marketplace host dependency and XML API](57-marketplace-xb-live-host-and-xml-api.md).

- Corrected import-table location: `analysis/sop_dash_mp_contentexplorer_lex_17559/imports.tsv` in the pinned 17559 source.
- ContentExplorer's three dashboard imports are ordinals `0x2C84`, `0x2CAE`, `0x2CCF`, with thunks `0x9B106300`, `0x9B1062E0`, `0x9B1062F0` respectively. It has 36 kernel imports and no direct XAM imports in the recorded table.
- ContentExplorer's three dashboard imports remain unresolved by name/address. The pinned analysis script shows how to map dashboard export ordinals, but the exact decoded dashboard image and a published dashboard export table are absent at the checked paths. The three target functions and ContentExplorer call sites remain untraced.
- See [58 — ContentExplorer dashboard-import resolution boundary](58-contentexplorer-dashboard-import-resolution-boundary.md).
- Reports 59–60 now resolve all three ContentExplorer imports against retail 17559 and disassemble their call sites. Report 61 shows all are used in one ContentExplorer startup routine around `section://%X,%S`, `DashUI`, and `UI`; one is an HRESULT-style error logger and the others appear to be UI resource setup helpers. They are not currently evidenced as catalog/XML parser functions. The next focus is the separate `Dash.MP.Core.xex` module and its network/parser path. Current dashboard metadata has 28,350 function starts and 126,984 direct-call sites, but the exact decoded image/export table is not published; ContentExplorer's decoded call graph is also absent. Its three dashboard imports therefore remain unresolved by name/address.
- See [56 — ContentExplorer import thunks](56-contentexplorer-import-thunks.md).



- Pinned 17559 ContentExplorer identity: source SHA-256 `6ef972c81031f2b557bf9510afeaddc42145bc29b9a0eeddefd980ca52d51ea1`; decoded SHA-256 `ffb64d56258c99317a836459b0c4438c408c5ee6c1ceb4e85c1f8c8174b1fa1f`; base `0x9B100000`; size 1,343,488 bytes; entry `0x9B102000`; 59 PDATA functions.
- Import census: 3 `dash.xex`, 36 `xboxkrnl.exe`, no direct XAM imports. This does not rule out indirect networking through dashboard wrappers or kernel APIs.
- Expected generated import table `analysis/sop_dash_mp_contentexplorer_17559/imports.tsv` was not retrievable; exact imported ordinals and callers remain unknown.
- See [55 — ContentExplorer 17559 binary boundary](55-contentexplorer-17559-binary-boundary.md).



- New routing evidence maps `gamesmp:` to `Dash.MP.ContentExplorer.lex`; historical/community XML templates corroborate this route. Xenia's route table is reference code, not a retail 17559 function trace.
- Investigate ContentExplorer alongside MP.Core; the retail module/function that fetches and parses FindGames remains unknown.

## New result: report 62 — MP.Core import and string census (2026-12-18)

- The pinned Dash.MP.Core.xex decoded and identity checks passed: source SHA-256 b47f40d0e53fdb887b8a289c95e955fd81e2165354453a1becb129ec75829631; decoded SHA-256 3d94b453651177ed66a7e3a1dc9df1cffb7716c327333552f4583ba6566c4257; image base 0x9EBF0000; 716,800 bytes; entry 0x9EC00000.
- Generated census: 1,174 PDATA functions, 312 imports (132 dashboard, 100 XAM, 80 kernel), 2,549 direct import-call sites, and 395 static string matches.
- Relevant strings include /marketplacecatalog/v1/product, /Catalog/Catalog.asmx/Query, FindGames, FindGameOffers, HttpGet, HttpPost, and QueryResult. These establish that the module contains Marketplace/catalog HTTP-related code and data, not that a specific endpoint is live on the console.
- Important correction: the report's 11 “network-named” import calls are a broad keyword classification. They include background-download/content-management APIs; the only obvious socket initialization import is NetDll_WSAStartup called from 0x9EC24F60. No imported HTTP/XML parser API was identified in this pass.
- The generated scan records direct PPC calls to imported thunks and static strings. It does not calculate string cross-references, trace indirect calls, identify HTTP response buffers, or disassemble parser routines. Therefore it is an import/string census, not a response-reading/parser trace.
- Report and raw tables: [62 report](62-mp-core/mp-core-analysis.md), [function list](62-mp-core/mp-core-functions.tsv), [import calls](62-mp-core/mp-core-import-calls.tsv), [network-import subset](62-mp-core/mp-core-network-import-calls.tsv), [string matches](62-mp-core/mp-core-string-matches.tsv).

## Next static-analysis tasks

1. Cross-reference the catalog/HTTP strings against PPC code and constant/pointer tables.
2. Disassemble the functions referencing the endpoint and operation strings; trace their callers and any indirect/runtime dispatch.
3. Identify the actual transport wrapper, request construction, response acquisition, length checks, allocation, and parser call chain.
4. Keep static evidence separate from the NextDNS hostname observation. Do not redirect marketplace-xb.xboxlive.com or send malformed responses.

## Previous Marketplace client-parser findings

- Marketplace opens normally on the target console (user report).
- 17559 uses `Dash.MP.Core.xex` for Marketplace and `Dash.MP.ContentExplorer.lex` for recommendation slots.
- Pinned MP.Core identity: source SHA-256 `b47f40d0e53fdb887b8a289c95e955fd81e2165354453a1becb129ec75829631`; decoded SHA-256 `3d94b453651177ed66a7e3a1dc9df1cffb7716c327333552f4583ba6566c4257`; image base `0x9EBF0000`; size 716,800 bytes; entry `0x9EC00000`; 1,174 PDATA functions.
- The module has 132 dash, 100 XAM, and 80 kernel imports. This is structural metadata, not a parser call graph.
- The reconstruction documents Atom/XML catalog feeds and a shared catalog/purchase-history query engine.
- The available Python Marketplace implementation is server-side emulation, not the retail parser.
- Expected generated import table `analysis/sop_dash_mp_core_17559/imports.tsv` was not retrievable from the public repository at the checked commit. Targeted searches did not expose function-level parser references.
- Individual listing descriptions/artwork have not yet been confirmed in the user's observation.
- Next useful evidence: a public decoded MP.Core function map or exact stock-console request/response observation. Do not inject malformed XML or redirect production endpoints.
- See [53 — MP.Core function-map availability check](53-mp-core-function-map-availability.md).

## Confirmed network paths with trust boundaries

- EPIX/LUAXZP can historically deliver dashboard Lua/XUI content, but published analysis documents XSigner verification for dashboard Lua scripts.
- The 17559 EPIX home-manifest reader has a documented XSigner signature check.
- XAM system-online extensions are delivered through a signed manifest and module hash checks.
- DNS redirection alone does not defeat HTTPS validation, XSigner/RSA signatures, or Microsoft system-manifest signatures.
- A local research patch can opt into unsigned EPIX home acceptance and calculate a replacement digest; it changes dashboard code and is not a DNS-triggerable switch on stock retail hardware.

## EPIX/LUAXZP generation boundary

- Historical EPIX XML pairs `EcNavToDashApp` with `.lzp` URLs and `LUAXZP` type tags.
- A public reverse-engineering project maps the `EpixCmd` command table and jump-table dispatcher for **NXE 9199**.
- That project explicitly concerns the older NXE dashboard. Its command IDs, addresses, and scene loader must not be projected onto Metro/17559.
- Searches did not find a corresponding 17559 retail `EcNavToDashApp` handler or child-package fetch/validation path.
- Exact 17559 LUAXZP package loader and validation flags remain untraced.
- See [52 — NXE EPIX dispatcher generation boundary](52-nxe-epix-dispatch-generation-boundary.md), plus reports 41–51.

## Other known exploit families

- BadUpdate/ABadAvatar: real software entry paths, but documented chains require local files/storage and/or a game/save route.
- IPTVHaxx: published 17559-relevant hypervisor exploit family, but demonstrated chain requires game/save and USB.
- These are useful comparisons, not solutions under the project's constraints.

## DNS test status

- Harmless NextDNS rewrite responses have been verified for two test hostnames.
- Ordinary public DNS resolution also worked.
- The supplied console log batch did not show either test hostname.
- Series X BedrockConnect DNS behavior is a separate-generation observation and does not establish Xbox 360 code execution.

## Evidence threshold

Do not call a lead an exploit until evidence shows:
1. the stock 17559 console makes the relevant request;
2. attacker-controlled response bytes reach the specific retail parser/loader;
3. a concrete trust-boundary failure is reachable; and
4. the result is more than a UI change or server-side emulator behavior.

## Marketplace and dashboard content findings

- [35 — Marketplace HTTP transport](35-marketplace-http-transport.md)
- [36 — Marketplace module boundary](36-marketplace-module-boundary.md)
- [37 — Marketplace two network paths](37-marketplace-two-network-paths.md)
- [38 — Retail Marketplace parser research gap](38-retail-marketplace-parser-trace-gap.md)
- [39 — Marketplace module artifact check](39-marketplace-module-artifact-check.md)
- [40 — Bing/Search channel path](40-bing-search-channel-path.md)

Marketplace catalog FindGames is documented as a direct plain-HTTP request to `catalog.xboxlive.com` returning Atom XML. Purchase history is a separate POST through secure gateway service port 9. This remains the strongest DNS-relevant data-parser lead, but the retail parser's full call graph and memory safety are unknown.

## EPIX findings

- [49 — Concrete LUAXZP child-package URLs](49-luaxzp-child-package-url-evidence.md)
- [41 — EPIX manifest signature gate](41-epix-manifest-signature-gate.md)
- [42 — EPIX child-resource boundaries](42-epix-child-resource-boundaries.md)
- [43 — Retail EPIX parser trace gap](43-epix-retail-parser-trace-gap.md)
- [44 — EPIX child-resource type inventory](44-epix-child-resource-types.md)
- [45 — LZP Lua tile package lead](45-lzp-lua-tile-package-lead.md)
- [46 — Current EPIX LZP presence check](46-current-epix-lzp-presence-check.md)
- [47 — LUAXZP signature and staging gate](47-luaxzp-signature-and-staging-gate.md)
- [48 — Unsigned EPIX override is a local patch](48-unsigned-epix-override-is-local.md)
- [50 — LUAXZP child dispatch and validation gap](50-luaxzp-child-dispatch-and-validation-gap.md)
- [51 — LUAXZP signature-verification evidence](51-luaxzp-signature-verification-evidence.md)
- [52 — NXE EPIX dispatcher generation boundary](52-nxe-epix-dispatch-generation-boundary.md)
- [53 — MP.Core function-map availability check](53-mp-core-function-map-availability.md)

## Current verdict

**No DNS-only code-execution path has been demonstrated.** Marketplace plain-HTTP catalog parsing remains an open lead. We now have a pinned 17559 MP.Core binary identity, but not its retail catalog parser call graph or a demonstrated parser flaw. EPIX home-manifest substitution is blocked by the documented stock signature check; child-resource handling remains unknown. Signed system-online module delivery remains protected. Keep the investigation evidence-led and separate network redirection from code execution.


## New static-analysis results (2026-12-19)

Reports 63–67 extend the MP.Core census with string cross-references and generic object-helper analysis. They identify Marketplace/catalog strings and a table entry adjacent to `xParseXml`, but do not yet prove that the associated function consumes live HTTP response bytes.

Report 68 traces retail XAM HTTP/XML setup:
- Dashboard XHTTP wrapper `0x92247B60` has direct callers `0x92436F28` and `0x9288C670`, forwarding through `0x9293AFEC`.
- XAM `NetDll_XHttpOpenRequestUsingMemory` is at `0x8176BD28`.
- XML transfer setup at `0x81778768` creates/configures an HTTP request, sets up response receive, queries metadata, and sends the request.
- Request construction uses a bounded `0x8100` internal request-string buffer in the inspected path. No overflow has been confirmed.
- Response-body/stream helpers have some observed length and buffer checks; the full asynchronous response path still needs audit.

A follow-up arithmetic check found that the XML object initializers construct candidate vtable addresses `0x81600B1C` and `0x81600B78`, not `0x815F0B1C` / `0x815F0B78`. The earlier extraction read addresses 0x10000 too low; its apparent ordinal matches are withdrawn. Scanner commit [593139e3](https://github.com/KaiDevious/360str2hax/commit/593139e3a02adfffc018b5a343473f9584243e85) corrects the addresses. The new artifact still needs inspection before any vtable slot interpretation.

The XAM DNS resolver remains a separate target: `NetDll_XNetDnsLookup` at `0x81741150`, with global pointer `0x81AC7C04` and helper branches `0x81756F00` / `0x81759E70`.

**Current verdict remains unchanged:** no DNS-only code execution or exploitable parser flaw has been demonstrated. Do not redirect production Marketplace endpoints or inject malformed responses. Next: verify the corrected vtable artifact, identify virtual call sites, trace response-byte flow, and continue the DNS resolver trace.

See [69 — XAM XML response vtable resolution](69-xam-xml-response-vtable-resolution.md).


## Corrected XML object table results

The corrected scan uses the actual initializer-computed addresses `0x81600B1C` and `0x81600B78`. Artifact `17321576919` from run [50517335957](https://github.com/KaiDevious/360str2hax/actions/runs/50517335957) confirms the first table contains absolute XAM code pointers. Several methods inspect caller-provided spans, object state, buffer lengths, and a data buffer at `+0x904`; one routine copies/consumes ranges while updating an offset. This strengthens the structured response/download-buffer lead.

The second region begins with two code pointers (`0x81778D68`, `0x81778700`), followed by zero entries and path-like ASCII data; it should not be treated as a 16-method vtable.

The artifact was uploaded successfully, but the workflow's final Git push failed due to a concurrent workflow commit. A follow-up scanner run [50517496891](https://github.com/KaiDevious/360str2hax/actions/runs/50517496891) uploaded artifact 17320854780 with complete PDATA bodies for the principal vtable methods. The analysis and artifact upload succeeded, although the final Git commit step failed due to a concurrent push. Virtual call sites and object reachability remain untraced. No live Marketplace response linkage or parser flaw is proven.


The full-method disassembly confirms the principal methods are available for offline tracing; it does not establish a parser flaw or code execution. The next task is to find call sites and prove whether network response bytes reach this object.

## New confirmed static XAM XML-download data flow (2026-12-19)

Report 70 closes an important transport gap. The retail XAM `NetDll_XmlDownloadStart` path opens an XHTTP session, explicitly registers callback `0x817786A8`, and sends the nested XML response object as the request context. XHTTP retains that context and the registered callback. The response-read path invokes the callback with status `0x00080000`, a read buffer pointer, and byte count; the value matches WinHTTP `READ_COMPLETE` and its callback contract.

`NetDll_XmlDownloadContinue` forwards to `0x817784E0`, which calls `0x81778A48`. This 692-byte state machine calls XHTTP receive, header-query, and read APIs and tracks received/remaining byte counts and a capacity boundary. The callback records the read count/status; the continuation state machine handles subsequent response processing.

**Evidence update:** XAM XML-download response delivery is now statically established. The missing link is no longer "does XAM XmlDownload read response bytes?" It is "does the Marketplace flow use this API, and do these bytes reach MP.Core's separate `xParseXml` path?"

No DNS-only exploit, parser flaw, or code execution is demonstrated. Do not redirect production Marketplace endpoints or inject malformed responses.

See [70 — XAM XML download HTTP callback and continuation data flow](70-xam-xml-http-callback-dataflow.md).


## New MP.Core/XAM boundary result (2026-12-21)

Report 71 checks the full 100-entry XAM import subset for the pinned MP.Core binary. It imports `NetDll_WSAStartup` and `NetDll_WSACleanup`, but does not import XAM XmlDownload ordinals `0x0097–0x009B` or the XHTTP APIs used by the XAM response path in Report 70.

**Interpretation:** Report 70 proves a generic XAM XML-download/XHTTP transport path, not the Marketplace transport. The ordinary imported-thunk path from MP.Core into that API family is absent. Dynamic resolution, wrappers, shared services, or another dashboard module remain possible but unproven.

MP.Core's catalog strings, HTTP method table, and `xParseXml` table association remain the strongest next static targets. Trace the MP.Core method dispatch/request builder, its `NetDll_WSAStartup` caller at `0x9EC24F60`, and the adjacent `xParseXml` function pointer. No DNS-only exploit or parser flaw is demonstrated.

See [71 — MP.Core XAM import boundary](71-mpcore-xam-import-boundary.md).


## MP.Core xParseXml-adjacent function trace (Report 72)

The `xParseXml` string pointer at `0x9EC4CEE4` is followed by a function pointer at `0x9EC4CEE8` targeting PDATA function `0x9EC19DC0`. Its body creates/configures a `0x28E0`-byte structured object via `0x9EC19D28` and `0x9EC1A7A0`, then passes the object to a dashboard helper. The object constructor includes indirect virtual dispatch.

This is a concrete function-level lead, but it is not yet proven to be an XML parser or to consume Marketplace response bytes. Resolve the dashboard helper exports and trace the table's lookup/registration path and catalog response flow. See [Report 72](72-mpcore-xparsexml-adjacent-object-path.md).


## Kinect Adventures! prototype and engine evidence (2026-12-27)

- Hidden Palace records multiple prototypes: Mar 31 “Takehome Beta”/“Avateers” (private retail Xbox Live beta), Apr 2 PartnerNET build, Jun 24 E3-era minigame builds, and Sep 3 “Springfield Beta” (Games on Demand). Several page download links currently report missing files; no prototype binary was inspected. The Mar 31 archive has a separate 692.96 MB file record and external mirror listing, which remains unverified as an accessible/complete file.
- Xenia's compatibility issue #1559 labels Title ID `4D5308ED` as Unreal Engine, Kinect-required, and menu-functional before gameplay. The tested emulator build reaches Kinect setup but cannot complete the game due to missing Kinect support. This is emulator compatibility context, not retail exploit evidence.
- If a verified prototype binary becomes available, it may provide a code/asset comparison point, but findings must be revalidated against the user's Rev 1 retail build. No exploit or vulnerability is demonstrated.
- Sources: https://hiddenpalace.org/Kinect_Adventures!_(Mar_31,_2010_prototype), https://hiddenpalace.org/Kinect_Adventures!_(Apr_2,_2010_prototype), https://hiddenpalace.org/Kinect_Adventures!_(Jun_24,_2010_River_Rush_prototype), https://hiddenpalace.org/Kinect_Adventures!_(Sep_3,_2010_prototype), https://github.com/xenia-project/game-compatibility/issues/1559.

## Kinect Adventures! executable research surface (Report 73)

Kinect Adventures! is now catalogued as an additional static-analysis target. Its title ID is `4D5308ED`; known disc Media IDs include `6D571F26` and `6C5090A4`, with additional revision variants documented. Two title-update package variants are catalogued with distinct hashes. An experimental Xenia Kinect branch documents a version-specific module hash `FEF1C9FF272B3BD9` for a Rev 2 image; this is emulator compatibility evidence, not an exploit.

The user has identified their physical disc as Media ID `6D571F26` (Rev 1), with inner-ring marking `6D571F26-L1 1N` and separate mould/stamper marking `IFPK 4K48`. The disc database maps `6D571F26` to mastering code `MS228502W0X11`.  Redump's missing-DMI/SS index lists Media ID `6D571F26` as “Have files, but missing 7 DMI/SS”; therefore it is not accurate to call the preservation record fully verified. A prior lookup transcribed a detailed record with the matching L1 string and full-disc hashes, but the live record could not be reopened in this pass and the mould SID transcription (`IFPI 4K48`) differs from the user's corrected `IFPK 4K48`. Those pressing/hash details are now marked provisional pending direct confirmation. A secondary game-verification list associates this exact Title ID/Media ID pair with XEX CRC-32 `032728F0` and date `2010-11-10`; its separate `2011-03-05` entry is for base Media ID `6C5090A4`, not the user's Rev 1 disc. A third-party page advertises ISO and extracted-XEX entries for `6D571F26`, but no binary was acquired or verified; treat it as an availability lead only. No game executable or title-update binary has yet been acquired and analyzed. No vulnerability or game-to-dashboard execution path is established. Next step is to obtain authorized Rev 1 executable/update inputs or reliable metadata and compare them offline; do not reuse the Rev 2 emulator hash as a Rev 1 identity.

This is an additional binary research target only. The current DNS-only/no-game-trigger project constraint remains unchanged unless explicitly revised.

See [73 — Kinect Adventures! disc and title-update research](73-kinect-adventures-disc-and-title-update-research.md).


## Kinect prototype follow-up (2026-12-27)

A current re-read of the June 24 Hidden Palace records adds an important qualification to Report 73:
- The E3-era preservation set contains three minigame demos (Rally Ball, Reflex Ridge, River Rush). River Rush/Reflex Ridge records describe LSP and NO-LSP variants selected by `override.txt`.
- Associated symbol metadata names `SpringfieldGame-XeReleaseLTCG-DebugCon`, `SpringfieldGame-XeReleaseTest`, `SpringfieldGame-XeDebug`, and `SpringfieldGame-XeRelease` PDB/XDB files. The River Rush record says its XEX is associated with the LTCG Debug Console PDB/XDB. This is build-identification metadata only.
- River Rush files reportedly span June 23–September 9, so the set contains mixed file dates despite its June 24 label.
- The current pages report an Oct. 17, 2026 Xenia Canary test showing placeholder title/recommendation screens and an NUI troubleshooter prompt, while the documented retail-console test could not initialize either LSP variant. This supersedes the simpler July 2024 “reaches menu” description; it does not establish an exploit.
- Current download links are missing; no binary or symbol file was inspected.
- Sources: https://hiddenpalace.org/Kinect_Adventures!_(Jun_24,_2010_River_Rush_prototype), https://hiddenpalace.org/Kinect_Adventures!_(Jun_24,_2010_Reflex_Ridge_prototype).


## Kinect prototype record refinement (2026-12-27)

- The September 3, 2010 Springfield Beta is a particularly useful late-stage comparison target: Hidden Palace describes it as a Games on Demand build with almost every final-game level, incomplete Adventure Mode, and the first beta playable on a real console. It reportedly weighs about half the final game. Its download file is currently missing.
- June 24 Rally Ball/River Rush records list PDB/XDB build names including `SpringfieldGame-XeReleaseLTCG-DebugCon`, `SpringfieldGame-XeReleaseTest`, and `SpringfieldGame-XeDebug`; the present XEX is associated with the LTCG Debug Console symbols. This is build metadata, not an executable hash.
- Keep prototype test results scoped to their individual pages/variants. River Rush has a Dec. 21, 2026 report of booting to a menu on a retail console only with DashLaunch plugins `xbdm.xex` and `HvP2.xex`; its keyboard tilde dev console is a dev/test affordance, not a stock retail DNS route. Do not generalize that result to other minigame builds.
- The June 24 pages describe files spanning June 23–September 9. Current download links remain missing; no binaries were inspected.
- Sources: https://hiddenpalace.org/Kinect_Adventures!_(Jun_24,_2010_Rally_Ball_prototype), https://hiddenpalace.org/Kinect_Adventures!_(Jun_24,_2010_River_Rush_prototype), https://hiddenpalace.org/Kinect_Adventures!_(Jun_24,_2010_Reflex_Ridge_prototype), https://hiddenpalace.org/Kinect_Adventures!_(Sep_3,_2010_prototype).
