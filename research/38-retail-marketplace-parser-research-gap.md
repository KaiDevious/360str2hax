# 38. Retail Marketplace parser research gap

**Date:** 2026-12-17

## Search result

A targeted search of the public `lizardpeter/x360-decomp` repository and broader GitHub results found:
- A server-side Marketplace purchase-history implementation at `services/live/marketplace.py`.
- Documentation that `Dash.MP.Core` consumes catalog and purchase-history responses through a shared feed/query engine using `feed`, `entry`, `totalItems`, and `numItems`.
- The public Atom response shape for catalog `FindGames`.
- 17559 staging/import-table metadata for `Dash.MP.Core.xex` and `Dash.MP.ContentExplorer.lex`.

It did **not** surface a published function-level decompilation, parser call graph, or parser-specific memory-safety analysis for the retail `Dash.MP.Core.xex`.

## Important distinction

The Python code in `services/live/marketplace.py` is a server-side emulator. It parses incoming purchase-history query form fields and emits an Atom feed. It is not the Xbox's client-side XML parser. Its use of feed field names is evidence about the wire format and observed client behavior, not proof of the retail parser implementation.

Likewise, Omni360's catalog client is an independent implementation that requests and parses the public catalog. It does not establish how the stock dashboard handles the same response.

## Current technical position

- Direct HTTP catalog browsing remains the most plausible DNS-influenceable Marketplace data path.
- The exact retail request behavior for each Marketplace screen is not yet directly observed from this console.
- The retail XML parser's implementation and memory-safety properties remain unknown.
- No parser flaw, memory corruption, or code execution has been demonstrated.

## Next safe research steps

1. Continue looking for retail binary analysis artifacts or documented symbols for `Dash.MP.Core.xex`.
2. Compare a normal Marketplace home screen with a specific title details screen, if the user can test it, noting whether title text, description, and artwork load.
3. Do not substitute malformed XML or redirect the production catalog hostname. First establish the exact retail request and parser boundary.

## Sources

- https://github.com/lizardpeter/x360-decomp/blob/3951c8aba14899d648ce2f7a9c10e864d4d31ab3/services/live/marketplace.py
- https://github.com/lizardpeter/x360-decomp/blob/3951c8aba14899d648ce2f7a9c10e864d4d31ab3/docs/live-service.md
- https://github.com/JustGillin/omni360/blob/1bbed9eeb6f4e2b46c86b17a06f14ea697d9706a/tools/make_catalog_titles.py
- https://github.com/lizardpeter/x360-decomp/blob/3951c8aba14899d648ce2f7a9c10e864d4d31ab3/tools/stage_system_ext_modules.py
