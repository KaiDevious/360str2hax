# 54 — Marketplace route points to ContentExplorer, not directly to MP.Core

## New routing evidence

A Xenia-derived XAM URI-routing table in `xenios-jp/XeniOS` maps the dashboard's `gamesmp:` and `appsmp:` URI schemes to module-specific routes:

- `gamesmp:` → `hub:root:Dash.MP.ContentExplorer.lex:gamesmp:%s`
- `appsmp:` → `hub:root:Dash.MP.ContentExplorer.lex:appsmp:%s`
- `gameslibrary:` and `applibrary:` → the local content-library route

The same source comments that Live templates open `Dash.MP.ContentExplorer.lex`, which Live keeps in the console cache rather than the system files. This helps explain why Marketplace browsing involves a distinct ContentExplorer module.

Historical/community EPIX and Marketplace XML templates independently show actions such as:

`EcNavToURI` → `gamesmp:..._MethodName=FindGames...`

and module provider arguments naming `Dash.MP.ContentExplorer.lex`.

These are useful cross-checks for the route's intended role, but community manifests are not proof of the exact current stock 17559 home manifest. The Xenia routing table is emulator implementation/reference code, not a retail binary trace.

## Revised module investigation map

The earlier focus on `Dash.MP.Core.xex` was too narrow if interpreted as the sole Marketplace listing parser. The evidence now separates at least three components:

1. **Dashboard URI routing:** resolves `gamesmp:` into a ContentExplorer route.
2. **Dash.MP.ContentExplorer.lex:** handles the Marketplace browsing/slot scene route; 17559 module identity and PDATA count are documented separately in the decomp project.
3. **Dash.MP.Core.xex:** a distinct Marketplace core extension loaded by the dashboard; its exact responsibilities and relation to catalog requests still need function-level proof.

The catalog protocol's `FindGames` endpoint is documented by independent clients, and community templates pass `_MethodName=FindGames` to the ContentExplorer route. This makes **ContentExplorer.lex** at least as important as MP.Core for the next parser-tracing pass. Do not assume the network parser lives in MP.Core just because of its name.

## What this does and does not prove

It strengthens the component map and corrects the investigation target. It does not establish:
- which exact 17559 function sends the catalog request;
- whether ContentExplorer or MP.Core owns Atom/XML parsing;
- the actual response-buffer handling or memory-safety properties;
- that the user's retail console makes the request in the current session;
- any exploitable flaw or DNS-only code execution.

## Next research step

Prioritize the 17559 `Dash.MP.ContentExplorer.lex` binary alongside `Dash.MP.Core.xex`: locate its pinned binary identity, PDATA/function map, imports, and any disassembly/string cross-references to FindGames, Atom/XML, XHTTP, or XML download APIs. Then trace the call relationship between the two modules if artifacts permit.

No malformed response injection or production DNS rewrite is warranted before that call path is known.

## Sources

- https://github.com/xenios-jp/XeniOS/blob/c60adae7b8ea57c2a545b2e993bf180a48b6d074/src/xenia/kernel/xam/xam_info.cc
- https://github.com/konroi/XboxArchive/blob/9940956efedd699cf54377940563e56593ee5937/dashboard/exl-GamesMarketplace.xml
- https://github.com/silent06/xbLive-Content/blob/204a2e03b764ee370d8ba66540f44ded6702b710/xmls/exl-GamesMarketplace.xml
- https://github.com/lizardpeter/x360-decomp/blob/c215f68a50776f2fdeb081076ccd089677f47e79/tools/stage_system_ext_modules.py
- https://github.com/lizardpeter/x360-decomp/blob/c215f68a50776f2fdeb081076ccd089677f47e79/docs/live-service.md

## Verdict

**No DNS-only code execution demonstrated.** The most useful new result is a better component map: Marketplace URI browsing routes through `Dash.MP.ContentExplorer.lex`, so its 17559 binary and parser path must be investigated alongside MP.Core.
