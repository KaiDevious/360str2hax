# 52 — NXE EPIX command-dispatch lead is a different dashboard generation

## Finding

A broader GitHub search surfaced a detailed reverse-engineering project, `taglocklar/360dashboards`, that maps the old NXE dashboard's `EpixCmd` command table and dispatcher.

Its `dashboards/nxe/navigation.ts` documents:
- a 35-entry command-name/ID table in the NXE dashboard image;
- a jump-table dispatcher at `.text 0x922d312c`;
- `EcNavToGamesLibrary`, `EcNavToSettings`, `EcNavToXboxBasics`, `EcNavToWhatsNew`, and other navigation commands;
- command cases that open local `.xzp/.xur` scenes or call local library-building functions.

The companion `dashboards/nxe/epix.ts` describes the NXE home-page XML parser and the `EpixCmd` / `KeyDown` click-action model. This is useful evidence that EPIX command names were parsed and dispatched by dashboard code in that older generation.

## Critical version boundary

The project explicitly labels this implementation as **NXE 9199**. Its addresses, command table, jump table, scene graph, and local `.xzp/.xur` destinations must not be projected onto the later Metro/17559 dashboard.

The search did not find a corresponding 17559 retail `EcNavToDashApp` handler or a call path from that command to a LUAXZP package downloader. The 17559 evidence already collected remains:
- historical EPIX XML pairs `EcNavToDashApp` with `.lzp` URLs and `LUAXZP`;
- retail 17559 EPIX home manifest parsing has an XSigner gate;
- published reverse engineering says dashboard Lua scripts are XSigner-verified;
- the exact 17559 child-package loader and its validation flags remain untraced.

A separate stealth-server manifest using a custom `.NiNJA` resource is community-authored content, not proof that stock 17559 accepts arbitrary resource types or unsigned packages.

## What this changes

This is a useful historical command-dispatch reference, but it does **not** close the 17559 LUAXZP gap and does not create a new DNS-only exploit path. It strengthens the need to keep dashboard generations separate.

## Next research target

Search the 17559 Metro binary/function artifacts for the command string `EcNavToDashApp`, the EPIX command dispatcher, and the child-resource fetch/validation path. If no 17559 code artifact exists publicly, pivot to the Marketplace `Dash.MP.Core.xex` parser rather than treating NXE 9199 offsets as applicable.

## Sources

- https://github.com/taglocklar/360dashboards/blob/ad85c697bde95022cf3c9425bb0b51e7c4a9f1e9/dashboards/nxe/navigation.ts
- https://github.com/taglocklar/360dashboards/blob/ad85c697bde95022cf3c9425bb0b51e7c4a9f1e9/dashboards/nxe/NxeShell.ts
- https://github.com/taglocklar/360dashboards/blob/ad85c697bde95022cf3c9425bb0b51e7c4a9f1e9/dashboards/nxe/epix.ts
- https://github.com/konroi/XboxArchive/blob/9940956efedd699cf54377940563e56593ee5937/dashboard/exl-HELP-on-360.xml
- https://github.com/landaire/landaire.github.io/blob/59c79b8c79bc628a198cd16075eee26551654932/content/2024-07-30-mitming-the-xbox-360-dashboard-for-rce-and-fun.md

## Verdict

**No DNS-only code execution demonstrated.** The NXE dispatcher is an older-generation reference only. The 17559 child-package handler and validation path remain unknown.
