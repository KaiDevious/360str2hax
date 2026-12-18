# Xbox 360 DNS-only modding research

This folder is the consolidated research archive for the **360str2hax** project.

## Main documents

- [Master research notebook](MASTER.md) — accumulated research, source links, exploit-path audits, protocol notes, and current assessment.
- [Test plan and observations](TEST_PLAN.md) — NextDNS configuration tests and console-side observations.
- [Research status](STATUS.md) — concise current verdict and next investigation targets.

## Scope

Target: retail Xbox 360 Slim, Trinity motherboard, dashboard 17559.

Project constraints: DNS-only entry point; no USB, game/save trigger, soldering, modchip, or local file-loading step. The goal is to determine whether a stock network-facing dashboard/service path can be shown to reach a security flaw. Preserve the distinction between DNS redirection, remote content delivery, authenticated module loading, and actual code execution.

## Evidence labels

- **Confirmed** — directly documented by a primary source or observed by the user.
- **Lead** — plausible research surface, but missing a critical link.
- **Not demonstrated** — no evidence currently establishes the claim.
- **Out of scope** — a real technique that violates the project's constraints.

## Current verdict

**No DNS-only code-execution path has been demonstrated.** Marketplace feed parsing is an open research lead; EPIX and system-online module delivery are confirmed network paths with documented signature/integrity checks. The full reasoning and citations are in [MASTER.md](MASTER.md).
