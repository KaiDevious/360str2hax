# 56 — ContentExplorer imports: exact 17559 thunk table

## Correction to report 55

The generated import table was initially missed because the directory is named `sop_dash_mp_contentexplorer_lex_17559`, not `sop_dash_mp_contentexplorer_17559`.

The table is present at the pinned `lizardpeter/x360-decomp` commit:

https://github.com/lizardpeter/x360-decomp/blob/c215f68a50776f2fdeb081076ccd089677f47e79/analysis/sop_dash_mp_contentexplorer_lex_17559/imports.tsv

## Three dashboard imports

The 17559 ContentExplorer image imports exactly these dashboard ordinals:

| Ordinal | Value slot | Import thunk |
|---|---:|---:|
| `0x2C84` | `0x9B100408` | `0x9B106300` |
| `0x2CAE` | `0x9B100404` | `0x9B1062E0` |
| `0x2CCF` | `0x9B100400` | `0x9B1062F0` |

The remaining 36 imports are from `xboxkrnl.exe`. The table contains no direct `xam.xex` imports.

The table is import metadata, not symbol names: the three dashboard ordinal values still need to be resolved to their export targets and callers. The pinned dashboard export mapping is not directly listed as a ready-made `analysis/dash_17559/exports.tsv` file in the checked tree. The source's export-analysis code computes ordinal-to-address mappings from the decoded image.

## What this establishes

- The exact 17559 ContentExplorer import thunk addresses are known.
- ContentExplorer does not directly import XAM exports in this recorded import table.
- It may still access network functionality through dashboard exports or kernel imports; absence of direct XAM imports is not evidence that it cannot use networking.
- No retail catalog parser call graph is established yet.

## Next research step

Resolve dashboard ordinals `0x2C84`, `0x2CAE`, and `0x2CCF` to their export target addresses using the pinned dashboard image's export table, then inspect cross-references to the three ContentExplorer thunk addresses. This will reveal whether these imports are generic UI helpers, service wrappers, or something more relevant to Marketplace navigation.

Do not infer an exploit primitive from the presence of imports alone.

## Verdict

**No DNS-only code execution demonstrated.** We now have the exact three dashboard import ordinals and thunk addresses for the 17559 ContentExplorer module, but not their resolved target names or the code paths that use them.
