# 58 — ContentExplorer dashboard-import resolution boundary

**Date:** 2026-12-18  
**Target:** retail Xbox 360 dashboard 17559  
**Evidence type:** pinned decoded-image metadata, import table, and analysis-tool source review

## Confirmed ContentExplorer import facts

The pinned 17559 import table for `Dash.MP.ContentExplorer.lex` contains exactly three imports from `dash.xex`:

| Dashboard ordinal | ContentExplorer value slot | Import thunk |
|---|---:|---:|
| `0x2C84` | `0x9B100408` | `0x9B106300` |
| `0x2CAE` | `0x9B100404` | `0x9B1062E0` |
| `0x2CCF` | `0x9B100400` | `0x9B1062F0` |

The other imports are 36 kernel imports. The module has no direct XAM imports in this recorded table.

Pinned import table:
https://github.com/lizardpeter/x360-decomp/blob/c215f68a50776f2fdeb081076ccd089677f47e79/analysis/sop_dash_mp_contentexplorer_lex_17559/imports.tsv

## How the source project resolves imports

The pinned `tools/analyze_decoded.py` contains an `ordinal_exports(image, base, xex)` routine. It reads the XEX export-directory address, parses the export ordinal base/count and address-offset table, and produces an ordinal-to-address mapping. The same script creates function inventories and direct-call edges from decoded PowerPC instructions.

For the dashboard, the repository publishes:
- `analysis/dash_17559/decoded.json`, confirming a verified decoded dashboard image inventory and its metadata;
- `analysis/dash_17559/functions.tsv`, the PDATA function-start/size table;
- `analysis/dash_17559/direct_call_edges.tsv`, the static direct-call graph;
- `analysis/dash_17559/xex.json`, the XEX import metadata.

However, the dashboard's decoded image bytes are not present at the expected tracked path `originals/decoded/dash_17559.image.bin`, and no `analysis/dash_17559/exports.tsv` is published. The analysis script writes an `exports.tsv` for XAM, but only saves the dashboard's own export mapping in memory while resolving dashboard imports of XAM. It does not emit a dashboard export table for other modules.

This means the three ContentExplorer dashboard ordinals cannot be resolved from the currently published metadata alone. The exact decoded dashboard image (or a separately generated dashboard export table) is required to map those ordinals to retail function addresses.

## Cross-checks and non-findings

A targeted GitHub search for the three ordinals found other 17559 online-extension import tables using overlapping dashboard ordinals. This confirms these are ordinary dashboard-export references used across modules, but does not identify their names or targets. Ordinal reuse across modules is expected; do not infer a function name from another module's slot or thunk address.

The ContentExplorer import table itself does not reveal which of its functions call these thunks. The pinned source's generic analysis pipeline could generate that caller information if the decoded ContentExplorer image and its PDATA metadata were available, but those function-level outputs are not published at the checked paths.

## Next required artifact

Obtain one of:
1. the exact decoded 17559 `dash.xex` image matching SHA-256 `06a8446849184331dc1b513a894c08ad3f160dcec8473f70cdcae9f54b7c86f9`, then run the repository's export-table routine to resolve ordinals `0x2C84`, `0x2CAE`, and `0x2CCF`; or
2. a trustworthy export ordinal-to-address table generated from that exact image.

Then inspect the three target functions and their callers, while separately obtaining ContentExplorer decoded bytes/function metadata. Only after that can we tell whether any imported dashboard helper relates to navigation, networking, XML parsing, or another service.

## Verdict

The three ContentExplorer dashboard imports are now pinned precisely, and the source analysis method for resolving them is understood. Their target names/addresses and ContentExplorer call sites remain unresolved because the required decoded image/function artifacts are not published at the inspected paths. No parser flaw or DNS-only execution path has been demonstrated.
