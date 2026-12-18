# 42. EPIX child-resource boundaries

**Date:** 2026-12-18

## Finding

The 17559 EPIX layout is not only a single home XML file. Its channel definitions can name additional XML, images, video, and packages. The x360-decomp reconstruction stages a layout bundle containing `dashhome.xml`, other named Epix XML, and `assets/` files, recursively following the resources named by the XML.

The repository's `services/live/epix.py` describes the asset lookup path as including:
- `compass.xboxlive.com/assets/<prefix>/<asset-id>.<extension>`
- `epix.xbox.com/shaXam/0201/<prefix>/<asset-id>.<extension>`

Its `asset(path)` handler classifies resources as image, video, package, or Epix XML. The test service's web handler separately accepts GET requests for those asset paths and returns the mapped bytes and content type.

## What this does and does not prove

The retail home-manifest signature check is confirmed for `dashhome.xml`: the 17559 reader verifies the XSigner signature and rejects an unsigned manifest.

That result must not be generalized to every child resource without evidence. The public reconstruction documents how the resources are fetched and staged, but does not by itself prove:
- whether every child XML is signed or verified;
- whether image/video/package data is authenticated, hashed, or merely decoded;
- which retail module consumes each child type;
- whether any child parser has a memory-safety flaw;
- whether the relevant retail console session requests any particular historical asset.

The existence of an XML or package child resource is not proof of executable loading. In particular, an image decoder, XML parser, video player, or package handler has distinct trust and validation boundaries.

## Transport cautions

The archived asset examples use more than one hostname. `compass.xboxlive.com` is used for asset paths; `epix.xbox.com/shaXam` appears in older layouts. Do not assume they share the same transport or authentication policy. The Bing example's image URL uses HTTPS on `compass-ssl.xboxlive.com`; the old `epix.xbox.com/shaXam` examples use HTTP URLs. A DNS answer change cannot bypass TLS hostname/certificate validation.

## Current assessment

- **Confirmed:** EPIX XML can reference additional XML and non-XML resources.
- **Confirmed:** the main 17559 home manifest is signature-checked.
- **Unknown:** child-resource authentication and per-type parser behavior.
- **Not demonstrated:** DNS-only code execution or unsigned homebrew launch.

## Safe next research

The next meaningful artifact is a retail 17559 call-path or disassembly showing how the Epix reader resolves a `deepasset`/asset path and dispatches the returned bytes by type, including any signature/hash verification before parsing or decoding. Until then, no production hostname should be redirected and no malformed response should be served.

## Sources

- https://github.com/lizardpeter/x360-decomp/blob/c215f68a50776f2fdeb081076ccd089677f47e79/services/live/epix.py
- https://github.com/lizardpeter/x360-decomp/blob/c215f68a50776f2fdeb081076ccd089677f47e79/services/live/web.py
- https://github.com/lizardpeter/x360-decomp/blob/c215f68a50776f2fdeb081076ccd089677f47e79/tools/stage_live_content.py
- https://github.com/lizardpeter/x360-decomp/blob/c215f68a50776f2fdeb081076ccd089677f47e79/target.toml
- https://github.com/lizardpeter/x360-decomp/blob/c215f68a50776f2fdeb081076ccd089677f47e79/docs/live-service.md
