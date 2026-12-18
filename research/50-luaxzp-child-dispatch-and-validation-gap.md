# 50. LUAXZP child-package dispatch: what the public evidence actually proves

Date: 2026-12-18

## Question

Does the historical `EcNavToDashApp` action establish a retail 17559 route that downloads and executes a Lua tile package, and is its validation weaker than the signed EPIX home-manifest path?

## Findings

### 1. Historical manifests explicitly pair the command with a package URL

The archived XboxArchive file `dashboard/exl-HELP-on-360.xml` contains an EPIX action:

- `<action>EpixCmd</action>`
- `<cmd>EcNavToDashApp</cmd>`
- A child `.lzp` URL, including a historical `http://compass.xboxlive.com/assets/...lzp` example.
- `<param2>LUAXZP</param2>`

The same archived file also contains a historical `epix.xbox.com/shaXam/0204/...lzp` URL. This is strong evidence that the old EPIX content format could direct a dashboard command to a Lua/XZP package URL.

Sources:
- https://github.com/konroi/XboxArchive/blob/9940956efedd699cf54377940563e56593ee5937/dashboard/exl-HELP-on-360.xml
- https://github.com/silent06/xbLive-Content/blob/204a2e03b764ee370d8ba66540f44ded6702b710/xmls/exl-HELP-on-360.xml

### 2. The retail 17559 source repository does not expose the command handler by name

Targeted code searches in `lizardpeter/x360-decomp` for `EcNavToDashApp`, `LUAXZP`, and `XmlDownloadStart` did not find a retail handler or parser call site. The only `EpixCmd` hit is in the server-side EPIX manifest generator, which serializes command names into XML; it is not the Xbox dashboard's command dispatcher.

Therefore, we cannot yet say which retail function handles `EcNavToDashApp`, whether it routes through XAM XML download, XHTTP, or another asset loader, or which checks apply before Lua execution.

Relevant reconstruction:
- https://github.com/lizardpeter/x360-decomp/blob/c215f68a50776f2fdeb081076ccd089677f47e79/services/live/epix.py

### 3. The Lua runtime itself is a separate signed system-online extension

The pinned 17559 research identifies `luaext.xex` as the Lua runtime for Hub Lua tiles. It is staged as a system-online extension and downloaded from `download.xbox.com` by SHA-1 named in the signed system-online manifest. The staging notes describe the console checking the downloaded file against that manifest identity.

This is a separate trust boundary from a content `.lzp` package. It rules out the simplistic theory that DNS can replace the Lua runtime with an arbitrary XEX, but it does not by itself answer whether child LUAXZP packages have their own signature/hash gate.

Sources:
- https://github.com/lizardpeter/x360-decomp/blob/c215f68a50776f2fdeb081076ccd089677f47e79/docs/live-service.md
- https://github.com/lizardpeter/x360-decomp/blob/c215f68a50776f2fdeb081076ccd089677f47e79/tools/stage_system_aux_partition.py
- https://github.com/lizardpeter/x360-decomp/blob/c215f68a50776f2fdeb081076ccd089677f47e79/tools/stage_system_ext_modules.py
- https://github.com/lizardpeter/x360-decomp/blob/c215f68a50776f2fdeb081076ccd089677f47e79/target.toml

### 4. The historical plain-HTTP URL is not proof of a current DNS entry point

A plain-HTTP URL means the transport may lack TLS authentication, but it does not prove:
- the URL is still served;
- stock 17559 currently receives a signed manifest containing that action;
- the retail console requests the package on the user's normal path;
- the package parser accepts arbitrary bytes;
- the package is unsigned or skips integrity checks;
- a parser bug exists or yields code execution.

The archived XML and community content are historical evidence, not a capture of the current Microsoft response delivered to this console.

## Current verdict

**Lead strengthened; exploit status unchanged.**

We have concrete historical evidence of an EPIX action that names a Lua/XZP package URL and labels it `LUAXZP`. We do not have the retail 17559 command-dispatch implementation or the child-package validation chain. The signed `luaext.xex` runtime is a separate protected system-online component.

No DNS-only unsigned Lua execution or native code execution has been demonstrated.

## Next research targets

1. Locate the retail EPIX command dispatcher and identify the handler for `EcNavToDashApp`.
2. Trace the package-fetch function from that handler to its response parser.
3. Determine whether the LUAXZP package is XSigner-verified, digest-checked, checked against a manifest hash, or otherwise constrained.
4. Establish whether a current 17559-supplied signed manifest still references any LUAXZP child package.
5. Keep any console-side work passive and reversible. Do not substitute production DNS responses or send malformed content.
