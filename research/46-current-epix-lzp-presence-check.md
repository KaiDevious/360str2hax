# 46. Current EPIX LZP presence check

**Date:** 2026-12-18

## Layout inventory evidence

The pinned x360-decomp `target.toml` and `tools/stage_live_content.py` distinguish five EPIX layouts:

- `current`: post-2024 home served in 2026; target metadata describes one home manifest and two images.
- `classic`: approximately 2016–2019 hub and archived images/other XML.
- `2012`: Microsoft test/preview hub, with 165 staged files; its test manifest names LZP Lua tile packages.
- `2013`: archived retail US hub from 23 September 2013, with 100 named assets.
- `2011`: historical companion-app/Metro preview hub, with 41 images and a named advertising LZP slot.

The explicit LZP references found in `docs/live-service.md` are attached to the 2011 and 2012 layouts:
- 2011: `Dashboard.Slot.Advertising.lzp`.
- 2012: advertising, LiveTV and XpSlot Lua tile packages.

The source's description of the current layout says it consists of the post-2024 home and two images. It does not identify an LZP package in that current layout. The 2013 archive is described as having 100 assets, but the metadata inspected here does not enumerate their extensions, so absence of LZP from that archive is not established.

## Interpretation

This narrows the lead substantially:
- Confirmed historical LZP usage exists in 2011/2012 EPIX layouts.
- The current post-2024 EPIX layout is described as a small home-plus-two-images bundle, with no LZP mentioned.
- The 2013 historical retail layout's full extension inventory remains unverified.
- There is still no evidence that a retail 17559 console currently downloads an LZP package.

The separate `luaext.xex` is a system-online extension named in the protected system-online module pipeline. It must not be conflated with LZP tile assets. A Lua runtime module and an interpreted tile package are different trust boundaries.

## Next target

The most useful next evidence is a file-level inventory of the 2013 retail layout archive (all 100 asset names/extensions), followed by the exact retail consumer/validation path for any LZP found. Until that exists, LZP should remain a historical lead, not the primary exploit hypothesis.

## Verdict

**Current retail LZP delivery:** not demonstrated.

**Historical LZP tile packages:** confirmed for 2011/2012 preview/test layouts.

**2013 archive LZP presence:** unknown from the metadata inspected.

## Sources

- https://github.com/lizardpeter/x360-decomp/blob/c215f68a50776f2fdeb081076ccd089677f47e79/target.toml
- https://github.com/lizardpeter/x360-decomp/blob/c215f68a50776f2fdeb081076ccd089677f47e79/tools/stage_live_content.py
- https://github.com/lizardpeter/x360-decomp/blob/c215f68a50776f2fdeb081076ccd089677f47e79/docs/live-service.md
- https://github.com/lizardpeter/x360-decomp/blob/c215f68a50776f2fdeb081076ccd089677f47e79/services/live/epix.py
