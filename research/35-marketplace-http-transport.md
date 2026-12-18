# Marketplace HTTP catalog and artwork research

## New finding

Independent Xbox 360 Marketplace clients document the catalog and artwork services as plain HTTP.

### Catalog

- Host: `catalog.xboxlive.com`
- Route: `/Catalog/Catalog.asmx/Query`
- Method: `FindGames`
- Format: Atom XML with Marketplace `live:` fields.
- Common fields include `titleId`, `effectiveTitleId`, `fullTitle`, `reducedTitle`, `categories`, ratings and release date.

The final dashboard user-agent string is documented by a separate client as `Xbox Live Client/2.0.17559.0`.

### Artwork

Omni360 documents Marketplace artwork on:

`http://download.xbox.com/content/images/66acd000-77fe-1000-9115-d802XXXXXXXX/1033/`

Files include `background.jpg` and `screenlgN.jpg`.

### Evidence sources

- [Omni360 catalog fetcher](https://github.com/JustGillin/omni360/blob/1bbed9eeb6f4e2b46c86b17a06f14ea697d9706a/tools/make_catalog_titles.py)
- [Omni360 StoreArt interface](https://github.com/JustGillin/omni360/blob/1bbed9eeb6f4e2b46c86b17a06f14ea697d9706a/src/StoreArt.h)
- [Omni360 StoreArt implementation](https://github.com/JustGillin/omni360/blob/1bbed9eeb6f4e2b46c86b17a06f14ea697d9706a/src/StoreArt.cpp)
- [XboxChef client constants](https://github.com/XboxChef/XBLMarketplace-For-PC/blob/5709a9c068c5f5c9a5962567dddc98e80703d28f/Constants.cs)
- [Xenia Live Hive defaults](https://github.com/phforner0/Xendroid-Plus/blob/6e5400e6a2a5abafbbc17f3e7203e44ab57f2fb3/emulator-core/src/main/cpp/xenia/src/xenia/kernel/xam/xam_live_hive.cc)
- [17559 reconstruction Marketplace service notes](https://github.com/lizardpeter/x360-decomp/blob/3951c8aba14899d648ce2f7a9c10e864d4d31ab3/services/live/marketplace.py)

## What this does and does not prove

This establishes a credible plain-HTTP network content surface. It does not prove the retail 17559 parser is vulnerable, nor that DNS redirection can cause native code execution. Omni360's own XML parser is not Microsoft's retail parser.

## Next non-invasive test

Open one individual game listing on the target console. Report whether the description/title and cover art load. This tests whether the detailed catalog and artwork path is active without injecting or modifying content.

**Status:** stronger network-reachability lead; exploitability unconfirmed.
