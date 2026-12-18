# 55 — ContentExplorer 17559 binary identity and import boundary

## Pinned retail module

The 17559 system-online module inventory in `lizardpeter/x360-decomp` pins `Dash.MP.ContentExplorer.lex` as:

- Source SHA-256: `6ef972c81031f2b557bf9510afeaddc42145bc29b9a0eeddefd980ca52d51ea1`
- Decoded image SHA-256: `ffb64d56258c99317a836459b0c4438c408c5ee6c1ceb4e85c1f8c8174b1fa1f`
- Image base: `0x9B100000`
- Image size: `1,343,488` bytes
- Entry point: `0x9B102000`
- PDATA function count: `59`
- Import census: 3 from `dash.xex`, 36 from `xboxkrnl.exe`, no direct `xam.xex` imports in the recorded census.

This is a much smaller function inventory than MP.Core's 1,174 functions.

## Loading and role evidence

The staging script describes ContentExplorer as the recommendation-slots extension and MP.Core as the Marketplace core the hub asks for next. The online extension is staged in the system auxiliary partition's online cache and is checked against the signed system-online manifest's SHA-1 before loading.

Separately, Xenia-derived XAM routing maps `gamesmp:` and `appsmp:` URIs to a `Dash.MP.ContentExplorer.lex` route. Historical/community dashboard templates also use Marketplace URI actions. These sources support investigating ContentExplorer in the Marketplace browsing route, but they are not a retail 17559 call trace.

## Import-boundary interpretation

The recorded ContentExplorer import census contains only three dashboard imports and 36 kernel imports, with no direct XAM imports. That does **not** mean the module has no networking capability: it may call dashboard-exported wrappers, kernel APIs, or indirect services. It does mean we should not claim a direct XAM HTTP/XML API call without finding the specific import thunk and caller.

The public staging script expects a generated import table at:

`analysis/sop_dash_mp_contentexplorer_17559/imports.tsv`

That exact file was not retrievable at the checked public commit, so the individual imported ordinals and thunk addresses could not be verified from the repository artifact.

## Research priority

1. Obtain the generated import table or equivalent disassembly for the pinned ContentExplorer image.
2. Resolve its three `dash.xex` imports to exact dashboard exports and inspect their call paths.
3. Search the 59 functions for strings, HTTP request setup, XML/Atom parsing, response buffers, and calls into MP.Core.
4. Only then decide whether the catalog parser is in ContentExplorer, MP.Core, or another component.

No malformed response injection or production DNS rewrite is justified before identifying the actual retail call path.

## Sources

- https://github.com/lizardpeter/x360-decomp/blob/c215f68a50776f2fdeb081076ccd089677f47e79/tools/stage_system_ext_modules.py
- https://github.com/lizardpeter/x360-decomp/blob/c215f68a50776f2fdeb081076ccd089677f47e79/target.toml
- https://github.com/lizardpeter/x360-decomp/blob/c215f68a50776f2fdeb081076ccd089677f47e79/tools/stage_system_aux_partition.py
- https://github.com/xenios-jp/XeniOS/blob/c60adae7b8ea57c2a545b2e993bf180a48b6d074/src/xenia/kernel/xam/xam_info.cc

## Verdict

**No DNS-only code execution demonstrated.** ContentExplorer is now pinned to a 59-function 17559 image, but its function-level import table and catalog parser path remain unavailable in the checked public artifacts.
