# 49 — Concrete LUAXZP child-package URLs in archived manifests

## Finding

Targeted repository searches found real EPIX manifest entries that identify child resources with the `LUAXZP` format tag and provide package URLs. This advances the investigation beyond the generic `.lzp` extension inventory.

### Examples

1. Archived `dashboard/exl-HELP-on-360.xml` in `konroi/XboxArchive`:
   - Manifest declares the `luaext.xex` system extension with tag `LUAXZP`.
   - The “Update Password” tile's `EcNavToDashApp` action references:
     `http://compass.xboxlive.com/assets/1d/dd/1ddd1a77-4d11-4497-83d7-f4535e71d6be.lzp?n=360-UpdatePasswordBBD-v5.lzp`
   - The same action declares `param2=LUAXZP`.
   - Another action references an older `http://epix.xbox.com/shaXam/0204/...lzp` package with `param2=LUAXZP`.
   - Source: https://github.com/konroi/XboxArchive/blob/9940956efedd699cf54377940563e56593ee5937/dashboard/exl-HELP-on-360.xml

2. A later-looking advertising example in `silent06/xbLive-Content`:
   - `dashhome.xml` contains a `deepasset` with `format=LUAXZP`.
   - Its package URL is `https://compass-ssl.xbox.com/assets/99/06/99066418-2370-4d9a-a96e-4e7a3f3e2a35.lzp`.
   - A second LZP destination URL is passed as a parameter.
   - Source: https://github.com/silent06/xbLive-Content/blob/204a2e03b764ee370d8ba66540f44ded6702b710/xmls/dashhome.xml

3. The same content repository contains EPIX manifests with `EcNavToDashApp` and `LUAXZP` for a password-update package. These are useful schema/usage examples but are community-hosted content and are not proof of what stock Microsoft 17559 currently serves.

## Why this matters

- The dashboard manifest format can describe a child resource as `LUAXZP` and pass a URL to a dashboard navigation command.
- At least one archived URL uses plain HTTP on `compass.xboxlive.com`, so TLS does not protect that historical request at the transport layer.
- Other package examples use HTTPS on `compass-ssl.xbox.com`; DNS redirection cannot by itself forge the TLS certificate or replace the authenticated response.
- The package is not merely an image or generic attachment: the manifest explicitly labels it as a Lua/XUI package format.

## What remains unproven

- Whether the plain-HTTP package URL is still live or requested by current retail 17559.
- Whether stock 17559 currently receives a signed manifest that references such a package.
- Whether the package itself is independently XSigner-verified, hash-checked, or validated by another mechanism before Lua execution.
- Whether any relevant manifest/action can be influenced on an untouched retail console through DNS alone.
- Whether the child-package loader contains a memory-safety flaw.

The archived `exl-HELP-on-360.xml` file is a historical artifact. The `xbLive-Content` examples are third-party/community content and must not be treated as stock Microsoft responses. Neither is evidence of a working exploit.

## Next research target

Find the retail 17559 call path for `EcNavToDashApp` when `param2=LUAXZP`, then identify the package downloader and signature-validation calls. Search the dashboard binary/function map for the command handler, package format tag, and `luaext.xex` handoff. Keep network tests passive; do not replace live Microsoft resources.

## Verdict

**Stronger child-resource lead, unchanged exploit verdict.** A historical plain-HTTP LUAXZP package URL exists in an archived manifest, but the current retail request and child-package trust checks are not yet established. No DNS-only unsigned Lua acceptance or code execution is demonstrated.
