# 47. LUAXZP signature and staging-mode gate

**Date:** 2026-12-18

## Format identification

Historical EPIX manifests label downloaded Lua tile resources with the explicit format tag `LUAXZP`, not merely a generic .lzp extension. Examples include:
- 2011 dashboard companion-app stub: `Dashboard.Slot.Advertising.lzp`.
- 2012 test layout: XpSlot packages and advertising/LiveTV packages.
- Historical beta-channel manifest: `Beta_Announcements.lzp`.

These are Lua/XUI tile packages interpreted by the dashboard's Lua extension runtime, `luaext.xex`.

## Signature enforcement evidence

The 2024 write-up "MITMing the Xbox 360 Dashboard for Fun and RCE" documents historical reverse engineering:
- `XamVerifyXSignerSignature` verifies dashboard manifest files and their Lua scripts.
- A special Preview Tool called `XamSetStagingMode`, which changed a global and allowed a staging/dev path to accept otherwise-untrusted signatures when the caller requested that behavior.
- The author explicitly corrects the earlier interpretation: the dashboard caller used to provide a flag allowing untrusted signatures in staging/dev mode, but no longer appeared to do so.
- The historical technique therefore depended on Preview Tool/staging mode and alternate preview content, not simply DNS redirection of a retail console.

Separately, the pinned 17559 research traces the retail EPIX home manifest reader using flags 0x723, including 0x100 for XSigner verification. The retail reader rejects an unsigned home manifest and falls back to the offline dashboard. This is consistent with the broader signature gate, though the exact retail child-LUAXZP call site has not yet been traced.

## What this means for DNS-only research

DNS can change where a hostname resolves, but it cannot create a valid XSigner signature or set the console's staging-mode global. Replacing a remote LUAXZP package with unsigned content is therefore not an evidenced retail 17559 path.

A valid next research step is to identify the exact 17559 code path that opens LUAXZP resources and confirm the signature flags and digest source. Do not infer that every child package uses precisely the same flags as the home manifest until the call site is found.

## Layout scope

The current post-2024 EPIX layout is described in the pinned source as the home plus two images; it does not identify LZP resources. Explicit package references found so far belong to historical 2011/2012 preview/test manifests. The 2013 archived retail layout's full asset extension inventory remains unenumerated.

## Verdict

- `LUAXZP` means a Lua/XUI package format in historical EPIX manifests.
- Historical staging-mode research demonstrates why preview/dev signature bypasses existed.
- Current retail 17559 home-manifest verification is a hard trust boundary.
- No DNS-only unsigned Lua-package acceptance or code execution has been demonstrated.

## Sources

- https://github.com/landaire/landaire.github.io/blob/59c79b8c79bc628a198cd16075eee26551654932/content/2024-07-30-mitming-the-xbox-360-dashboard-for-rce-and-fun.md
- https://github.com/mediaexplorer74/XBoxAssistant/blob/8e864950703468ab287aa465e0eefe3c3a7f24dc/Src/Xbox.Live.Phone.Services/Xbox/Live/Phone/Services/StubData/Programming.xml
- https://github.com/Elijiahwrapper/metro.early.io/blob/19b28dd7d4d7ff9785b62637356c3ff6964004d5/dashhome.xml
- https://github.com/lizardpeter/x360-decomp/blob/c215f68a50776f2fdeb081076ccd089677f47e79/docs/live-service.md
- https://github.com/lizardpeter/x360-decomp/blob/c215f68a50776f2fdeb081076ccd089677f47e79/tools/instrument_metro_profile.py
