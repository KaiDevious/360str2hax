# 48 — Unsigned EPIX override: local patch boundary

## New source examined

Pinned source: `lizardpeter/x360-decomp` at commit `c215f68a50776f2fdeb081076ccd089677f47e79`, file `enhanced/metro_unsigned_epix.hpp`.

Source:
https://github.com/lizardpeter/x360-decomp/blob/c215f68a50776f2fdeb081076ccd089677f47e79/enhanced/metro_unsigned_epix.hpp

## What the code documents

The 17559 dashboard's EPIX home download is opened with flags `0x723`. The `0x100` bit requests XSigner verification. The normal retail path does not set `0x2000`, which the source identifies as the unsigned-content mode accepted by the dashboard's signature-check helper.

The research project adds an **opt-in local patch** (enabled at build time with `X360_METRO_UNSIGNED_EPIX=1`) that ORs `0x2000` into that request's flags. It also adds a second local patch to calculate a SHA-1 digest for an accepted unsigned response, because the normal signature helper populates the digest buffer and the manifest reader compares it to detect changed content.

The file identifies the relevant dashboard locations:
- `0x9231E850`: EPIX download setup / flags.
- `0x9231CC70`: signature-check path.
- `0x9231CCBC`: digest handling hook.
- `0x9232F674`: manifest digest comparison.

## Why this matters — and what it does not mean

This is a more exact explanation of the EPIX signature gate and why simply serving unsigned XML is not enough. It also shows that the dashboard has an unsigned-content mode internally, but the retail EPIX request does not enable it.

Crucially, the override is a **dashboard-side code modification in the research/emulation project**. DNS cannot set a CPU register, change the request flags, patch the digest buffer, or enable this build-time option on an untouched retail console.

The patch therefore does not establish a DNS-only exploit, a remotely triggerable staging-mode transition, or unsigned manifest acceptance on stock 17559. It is useful for controlled parser research in the modified research environment, not a solution for the retail target.

## Next research question

Trace the child-resource path separately from the home-manifest path. The remaining unknown is whether any child XML/LUAXZP resource is fetched over a DNS-controllable plaintext transport and what independent integrity/signature checks and parser are used. Do not assume the home-manifest flags automatically apply to every child resource.

## Verdict

**No change to the retail DNS-only verdict.** The EPIX home signature barrier remains confirmed for stock 17559. The new source provides a local research-only override and a precise digest-handling explanation, not a remote bypass.
