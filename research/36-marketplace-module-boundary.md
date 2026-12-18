# 36. 17559 Marketplace module boundary and update pipeline

**Date:** 2026-12-17

## Exact retail modules identified

The 17559 system-online manifest/module staging data in `lizardpeter/x360-decomp` identifies:

| Module | Role documented by project | Original size | SHA-256 |
|---|---|---:|---|
| `Dash.MP.Core.xex` | Marketplace core | 729,088 bytes | `b47f40d0e53fdb887b8a289c95e955fd81e2165354453a1becb129ec75829631` |
| `Dash.MP.ContentExplorer.lex` | Recommendation slots | 1,347,584 bytes | `6ef972c81031f2b557bf9510afeaddc42145bc29b9a0eeddefd980ca52d51ea1` |

The project also lists 1,174 PDATA functions for MP.Core and 59 for ContentExplorer, and commits import tables for the system-online modules under `analysis/sop_...`. These are useful reverse-engineering artifacts, but the inspected staging script writes/validates module import tables; it does not establish that a complete source-level decompilation or XML parser function map is available.

Sources:
- https://github.com/lizardpeter/x360-decomp/blob/3951c8aba14899d648ce2f7a9c10e864d4d31ab3/tools/stage_system_ext_modules.py
- https://github.com/lizardpeter/x360-decomp/blob/3951c8aba14899d648ce2f7a9c10e864d4d31ab3/target.toml

## Stronger boundary finding: module delivery is separately authenticated

The 17559 system-online manifest names the extension modules. XAM's demand-update path downloads missing extensions from `download.xbox.com` by SHA-1, stages them under the manifest's version directory, and loads them on a later request. The reconstruction records checks tying each original module to the SHA-1 named by the manifest.

The manifest itself is an `XMNP` / `xonm` structure verified with system key 0. Therefore, redirecting the download hostname via DNS is not sufficient to replace a module: the expected digest is supplied by a signed manifest. A server could potentially affect availability or observe ordinary requests, but arbitrary module substitution would require defeating the manifest trust chain, not merely DNS.

Source:
- https://github.com/lizardpeter/x360-decomp/blob/3951c8aba14899d648ce2f7a9c10e864d4d31ab3/tools/stage_system_aux_partition.py
- https://github.com/lizardpeter/x360-decomp/blob/3951c8aba14899d648ce2f7a9c10e864d4d31ab3/docs/live-service.md

## Implication for DNS-only research

This separates two paths that must not be conflated:

1. **Marketplace catalog content:** independent evidence documents a plain-HTTP Atom/XML catalog path. Its retail parser remains unverified and is still the more interesting data-parser lead.
2. **Executable dashboard extensions:** the online manifest and per-module SHA-1 checks constrain the downloaded bytes. DNS redirection alone does not provide an unsigned-code path here.

The next research target is the actual MP.Core feed-handling call path or a direct retail request observation—not the signed module download path. No malformed response, production-host redirect, or exploit has been tested.

## Current conclusion

The Marketplace HTTP catalog remains a plausible network-reachable data path, not a demonstrated memory-corruption or code-execution primitive. The signed system-extension pipeline is a poor DNS-only replacement target unless a separate signature/hash validation flaw is found.
