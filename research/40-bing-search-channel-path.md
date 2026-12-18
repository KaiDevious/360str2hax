# 40. Bing/Search channel path

**Date:** 2026-12-18

## What the 17559 evidence shows

The classic/2012 dashboard hub has a Bing channel whose definition is routed to the separately loaded `Dash.Search.lex` module:

```xml
<id>BING</id>
<description>bing</description>
<definitionpath>channel://dash.search.lex/ShowIOTD;ImageURL="https://compass-ssl.xboxlive.com/assets/…";PhotoCredits="…";</definitionpath>
```

The same channel definition appears in archived dashboard `dashhome.xml` files and in community stealth-server manifest examples. These are dashboard layout examples, not proof that every retail 17559 console loads that exact definition.

The reverse-engineering repository pins the 17559 `Dash.Search.lex` module:
- Source size: 266,240 bytes.
- SHA-256: `80f42b98c48c0392bb034d53a5da17aa12ed10e98881f06fbd491e04bbd256ad`.
- Decoded image size: 253,952 bytes.
- PDATA function count: 290.
- Import census in the staging script: 16 imports from dash.xex, 5 from xam.xex, and 43 from xboxkrnl.exe.

The module is downloaded as an online system extension from `download.xbox.com`, selected by the system online manifest's SHA-1, and the console validates the manifest/module signature and hash. DNS-only redirection cannot simply replace this executable with arbitrary code.

## Network implications

The example Bing channel's `ImageURL` points to `compass-ssl.xboxlive.com` over HTTPS. DNS can influence name resolution, but it cannot by itself decrypt or forge a valid TLS session for that hostname. The image URL is a content parameter in the channel definition; it does not establish a code-loading interface.

The classic/2012 hub itself is driven by EPIX XML manifests and their referenced assets. The separate Search module implements the Bing channel behavior. We have not located a retail function-level disassembly showing how `Dash.Search.lex` parses its channel parameters or fetches the image.

## Assessment

This gives us a second concrete remote-data surface to map:
1. EPIX XML/layout supplies the BING channel definition and image URL.
2. The dashboard dispatches the channel to `Dash.Search.lex`.
3. The image host in archived examples is HTTPS.

However:
- The archived manifest may not match the exact 17559 retail manifest in the user's session.
- No direct retail capture confirms the user's console requests this image URL.
- The image URL is HTTPS, so DNS redirection alone is not a TLS bypass.
- No unsafe parser behavior or code execution has been demonstrated.

## Safe next steps

- Correlate the user's already-observed `manifest.xboxlive.com` DNS activity with normal dashboard navigation, without changing DNS answers.
- Look for a direct retail 17559 manifest or disassembly that confirms the exact BING definition and Search module request flow.
- Do not redirect `compass-ssl.xboxlive.com` or serve altered production content. Establish the actual request and TLS behavior first.

## Sources

- https://github.com/konroi/XboxArchive/blob/9940956efedd699cf54377940563e56593ee5937/dashboard/dashhome.xml
- https://github.com/Avexiis/xbNexus/blob/b4dfda957b45bc1a5dd151bbce9173ae3b654a69/Original%20XMLs/dashhome.xml
- https://github.com/lizardpeter/x360-decomp/blob/c215f68a50776f2fdeb081076ccd089677f47e79/tools/stage_system_ext_modules.py
- https://github.com/lizardpeter/x360-decomp/blob/c215f68a50776f2fdeb081076ccd089677f47e79/target.toml
- https://github.com/lizardpeter/x360-decomp/blob/c215f68a50776f2fdeb081076ccd089677f47e79/tools/stage_system_aux_partition.py
- https://github.com/lizardpeter/x360-decomp/blob/c215f68a50776f2fdeb081076ccd089677f47e79/docs/live-service.md
