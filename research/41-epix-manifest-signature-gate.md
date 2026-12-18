# 41. EPIX manifest transport and signature gate

**Date:** 2026-12-18

## Observed 17559 request

The x360-decomp 17559 Live-service research records a retail dashboard request for:

```
http://manifest.xboxlive.com/epix/en-US/dashhome.xml
```

The request recurs approximately once per minute in the documented live-sign-in capture. This is a concrete HTTP endpoint in the dashboard's EPIX home-manifest path, distinct from the historical `epix.xbox.com` hostname.

## Acceptance gate

The same reverse-engineering record traces the retail Epix reader:
- The dashboard opens the download with flags `0x723`.
- Flag `0x100` causes XAM to verify the file's XSigner signature through `XamVerifyXSignerSignature` (XAM ordinal `0xB4A`).
- An unsigned manifest is rejected with `8B010008`; the dashboard falls back to `dashhome-offline.xml`.
- The retail path does not set the `0x2000` flag that would permit the unsigned-content case described by the project.
- The genuine current home has a 0x130-byte XSigner header; a signed copy is served unchanged in the project's faithful test path.

This is direct reverse-engineering evidence for the signature check in the 17559 dashboard path. It is not evidence that DNS can forge or bypass that signature.

## Security interpretation

DNS-only redirection can change the destination IP for the HTTP hostname, but cannot produce Microsoft's valid XSigner signature. Serving arbitrary XML at the redirected address therefore fails the dashboard's documented acceptance check. A normal layout substitution is not a viable DNS-only path under this verified behavior.

The Epix manifest recursively names assets and other XML files. Those child resources should be evaluated separately: their transport, signature requirements, content types, and consumers may differ. Do not assume every image or child file inherits the same validation behavior, and do not assume that an unsigned image response can execute code.

## Project relevance

This finding narrows the EPIX hypothesis:
- **Confirmed:** HTTP request path and signed-manifest validation.
- **Not demonstrated:** a DNS-only way to supply an accepted replacement manifest.
- **Still open:** whether any separately fetched, unsigned child resource is parsed by a vulnerable retail component. That requires identifying the exact request and consumer before proposing a controlled test.

No production DNS rewrite or modified response was performed.

## Sources

- https://github.com/lizardpeter/x360-decomp/blob/c215f68a50776f2fdeb081076ccd089677f47e79/docs/live-service.md
- https://github.com/lizardpeter/x360-decomp/blob/c215f68a50776f2fdeb081076ccd089677f47e79/target.toml
- https://github.com/lizardpeter/x360-decomp/blob/c215f68a50776f2fdeb081076ccd089677f47e79/tools/stage_live_content.py
