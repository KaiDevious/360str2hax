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

Function `0x81777AF8` (PDATA size 88) constructs `0x81600B1C` as the object's first word, consistent with installing a vtable pointer. It also stores caller-supplied values at object offsets `+0x42C`, `+0x430`, and `+0x434`, and initializes fields at `+0x428`, `+0x438`, `+0x8FC`, and `+0x900`.

Function `0x81778658` initializes a distinct object with vtable pointer `0x81600B78`, stores values at offsets `+4`, `+0x10`, and `+0x14`, and initializes fields at `+8` and `+0xC`.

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

## Vtable address correction — previous extraction invalid

A manual re-check of the PowerPC address construction in the two initializers exposed an arithmetic error in the earlier report and scanner.

Both routines use `lis r10, -0x7ea0`, followed by `addi` with the low offset:

- `0x81777B28` uses `addi r10, r10, 0x0B1C`, so the constructed address is **`0x81600B1C`**.
- `0x81778668` uses `addi r10, r10, 0x0B78`, so the constructed address is **`0x81600B78`**.

The prior extraction scanned `0x815F0B1C` and `0x815F0B78`, each 0x10000 below the actual constructed address. The apparent small export-ordinal values at the first wrong location and the ASCII-like words at the second wrong location are therefore **not valid evidence about these object's vtables**. All previous slot interpretations based on those wrong locations are withdrawn.

The scanner was corrected in commit `593139e3a02adfffc018b5a343473f9584243e85` to extract `0x81600B1C` and `0x81600B78`. The new workflow artifact has not yet been retrieved and inspected. Until that output is checked, the actual table contents and any export-ordinal matches are unknown.

Commit:
https://github.com/KaiDevious/360str2hax/commit/593139e3a02adfffc018b5a343473f9584243e85

## Related XHTTP findings

The XAM HTTP wrapper analysis identifies:

- `NetDll_XHttpOpenRequestUsingMemory` export at `0x8176BD28`
- Dashboard import wrapper at `0x92247B60`
- Two direct dashboard callers at `0x92436F28` and `0x9288C670`
- Wrapper dispatch into `0x9293AFEC`

The request builder `0x8176F8D0` builds request strings in a bounded internal buffer with a stated cap of `0x8100` bytes and length/capacity checks observed in the current static trace. No overflow has been confirmed.

The response-body path is now traced through the XHTTP callback and `XmlDownloadContinue` API. See [Report 70](70-xam-xml-http-callback-dataflow.md) for the full static chain from `XmlDownloadStart` to XHTTP `READ_COMPLETE`, callback context, `XHttpReadData`, and the continuation state machine. This establishes response delivery for the XAM XML-download API, but not a link to Marketplace or MP.Core.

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

The work has established a static XML-download/XHTTP request setup chain and two candidate object-vtable addresses computed from PPC instructions. The first extraction used addresses 0x10000 too low and is invalid; the scanner now targets the corrected addresses, but the new output is pending. Virtual dispatch, object reachability, response-body delivery to the object, parser acceptance, and any memory-safety flaw remain unproven.

**No DNS-only exploit or code execution has been demonstrated.** No console test, production endpoint rewrite, malformed response, or network injection is justified by the current evidence.


## Corrected vtable artifact results (run 50517335957)

The corrected scanner successfully generated and uploaded its artifact (artifact ID `17321576919`; run page: https://github.com/KaiDevious/360str2hax/actions/runs/50517335957). The overall job ended in failure only at the final report-commit step because a concurrent workflow push made the Git push non-fast-forward. The analysis step and artifact upload completed successfully. The artifact is therefore usable evidence even though the workflow conclusion is not green.

### Vtable at 0x81600B1C

The corrected table contains absolute XAM code pointers, not the ordinal-like words previously observed at the wrong address:

| Slot | Target | PDATA size / note |
|---:|---:|---|
| 0 | `0x81777C78` | 596 bytes |
| 1 | `0x81777ED0` | 308 bytes |
| 2 | `0x81778008` | 348 bytes |
| 3 | `0x81964638` | short zero-return stub; no PDATA record |
| 4 | `0x81777AA0` | adjustor/virtual thunk |
| 5 | `0x81964638` | same short stub |
| 6 | `0x81778168` | 88 bytes |
| 7 | `0x81778210` | 224 bytes |
| 8 | `0x81777ED0` | repeated target |
| 9 | `0x81778008` | repeated target |
| 10 | `0x81964638` | same short stub |
| 11 | `0x81777AA0` | repeated thunk |
| 12 | `0x81964638` | same short stub |
| 13 | `0x817781C0` | 76 bytes |
| 14 | `0x81778488` | adjustor thunk into `0x81778490` |
| 15 | `0x81778570` | 232 bytes |

The first three methods and slots 7/15 are particularly relevant to the response-data path:

- `0x81777C78` reads a caller-provided span using `r4`/`r5`, tracks an object counter at `+0x8FC`, scans backward for a colon byte (`0x3A`), and uses per-entry state around `+0x43C). This is consistent with structured/chunk processing, but its exact semantic role remains unconfirmed.
- `0x81777ED0` checks object state and per-entry fields, then compares a requested length with the available range derived from `+0x438` and `+0x434`.
- `0x81778008` also scans the supplied span for a colon byte, updates the object counter, and can dispatch through the object's first virtual method.
- `0x81778210` manages a buffer at `+0x904), records its length at `+0x908), allocates/replaces storage, and copies data into it.
- `0x81778570` uses `0x81777A48` to consume/copy a range from the associated object buffer, updates an offset at `+0x4C`, and checks it against a stored length at `+0x14`.
- `0x81778168` installs `0x81600B1C` and performs object/base initialization. `0x817781C0` calls `0x81777C28` and performs conditional cleanup. `0x81778488` is a thunk adjusting the object pointer by `-0x904` before entering `0x81778490`.

These methods materially narrow the object toward a structured response/download buffering and consumption role. They do not yet prove that the bytes are the Marketplace catalog response, that a specific XML parser accepts them, or that a virtual method is reachable from the live network completion path.

### Secondary table at 0x81600B78

The first two words are code pointers:

- Slot 0: `0x81778D68` (76-byte PDATA function), which calls `0x81778718` and conditionally frees the object.
- Slot 1: `0x81778700`, a short helper that advances the pointer stored at `*r5` by `r4`.

Slots 2–5 are zero. Later words decode as ASCII path-like data, including `\\Device\\CdRom0` and a following default-file path fragment. Therefore this region appears to contain a short two-entry interface followed by adjacent string data; do not treat all 16 words as vtable slots.

### Remaining gap

The scanner now has the correct addresses, but its current vtable-method windows are limited for some targets. Commit `e4b64a8391bb55f455d6cd43acaa3afe00648e4d` changes the output to include the complete PDATA body for each target where a boundary exists. That run is pending. A separate scan for virtual call sites and object reachability is still required.


## Full-method artifact verification (run 50517496891)

The expanded scanner run completed the analysis and uploaded artifact `17320854780` (run: https://github.com/KaiDevious/360str2hax/actions/runs/50517496891). As with the preceding run, the workflow's final report-commit step failed because another workflow pushed to `main` concurrently; the disassembly and artifact upload steps succeeded.

The artifact confirms complete PDATA disassembly was captured for the main vtable targets:

| Target | PDATA bytes | Instructions |
|---|---:|---:|
| `0x81777C78` | 596 | 149 |
| `0x81777ED0` | 308 | 77 |
| `0x81778008` | 348 | 87 |
| `0x81778168` | 88 | 22 |
| `0x81778210` | 224 | 56 |
| `0x817781C0` | 76 | 19 |
| `0x81778570` | 232 | 58 |
| `0x81778D68` | 76 | 19 |

This verifies that the scanner's full-PDATA expansion worked. It does not add a virtual-call-site trace: the vtable's runtime callers, owning object reachability, and linkage to the Marketplace catalog request are still unresolved.

The strongest static interpretation remains that the `0x81600B1C` object methods process spans and manage an internal buffer/offset structure. The exact data format and whether those bytes are network response content remain unknown.


## Follow-up: XML-download HTTP callback and continuation traced

Report 70 establishes that the XAM XML-download API explicitly registers callback `0x817786A8`, passes the nested response object as XHTTP request context, and reads response data through `NetDll_XHttpReadData`. `NetDll_XmlDownloadContinue` forwards to `0x817784E0`, which calls the 692-byte state machine at `0x81778A48`. That state machine calls XHTTP receive, header-query, and read operations, tracks received/remaining byte counts, and checks a stored capacity boundary.

This resolves the earlier uncertainty about whether XAM's XML-download API has a response-data path: it does. It does **not** prove that Marketplace catalog traffic uses this API or that the MP.Core `xParseXml` path consumes the same bytes.

See [70 — XAM XML download HTTP callback and continuation data flow](70-xam-xml-http-callback-dataflow.md).
