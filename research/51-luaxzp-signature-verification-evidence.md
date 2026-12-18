# 51. LUAXZP signature verification and command semantics

Date: 2026-12-18

## New source review

A full read of landaire's 2024 write-up, “MITMing the Xbox 360 Dashboard for Fun and RCE,” adds an important detail to report 50.

Source:
https://github.com/landaire/landaire.github.io/blob/59c79b8c79bc628a198cd16075eee26551654932/content/2024-07-30-mitming-the-xbox-360-dashboard-for-rce-and-fun.md

The author states that `XamVerifyXSignerSignature` is used to verify dashboard manifest files and Lua scripts. The write-up also corrects an earlier interpretation: staging mode alone is not a blanket bypass; unsigned content is accepted only when the caller supplies a particular flag requesting acceptance of untrusted signatures in devkit/staging mode. The author says the dashboard path that once supplied this flag no longer appeared to do so.

This is directly relevant to LUAXZP because the historical manifests identify these packages as Lua tile content. It makes “plain HTTP means arbitrary Lua is accepted” an especially unsafe assumption. The likely security gate is XSigner validation somewhere in the Lua-content path, but the exact 17559 child-package call site and flags remain untraced.

## Command semantics: what we can and cannot infer

Additional community-hosted manifests show `EpixCmd` / `EcNavToDashApp` used with:
- a `.lzp` URL;
- `param2=LUAXZP`;
- in one stealth-server example, a custom-hosted `.NiNJA` resource and an additional URL parameter.

Sources:
- https://github.com/konroi/XboxArchive/blob/9940956efedd699cf54377940563e56593ee5937/dashboard/exl-HELP-on-360.xml
- https://github.com/TeaModz/XeLiveStealth-Full-Source/blob/d4a7439ac6241c4a13e883a6f156623d1c08f6eb/XeLive.API/public/manifest/dashhome.xml

This shows the command is used by content authors to navigate to a dashboard app/resource with a supplied type and parameters. It does not reveal the retail implementation or prove that arbitrary package types are accepted by stock 17559.

## Updated assessment

- **Confirmed historical fact:** EPIX Lua scripts/packages are within the class of dashboard content for which XSigner verification is documented.
- **Confirmed historical fact:** a staging/dev mode can permit untrusted signatures only through a caller-requested option; the write-up says the relevant dashboard path no longer appeared to request it.
- **Not confirmed:** exact retail 17559 LUAXZP loader function, signature-check flags, package hashing, or whether any separate package-validation bypass exists.
- **Not confirmed:** current retail 17559 manifest still exposes a clickable LUAXZP child package.
- **No exploit:** no DNS-only unsigned Lua execution or native code execution demonstrated.

## Next step

The research bottleneck is now specifically the retail 17559 call site that consumes a LUAXZP package and invokes `XamVerifyXSignerSignature` (or another validator). Search by imports, strings, and cross-references in the decoded dashboard/runtime modules rather than treating the HTTP URL as a vulnerability.
