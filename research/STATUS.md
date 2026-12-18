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

- EPIX/LUAXZP can historically deliver dashboard Lua/XUI content, but published analysis documents XSigner verification for dashboard Lua scripts.
- The 17559 EPIX home-manifest reader has a documented XSigner signature check.
- XAM system-online extensions are delivered through a signed manifest and module hash checks.
- DNS redirection alone does not defeat HTTPS validation, XSigner/RSA signatures, or Microsoft system-manifest signatures.
- A local research patch can opt into unsigned EPIX home acceptance and calculate a replacement digest; it changes dashboard code and is not a DNS-triggerable switch on stock retail hardware.

## EPIX/LUAXZP generation boundary

- Historical EPIX XML pairs `EcNavToDashApp` with `.lzp` URLs and `LUAXZP` type tags.
- A new public reverse-engineering project maps the `EpixCmd` command table and jump-table dispatcher for **NXE 9199**.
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
- [38 — Retail Marketplace parser research gap](38-retail-marketplace-parser-research-gap.md)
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

## Current verdict

**No DNS-only code-execution path has been demonstrated.** Marketplace plain-HTTP catalog parsing remains an open lead. EPIX home-manifest substitution is blocked by the documented stock signature check; child-resource handling remains unknown. Signed system-online module delivery remains protected. The NXE 9199 command-dispatch findings are not evidence of the 17559 command handler. Keep the investigation evidence-led and separate network redirection from code execution.
