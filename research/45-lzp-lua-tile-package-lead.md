# 45. LZP Lua tile package lead

**Date:** 2026-12-18

## Stronger identification

The x360-decomp `docs/live-service.md` explicitly describes the `.lzp` resources in the 2012 EPIX test manifest as **Lua tile packages**. The named examples are the advertising slot, LiveTV, and XpSlot tiles. A separate 2011 layout identifies `Dashboard.Slot.Advertising.lzp` as the ad-service slot package.

This is a much better classification than the earlier generic "opaque package" description: at least in those historical/test layouts, LZP files are associated with Lua-driven dashboard tile content.

## Critical scope limit

The 2012 manifest is explicitly identified in the source as a Microsoft test/preview manifest, not the retail 17559 home. Its channels include preview/test markers and templates that 17559 no longer carries. The 2011 layout is also a historical preview. These examples do **not** establish that the current retail 17559 layout downloads or consumes any of those LZP packages.

The source separately identifies `luaext.xex` as the Lua runtime for hub Lua tiles. That runtime is a system-online extension delivered through the signed/hash-checked system online manifest. The documentation says the 2012/classic hubs download `luaext.xex`, `Dash.Search.lex`, and `Dash.Social.lex` as code modules; these are distinct from the EPIX `.lzp` tile assets.

The documentation also says the runtime used in the research setup runs only modules recompiled ahead of time. This is a limitation of that research runtime, not proof of every retail runtime policy.

## Security interpretation

- LZP is not an arbitrary "executable file" conclusion. The source associates it with Lua tile packages, but the exact container structure, signature/integrity format, and retail loader checks are not established here.
- The signed system-online manifest protects the `luaext.xex` runtime module path. That does not automatically prove that each downloaded LZP package has the same or a different validation policy.
- A Lua tile package could be data/script content interpreted by an already trusted runtime; it is not equivalent to replacing a signed XEX.
- No evidence currently shows that a DNS-only attacker can replace an LZP package accepted by retail 17559, or that any such package can launch arbitrary native code.

## Next evidence target

Find the exact package bytes and the retail consumer path for an LZP referenced by a manifest that 17559 actually uses. Establish:
1. whether current retail manifests reference LZP at all;
2. the package header/container structure;
3. whether the LZP itself has a signature/hash or is covered by a signed manifest;
4. how the dashboard passes its contents to `luaext.xex`;
5. whether the runtime accepts interpreted source or only precompiled/approved modules.

Until those points are answered, do not redirect the asset host or attempt package substitution.

## Verdict

**Confirmed historical use:** LZP assets were Lua tile packages in 2011/2012 EPIX layouts.

**Not confirmed:** current retail 17559 use, package trust policy, or a DNS-only code-execution route.

## Sources

- https://github.com/lizardpeter/x360-decomp/blob/c215f68a50776f2fdeb081076ccd089677f47e79/docs/live-service.md
- https://github.com/lizardpeter/x360-decomp/blob/c215f68a50776f2fdeb081076ccd089677f47e79/services/live/epix.py
- https://github.com/lizardpeter/x360-decomp/blob/c215f68a50776f2fdeb081076ccd089677f47e79/tools/stage_system_ext_modules.py
- https://github.com/lizardpeter/x360-decomp/blob/c215f68a50776f2fdeb081076ccd089677f47e79/target.toml
