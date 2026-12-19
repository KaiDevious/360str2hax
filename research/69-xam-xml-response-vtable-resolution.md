# 69 — Retail 17559 XAM XML response vtable resolution

**Status:** static lead; corrected scanner committed, regenerated output pending.  
**Target:** retail Xbox 360 XAM from system update 17559.  
**Scope:** offline static analysis only. No console traffic was redirected or modified.

## Inputs and identity

The XAM analysis uses the pinned retail 17559 system update input:

- PIRS SHA-256: `8119312192ad3ac41345336c6302a97bc471af2ab6689f04ffe92e9e07bc7c45`
- Extracted `$flash_xam.xex` SHA-256: `78b3dbd8ae866f4258f5444205486ea9f8451afaa30f469c875dcf345f828467`
- Decoded XAM SHA-256: `f9e44cd6f4b04875ddc5a3b8fd519785ba2b0488b1c4622f818b740ba4064313`
- Image base: `0x815F0000`
- PDATA function count: 13,799

## XML object construction

Function `0x81777AF8` (PDATA size 88) writes `0x815F0B1C` as the object's first word, consistent with installing a vtable pointer. It also stores caller-supplied values at object offsets `+0x42C`, `+0x430`, and `+0x434`, and initializes fields at `+0x428`, `+0x438`, `+0x8FC`, and `+0x900`.

Function `0x81778658` initializes a distinct object with vtable pointer `0x815F0B78`, stores values at offsets `+4`, `+0x10`, and `+0x14`, and initializes fields at `+8` and `+0xC`.

These observations establish two XML-related object vtable addresses in static XAM data. They do **not** establish the semantic role of every slot or prove that a particular slot is a network callback.

## XML transfer path

Function `0x81778768` (PDATA size 464) sets up an XML download transfer and calls the following XHTTP helpers:

- `0x8176BEF8` — session/handle validation path
- `0x8176BC90` — request creation
- `0x8176BCD8` — request configuration
- `0x8176BCC0` — additional request/response setup
- `0x8176C138` — receive/callback setup
- `0x8176BE10` — response metadata query (query index `0x59`)
- `0x8176BD80` — request send

It stores request/transfer handles in object fields `+0x18`, `+0x1C`, and `+0x20`, with cleanup paths on failure. This is evidence of an XML-download-to-XHTTP request setup chain. It is not yet proof that the object vtable receives the HTTP response body or that the body reaches a particular parser.

## Vtable contents and ordinal interpretation

The first table begins at `0x815F0B1C`. The previously extracted first 16 words include:

| Slot | Stored word |
|---:|---:|
| 0 | `0x0000016C` |
| 1 | `0x00000119` |
| 2 | `0x0000034D` |
| 3 | `0x00000355` |
| 4 | `0x00000353` |
| 5 | `0x00000350` |
| 6 | `0x00000357` |
| 7 | `0x00000351` |
| 8 | `0x00000000` |
| 9 | `0x00000000` |
| 10 | `0xA192AA5D` |
| 11 | `0x00000000` |
| 12 | `0x02000000` |
| 13 | `0x62000000` |
| 14 | `0xC0380600` |
| 15 | `0xC0380600` |

Several small values match keys in the XAM export-ordinal map. In particular, the previously mapped values `0x034D`, `0x0355`, `0x0353`, `0x0350`, `0x0357`, and `0x0351` resolve to XAM export addresses. The small stored words must not be disassembled as code addresses.

**Important scanner correction:** the earlier script compared vtable words against the export map but generated disassembly windows from the original word. Commit `67aeccef39c33266c99ebaaeb6667ce69f995a8b` changes this: matching entries now carry the resolved export address, its PDATA function boundary (when available), and disassembly from that resolved address. It also extracts the second vtable at `0x815F0B78`.

The commit is visible at:
https://github.com/KaiDevious/360str2hax/commit/67aeccef39c33266c99ebaaeb6667ce69f995a8b

At the time this report was written, the workflow run for that commit had not yet appeared in the GitHub commit-run lookup. Therefore the new report artifact and resolved disassemblies are **pending verification**. Do not treat the anticipated output as a completed result.

## Related XHTTP findings

The XAM HTTP wrapper analysis identifies:

- `NetDll_XHttpOpenRequestUsingMemory` export at `0x8176BD28`
- Dashboard import wrapper at `0x92247B60`
- Two direct dashboard callers at `0x92436F28` and `0x9288C670`
- Wrapper dispatch into `0x9293AFEC`

The request builder `0x8176F8D0` builds request strings in a bounded internal buffer with a stated cap of `0x8100` bytes and length/capacity checks observed in the current static trace. No overflow has been confirmed.

The response-body helper path includes `0x817726A8`, which uses buffered and stream-transfer paths. Existing notes describe bounds/copy checks in the inspected paths, but a full end-to-end audit of every asynchronous callback and stream-buffer state transition remains incomplete.

## Related MP.Core findings

Pinned `Dash.MP.Core.xex` static analysis established:

- Source SHA-256: `b47f40d0e53fdb887b8a289c95e955fd81e2165354453a1becb129ec75829631`
- Decoded SHA-256: `3d94b453651177ed66a7e3a1dc9df1cffb7716c327333552f4583ba6566c4257`
- Image base: `0x9EBF0000`; decoded size: 716,800 bytes; entry: `0x9EC00000`
- 1,174 PDATA functions; 312 imports; 2,549 direct imported-thunk call sites; 395 static strings

Report 63 string cross-references include pointer-table entries for `FindGames`, `FindGameOffers`, `/Catalog/Catalog.asmx/Query`, `/marketplacecatalog/v1/product`, `HttpGet`, `HttpPost`, `QueryResult`, and `xParseXml`. The `xParseXml` string is adjacent to a function pointer `0x9EC19DC0` in a table; adjacency is a lead, not proof of a live HTTP response parser.

Functions `0x9EC0A6F0` and `0x9EC0A880` use the literal `GetResponse` through generic named-property lookup helpers. Current evidence suggests generic object/property access rather than a direct HTTP response-body parser.

The MP.Core helper functions inspected so far (`0x9EC19DC0`, `0x9EC19D28`, `0x9EC1A7A0`, `0x9EC1C528`, and related helpers) construct or process structured objects, but none has been proven to consume attacker-controlled Marketplace response bytes.

## DNS resolver path still open

XAM `NetDll_XNetDnsLookup` is at `0x81741150`. It loads a global pointer from `0x81AC7C04` and branches through `0x81756F00` / `0x81759E70`. This implementation has not yet been fully traced.

This DNS resolver path is separate from the Marketplace HTTP/XML response path. Even if a DNS name can be redirected, code execution would still require a separately demonstrated vulnerable network consumer.

## Next static tasks

1. Run and inspect the corrected workflow artifact for commit `67aeccef`.
2. Resolve both vtables' ordinal matches to exact XAM export functions and inspect their PDATA bodies.
3. Find virtual call sites and establish whether either object's methods receive response bytes, completion status, or parser output.
4. Trace `NetDll_XNetDnsLookup` through its global dispatch pointer and resolver helpers.
5. Continue end-to-end response-body tracing through asynchronous XHTTP and XML transfer paths.
6. Keep the Marketplace client parser trace separate from the XAM XML download implementation; do not assume they are the same path.

## Evidence conclusion

The work has established a static XML-download/XHTTP request setup chain and two XML-related object vtable locations. The vtable export-ordinal resolution is a useful lead, and the scanner has been corrected to inspect the resolved functions. However, virtual dispatch, object reachability, response-body delivery to the object, parser acceptance, and any memory-safety flaw remain unproven.

**No DNS-only exploit or code execution has been demonstrated.** No console test, production endpoint rewrite, malformed response, or network injection is justified by the current evidence.
