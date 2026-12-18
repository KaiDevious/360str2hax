# 44. EPIX child-resource type inventory

**Date:** 2026-12-18

## Newly confirmed in the reconstruction

The pinned x360-decomp service's `services/live/epix.py` defines an asset-path matcher for six extensions:
- `.jpg`, `.jpeg`, `.png` — image MIME types;
- `.wmv` — video MIME type;
- `.lzp` — served as `application/octet-stream`;
- `.xml` — served as `text/xml`.

The same file documents asset paths on `compass.xboxlive.com/assets/... ` and historical `epix.xbox.com/shaXam/0201/... ` paths. It also has a separate locale/name XML lookup for child Epix XML files under `/epix/<locale>/<name>.xml`.

This establishes that the reconstructed EPIX service models more than image downloads: it has distinct child XML and opaque package-like `.lzp` assets, in addition to video and images.

## Important limitation

This is the **server-side reconstruction's resource inventory and routing**, not a retail Xbox binary's parser dispatch table. It does not establish:
- that every listed extension is used by the user's current 17559 dashboard layout;
- whether `.lzp` is executable, a resource bundle, or another package format in this context;
- whether child XML is XSigner-signed or independently validated;
- which retail function consumes each returned type;
- whether any resource can affect control flow or memory unsafely.

The service's own `lookup()` and `asset()` routines are not proof of retail client behavior. The main manifest's XSigner check remains a confirmed retail gate.

## Research consequence

The best next artifact is not another list of URLs. It is a retail call trace from one known child resource to the relevant consumer, with the validation step identified. The `.lzp` path is worth classifying first because its opaque MIME type means the reconstruction does not describe it as a normal image/video/XML payload—but that alone says nothing about its contents or execution semantics.

## Verdict

A richer EPIX child-resource surface exists in the reconstructed service. Retail validation and parser behavior remain unknown. No DNS-only code execution is demonstrated.

## Sources

- https://github.com/lizardpeter/x360-decomp/blob/c215f68a50776f2fdeb081076ccd089677f47e79/services/live/epix.py
- https://github.com/lizardpeter/x360-decomp/blob/c215f68a50776f2fdeb081076ccd089677f47e79/services/live/web.py
- https://github.com/lizardpeter/x360-decomp/blob/c215f68a50776f2fdeb081076ccd089677f47e79/docs/live-service.md
