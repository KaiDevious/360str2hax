# Xbox 360 DNS-only modding research

This folder is the consolidated research archive for the **360str2hax** project.

## Main documents

- [Master research notebook](MASTER.md) — accumulated research notebook.
- [Test plan and observations](TEST_PLAN.md) — NextDNS configuration tests and console-side observations.
- [Research status](STATUS.md) — concise current verdict and next investigation targets.

## Latest focused reports

- [73 — Kinect Adventures! disc and title-update research](73-kinect-adventures-disc-and-title-update-research.md)

- [72 — MP.Core xParseXml-adjacent function and object-construction path](72-mpcore-xparsexml-adjacent-object-path.md)
- [71 — MP.Core XAM import boundary for XML-download linkage](71-mpcore-xam-import-boundary.md)

- [70 — XAM XML download HTTP callback and continuation data flow](70-xam-xml-http-callback-dataflow.md)

- [69 — Retail 17559 XAM XML response vtable resolution](69-xam-xml-response-vtable-resolution.md)
- [68 — Retail XHTTP wrapper callers](68-dashboard-network-imports/xhttp-wrapper-callers.md)
- [68 — XAM network API trace](68-dashboard-network-imports/xam-network-api-trace.md)
- [68 — XAM network dispatch and XML object tables](68-dashboard-network-imports/xam-network-dispatch-tables.md)
- [63 — MP.Core string cross-reference report](63-mp-core-xrefs/mp-core-xref-report.md)
- [63 — MP.Core string pointer table](63-mp-core-xrefs/mp-core-string-pointers.tsv)

- [62 — Retail 17559 MP.Core import and string census](62-mp-core/mp-core-analysis.md)

- [61 — ContentExplorer startup UI/resource imports](61-contentexplorer-startup-ui-imports.md)
- [60 — Disassembly of the three resolved dashboard imports](60-dashboard-import-targets.md)
- [59 — Dashboard export-table generation and ContentExplorer lookup gap](59-dashboard-export-and-contentexplorer-analysis-gap.md)
- [58 — ContentExplorer dashboard-import resolution boundary](58-contentexplorer-dashboard-import-resolution-boundary.md)
- [57 — Live Marketplace host dependency and XML API](57-marketplace-xb-live-host-and-xml-api.md)

- [56 — ContentExplorer import thunks](56-contentexplorer-import-thunks.md)

- [55 — ContentExplorer 17559 binary boundary](55-contentexplorer-17559-binary-boundary.md)

- [54 — Marketplace ContentExplorer route](54-marketplace-contentexplorer-route.md)

- [53 — MP.Core function-map availability check](53-mp-core-function-map-availability.md)
- [52 — NXE EPIX dispatcher generation boundary](52-nxe-epix-dispatch-generation-boundary.md)
- [51 — LUAXZP signature-verification evidence](51-luaxzp-signature-verification-evidence.md)
- [50 — LUAXZP child dispatch and validation gap](50-luaxzp-child-dispatch-and-validation-gap.md)
- [49 — Concrete LUAXZP child-package URLs](49-luaxzp-child-package-url-evidence.md)
- [48 — Unsigned EPIX override is a local patch, not a DNS bypass](48-unsigned-epix-override-is-local.md)
- [47 — LUAXZP signature and staging gate](47-luaxzp-signature-and-staging-gate.md)
- [46 — Current EPIX LZP presence check](46-current-epix-lzp-presence-check.md)
- [45 — LZP Lua tile package lead](45-lzp-lua-tile-package-lead.md)

## Scope

Target: retail Xbox 360 Slim, Trinity motherboard, dashboard 17559.

Project constraints: DNS-only entry point; no USB, game/save trigger, soldering, modchip, or local file-loading step. The goal is to determine whether a stock network-facing dashboard/service path can be shown to reach a security flaw. Preserve the distinction between DNS redirection, remote content delivery, authenticated module loading, and actual code execution.

## Evidence labels

- **Confirmed** — directly documented by a primary source or observed by the user.
- **Lead** — plausible research surface, but missing a critical link.
- **Not demonstrated** — no evidence currently establishes the claim.
- **Out of scope** — a real technique that violates the project's constraints.

## Current verdict

**No DNS-only code-execution path has been demonstrated.** Marketplace feed parsing remains an open research lead. The 17559 MP.Core binary is pinned and its catalog strings have been cross-referenced, but its full parser call graph is not established. The XAM XML-download/XHTTP response-object path is now statically traced through buffer-handling methods, but the virtual call sites and link to Marketplace response bytes remain unproven. EPIX and system-online module delivery have documented signature/integrity checks. NXE 9199 command-dispatch research is a historical-generation reference and cannot be assumed to describe 17559. See [STATUS.md](STATUS.md) and [MASTER.md](MASTER.md) for the full assessment.
