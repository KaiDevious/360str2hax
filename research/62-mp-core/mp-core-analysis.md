# 62 — Retail 17559 Marketplace core import and string census

- Source SHA-256: `b47f40d0e53fdb887b8a289c95e955fd81e2165354453a1becb129ec75829631`
- Decoded SHA-256: `3d94b453651177ed66a7e3a1dc9df1cffb7716c327333552f4583ba6566c4257`
- Image base: `0x9EBF0000`
- Image size: 716,800 bytes
- Entry point: `0x9EC00000`
- PDATA functions: 1,174
- Direct import call sites: 2,549
- Network-named import call sites: 11
- Matched static strings: 395

## Imports by library

| Library | Imports |
|---|---:|
| `dash.xex` | 132 |
| `xam.xex` | 100 |
| `xboxkrnl.exe` | 80 |

## Network-related named import calls

| Library | Ordinal | Name | Caller | Call site |
|---|---:|---|---:|---:|
| `xam.xex` | `0x09CE` | `XamBackgroundDownloadItemToContentData` | `0x9EC0BFF8` | `0x9EC0C05C` |
| `xam.xex` | `0x09CE` | `XamBackgroundDownloadItemToContentData` | `0x9EC0C0C0` | `0x9EC0C108` |
| `xam.xex` | `0x09CE` | `XamBackgroundDownloadItemToContentData` | `0x9EC0C790` | `0x9EC0C814` |
| `xam.xex` | `0x0271` | `XamContentCreateInternal` | `0x9EC0C790` | `0x9EC0C854` |
| `xam.xex` | `0x025A` | `XamContentClose` | `0x9EC0C790` | `0x9EC0C86C` |
| `xam.xex` | `0x09CE` | `XamBackgroundDownloadItemToContentData` | `0x9EC14328` | `0x9EC14A44` |
| `xam.xex` | `0x0276` | `XamContentResolveInternal` | `0x9EC14328` | `0x9EC14A88` |
| `xam.xex` | `0x0001` | `NetDll_WSAStartup` | `0x9EC24F60` | `0x9EC25000` |
| `xam.xex` | `0x025A` | `XamContentClose` | `0x9EC2F9E8` | `0x9EC2FA24` |
| `xam.xex` | `0x0271` | `XamContentCreateInternal` | `0x9EC2FBB0` | `0x9EC2FC98` |
| `xam.xex` | `0x0272` | `XamContentSetThumbnailInternal` | `0x9EC2FBB0` | `0x9EC2FCE4` |

## Static string matches

- `0x9EBF0B20` (ascii): `e:\bt\16d5f6\core\private\flash\marketplace\dash\src\main\main.cpp`
- `0x9EBF0B84` (ascii): `Xbox.Marketplace.Cache`
- `0x9EBF0B9C` (ascii): `Xbox.Marketplace`
- `0x9EBF1570` (ascii): `ModernMarketplacePurchaseResult`
- `0x9EBF15B8` (ascii): `MissingCreditCardOffer`
- `0x9EBF15F8` (ascii): `RecordGoldUpsellOffersExperimentResults`
- `0x9EBF1650` (ascii): `RecordPageView`
- `0x9EBF16A4` (ascii): `QueryResult`
- `0x9EBF1740` (ascii): `MPQUERY`
- `0x9EBF1754` (ascii): `MPPAGEVIEW`
- `0x9EBF1980` (ascii): `Marketplace`
- `0x9EBF19D8` (ascii): `e:\bt\16d5f6\core\private\flash\marketplace\shared\src\lib\mpetx.cpp`
- `0x9EBF1A34` (ascii): `EffectiveTitleId`
- `0x9EBF1A48` (ascii): `LegacyOfferId`
- `0x9EBF1A90` (ascii): `OfferGuid`
- `0x9EBF1A9C` (ascii): `OfferId`
- `0x9EBF1AC8` (ascii): `PageName`
- `0x9EBF1BF0` (ascii): `HttpGet`
- `0x9EBF1BF8` (ascii): `HttpDelete`
- `0x9EBF1C04` (ascii): `HttpPost`
- `0x9EBF1C10` (ascii): `HttpPut`
- `0x9EBF1C88` (ascii): `{"sessionRef": null,"feedbackType":"UserContentActivityFeed","textReason": "{1}","voiceReasonId": null,"evidenceId": "{2}"}`
- `0x9EBF1DC0` (ascii): `{1}/users/xuid({2})/feedback`
- `0x9EBF1DF0` (ascii): `https://{2}`
- `0x9EBF25D0` (ascii): `/activity/people/people/feed`
- `0x9EBF2648` (ascii): `/xbos/SubscriptionOfferEnumerate.asmx/Enumerate`
- `0x9EBF2678` (ascii): `/xbos/history.asmx/Query`
- `0x9EBF26CC` (ascii): `/marketplacecatalog/v1/product`
- `0x9EBF26EC` (ascii): `/Catalog/Catalog.asmx/Query`
- `0x9EBF2718` (ascii): `ActivityFeed`
- `0x9EBF2784` (ascii): `SubscriptionOfferEnumerate`
- `0x9EBF27E8` (ascii): `FindGameOffers`
- `0x9EBF27F8` (ascii): `FindGames`
- `0x9EBF2824` (ascii): `QueryTargetPaths`
- `0x9EBF2838` (ascii): `QueryTargets`
- `0x9EBF28C0` (ascii): `ActivityActionToQueryType`
- `0x9EBF291C` (ascii): `ActivityActionHttpVerb`
- `0x9EBF2A10` (ascii): `e:\bt\16d5f6\core\private\flash\marketplace\shared\src\lib\luauser.cpp`
- `0x9EBF31F8` (ascii): `PreviewProductPurchase`
- `0x9EBF328C` (ascii): `OfferPrice`
- `0x9EBF3298` (ascii): `PreviewProductPurchase failed`
- `0x9EBF32F0` (ascii): `e:\bt\16d5f6\core\private\flash\marketplace\shared\src\lib\luapreviewpurchase.cpp`
- `0x9EBF3344` (ascii): `_XOfferingPreviewProductPurchase error`
- `0x9EBF339C` (ascii): `OfferMediaType`
- `0x9EBF340C` (ascii): `IsUnratedContentAllowed`
- `0x9EBF3498` (ascii): `e:\bt\16d5f6\core\private\flash\marketplace\shared\src\lib\luaparentalcontrols.cpp`
- `0x9EBF3554` (ascii): `GetGamertagChangeOffer`
- `0x9EBF356C` (ascii): `Xbox.Marketplace.Legacy`
- `0x9EBF3588` (ascii): `e:\bt\16d5f6\core\private\flash\marketplace\shared\src\lib\luagamertag.cpp`
- `0x9EBF35D4` (ascii): `GetGamertagChangeOffer Failed!`
- `0x9EBF3650` (ascii): `_XOfferingContentEnumerate error`
- `0x9EBF3674` (ascii): `_XOfferingPurchaseGamertagEx_Schema_7_5 error`
- `0x9EBF3778` (ascii): `e:\bt\16d5f6\core\private\flash\marketplace\shared\src\lib\termsofuse.cpp`
- `0x9EBF381C` (ascii): `GetContentCategories`
- `0x9EBF3854` (ascii): `Content`
- `0x9EBF3874` (ascii): `PurchaseOffer`
- `0x9EBF3884` (ascii): `GetPointsOffer`
- `0x9EBF3894` (ascii): `GetPointsOffers`
- `0x9EBF38CC` (ascii): `Title`
- `0x9EBF38D8` (ascii): `e:\bt\16d5f6\core\private\flash\marketplace\shared\src\lib\lualegacypurchase.cpp`
- `0x9EBF392C` (ascii): `GetPointsOffer Failed!`
- `0x9EBF3950` (ascii): `GetPointsOffers Failed!`
- `0x9EBF3968` (ascii): `PurchaseOffer Failed!`
- `0x9EBF3980` (ascii): `_XOfferingPurchase failed`
- `0x9EBF39CC` (ascii): `The starting index for GetPointsOffers must be 1 or greater`
- `0x9EBF3A08` (ascii): `Xbox.Object.Marketplace.Subscriptions`
- `0x9EBF3A30` (ascii): `Xbox.Marketplace.Subscriptions`
- `0x9EBF3A50` (ascii): `Xbox.Object.Marketplace.UserSubscriptionDetails`
- `0x9EBF3A80` (ascii): `Xbox.Marketplace.UserSubscriptionDetails`
- `0x9EBF3AAC` (ascii): `Xbox.Object.Marketplace.SubscriptionDetails`
- `0x9EBF3AD8` (ascii): `Xbox.Marketplace.SubscriptionDetails`
- `0x9EBF3B00` (ascii): `Xbox.Object.Marketplace.PostalCodes`
- `0x9EBF3B24` (ascii): `Xbox.Marketplace.PostalCodes`
- `0x9EBF3B48` (ascii): `e:\bt\16d5f6\core\private\flash\marketplace\shared\src\lib\xonlineadapter.h`
- `0x9EBF3D14` (ascii): `ResponseFlags`
- `0x9EBF3D24` (ascii): `RelatedOfferId`
- `0x9EBF3D78` (ascii): `TitleName`
- `0x9EBF3D84` (ascii): `TitleCategories`
- `0x9EBF3D94` (ascii): `TitleId`
- `0x9EBF3DC4` (ascii): `OfferType`
- `0x9EBF3DD0` (ascii): `OfferName`
- `0x9EBF3DDC` (ascii): `_XOfferingSubscriptionEnumerate`
- `0x9EBF3FBC` (ascii): `OfferingDetails`
- `0x9EBF4058` (ascii): `RenewalOfferDetails`
- `0x9EBF406C` (ascii): `CurrentOfferDetails`
- `0x9EBF4080` (ascii): `RenewalOfferId`
- `0x9EBF4090` (ascii): `RenewalOfferStatus`
- `0x9EBF4120` (ascii): `CurrentOfferStatus`
- `0x9EBF4174` (ascii): `_XOfferingSubscriptionDetails`
- `0x9EBF41D8` (ascii): `GetResponse`
- `0x9EBF41E4` (ascii): `IsTitlePlayed`
- `0x9EBF4228` (ascii): `e:\bt\16d5f6\core\private\flash\marketplace\shared\src\lib\achievements.cpp`
- `0x9EBF42C0` (ascii): `IsContentPlayable`
- `0x9EBF42D4` (ascii): `GetXContentInfo`
- `0x9EBF4344` (ascii): `IsDownloaderInSingleItemMode`
- `0x9EBF4364` (ascii): `DownloadSingleItem`
- `0x9EBF4548` (ascii): `Xbox.Marketplace.Downloader`
- `0x9EBF4568` (ascii): `e:\bt\16d5f6\core\private\flash\marketplace\shared\src\lib\backgrounddownloader.cpp`
- `0x9EBF4610` (ascii): `Unable to convert download item to content data`
- `0x9EBF4640` (ascii): `Unable to cache mapping information for Legacy Offer ID`
- `0x9EBF469C` (ascii): `GuideMarketplaceTest`
- `0x9EBF4804` (ascii): `CatalogPriceToNumber`
- `0x9EBF4870` (ascii): `e:\bt\16d5f6\core\private\flash\marketplace\shared\src\lib\luapurchase.cpp`
- `0x9EBF4950` (ascii): `offerId`
- `0x9EBF4958` (ascii): `expected table of offers`
- `0x9EBF4B54` (ascii): `NormalizeTitleId`
- `0x9EBF4B7C` (ascii): `CheckTitleIdPublisher`
- `0x9EBF4B94` (ascii): `AreTitleIdsEqual`
- `0x9EBF4BBC` (ascii): `GetMarketplaceCounts`
- `0x9EBF4C54` (ascii): `GetCurrentTitleId`
- `0x9EBF4C68` (ascii): `GetXStorageDownloader`
- `0x9EBF4CD8` (ascii): `GetLegacyOfferIdFromGuid`
- `0x9EBF4CF4` (ascii): `GetFusionTitleId`
- `0x9EBF4D08` (ascii): `GetOfferGuid`
- `0x9EBF4D18` (ascii): `GetMarketplaceRequestFlagsStringArray`
- `0x9EBF4E10` (ascii): `e:\bt\16d5f6\core\private\flash\marketplace\shared\src\lib\mpsharedutils.cpp`
- `0x9EBF4FF0` (ascii): `TotalOffers`
- `0x9EBF4FFC` (ascii): `NewOffers`
- `0x9EBF5008` (ascii): `GetMarketplaceCounts failed!`
- `0x9EBF5028` (ascii): `XContentGetMarketplaceCountsEx API failed.`

## Limits

- Direct call scan covers PPC branch-and-link calls to import thunks inside PDATA functions; indirect calls and runtime-resolved dispatch are not covered.
- XAM and xboxkrnl names come from pinned Xenia export tables; dashboard imports are mapped to addresses but remain unnamed.
- String hits are static data only and do not prove that a string is used in the live Marketplace request path.
- No retail console requests or responses are modified or tested.
