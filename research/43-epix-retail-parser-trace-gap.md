# 43. EPIX retail parser trace gap

**Date:** 2026-12-18

## What the pinned 17559 analysis identifies

The x360-decomp 17559 instrumentation source identifies a small set of EPIX runtime trace points:
- `9232F518`: entry to `EpixReadManifest`;
- `9232F748`: manifest-reader status return;
- `9232BBD4`: homepage fallback result;
- `9232ADF8`: EPIX slot-condition dispatch, with trace points for several condition handlers;
- `9232CD08`: EPIX config-option parser, with trace points around the family-mode option.

These are useful runtime landmarks. They do not provide a function-level trace for resolving and consuming each `deepasset`, child XML, image, video, or package resource.

The public source search for `XmlDefReadManifest` and `deepasset` found schema references in the reconstructed service's `services/live/epix.py`, but did not surface a retail implementation/decompilation of the XML parser or child-resource dispatcher. That service code is a server-side reconstruction, not the dashboard parser.

## Implication

We can now separate two evidence layers:
1. **Manifest reader:** retail function and signature-verification behavior are identified and instrumented.
2. **Child-resource pipeline:** URL resolution, download flags, integrity/authentication checks, type dispatch, and parser/decoder call sites remain untraced in the public artifacts inspected.

It would be incorrect to infer that child XML is unsigned just because the service can serve it as an ordinary HTTP asset. It would also be incorrect to infer code execution from the presence of a package resource. The retail consumer and validation path must be established first.

## Current verdict

No verified DNS-only code-execution path has been identified. EPIX remains a research lead only at the child-resource boundary; the main home manifest itself is blocked by XSigner verification on retail 17559.

## Next evidence target

A pinned 17559 disassembly or runtime trace that follows one actual child-resource reference from XML parsing through request construction, response validation, and final consumer. Until that exists, do not redirect production endpoints or send crafted responses.

## Sources

- https://github.com/lizardpeter/x360-decomp/blob/c215f68a50776f2fdeb081076ccd089677f47e79/tools/instrument_metro_profile.py
- https://github.com/lizardpeter/x360-decomp/blob/c215f68a50776f2fdeb081076ccd089677f47e79/services/live/epix.py
- https://github.com/lizardpeter/x360-decomp/blob/c215f68a50776f2fdeb081076ccd089677f47e79/docs/live-service.md
- https://github.com/lizardpeter/x360-decomp/blob/c215f68a50776f2fdeb081076ccd089677f47e79/enhanced/metro_unsigned_epix.hpp
