# 37. Marketplace catalog versus purchase-history network paths

**Date:** 2026-12-17

## Finding

Marketplace does not use one universal transport for all data. The 17559 reconstruction documents at least two distinct request paths:

1. **Catalog browsing / FindGames:** `catalog.xboxlive.com/Catalog/Catalog.asmx/Query?methodName=FindGames`, independently documented by Omni360 and the XBLMarketplace-for-PC client as plain HTTP. The expected response is an Atom XML feed with `feed`, `entry`, `live:totalItems`, and `live:numItems`.
2. **Purchase history:** `Dash.MP.Core` sends `POST /xbos/history.asmx/Query` through Xbox Live's secure gateway on service port 9. Its form body includes `methodName=PurchaseHistory`, `UserPuid`, `MachinePuid`, and paired `Names`/`Values` catalog-protocol parameters. This path is inside the gateway association, not an ordinary DNS-routed HTTP request to the catalog host.

The x360-decomp `services/live/marketplace.py` describes the second path and explicitly says its reconstructed retail client reads catalog and history answers with the same feed/query engine. Its service implementation is a server-side emulator, but its comments and documented captures are useful evidence about the original client behavior.

Sources:
- https://github.com/lizardpeter/x360-decomp/blob/3951c8aba14899d648ce2f7a9c10e864d4d31ab3/services/live/marketplace.py
- https://github.com/lizardpeter/x360-decomp/blob/3951c8aba14899d648ce2f7a9c10e864d4d31ab3/docs/live-service.md
- https://github.com/JustGillin/omni360/blob/1bbed9eeb6f4e2b46c86b17a06f14ea697d9706a/tools/make_catalog_titles.py
- https://github.com/XboxChef/XBLMarketplace-For-PC/blob/5709a9c068c5f5c9a5962567dddc98e80703d28f/Constants.cs

## Security interpretation

- DNS redirection of `catalog.xboxlive.com` could in principle influence the resolution/routing of the plain-HTTP catalog request, if the retail console makes that request directly in the relevant screen.
- DNS cannot by itself redirect or inspect the application payload of purchase-history traffic once it is carried inside the authenticated/encrypted Xbox Live gateway association.
- Both paths appear to feed a shared catalog-style XML/Atom query engine according to the reconstruction, but the exact retail parser call graph and memory-safety properties remain unverified.
- A UI change or altered catalog response would still not constitute arbitrary code execution.

## Next evidence to seek

1. Determine from retail capture notes / source comments which Marketplace screens issue direct `FindGames` catalog requests and which use gateway service calls.
2. Inspect any available MP.Core analysis beyond import tables; current repository evidence does not establish a complete parser decompilation.
3. Keep console testing to normal UI navigation: compare Marketplace home with a specific game's details page. No malformed XML or production-host rewrite.

## Conclusion

The direct HTTP catalog feed remains the best DNS-relevant data path. Purchase history is a separate encrypted gateway service and should not be treated as equally DNS-controllable. No DNS-only exploit or parser vulnerability is demonstrated.
