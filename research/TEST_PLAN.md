# Test plan

## Phase 1 — DNS connectivity (completed)

- [x] Create a NextDNS profile and save its Linked IP.
- [x] Configure the profile's IPv4 DNS addresses on the Xbox 360 Slim.
- [x] Run the console's network / Xbox Live connection test successfully (user-reported).

**Result:** ordinary DNS-backed console connectivity works through the selected NextDNS profile. This is not evidence of DNS rewriting, an exploit trigger, or code execution.

## Phase 2 — DNS behavior

- [x] Add a harmless rewrite for `dns-test.example.com` to `192.0.2.123` and verify its answer.
- [x] Add a second harmless rewrite for `dns-check.example.com` to `192.0.2.200` and verify its answer.
- [x] Query an unrelated public hostname to check ordinary DNS resolution.

**Verified results (2026-12-16):**
- `dns-test.example.com` returned `Status: 0` and A record `192.0.2.123` (TTL 300).
- `dns-check.example.com` returned `Status: 0` and A record `192.0.2.200` (TTL 300).
- `example.com` returned `Status: 0` and two A records: `104.20.23.154` and `172.66.147.243` (TTL 149).

**Conclusion:** both configured rewrites return their expected answers, and an unrelated public name also resolves successfully through the profile-specific NextDNS JSON endpoint. This validates the profile's tested rewrite and ordinary lookup behavior. It does not prove the Xbox 360 requested either test hostname, that any Xbox service is redirected, or that an exploit trigger or code execution exists.

## Phase 3 — Console network observations

- [ ] Record the Xbox network configuration before further testing.
- [ ] Change only the DNS setting for a controlled observation.
- [x] Run ordinary, user-initiated dashboard/network connection testing and capture a batch of DNS log entries (2026-12-16).
- [ ] Confirm the logged requests are attributable to the Xbox 360 rather than another device sharing the public IP.
- [ ] Record whether the console resolves either harmless test hostname.
- [ ] Restore the original DNS setting after testing if needed.

**Observed log batch (2026-12-16, user-provided):** NextDNS showed requests for `notice.xbox.com`, `xetgs.xboxlive.com`, `xeas.xboxlive.com`, `xexds.xboxlive.com`, `www.msftncsi.com`, `settings.xboxlive.com`, `download-ssl.xbox.com`, `download-ssl.xboxlive.com`, `cms-assets.xboxservices.com`, `manifest.xboxlive.com`, `eplists.xboxlive.com`, `roamingprofile.xboxlive.com`, and `login.live.com`. Entries displayed public IP `47.25.153.221`. User reported the Xbox Series X was powered off during this observation, making the Xbox 360 the likely source, although a shared public IP alone cannot identify an individual device. The user also confirmed that `xetgs.xboxlive.com`, `xeas.xboxlive.com`, `xexds.xboxlive.com`, `settings.xboxlive.com`, and `manifest.xboxlive.com` appear in NextDNS Analytics. Neither test hostname appeared in the supplied log batch.

## Phase 4 — Candidate validation

- [ ] Identify a documented network-facing component.
- [ ] Verify exact dashboard applicability (target dashboard: 17559).
- [ ] Establish a safe, non-destructive reproduction plan before attempting any trigger.

No test in this plan currently demonstrates code execution.


## Phase 5 — Marketplace observation (2026-12-17)

- [x] Open Marketplace on the target Xbox 360.
- [x] Confirm whether the Marketplace UI loads.

**User-reported result:** Marketplace opens and loads normally.

**Limit:** This does not yet establish that individual listing descriptions, cover images, recommendations, or purchase-history data all load. It also does not identify the exact request or parser. The next safe observation is to open an individual game listing and note whether its description and artwork appear. Do not use malformed responses or arbitrary DNS rewrites as a first test.


## Phase 6 — Individual Marketplace listing (pending)

- [ ] Open an individual game listing from Marketplace.
- [ ] Note whether title/description text appears.
- [ ] Note whether cover art appears.

This is a normal UI observation only. Do not inject malformed XML, substitute artwork, or rewrite the production catalog hostname.


## Phase 7 — Marketplace module trust boundary (research-only, 2026-12-17)

- [x] Identify the 17559 Marketplace core and recommendation extension names.
- [x] Check available module-analysis artifacts and distinguish import tables from full parser decompilation.
- [x] Trace the documented system-online extension delivery checks.

**Finding:** `Dash.MP.Core.xex` is the Marketplace core; `Dash.MP.ContentExplorer.lex` handles recommendation slots. The inspected analysis pipeline records import tables/function counts but does not prove a complete retail XML parser decompilation. Missing system-online extensions are downloaded by SHA-1 under a signed system-online manifest, so DNS-only substitution of executable modules is blocked by the documented trust chain.

**Next:** continue investigating the Marketplace catalog response parser/data path. No malformed feed or production hostname rewrite should be attempted until the exact retail request and parser boundary are established.

## Phase 8 — MP.Core static import/string census (completed 2026-12-18; parser trace pending)

- [x] Fetch and verify the pinned retail 17559 Dash.MP.Core.xex source and decoded image.
- [x] Generate the 1,174-function PDATA list, import table, direct imported-thunk call list, and static string inventory.
- [x] Record the generated report and TSV tables in research/62-mp-core/.
- [ ] Cross-reference Marketplace/catalog/HTTP strings into PPC functions and pointer tables.
- [ ] Trace request construction, transport wrapper, response-reading buffers, length/bounds checks, allocation, and parser calls.

**Result:** report 62 confirms the pinned binary contains Marketplace catalog/HTTP-related strings, including /marketplacecatalog/v1/product, /Catalog/Catalog.asmx/Query, FindGames, HttpGet, and HttpPost. The import census found 2,549 direct imported-thunk call sites but no named HTTP/XML parser import. The 11 calls labeled “network-related” by a broad keyword filter include background-download/content APIs; only NetDll_WSAStartup is an obvious socket-init import. This pass does not prove which endpoint is used, that response bytes are received from the DNS-observed host, or how XML is parsed.

**Safety:** no console request or response was modified. Do not redirect the production Marketplace hostname or send malformed responses. Continue with offline cross-reference and disassembly first.

## Phase 9 — Marketplace hostname dependency observation (2026-12-19)

- [x] Observe Marketplace behavior while the candidate hostname is temporarily denied in NextDNS.
- [x] Restore normal resolution by removing the denylist entry.
- [x] Confirm the user-visible behavior after restoring the hostname.

**User-reported result:** denying `marketplace-xb.xboxlive.com` prevented clicking/opening games in Marketplace. The deny rule was removed. The user identified this hostname as the current Marketplace catalog host/replacement for the older `catalog` hostname.

**What this establishes:** the hostname is functionally relevant to the tested Marketplace game-selection flow. Together with the earlier fresh NextDNS lookup observed when opening a listing, this strengthens the DNS-dependency evidence.

**What it does not establish:** the exact HTTP method/path, response format received by the console, which retail module consumes the response, whether the response is parsed by the candidate XML code, or any parser flaw/code execution. A DNS query/deny effect is not proof of attacker-controlled response delivery.

**Safety:** the deny rule was removed. Do not redirect this production hostname or inject malformed content. Continue static tracing until the request, response, and parser boundary are established.


## Phase 10 — MP.Core versus XAM XML-download import boundary (static, 2026-12-21)

- [x] Inspect all 100 XAM imports in the pinned MP.Core import table.
- [x] Check for XAM XmlDownload ordinals `0x0097–0x009B`.
- [x] Check for the XHTTP APIs used by the Report 70 XAM response path.
- [ ] Trace MP.Core's internal HTTP method table and catalog request builder.
- [ ] Trace the `NetDll_WSAStartup` caller at `0x9EC24F60`.
- [ ] Resolve the `xParseXml` table association and its callers.

**Result:** MP.Core imports `NetDll_WSAStartup` and `NetDll_WSACleanup`, but no XAM XmlDownload or XHTTP APIs. This rules out a direct ordinary imported-thunk call from MP.Core to the Report 70 API family. It does not rule out dynamic resolution, wrappers, shared services, or another module. Report 70 must not be treated as proof of Marketplace transport.

**Safety:** offline static analysis only. No DNS change, production endpoint rewrite, malformed response, or console test was performed. See [Report 71](71-mpcore-xam-import-boundary.md).
