# 53 — MP.Core function-map availability check

## New confirmed binary identity

The pinned 17559 system-online module inventory in `lizardpeter/x360-decomp` identifies the retail Marketplace core as:

- Module: `Dash.MP.Core.xex`
- Source SHA-256: `b47f40d0e53fdb887b8a289c95e955fd81e2165354453a1becb129ec75829631`
- Decoded image SHA-256: `3d94b453651177ed66a7e3a1dc9df1cffb7716c327333552f4583ba6566c4257`
- Image base: `0x9EBF0000`
- Image size: `716,800` bytes
- Entry point: `0x9EC00000`
- PDATA function count: `1,174`
- Imports: 132 from `dash.xex`, 100 from `xam.xex`, 80 from `xboxkrnl.exe`

The staging script says the module is loaded from the system auxiliary partition's online cache after the hub requests it. It is a pinned original and is recompiled in the project's reconstruction. This establishes a much more precise binary target than the previous module-name-only evidence.

## Function-analysis artifact check

The same script expects a generated import table at:

`analysis/sop_dash_mp_core_17559/imports.tsv`

However, that path and likely companion analysis files were not retrievable from the public repository at the pinned commit, and targeted code searches did not surface function-level references for:
- `catalog.xboxlive.com`
- `FindGames`
- Atom/XML parser strings inside MP.Core
- XHTTP response-read call sites inside MP.Core

The script's PDATA count and import census are structural metadata, not a call graph. The 312 imports do not identify which function handles catalog responses or whether any parser has unsafe length/allocation behavior.

## Separate content and core modules

The 17559 asset inventory in `fabegalo/x360-native` also distinguishes Marketplace UI resource packages, including:
- `L.Dash.MP.ContentExplorer.lex.DashUI.xzp`
- `L.Dash.MP.Core.xex.SharedUI.xzp`
- Account-management and signup UI packages

These are UI/resource assets and must not be mistaken for the MP.Core executable or its catalog parser. Their presence helps map the component boundary, not the network parser.

## Catalog evidence remains a lead

Independent implementations still document the catalog FindGames endpoint as plain HTTP and the expected Atom feed shape. The x360-decomp service reconstruction says MP.Core uses the same query engine for catalog and purchase-history answers, with strings such as `feed`, `entry`, `totalItems`, and `numItems`. That is useful protocol evidence, but the Python service is not the retail parser.

No evidence yet proves the user's stock console requested a particular catalog URL in the tested session, and no parser flaw has been identified.

## Next research step

The highest-value missing artifact is a decoded 17559 MP.Core disassembly or function map for the pinned hash above. If no public function map exists, the next practical non-invasive observation is whether an individual Marketplace listing loads its description and artwork on the console. That can establish which UI path is active, but not by itself establish memory corruption.

Do not inject malformed XML or redirect the production catalog hostname. First establish the exact request and parser.

## Sources

- https://github.com/lizardpeter/x360-decomp/blob/c215f68a50776f2fdeb081076ccd089677f47e79/tools/stage_system_ext_modules.py
- https://github.com/lizardpeter/x360-decomp/blob/c215f68a50776f2fdeb081076ccd089677f47e79/target.toml
- https://github.com/lizardpeter/x360-decomp/blob/c215f68a50776f2fdeb081076ccd089677f47e79/docs/live-service.md
- https://github.com/fabegalo/x360-native/blob/39e7ffd001c86d6b8260ed7a6e66d728ae7ab3d9/titles/dash_17559/src/original_assets.h
- https://github.com/fabegalo/x360-native/blob/39e7ffd001c86d6b8260ed7a6e66d728ae7ab3d9/titles/dash_17559/preparation.toml
- https://github.com/JustGillin/omni360/blob/3ab7b1ef497d5400e904d4dfe12e2a2dc30b4b1f/tools/make_catalog_titles.py

## Verdict

**No DNS-only code execution demonstrated.** We now have a pinned 17559 MP.Core binary identity and structural metadata, but not the retail catalog parser call graph or a demonstrated parser flaw. Marketplace remains an open research lead, not an exploit.
