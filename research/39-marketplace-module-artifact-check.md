# 39. Marketplace module artifact check

**Date:** 2026-12-18

## What was checked

A second targeted search of `lizardpeter/x360-decomp` looked for:
- Exact `Dash.MP.Core.xex` references and its 17559 source metadata.
- Candidate function-analysis directories for the Marketplace core and ContentExplorer.
- `FindGames`, Atom, XHTTP, and Marketplace import references.
- The module staging script and its generated-analysis conventions.

## Findings

1. `Dash.MP.Core.xex` is identified as the Marketplace core loaded by the dashboard after the other online extensions. Its pinned original is 729,088 bytes, with SHA-256 `b47f40d0e53fdb887b8a289c95e955fd81e2165354453a1becb129ec75829631`.
2. `Dash.MP.ContentExplorer.lex` is identified separately as recommendation-slot content. It is not the Marketplace core parser by name or role.
3. The staging script documents an import-table generation pipeline for system extension modules, but the obvious candidate import-table paths for MP.Core and ContentExplorer were not present at the paths checked. Searches did not reveal a function-level MP.Core parser analysis.
4. The repository's host-service import census lists XHTTP exports among dashboard imports, but this aggregate record does not establish which Marketplace-core functions call them, or how the catalog response is parsed.
5. Search hits for `FindGames` still lead to the server-side feed reconstruction and independent third-party catalog client, not a retail client parser.

## Interpretation

The repository establishes the module boundary and gives us a pinned retail binary identity, but does not currently provide enough public analysis to trace the retail catalog parser. We should not infer parser bugs from the server emulator, third-party client, or aggregate import census.

## Next research direction

The next useful artifact would be a real decoded-code disassembly or function map for the pinned MP.Core binary, including references to HTTP response reads, Atom/XML token strings, and allocation/length handling. If that analysis is unavailable, the next best evidence is a direct retail request/response observation for a specific Marketplace details screen.

No DNS rewrite, malformed response, or production-host substitution was performed or recommended.

## Sources

- https://github.com/lizardpeter/x360-decomp/blob/c215f68a50776f2fdeb081076ccd089677f47e79/target.toml
- https://github.com/lizardpeter/x360-decomp/blob/c215f68a50776f2fdeb081076ccd089677f47e79/tools/stage_system_ext_modules.py
- https://github.com/lizardpeter/x360-decomp/blob/c215f68a50776f2fdeb081076ccd089677f47e79/records/host_services.tsv
- https://github.com/lizardpeter/x360-decomp/blob/c215f68a50776f2fdeb081076ccd089677f47e79/services/live/marketplace.py
- https://github.com/lizardpeter/x360-decomp/blob/c215f68a50776f2fdeb081076ccd089677f47e79/docs/live-service.md
