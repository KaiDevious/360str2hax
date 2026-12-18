# Current research status

**Last consolidated:** 2026-12-18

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
- No public function-level retail parser map or parser-specific memory-safety analysis was found in targeted searches.
- Next useful evidence: exact stock-console request/response observation or a retail MP.Core function map. Do not inject malformed XML or redirect production endpoints.

## Confirmed network paths with trust boundaries

- EPIX/LUAXZP can historically deliver dashboard Lua/XUI content, but retail signature checks are documented.
- XAM can download system-online extensions, but the system-online manifest and module trust checks are documented.
- DNS redirection alone does not defeat HTTPS validation, XSigner/RSA signatures, or Microsoft system-manifest signatures.
- A new local research patch documents how an opt-in modified dashboard can set EPIX unsigned-content flags and compute a replacement digest. This is a local code patch in the research environment, not a DNS-triggerable switch on stock retail hardware.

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

## Marketplace and dashboard content findings

- [35 — Marketplace HTTP transport](35-marketplace-http-transport.md)
- [36 — Marketplace module boundary](36-marketplace-module-boundary.md)
- [37 — Marketplace two network paths](37-marketplace-two-network-paths.md)
- [38 — Retail Marketplace parser research gap](38-retail-marketplace-parser-research-gap.md)
- [39 — Marketplace module artifact check](39-marketplace-module-artifact-check.md)
- [40 — Bing/Search channel path](40-bing-search-channel-path.md)

Marketplace catalog FindGames is documented as a direct plain-HTTP request to `catalog.xboxlive.com` returning Atom XML. Purchase history is a separate POST through secure gateway service port 9. This remains the strongest DNS-relevant data-parser lead, but the retail parser's full call graph and memory safety are unknown.

## EPIX findings

- [49 — Concrete LUAXZP child-package URLs](49-luaxzp-child-package-url-evidence.md)

Archived EPIX manifests contain explicit `LUAXZP` child-package URLs. One historical example uses plain HTTP on `compass.xboxlive.com`; other examples use HTTPS on `compass-ssl.xbox.com`. This establishes a concrete historical child-resource format/URL lead, but not a current stock 17559 request or an unsigned-package acceptance path. Package signature/hash validation remains unknown.

- [41 — EPIX manifest signature gate](41-epix-manifest-signature-gate.md)
- [42 — EPIX child-resource boundaries](42-epix-child-resource-boundaries.md)
- [43 — Retail EPIX parser trace gap](43-epix-retail-parser-trace-gap.md)
- [44 — EPIX child-resource type inventory](44-epix-child-resource-types.md)
- [45 — LZP Lua tile package lead](45-lzp-lua-tile-package-lead.md)
- [46 — Current EPIX LZP presence check](46-current-epix-lzp-presence-check.md)
- [47 — LUAXZP signature and staging gate](47-luaxzp-signature-and-staging-gate.md)
- [48 — Unsigned EPIX override is a local patch](48-unsigned-epix-override-is-local.md)

The 17559 EPIX home manifest reader checks XSigner signatures. Historical LUAXZP packages existed in preview/test layouts, but current retail use and child-package validation remain untraced. The new source file `enhanced/metro_unsigned_epix.hpp` adds an opt-in local patch that enables unsigned EPIX home acceptance and calculates a digest for modified content. This is useful for controlled research in a modified environment only; it does not change the stock retail verdict.

## Current verdict

**No DNS-only code-execution path has been demonstrated.** Marketplace plain-HTTP catalog parsing remains an open lead. EPIX home-manifest substitution is blocked by the documented stock signature check; child-resource handling remains unknown. Signed system-online module delivery remains protected. Keep the investigation evidence-led and separate network redirection from code execution.


## Latest EPIX/LUAXZP finding (report 50)

- Historical XML explicitly pairs `EcNavToDashApp` with a child `.lzp` URL and `LUAXZP` type tag.
- A plain-HTTP Compass URL appears in the archived manifest, but it is historical evidence only.
- Retail 17559 command dispatch, package download path, and child-package signature/integrity checks remain untraced.
- `luaext.xex` itself is a separate signed system-online extension; DNS cannot simply replace it with arbitrary code.
- No DNS-only unsigned Lua execution or code execution demonstrated.

Next: trace the retail command dispatcher and package-validation chain, then establish whether current signed 17559 content references such a package.


## LUAXZP signature finding (report 51)

- Published dashboard reverse-engineering explicitly documents XSigner verification for dashboard Lua scripts.
- Unsigned acceptance in staging/dev mode requires a caller-supplied allow-untrusted flag; staging mode alone is not a blanket bypass.
- The author reports the relevant dashboard path no longer appeared to pass that flag.
- Exact retail 17559 LUAXZP loader and validation call site remain untraced.
- DNS-only unsigned Lua execution remains unproven.
