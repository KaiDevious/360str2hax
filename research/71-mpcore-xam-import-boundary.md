# 71 — MP.Core XAM import boundary for XML-download linkage

**Status:** confirmed negative import-table result; no direct MP.Core import linkage to XAM XML-download/XHTTP APIs.  
**Target:** retail Xbox 360 dashboard 17559, `Dash.MP.Core.xex`.  
**Method:** offline inspection of the pinned MP.Core import census and the successful combined research artifact from XAM workflow run `50518675059`. No console traffic was redirected or modified.

## Input identity

MP.Core identity, from report 62:

- Source SHA-256: `b47f40d0e53fdb887b8a289c95e955fd81e2165354453a1becb129ec75829631`
- Decoded SHA-256: `3d94b453651177ed66a7e3a1dc9df1cffb7716c327333552f4583ba6566c4257`
- Image base: `0x9EBF0000`
- Decoded size: 716,800 bytes
- Import census: 312 total imports, including 100 XAM imports.

The inspected workflow artifact is `contentexplorer-import-map-17559`, artifact ID `17321872655`, from run `50518675059`. It contains the MP.Core import census and cross-reference tables alongside the XAM disassembly/callgraph output.

## XAM import-table result

The complete 100-entry XAM import subset in `62-mp-core/mp-core-imports.tsv` contains:

- `NetDll_WSAStartup` — ordinal `0x0001`
- `NetDll_WSACleanup` — ordinal `0x0002`
- Other XAM APIs for profiles, content, notifications, background downloads, certificates, user/session state, and dashboard integration.

It does **not** contain imports for:

- `NetDll_XmlDownloadStart` (`0x0097`)
- `NetDll_XmlDownloadContinue` (`0x0098`)
- `NetDll_XmlDownloadStop` (`0x0099`)
- `NetDll_XmlDownloadGetParseTime` (`0x009A`)
- `NetDll_XmlDownloadGetReceivedDataSize` (`0x009B`)
- XHTTP request/session APIs such as `NetDll_XHttpOpen`, `NetDll_XHttpSetStatusCallback`, `NetDll_XHttpConnect`, `NetDll_XHttpOpenRequest`, `NetDll_XHttpSendRequest`, `NetDll_XHttpReceiveResponse`, `NetDll_XHttpQueryHeaders`, or `NetDll_XHttpReadData`.

This is a real boundary in the static import table: MP.Core does not directly call those XAM exports through ordinary imported thunks.

## How this changes the Report 70 hypothesis

Report 70 proves that XAM provides an XML-download API whose internal implementation uses XHTTP, retains a nested response context, reads response bytes, and advances a response-buffer pointer through a virtual helper.

However, the MP.Core import table does not show a direct imported-thunk route into that API. Therefore, the Report 70 transport chain must **not** be described as the Marketplace transport path.

The absence of direct imports does not prove the two components can never interact. Remaining possibilities include a dashboard wrapper, a dynamically resolved export, a function pointer or shared service, a different Marketplace module, or an MP.Core-owned transport path. None is established by this import census.

## MP.Core networking clues that remain

The MP.Core import table includes `NetDll_WSAStartup` and `NetDll_WSACleanup`, and the MP.Core image contains the strings:

- `/marketplacecatalog/v1/product`
- `/Catalog/Catalog.asmx/Query`
- `FindGames`
- `FindGameOffers`
- `HttpGet`
- `HttpPost`
- `QueryResult`
- `xParseXml`

The `HttpGet`/`HttpPost` strings appear in a method-name/pointer table. The `xParseXml` string is adjacent to a function-pointer value in a table, but the association is not yet a proven call path. These clues justify tracing MP.Core's own internal request and parser helpers rather than assuming it uses XAM XmlDownload.

The current artifact records the following useful cross-reference locations:

- `FindGames`: pointer entries at `0x9EC4AC70` and `0x9EC4ACF0`
- `FindGameOffers`: pointer entries at `0x9EC4AC78` and `0x9EC4ACF8`
- `/Catalog/Catalog.asmx/Query`: pointer entry at `0x9EC4AD74`
- `/marketplacecatalog/v1/product`: pointer entry at `0x9EC4AD7C`
- HTTP method names: pointer-table region `0x9EC4BC44–0x9EC4BCDC`
- `xParseXml`: string pointer entry at `0x9EC4CEE4`, adjacent function-pointer entry at `0x9EC4CEE8` (target `0x9EC19DC0`).

These are data-table relationships, not proof of live endpoint selection or response parsing.

## Updated conclusion

**Confirmed:** the XAM XmlDownload/XHTTP response path exists in retail 17559 XAM. The pinned MP.Core binary does not directly import that API family.

**Not demonstrated:** Marketplace uses XAM XmlDownload, MP.Core calls it dynamically, the catalog response reaches `xParseXml`, a parser flaw exists, or any DNS-only code execution.

## Next static tasks

1. Disassemble MP.Core functions that reference the catalog path and HTTP method table; trace the method-table dispatch and identify the request builder/transport implementation.
2. Trace the MP.Core `NetDll_WSAStartup` caller at `0x9EC24F60` and identify how subsequent socket/network operations are resolved.
3. Resolve the `xParseXml` adjacent function-pointer table entry and trace all indirect callers before assigning parser semantics.
4. Search other dashboard modules for imports/calls to XAM XmlDownload and determine whether Marketplace delegates transport to a separate component.
5. Keep the DNS hostname observation separate from all static API associations. No production endpoint rewrite or malformed response test is justified.

No console test, endpoint rewrite, malformed response, or network injection was performed.
