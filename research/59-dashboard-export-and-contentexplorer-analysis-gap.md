# 59 — Dashboard export-table generation and ContentExplorer lookup gap

**Date:** 2026-12-18  
**Target:** Xbox 360 retail dashboard 17559  
**Evidence:** pinned analysis-script inspection and cross-repository 17559 analysis

## New confirmation from the analysis pipeline

The current `lizardpeter/x360-decomp` analysis script contains a generic `ordinal_exports(image, base, xex)` parser. It reads the XEX export directory and returns ordinal-to-address pairs.

However, the generation logic writes `exports.tsv` only when the image being processed is `xam_17559`. For `dash_17559`, it records the dashboard's import rows and generates function/call metadata, but does not write a dashboard export table. The dashboard image bytes are written to a local generated-images directory during the workflow, but the workflow publishes metadata artifacts only and does not commit the image.

Source:
https://github.com/lizardpeter/x360-decomp/blob/main/tools/analyze_decoded.py

The current public dashboard analysis metadata is substantial:
- decoded image SHA-256: `06a8446849184331dc1b513a894c08ad3f160dcec8473f70cdcae9f54b7c86f9`
- image base: `0x92000000`
- image size: 16,941,056 bytes
- PDATA function count: 28,350
- direct call sites: 126,984
- direct-import call sites: 8,170

Yet the metadata still contains no `analysis/dash_17559/exports.tsv`, and the exact decoded image is not published in the repository tree. The latest public tree does include dashboard function and direct-call-edge tables, but those alone cannot resolve an imported dashboard ordinal to its export target address.

## ContentExplorer imports remain distinct

The pinned ContentExplorer import table records three dashboard ordinals:
- `0x2C84` — value slot `0x9B100408`, thunk `0x9B106300`
- `0x2CAE` — value slot `0x9B100404`, thunk `0x9B1062E0`
- `0x2CCF` — value slot `0x9B100400`, thunk `0x9B1062F0`

These are imports *from dash.xex into ContentExplorer*. They are not XAM ordinals and must not be resolved using `xam_17559/exports.tsv`. Similar ordinal values in other modules are not evidence of identical target functions.

Pinned ContentExplorer import table:
https://github.com/lizardpeter/x360-decomp/blob/c215f68a50776f2fdeb081076ccd089677f47e79/analysis/sop_dash_mp_contentexplorer_lex_17559/imports.tsv

## What is still missing

Two independent artifacts are needed:
1. The exact decoded 17559 dashboard image, or a trusted dashboard export table generated from it, to map `0x2C84`, `0x2CAE`, and `0x2CCF` to target addresses.
2. The decoded ContentExplorer image and its function/call-edge inventory, to identify which ContentExplorer functions call the three import thunks.

The public dashboard analysis has a large function/call graph, but the ContentExplorer analysis published at the inspected paths is currently only its import table. The source repository's analysis workflow can produce the missing metadata if run with the correct decoded module inputs, but those outputs are not currently present in the public tree.

## Verdict and next action

The limitation is now precisely identified in the analysis pipeline; it is not simply a missing grep result. The next practical source artifact is the 17559 dashboard export directory or original decoded image, plus a decoded ContentExplorer call graph. Until those are available, we cannot honestly name the three imports or trace their callers.

No Marketplace parser vulnerability, DNS-controlled XML acceptance, or code execution has been established.
