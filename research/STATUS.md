# Current research status

**Last consolidated:** 2026-12-17

## Target and constraints

- Xbox 360 Slim Model 1439, Trinity.
- Dashboard 17559.
- DNS-only; no USB, game/save trigger, soldering, modchip, or local file-loading.
- No confirmed DNS-only arbitrary code execution.

## Best current lead: Marketplace client parser

- Marketplace opens normally on the target console (user report).
- 17559 uses `Dash.MP.Core.xex` for Marketplace and `Dash.MP.ContentExplorer.lex` for recommendation slots.
- The reconstruction documents Atom/XML catalog feeds and a shared catalog/purchase-history query engine.
- The available Python Marketplace implementation is server-side emulation, not the retail parser.
- Individual listing descriptions/artwork have not yet been confirmed in the user's observation.
- Next investigation: determine whether retail parser/decompilation artifacts expose the XML/Atom parsing implementation and exact transport/security behavior.

## Confirmed network paths with trust boundaries

- EPIX/LUAXZP can deliver dashboard Lua/XUI content, but retail signature checks are documented.
- XAM can download system-online extensions, but the system-online manifest and module trust checks are documented.
- DNS redirection alone does not defeat HTTPS validation, XSigner/RSA signatures, or Microsoft system-manifest signatures.

## Other known exploit families

- BadUpdate/ABadAvatar: real software entry paths, but documented chains require local files/storage and/or a game/save route.
- IPTVHaxx: published 17559-relevant hypervisor exploit family, but demonstrated chain requires game/save and USB.
- These are useful comparisons, not solutions under this project's constraints.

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


## New Marketplace transport finding (2026-12-17)

Independent Xbox 360 clients document `catalog.xboxlive.com/Catalog/Catalog.asmx/Query` and Marketplace artwork on `download.xbox.com` as plain HTTP. Xenia's Live Hive defaults independently configure the catalog roots as HTTP on port 80. This makes Marketplace a stronger candidate for controlled content-path research than HTTPS/signed EPIX or system modules.

Caveat: independent client code is not the retail `Dash.MP.Core.xex` parser. No parser flaw or code execution is demonstrated. Next safe observation: open an individual game listing and check whether its details and artwork load.


## Marketplace module-boundary finding (2026-12-17)

The 17559 Marketplace core is identified as `Dash.MP.Core.xex`; recommendation slots use `Dash.MP.ContentExplorer.lex`. Available reconstruction artifacts include import tables and function counts, not a confirmed complete decompilation of the retail catalog parser. Missing system-online modules are fetched by SHA-1 according to a signed system-online manifest (`XMNP`/`xonm`, system key 0). Thus DNS redirection alone cannot substitute arbitrary executable module bytes. Keep the plain-HTTP catalog feed as the data-parser lead; do not conflate it with signed module delivery. Full report: `research/36-marketplace-module-boundary.md`.


## Marketplace transport split (2026-12-17)

Catalog FindGames is documented as a direct plain-HTTP request to `catalog.xboxlive.com` returning Atom XML. Purchase history is a separate `POST /xbos/history.asmx/Query` through secure gateway service port 9, so DNS does not expose its application payload in the same way. The reconstruction says both responses use the same feed/query engine, but the retail parser's full call graph remains unknown. Best DNS-relevant lead remains direct catalog browsing. Report: `research/37-marketplace-two-network-paths.md`.


## Retail Marketplace parser status (2026-12-17)

No public function-level decompilation or memory-safety analysis of the retail `Dash.MP.Core.xex` feed parser was found in the targeted searches. Available Python code is a server-side emulator; Omni360 is an independent client. Neither establishes retail parser behavior. Catalog HTTP remains a lead, not an exploit. Report: `research/38-retail-marketplace-parser-research-gap.md`.


## Marketplace binary analysis update (2026-12-18)

The pinned MP.Core binary is identified, but targeted searches and candidate artifact-path checks found no public function-level parser map. Aggregate XHTTP imports cannot be attributed to MP.Core. Parser vulnerability remains unproven. See `research/39-marketplace-module-artifact-check.md`.


## Bing/Search path update (2026-12-18)

A second candidate remote-data surface is the BING dashboard channel, dispatched to `Dash.Search.lex`; archived manifests pass an HTTPS `ImageURL` at `compass-ssl.xboxlive.com`. The Search module itself is delivered as a signed/hash-validated online extension. This is a data-path lead, not an exploit, and the exact retail 17559 request/parser behavior is unconfirmed. See `research/40-bing-search-channel-path.md`.


## EPIX manifest finding (2026-12-18)

The retail 17559 dashboard's HTTP EPIX home-manifest request is documented, but the Epix reader enforces XSigner verification and rejects unsigned replacement XML. This closes the simple DNS-to-manifest-substitution hypothesis. Separately fetched child resources remain unclassified; no exploit is demonstrated. See `research/41-epix-manifest-signature-gate.md`.


## EPIX child-resource update (2026-12-18)

EPIX child resources include additional XML, images, video, and packages. Their authentication and retail parser paths are not yet classified; do not infer they bypass the signed home-manifest check or imply code execution. See `research/42-epix-child-resource-boundaries.md`.


## EPIX parser trace status (2026-12-18)

Retail 17559 trace landmarks cover the manifest reader and some slot/config handling, but not the child-resource fetch/validation/consumer pipeline. Treat child resources as unclassified—not unsigned or executable. See `research/43-epix-retail-parser-trace-gap.md`.


## EPIX child-resource inventory (2026-12-18)

The reconstructed service models image, WMV, LZP/opaque package, and XML resources. Retail use, integrity checks, and consumer semantics remain unknown. The `.lzp` extension is a classification lead, not evidence of executable content. See `research/44-epix-child-resource-types.md`.


## LZP finding (2026-12-18)

Historical 2011/2012 EPIX layouts identify `.lzp` assets as Lua tile packages. Those layouts are preview/test content, not confirmed current retail 17559 resources. The separate `luaext.xex` runtime is delivered via the protected system-online module pipeline. LZP integrity/loader behavior and retail use remain unknown. See `research/45-lzp-lua-tile-package-lead.md`.


## Current EPIX LZP status (2026-12-18)

Historical 2011/2012 LZP use is confirmed; current post-2024 EPIX layout is described as a home plus two images, with no LZP identified. The 2013 retail archive's asset extensions remain unverified. Current retail LZP delivery is not demonstrated. See `research/46-current-epix-lzp-presence-check.md`.


## LUAXZP trust boundary (2026-12-18)

Historical `.lzp` resources are explicitly `LUAXZP` Lua/XUI packages. Historical Preview Tool research shows unsigned manifest/Lua acceptance depended on staging mode; the retail caller no longer appeared to request the untrusted-signature allowance. Retail 17559 home manifest verification is confirmed. Exact child-package retail validation call site remains unknown; no DNS-only package injection path is demonstrated. See `research/47-luaxzp-signature-and-staging-gate.md`.
