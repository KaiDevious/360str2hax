# 57 — Live Marketplace host dependency and product XML format

**Date:** 2026-12-18  
**Target:** retail Xbox 360 Slim, Trinity, dashboard 17559  
**Evidence type:** user-observed DNS activity and reversible denylist test; public API documentation/code

## New console observations

The user supplied a NextDNS log batch containing these hostnames from the console's public IP:

- `marketplace-xb.xboxlive.com`
- `epix.xbox.com`
- `manifest.xboxlive.com`
- `eds.xboxlive.com`
- `signals-ratings.xboxlive.com`
- `tiles.xbox.com`
- plus other dashboard/service hosts.

The user temporarily denied `marketplace-xb.xboxlive.com` in NextDNS. They then confirmed the Marketplace no longer allowed them to click/open games. This is a direct, target-console observation that this hostname is required for at least the tested Marketplace game-selection flow. It does **not** yet prove the host supplies every displayed field, that it is the only Marketplace backend, or that the response is XML consumed by a vulnerable parser.

The user also reported that the Marketplace and an individual game listing load fully when the hostname is not blocked. This establishes a working baseline and reduces the chance that the observation was only a static shell or previously cached listing.

## Public evidence for the newer catalog API

The archived public repository `TempleOfHorus/Xbox-360-Preservation` documents and uses this API family:

```
http://marketplace-xb.xboxlive.com/marketplacecatalog/v1/product/<locale>?pagenum=1&pagesize=100&postcsv=true&tiers=2.3&offerfilter=1&hextitles=0x...
```

Its `X360Content.cs` and `X360Database.cs` retrieve these responses and parse XML elements including `<totalItems>`, `<a:entry>`, `<a:id>`, `<productType>`, `<hexOfferId>`, and content URLs. This is strong evidence that `marketplace-xb.xboxlive.com` serves an XML product-catalog API. The code is an independent preservation client, not Microsoft's retail dashboard implementation.

Repository:
https://github.com/TempleOfHorus/Xbox-360-Preservation

The repository README also includes concrete historical API URLs and a 2022 database snapshot reference. Its documentation is useful for endpoint shape and response structure, not proof of current response details or the exact retail request URL.

## Relationship to the older catalog host

Older clients use:
`http://catalog.xboxlive.com/Catalog/Catalog.asmx/Query?methodName=FindGames`

Historical DNS data lists both `catalog.xboxlive.com` and `marketplace-xb.xboxlive.com` as aliases resolving through `marketplace-x360.trafficmanager.net`. That supports a shared backend/service family, but does not by itself prove one hostname formally replaced the other or that both expose identical API versions.

Sources:
- https://www.dnsgrep.cn/subdomain/xboxlive.com
- https://github.com/JustGillin/omni360/blob/3ab7b1ef497d5400e904d4dfe12e2a2dc30b4b1f/src/StoreArt.cpp
- https://github.com/TempleOfHorus/Xbox-360-Preservation

## Current interpretation

**Confirmed:** the user's retail 17559 Marketplace game-selection flow depends on DNS reachability to `marketplace-xb.xboxlive.com` under the tested conditions.

**Strong lead:** this host serves a product-catalog XML API. Independent code demonstrates a `/marketplacecatalog/v1/product/<locale>` route and parses XML product entries.

**Not yet established:**
- the exact URL and HTTP method requested by the retail console;
- whether the retail 17559 Marketplace client receives this exact XML response during the observed listing flow;
- which retail module parses the response and its allocation/length handling;
- whether the current server response contains the same fields as the archived API;
- whether any parser flaw or trust-boundary failure exists.

The old `catalog.xboxlive.com` Atom `FindGames` route and the newer `marketplace-xb.xboxlive.com` product route must not be conflated. The new host may be the active product API, but its exact relationship to the old service needs direct evidence.

## Safe next steps

1. Restore normal operation by removing the temporary NextDNS denylist entry for `marketplace-xb.xboxlive.com`.
2. Preserve a fresh DNS log capture while opening a previously unopened game listing; note whether the host is queried at the same time.
3. Continue tracing the pinned 17559 Marketplace/ContentExplorer binaries and public endpoint evidence to identify the retail request and response parser.
4. Do not redirect the production hostname or inject modified XML into the user's retail console until the exact request, response format, and trust checks are understood.

## Verdict

This is a meaningful improvement in network-path evidence: a specific Marketplace host is now directly tied to a user-observed retail UI dependency, and independent code documents XML catalog responses from that host. It is **not yet proof that the console accepted attacker-controlled XML**, and no parser flaw or DNS-only code execution has been demonstrated.


## Source-code confirmation of XML response structure

A line-level review of the archived `TempleOfHorus/Xbox-360-Preservation` client confirms the exact host and route in executable code:

- `X360Content.cs` constructs `http://marketplace-xb.xboxlive.com/marketplacecatalog/v1/product/<locale>?pagenum=...&pagesize=...&postcsv=true&tiers=2.3&offerfilter=1&hextitles=...` (lines 1826–1828).
- It downloads the response body, reads it as text, and extracts `<totalItems>` (lines 1832–1866).
- It iterates `<a:entry>` records and extracts `<a:id>`, `<productType>`, `<hexOfferId>`, `<contentId>`, and `<effectiveTitleId>` (lines 2003–2043 and 2208–2234).

This is stronger than the README alone: the archived client actually requests the new hostname and parses the response as XML. It remains third-party client code, not the retail dashboard parser. It proves the endpoint's XML format, not that the console uses identical parsing code or that its response can be replaced safely.

Source: https://github.com/TempleOfHorus/Xbox-360-Preservation/blob/main/X360Content.cs (especially lines 1826–1866, 2003–2043, 2208–2234).


## Follow-up DNS correlation after removing the denylist rule

After the temporary denylist entry was removed, the user opened a game listing again and confirmed that marketplace-xb.xboxlive.com appeared in the fresh NextDNS log entries. This ties a fresh DNS lookup for the hostname to the listing interaction, rather than relying only on an earlier broad log batch. Combined with the denylist test, the hostname is now directly correlated with the tested retail Marketplace game-selection flow.

This still records DNS resolution only: NextDNS does not expose the HTTP request path, method, response body, or the retail parser's acceptance of that response. The exact /marketplacecatalog/v1/product/... route remains independently documented by third-party client code, not yet captured from the console.
