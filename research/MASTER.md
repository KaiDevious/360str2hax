
#### 7.4 OpenPak replacement-Live path: important compatibility boundary

Reviewed OpenPak's `x360-kdc` protocol and deployment documentation (pinned repository revision `875636556296bf71cdeed291d7ba79636b10cc71`). This is a substantial reverse-engineering implementation of the 17559 MACS → XEAS → XETGS flow and the security-gateway transport. It documents DNS redirection of `xemacs.xboxlive.com`, `xeas.xboxlive.com`, and `xetgs.xboxlive.com`, followed by XRL service 25 for `GetLiveConfig.ashx`.

**Critical limitation for this project:** OpenPak's deployment guide explicitly says a real console must be provisioned with (1) a console certificate signed by the same CA trusted by that KDC and (2) firmware carrying the matching XMACS public key. It explicitly says the server does not accept Microsoft-signed certificates. Its development setup generates its own CA and console identity for Wharf; the Wharf test's `--console_ca_key` supplies the corresponding emulator identity. The guide's statement that a real 360 and Wharf hit the same endpoint is conditional on that matching provisioning, not evidence that an untouched retail console can authenticate to it.

The same docs describe the actual service-25 GetLiveConfig request as XRL 0x1300 carried through the security gateway after Live logon. Thus this is a useful confirmation of the secure-gateway dependency and a plausible replacement-Live architecture for specially provisioned consoles, but **not a DNS-only route for the stock Trinity/17559 console**. DNS redirection alone cannot replace the Microsoft-signed console certificate or the XMACS trust key embedded in stock firmware.

Additional protocol detail: a configured `SMRevision` must match the local 17559 revision (`126D69EB6CF3737C`) or XAM requests a system update; the OpenPak implementation therefore omits it unless deliberately configured. This is a configuration compatibility check, not a code-execution primitive.

Sources:
- https://github.com/openpak/x360-kdc/blob/875636556296bf71cdeed291d7ba79636b10cc71/docs/protocol.md
- https://github.com/openpak/x360-kdc/blob/875636556296bf71cdeed291d7ba79636b10cc71/docs/deploy.md
- https://github.com/openpak/x360-kdc/blob/875636556296bf71cdeed291d7ba79636b10cc71/example.env


## 12. New 2026 software entry-point research: ABadAvatar

A significant new lead changes the comparison of *known software entry points*, but does not satisfy the DNS-only constraint.

### 12.1 BadUpdate remains the privileged exploit, not the entry point

The upstream `grimdoomer/Xbox360BadUpdate` README confirms:
- the published retail build targets dashboard 17559;
- the current upstream trigger is Rock Band Blitz (Tony Hawk's American Wasteland is deprecated);
- the normal release requires a FAT32 USB drive containing the exploit files and payload;
- the exploit is non-persistent and its modified state ends at reboot or power-off.

The upstream repository is archived/read-only. This is a real 17559 software exploit, but it is not a network-triggered exploit and does not meet the user's no-USB/no-game-trigger constraints.

Source: https://github.com/grimdoomer/Xbox360BadUpdate

### 12.2 ABadAvatar removes the game requirement, not the local-data requirement

The original `shutterbug2000/ABadAvatar` README says the console must have the 17559 Avatar Update data and that the exploit payload is supplied separately in `BadUpdatePayload`. It uses dashboard avatar/profile handling as the entry point, rather than a game save. The README also warns to keep the console disconnected from Xbox Live while triggering it.

A later fork, `bibarub/Xbox360BadUpdate`, published `ABadAvatar v1.3-beta` on 29 August 2026 (updated 4 October 2026). Its release notes say:
- it ports the ABadAvatar entry point onto BadUpdate v1.3;
- Stage 1 searches local storage devices in order: USB, MU, then HDD;
- the release procedure initially unpacks the exploit to a FAT32 USB drive;
- the avatar profile and payload can subsequently be moved to HDD or a supported memory unit;
- the release remains beta, reports approximately 95% success in the author's testing, and warns that Kinect attachment at boot may reduce reliability;
- the maintainer explicitly instructs users to disconnect the console from the Internet before running it.

This is a meaningful advance for people who have local file-transfer/storage access: it removes the need to own a supported game and can eventually reside on HDD. But it does not show that an avatar exploit profile or its payload can be provisioned by DNS, Xbox messages, or ordinary network content. Its documented installation still begins with USB/local files. It is therefore **not currently testable under this project's constraints**.

Sources:
- https://github.com/shutterbug2000/ABadAvatar
- https://github.com/bibarub/Xbox360BadUpdate/releases/tag/avatar-v1.3-beta

### 12.3 Trinity compatibility and the misleading “softmod” impression

A 2026 technical write-up by dromzeh documents BadUpdate on a Trinity Xbox 360 S, but the author's console was dashboard 17526 and was updated to 17559 before using the exploit. This is useful real-world corroboration that Trinity hardware can run the 17559 chain after the required update; it is not evidence of DNS-only execution.

The write-up also explains why ABadAvatar can look like a boot-time softmod: the avatar/profile files persist on storage, but the patched kernel/hypervisor state is recreated at each boot. It remains a temporary runtime exploit, not a boot-chain replacement.

Source: https://dromzeh.dev/posts/xb360-exploit-chain/

### 12.4 What this means for the next DNS-only investigation

The newly identified avatar route makes one narrow question worth keeping open: can any *stock, authenticated, network-delivered* Xbox 360 profile/avatar mechanism cause the dashboard to ingest attacker-controlled avatar metadata in a way that reaches the ABadAvatar parser? The public ABadAvatar release documents local avatar/profile data and local payload lookup; it does not document an Xbox Live message, image, catalog, or DNS delivery route. Xbox 360 messages carrying ordinary images are not evidence that the dashboard treats those images as avatar profile packages.

Until a documented network-to-avatar-file import path is found, do not treat this as a viable DNS-only trigger. Do not test by sending malformed messages, changing DNS to arbitrary hosts, or connecting the console to Live with exploit files present. The release authors explicitly recommend disconnecting from the Internet during triggering.

**Updated conclusion:** There is now a game-free software entry point for 17559 (ABadAvatar), and Trinity has credible BadUpdate compatibility evidence. However, every documented working path still depends on locally provisioned avatar/profile data and a local payload. No DNS-only route, no-USB route, or remote-message-to-avatar exploit has been demonstrated.


## 13. ABadAvatar network-delivery audit: avatar update is not the exploit payload

This follow-up separates three different data classes that were easy to conflate:

1. **Official avatar runtime/update data.** The ConsoleMods Bad Update guide says the 17559 system update can supply the extra avatar data needed for ABadAvatar. It also says a console already on 17559 with working (non-gray) avatars already has this component, and that connecting to Xbox Live can install the normal system update. This means the *generic avatar runtime data* is not necessarily a permanent USB blocker.
2. **The exploit profile/avatar item.** The documented ABadAvatar setup separately installs a specially crafted profile under `Content/E0002FF78DFBDE7B/FFFE07D1/00010000/`. The 335,872-byte profile/avatar content is explicitly part of the prepared USB layout; the avatar item contains the injected Stage 0/1. The dashboard scans local profiles' avatars at the profile-selection screen. No source found documents Xbox Live, messages, Marketplace, or DNS as a way to deliver this crafted profile to the console.
3. **The exploit payload files.** Separate files under `BadUpdatePayload` are required, including stage binaries, `update_data.bin`, `xke_update.bin`, and a user-supplied `default.xex` (commonly FreeMyXe or XeUnshackle). The exploit's stage code reads these from the local payload path. The avatar item alone is not a complete all-in-one network payload.

The ConsoleMods filesystem documentation distinguishes the common public Marketplace download directory from per-profile directories. Public Marketplace downloads are normally Microsoft-signed LIVE/PIRS packages; per-profile files such as saves are commonly CON packages signed by the console. STFS documentation likewise describes LIVE/PIRS as Microsoft-signed and CON as console-signed. This creates a clear trust boundary: arbitrary DNS-hosted files cannot simply be substituted for the crafted profile or executable payload and accepted as trusted Marketplace content.

A normal Xbox Live profile download is not evidence that the ABadAvatar exploit profile can be delivered. The public instructions do not identify a profile-download endpoint or message attachment path that imports this specially crafted profile and its avatar data. Xbox 360 message image attachments are a separate media feature; no evidence was found that an image attachment is stored as a profile avatar item or parsed by the avatar update loader.

**New distinction for target testing:** if the user's existing 17559 dashboard already displays fully rendered avatars (not gray silhouettes), the generic avatar-update prerequisite is likely satisfied. That still does not install the crafted ABadAvatar profile or the separate stage/payload files. Thus it does not create a testable no-USB path.

Sources:
- https://consolemods.org/wiki/Xbox_360:Bad_Update
- https://consolemods.org/wiki/Xbox_360:Files_and_Directories
- https://github.com/EthanMeep/xboxwiki/blob/master/STFS.md
- https://github.com/shutterbug2000/ABadAvatar
- https://github.com/Yosyer21/USBadUpdate

### 13.1 Updated go/no-go

- Generic 17559 avatar data: may already be present or may be delivered by the official system update.
- Crafted ABadAvatar profile: documented as locally installed; no network delivery path demonstrated.
- Stage/payload binaries: documented as locally supplied; no stock dashboard network download path demonstrated.
- DNS-only execution on untouched Trinity 17559: still **NO-GO** on current public evidence.
- Safe, non-invasive check available on the console: inspect whether avatars render normally in the stock dashboard. This only establishes the generic avatar-data prerequisite; it does not test or activate the exploit.

## 14. Profile recovery and avatar-item import audit

This audit narrows the possible stock network import routes and corrects an important package-signature assumption.

### 14.1 CON profile signatures are not console-identity locks

The current Avatar Thrift Store reverse-engineering notes describe Xbox 360 profiles as CON packages whose certificate is checked against Microsoft's signing chain and whose package signature is verified against the certificate's public key. The notes explicitly state that the receiving console checks that the certificate is Microsoft-signed and that the signature matches; it does not require the profile to have been signed by that same receiving console. Profiles can therefore move between consoles.

**Correction to earlier wording:** a CON profile being console-signed does not, by itself, mean that it is cryptographically bound to the originating console. This removes one proposed objection to transferring a crafted profile. It does not show that the stock dashboard can fetch or import an arbitrary crafted profile from a DNS-controlled server.

Source: https://github.com/F4b1-/avatar-thrift-store

### 14.2 Stock profile recovery is account recovery, not arbitrary profile import

The documented stock dashboard flow includes a Download Profile / Recover Gamertag operation. Microsoft's archived KB article describes this as recovering the Xbox Live-enabled profile associated with the supplied Microsoft account credentials. It downloads the account's profile information from Xbox Live; it is not a general-purpose URL import, arbitrary STFS upload, or user-selectable profile-package installer.

The 17559 dashboard UI reverse-engineering project independently identifies the sign-in screen's Download Profile action and its recovery-intro page. This confirms the user-facing feature exists, but does not expose an arbitrary package source or a route for choosing a crafted profile.

Sources:
- https://www.betaarchive.com/wiki/index.php/Microsoft_KB_Archive/907333
- https://github.com/Trinculo54/XB360_DASH

### 14.3 Avatar Marketplace items are a different package class

The filesystem layout places avatar items in the public content tree under content type `00009000`, while profile data lives under each profile's `FFFE07D1/00010000` data path. The public Marketplace content directory normally contains LIVE/PIRS packages signed by Microsoft. This is distinct from the profile's CON package and its avatar/profile metadata.

The Avatar Thrift Store source further describes avatar items as LIVE packages, and explains that its ability to rewrite licenses and package hashes relies on a modded kernel tolerating the altered Microsoft signature. That is not behavior available on an untouched retail kernel. Community archives of avatar items also describe the packages as requiring XUID/license handling and local copying/import; they do not demonstrate that an avatar item can substitute for the ABadAvatar profile.

Sources:
- https://consolemods.org/wiki/Xbox_360:Files_and_Directories
- https://github.com/F4b1-/avatar-thrift-store
- https://www.youtube.com/watch?v=MsBmni2HoIQ
- https://consolemods.org/wiki/Xbox_360:360_Content_Manager

### 14.4 Result: no stock remote path to the crafted avatar profile

The audited stock paths currently resolve as follows:

| Candidate path | What it actually delivers | ABadAvatar profile delivery demonstrated? |
|---|---|---|
| Xbox Live profile recovery | The account's own authenticated Live profile | No |
| Avatar Marketplace download | A separately signed avatar-item package | No |
| Message image attachment | An image/media attachment | No |
| System avatar update | Generic avatar runtime/assets | No |
| DNS redirection | Hostname resolution to a chosen address | No |

No primary source found in this audit documents a stock dashboard feature that accepts an arbitrary remote CON profile, writes it into another profile's local directory, or imports message media as profile avatar metadata. The lack of a documented path is not proof that no bug exists; it means no safe, evidence-based DNS-only test can currently be proposed.

**Updated conclusion:** the crafted profile's CON signature is portable between consoles in principle, but stock Xbox Live recovery only retrieves the authenticated account profile, while Marketplace avatar items are a separate signed package type. The required payload binaries still need a demonstrated delivery/write path as well. DNS-only unsigned execution on untouched retail Trinity 17559 remains **NO-GO on current public evidence**.



## 15. Avatar Marketplace network-content path audit

A distinct stock network content surface was identified: Xbox 360 avatar items have public item identifiers and raw asset endpoints, and community tools can retrieve those assets from Xbox Live content servers and compile them into STFS packages. This is a real network-delivered content family and should not be conflated with ABadAvatar's crafted profile.

### 15.1 What the network path delivers

Community reverse-engineering documentation describes avatar item raw assets (including mesh/metadata and textures) fetched by item ID from `download-ssl.xboxlive.com`. A separate downloader project documents retrieving avatar item content from Xbox Live servers and compiling it into packages. These tools run externally; they do not establish that the retail dashboard accepts arbitrary server responses or that DNS can redirect its HTTPS requests.

Sources:
- https://github.com/killaketa/X360-Avatar-Tools
- https://github.com/killaketa/X360-Avatar-Tools/blob/main/README.md
- https://archive.vg-resource.com/thread-36913-post-658967.html

### 15.2 Retail trust boundary

The avatar-thrift-store reverse-engineering project identifies avatar items as `LIVE` STFS packages. The package contains license entries associated with profile XUIDs. Its license-unlocking operation changes package metadata and recomputes the header hash, but the Microsoft package signature then no longer matches; the project explicitly relies on a modded kernel tolerating that altered signature.

The STFS documentation independently identifies `LIVE` packages as Microsoft-signed Xbox Live content. Thus, changing DNS to serve a modified avatar item does not make that item acceptable to a stock retail kernel. A DNS redirect also does not by itself defeat HTTPS certificate validation for the documented `download-ssl` endpoint.

Sources:
- https://github.com/F4b1-/avatar-thrift-store
- https://github.com/EthanMeep/xboxwiki/blob/master/STFS.md
- https://archive.vg-resource.com/thread-36913-post-658967.html

### 15.3 Parser-surface distinction

Avatar item assets are consumed by the avatar rendering/editor pipeline, so this is a legitimate content-parser surface to understand. However, the available sources document asset retrieval and package construction, not a vulnerability in the stock 17559 avatar asset parser. A malformed or altered package would still face package-signature and transport trust checks before reaching that parser through the normal Marketplace path.

No source found in this audit demonstrates that the retail dashboard accepts unsigned raw avatar assets from an arbitrary DNS-selected host, imports them as a profile's ABadAvatar payload, or loads native executable code from an avatar item.

### 15.4 Result

| Question | Finding |
|---|---|
| Does a remote avatar-item content family exist? | Yes; public item IDs and raw asset endpoints are documented. |
| Does that prove stock dashboard accepts arbitrary remote assets? | No. External downloader tools are not proof of the console's request/validation path. |
| Are installed avatar items ordinary unsigned files? | No; they are documented as Microsoft-signed LIVE packages. |
| Can DNS alone forge the package signature or HTTPS identity? | No. |
| Does this deliver the ABadAvatar crafted profile or stage payload? | No demonstrated path. |
| Is there a demonstrated avatar-parser exploit from stock Marketplace content? | No. |

**Updated assessment:** avatar Marketplace downloads are a real remote content path, but the documented trust chain is Microsoft-signed LIVE packages over an HTTPS content endpoint. It does not presently supply a DNS-only unsigned-code route. The remaining useful source target would be the exact 17559 stock avatar-item download/verification and asset parsing call chain; absent a concrete parser flaw or bypass in that path, no safe retail-console test is justified.


## 16. XAM avatar API family: next reverse-engineering target

A cross-reference of the Xbox 360 XAM ordinal catalogue identifies a dedicated avatar API family. The listed exports include:

- `0x5DE` `XamAvatarGetManifestLocalUser`
- `0x5DF` `XamAvatarGetManifestsByXuid`
- `0x5E0` `XamAvatarGetAssetsResultSize`
- `0x5E1` `XamAvatarGetAssets`
- `0x5E3` `XamAvatarSetCustomAsset`
- `0x5E4` `XamAvatarSetManifest`
- `0x5E8-0x5EA` avatar asset enumeration functions
- `0x5F3` `XamAvatarGetAssetIcon`
- `0x5F5` `XamAvatarGetAssetBinary`
- `0x5F6` `XamAvatarReinstallAwardedAsset`
- `0x5F7` `XamAvatarGetInstalledAssetPackageDescription`

The same export catalogue lists `XamUserValidateAvatarManifest` at ordinal `0x207`, `XamLaunchAvatarEditor` at `0x7DB`, and `XamUserCreateAvatarAssetEnumerator` at `0x802`.

Source:
- https://github.com/emoose/xbox-reversing/blob/master/x360_imports.py

### 16.1 What can and cannot be inferred

The export names show that XAM separates avatar manifest operations, asset enumeration, asset retrieval, and an awarded-asset reinstall operation. This is a much more useful tracing target than treating all avatar activity as one Marketplace download function.

However, the export list is an ordinal/name catalogue. It does **not** provide function bodies, parameter contracts, call graphs, or proof that any of these routines accepts arbitrary network-originated data. In particular:

- `GetManifestLocalUser` sounds like a local profile lookup, but its exact implementation still needs tracing.
- `GetManifestsByXuid` may look up manifests by account identity; the name alone does not prove it contacts a server.
- `GetAssets` and `GetAssetBinary` may return assets already installed or cached locally; no remote-fetch behavior is established by the names.
- `SetManifest` and `SetCustomAsset` are potentially important write-side interfaces, but their caller authorization, input validation, and persistence behavior are unknown.
- `ReinstallAwardedAsset` is a promising network/content boundary to inspect, but the name does not establish whether it downloads a package, requests a license-bound reinstall, or only coordinates an existing content-store operation.

### 16.2 Independent manifest-format cross-check

The 360sona documentation describes an avatar manifest as a 1,000-byte description of the avatar's body, shape, colours, face, and worn item slots. It also documents that a gamertag lookup can return this manifest for rendering by an external SDK. This is a useful format-level distinction: a manifest describes an avatar's appearance and references items; it is not itself the full 3D asset package or the ABadAvatar executable payload.

The same 360sona developer guide says its local-console path reads a profile manifest through `XamAvatarGetManifestLocalUser`, while its separate online gamertag lookup is its own service. That guide is a third-party SDK's description, not proof of the native XAM implementation's internal call graph.

Sources:
- https://360sona.com/devs/docs/concepts/manifests
- https://360sona.com/devs/docs/guides/xbox360
- https://360sona.com/devs/docs/web-api

### 16.3 Priority trace plan

For a 17559 binary/decompilation, the useful next evidence is:

1. Resolve the actual function addresses for the avatar ordinals in the exact 17559 XAM build.
2. Trace callers of `XamAvatarSetManifest` and `XamAvatarSetCustomAsset`; identify whether they are reachable from dashboard UI, profile sync, or authenticated service responses.
3. Trace `XamAvatarReinstallAwardedAsset` into the content manager and determine whether the resulting package is verified as a Microsoft-signed LIVE package before installation.
4. Trace `XamAvatarGetAssetBinary` backwards to determine whether it reads only installed/cache content or can initiate a remote request.
5. Keep the profile manifest (small avatar description), avatar item package (signed Marketplace content), ABadAvatar crafted profile, and BadUpdate stage payload as four distinct data types.

No function body or retail 17559 call graph has yet been obtained in this audit. No remote-to-local avatar write primitive, parser vulnerability, or unsigned code path is demonstrated.

**Assessment:** this is a concrete and substantially narrower reverse-engineering target. It does not change the overall conclusion: DNS-only unsigned execution on untouched retail Trinity 17559 remains **NO-GO on current public evidence** until a real trust-boundary flaw is identified.


## 17. Marketplace shutdown and awarded-avatar reinstall path

Microsoft's official Xbox Wire announcement states that, after the Xbox 360 Store closure on July 29, 2024, users can continue to play and re-download content they previously purchased. The closure stopped new purchases through the Xbox 360 Store and Marketplace; it did not announce a shutdown of all owned-content delivery.

Source:
- https://news.xbox.com/en-us/2023/08/17/xbox-360-store-will-close-july-2024/

### 17.1 Relevance to avatar assets

This means the existence of a post-shutdown download path for an already-owned avatar item is plausible and consistent with Microsoft's stated policy. The XAM export catalogue's `XamAvatarReinstallAwardedAsset` (ordinal `0x5F6`) is therefore a useful API to investigate in the context of legitimate awarded-content restoration.

This does **not** establish that:
- the function accepts arbitrary item IDs or URLs;
- a user can cause it to fetch content not already awarded to their account;
- the downloaded bytes bypass HTTPS, license, STFS, or package-signature checks;
- avatar content can be converted into a profile manifest or ABadAvatar's crafted profile;
- any avatar asset parsing flaw exists.

### 17.2 What the store closure changes

The old storefront is no longer a route for acquiring new avatar items. Existing owned-content redownload is a different operation from browsing/purchasing new items. A DNS-only theory based on redirecting a new Marketplace purchase or substituting an arbitrary catalog item is therefore weaker than a theory involving the narrowly scoped reinstall of content already associated with the signed-in account.

### 17.3 Next evidence required

To decide whether this path has any security relevance, obtain the exact 17559 XAM implementation or a reliable call trace for `XamAvatarReinstallAwardedAsset`, then establish:

1. Whether it contacts a remote service or only invokes the content manager.
2. How the awarded item identity and account entitlement are obtained.
3. Which URL/host and transport security policy are used.
4. Whether the downloaded STFS package is verified before it is installed.
5. Whether the avatar renderer consumes only the verified installed package.

Until those facts are available, this is a research lead, not an exploit primitive.

**Assessment:** owned avatar redownload remains a legitimate network content path after the store closure, but no arbitrary-content import or unsigned-code path is demonstrated. DNS-only unsigned execution on untouched retail Trinity 17559 remains **NO-GO on current evidence**.


## 18. Avatar Editor redownload behavior and emulator-source check

### 18.1 Dashboard-initiated redownload is a real path, but entitlement-scoped

Historical Xbox 360 support guidance documents that a damaged/missing avatar award can be removed from storage and downloaded again by returning to the Avatar Editor's Awards section and selecting the relevant game/award. This establishes a genuine dashboard-initiated content-recovery workflow for awarded avatar items.

Sources:
- https://www.xboxachievements.com/forum/topic/245199-any-fix-for-missing-avatar-awards/
- https://gaming.stackexchange.com/questions/258526/recovering-earned-avatar-items

The evidence is historical community support guidance, not a current protocol trace. It describes recovery of an item already earned by a particular account/game, not arbitrary content acquisition. The item remains distinct from an ABadAvatar profile and from its separate exploit payload files.

### 18.2 Large public avatar-item archive does not create a stock import route

A 2025 archive video describes a collection of approximately 20,350 avatar items, with raw asset files and compiled STFS packages. Its described installation process requires external tooling to patch XUID/license data and then copy packages into the console's content directory (via USB/Horizon in the demonstrated workflow).

Source:
- https://www.youtube.com/watch?v=MsBmni2HoIQ

This is useful evidence that the underlying avatar catalogue can be archived and that compiled packages exist. It is not evidence of a stock dashboard URL-import function or a DNS-controlled package installer. The workflow depends on external preparation and local file transfer, both outside the user's constraints.

### 18.3 Independent homebrew implementation confirms the trust boundary

The Avatar Thrift Store project documents its own package workflow in detail:
- Avatar items are `LIVE` packages stored under the shared content tree in content type `00009000`.
- Its app reads local package files, patches license/XUID information and package hashes, then writes the result to the content folder.
- Its README explicitly says the Microsoft package signature no longer matches after this modification and that only modded kernels tolerate the changed signature.
- The project describes itself as running on jailbroken consoles and requires the user to supply avatar item packages.

Source:
- https://github.com/F4b1-/avatar-thrift-store

This is a particularly useful independent confirmation: changing an avatar item's license metadata is not a stock-console bypass. The project relies on a modded kernel for the modified package to be accepted.

### 18.4 Xenia is not a substitute source for retail XAM implementation

Xenia's current `xam_avatar.cc` source contains only stub implementations for `XamAvatarInitialize` and `XamAvatarShutdown`; it does not implement the retail avatar content pipeline or `XamAvatarReinstallAwardedAsset`.

Source:
- https://github.com/xenia-project/xenia/blob/master/src/xenia/kernel/xam/xam_avatar.cc

Therefore, Xenia cannot currently provide the missing implementation/call graph for the 17559 reinstall function. Treat emulator stubs as compatibility scaffolding, not evidence of retail behavior.

### 18.5 Updated assessment

The Avatar Editor's award-redownload path is a real network content path, but it is tied to an already-earned award and does not expose an arbitrary package import. Public archive workflows still require local file transfer and package manipulation. The independent homebrew implementation confirms that modified avatar package signatures require a modded kernel.

No stock 17559 arbitrary avatar-package installation primitive, signature bypass, vulnerable parser, or DNS-triggered code path has been demonstrated. The DNS-only goal remains **NO-GO on current public evidence**.


## 19. 17559 online system-extension loader: cache behavior and signature boundary

### 19.1 Exact demand-update behavior found in a 17559 reverse-engineering project

The public `lizardpeter/x360-decomp` project documents a trace of the original 17559 XAM demand-update path. Its `docs/live-service.md` records:

- XAM checks `\\sap\\online\\20446700\\<name>` (reported call site 17559 `0x817F5518`) using `NtQueryFullAttributesFile`.
- On a cache miss, it reports `80070490` and downloads the extension using the SHA-1 path named by the system online manifest.
- The trace says the newly downloaded extension is **not loaded in that same session**.
- A later cache-hit path reaches `XexLoadImage`.
- The project separately records that the console downloads `luaext.xex`, `Dash.Search.lex`, and `Dash.Social.lex` by SHA-1 from `download.xbox.com`, and that the console verifies their signatures.

Source:
- https://github.com/lizardpeter/x360-decomp/blob/f6acaf6f17c9fc2fa4fb26d9a9298ef578e80d97/docs/live-service.md

This is a reverse-engineering project's trace and implementation notes, not a physical test on the user's console. It is nevertheless specific to the 17559 XAM/dashboard code and materially narrows the suspected path.

### 19.2 The manifest is itself authenticated

The same trace documents that `XampDemandUpdateRefreshManifestDuringLogon` obtains the system online manifest through the downloader and validates it as a `CXamUpdateManifest`: an `xonm` body with an `XMNP` header and the system key-0 RSA signature, the same key used for `system.manifest`.

The trace also records that a first-logon console downloads the revision named by `UpdateUriRoot1`, while a previously signed-in console can retain the manifest in its system auxiliary partition. Thus DNS redirection can influence the destination host, but it does not by itself make an arbitrary manifest pass the signature validation.

### 19.3 The XEX has a separate executable trust check

The XEX2 format contains a security block with a 0x100-byte RSA signature, image metadata, digests, and per-page SHA-1 descriptors. The public XEX format reference documents this structure:
- https://reverseengineering.wiki/index.php/Format:XEX2_(Xbox_360_executable)

A separate Xbox 360 architecture reference explains that when a XEX is loaded, the kernel asks the hypervisor to check its signature; the hypervisor only marks the code executable after that check succeeds:
- https://github.com/flipacholas/Architecture-of-consoles/blob/master/articles/xbox-360.Rmd.md (sections around lines 684-686 and 1011-1014)

The second source is a general architecture explanation rather than a disassembly of the exact 17559 demand-update caller. Combined with the 17559 trace's explicit note that the console verifies the downloaded extension signatures, it supports the conclusion that the cache path is not an unsigned-XEX loader.

### 19.4 Two independent integrity boundaries

The observed pipeline has at least two separate authenticated objects:

1. **System online manifest:** signed with the system key, and supplies the expected content hashes/paths.
2. **Downloaded executable:** selected by the signed manifest's SHA-1 and separately subject to XEX signature verification by the console's executable-loading trust chain.

A DNS redirect alone changes name resolution; it does not create a valid Microsoft-signed system online manifest or Microsoft-signed XEX. Serving different bytes at the expected URL would fail the expected digest and/or executable signature checks.

### 19.5 Important cache nuance

A cache miss does not immediately load the newly downloaded extension in the same session, according to the 17559 trace. This corrects a simplistic interpretation of the earlier cache discussion: merely arranging for bytes to land in the online-extension cache does not demonstrate same-session execution. On a later cache hit, the dashboard reaches `XexLoadImage`, where the executable trust boundary still applies.

### 19.6 Assessment and remaining gap

This is the strongest direct evidence so far against the online-extension-loader theory. The extension cache is a real network-to-disk path, but the manifest is signed, the expected file digest is authenticated by that manifest, and the XEX is independently signature-checked before execution. No cache substitution, hash collision, signature bypass, or exploitable parser behavior has been demonstrated.

Remaining research gap: obtain an exact 17559 disassembly/call trace of the XEX verification result from the specific demand-update cache-hit call site through the hypervisor verification interface. The current sources support the trust boundary but do not document every instruction in that call chain.

**Assessment:** no DNS-only unsigned execution path is demonstrated here. The online-extension route is now **strongly disfavored** absent a specific defect in manifest validation, digest handling, or the XEX verification boundary. Overall status remains **NO-GO on current public evidence**.


## 19. 17559 online system-extension demand-update trace

A newly inspected reverse-engineering project, `lizardpeter/x360-decomp`, documents a trace of the original 17559 dashboard's online system-extension loader. Its source identifies the demand-update path as `XDemUpd` at 17559 address `0x817F5518`.

Sources:
- https://github.com/lizardpeter/x360-decomp/blob/f6acaf6f17c9fc2fa4fb26d9a9298ef578e80d97/docs/live-service.md
- https://github.com/lizardpeter/x360-decomp/blob/f6acaf6f17c9fc2fa4fb26d9a9298ef578e80d97/tools/stage_system_aux_partition.py
- https://github.com/lizardpeter/x360-decomp/blob/f6acaf6f17c9fc2fa4fb26d9a9298ef578e80d97/tools/stage_system_ext_modules.py
- https://github.com/proferabg/ManifestParser/blob/4333b28383788edc304247e564c77c1d2e460f18/examples/17559/system.online.manifest.txt

### 19.1 Observed cache/load sequence

The project's run notes describe this sequence for the 17559 dashboard:

1. The demand-update fetcher checks `\\sap\\online\\20446700\\<name>` using `NtQueryFullAttributesFile`.
2. On a missing file, the request reports `0x80070490`.
3. XAM downloads the named extension from `download.xbox.com` using the SHA-1 content path specified by the system online manifest.
4. The downloaded file is placed in the cache.
5. The missing-file request does not load it in that same session; a later request can find it in the cache and call `XexLoadImage`.

The trace records this for `luaext.xex`, `Dash.Search.lex`, `Dash.Social.lex`, and `Dash.MP.ContentExplorer.lex`; `Dash.MP.Core.xex` is also staged as a system online extension.

### 19.2 Why DNS substitution alone does not defeat this path

The system online manifest is itself an `XMNP` manifest with an `xonm` body and is verified with the same Microsoft system key 0 used for `system.manifest`. The extension hashes are named by that authenticated manifest. The staging script independently checks each original extension against the SHA-1 digest named by the manifest before placing it in the expected cache path.

The project’s trace notes that the console checks the extension's signature. The later cache-hit path reaches `XexLoadImage`, which is the native executable loader. The 17559 kernel configuration independently identifies the retail `XexLoadImage` entry at `0x8007D7C0`.

Consequently, redirecting `download.xbox.com` through DNS can redirect the network destination but does not give the replacement server authority to change the Microsoft-signed manifest, its expected extension hash, or the XEX signature. Serving arbitrary bytes under the expected URL would not make them match those trust checks.

### 19.3 Important limits

This evidence substantially narrows the demand-update hypothesis, but it is not a complete instruction-level audit of every branch inside the 17559 XEX loader. The exact retail signature-validation call chain for each extension type remains a separate reverse-engineering task. The source project also uses a hosted/recompiled environment for some experiments; its run notes distinguish those experiments from observations of the original XAM behavior.

No cache poisoning, hash bypass, signature bypass, or unsigned XEX execution route is demonstrated by this path.

**Assessment:** the online-extension loader is a real DNS-reachable download path, but its content identity is anchored by a Microsoft-signed manifest and the executable loader's signature policy. No DNS-only unsigned-code route is demonstrated. This target is lower priority unless a specific flaw is found in the manifest/hash verification or cache integrity logic.


## 20. System online manifest refresh: revision and cache decision points

Further source cross-referencing in the 17559 decompilation project identifies separate decision points in the system-online-manifest refresh path:

- `XamUpdate::CheckSOMRevision` at `0x8168C110` is instrumented as the revision comparison.
- `XampDemandUpdateRefreshManifestDuringLogon` is instrumented around `0x8168BD60`.
- The refresh task at `0x8168D070` loads a cached manifest through `0x8168C280` or downloads one through `0x8168CC38` (`CGenericDownloader`).
- The resulting object is validated as a `CXamUpdateManifest`, with an `XMNP` header and `xonm` body, using the same system key 0 signature as the 17559 system manifest.

Sources:
- https://github.com/lizardpeter/x360-decomp/blob/f6acaf6f17c9fc2fa4fb26d9a9298ef578e80d97/tools/instrument_metro_profile.py
- https://github.com/lizardpeter/x360-decomp/blob/f6acaf6f17c9fc2fa4fb26d9a9298ef578e80d97/docs/live-service.md
- https://github.com/lizardpeter/x360-decomp/blob/f6acaf6f17c9fc2fa4fb26d9a9298ef578e80d97/services/live/server.py

### 20.1 What the current evidence establishes

The server implementation's comments describe the Live Hive `SOMRevision` as naming the system online manifest the console must have. XAM compares that revision with the last-applied revision and uses the cache path `\\sap\\online\\system.online.manifest.<revision>`; if it needs another revision, it requests the manifest under `<UpdateUriRoot1>/fffe07d1/manifests/<revision>/system.online.manifest`.

The decompilation project's pinned revision `0D1C80138EC7534F` is a genuine cached manifest, 6,580 bytes, and is documented as verified with system key 0. The project explicitly notes that only Microsoft can sign a new manifest.

### 20.2 Remaining audit gap

The available source notes and instrumentation identify the important functions and branch points, but do not yet provide a complete instruction-by-instruction reconstruction of:
- the exact comparison semantics for the Live Hive revision string versus the manifest's embedded revision;
- every error and fallback branch for malformed, stale, or truncated cached/downloaded manifests;
- whether the downloaded manifest is written to the cache before or after the signature check, and whether any temporary file can be consumed by another path;
- all callers of the cached-manifest loader outside the normal logon refresh task.

Those are the remaining questions worth answering from the exact 17559 binary. They are not evidence of a flaw. A DNS server can influence the response source and timing, but it cannot produce a new manifest that verifies under Microsoft's system key.

### 20.3 Assessment

This refresh path is a high-value trust boundary because the signed manifest defines the online system extension inventory. Current evidence shows both revision selection and Microsoft signature validation, with a genuine signed cached manifest as the baseline. No manifest forgery, cache-before-verification exploit, rollback flaw, or DNS-only unsigned execution path has been demonstrated.

Next research should prioritize static call-site and branch tracing around `0x8168C110`, `0x8168C280`, `0x8168CC38`, and the `CXamUpdateManifest` verification routine, using only the exact 17559 build. Do not infer behavior from symbol names or hosted SDK shims.


## 21. System online manifest: revision field and verification evidence

A further source pass narrowed the manifest parser and revision comparison.

### 21.1 Manifest body layout

The 17559 reverse-engineering project's staging code documents the signed manifest structure as:
- `XMNP` at file offset `0x00`;
- body begins at `0x138`;
- body magic is `xsym` for the system manifest or `xonm` for the system online manifest;
- the revision is a 64-bit value at body offset `+0x18`.

The code attributes the body interpretation to `CXamUpdateManifest::ValidateAndAssignBody`. The system online manifest's signature is checked using the same system key 0 as the system manifest.

Sources:
- https://github.com/lizardpeter/x360-decomp/blob/f6acaf6f17c9fc2fa4fb26d9a9298ef578e80d97/tools/stage_system_ext_partition.py
- https://github.com/lizardpeter/x360-decomp/blob/f6acaf6f17c9fc2fa4fb26d9a9298ef578e80d97/services/live/server.py
- https://github.com/lizardpeter/x360-decomp/blob/f6acaf6f17c9fc2fa4fb26d9a9298ef578e80d97/docs/live-service.md

### 21.2 Revision comparison call site

The project's instrumentation maps the comparison inside `XamUpdate::CheckSOMRevision` to `0x8168BFE0`, with the routine result observed at `0x8168C110`. It also maps the logon refresh request at `0x8168BD60`, followed by the refresh task at `0x8168D070`.

Source:
- https://github.com/lizardpeter/x360-decomp/blob/f6acaf6f17c9fc2fa4fb26d9a9298ef578e80d97/tools/instrument_metro_profile.py

This provides a more exact comparison site than the earlier high-level notes. It still does not reveal the full comparison semantics (for example, rollback policy, equality handling for malformed values, or whether any secondary state participates).

### 21.3 What remains unproven

The source set identifies the parser's expected header/body format, the revision field, the comparison site, the cache/download functions, and the signature policy. It does **not** yet show the complete instruction-level order of:
1. receiving downloaded bytes;
2. validating the XMNP header and body;
3. verifying the RSA signature;
4. persisting the manifest to the system auxiliary partition;
5. making the object available to other callers.

No evidence currently shows that unverified bytes are written to a cache location that a later trusted caller consumes. Do not describe cache-before-verification as a vulnerability unless the exact 17559 control flow proves it.

**Assessment:** the manifest refresh path has a well-defined signed structure and an identified revision-comparison site. The remaining work is precise control-flow reconstruction, not speculative DNS testing. No signature bypass, rollback weakness, cache poisoning, or DNS-only unsigned-code execution has been demonstrated.


## 22. RefreshOnlineManifest caller-level trace points

A closer read of the 17559 instrumentation map adds two useful distinctions to section 21:

- `XamUpdate::CheckSOMRevision` compares the Live Hive revision in `r3` against the console-side value in `r30` at `0x8168BFE0`.
- The result is observed at `0x8168C110`, with `r29` holding the result and `r31` pointing to the update-needed word.
- The refresh task is `0x8168D070`; the caller records the cached-load result at `0x8168D144` and the download result at `0x8168D158`.
- The underlying cache loader is identified at `0x8168C280`; the downloader at `0x8168CC38`.

Source:
- https://github.com/lizardpeter/x360-decomp/blob/f6acaf6f17c9fc2fa4fb26d9a9298ef578e80d97/tools/instrument_metro_profile.py

These are caller-level instrumentation points. They show where outcomes are observed, but they do not instrument the internal file-write or signature-verification instructions. In particular, the `cached` and `download` labels identify result checkpoints, not proof that the downloaded object is persisted before validation or vice versa.

The auxiliary-partition staging script independently documents the intended persistent name as `\\sap\\online\\system.online.manifest.<revision>`, and describes it as a Microsoft-signed original copied from a console cache:
- https://github.com/lizardpeter/x360-decomp/blob/f6acaf6f17c9fc2fa4fb26d9a9298ef578e80d97/tools/stage_system_aux_partition.py

**Assessment:** this narrows the exact comparison and caller checkpoints but does not expose a trust-boundary defect. No cache-poisoning or DNS-only execution claim is justified by these observations.


## 23. Distinguish host-side manifest tests from retail XAM verification

A review of the 17559 reconstruction project's auxiliary-partition tooling found an important scope boundary:

- `tools/stage_system_aux_partition.py` extracts the revision from the `XMNP` / `xonm` structure and stages a pinned manifest copied from a console cache. Its local `revision()` helper checks the magic values and reads the revision; it does not perform RSA verification.
- `tests/test_system_aux_partition.py` builds a synthetic byte array containing only the `XMNP` header, `xonm` body marker and revision field. The tests verify revision parsing and server-side cache naming. They do not test the console's signature verifier or the retail XAM's download/cache ordering.
- The test's dummy manifest is deliberately not a signed retail manifest. Its successful use in these host-side tests must not be interpreted as evidence that a stock Xbox accepts unsigned manifests.
- The service test checks that the hosted server returns a configured byte string for a known update URL; it does not establish what the console does with those bytes after receipt.

Sources:
- https://github.com/lizardpeter/x360-decomp/blob/f6acaf6f17c9fc2fa4fb26d9a9298ef578e80d97/tools/stage_system_aux_partition.py
- https://github.com/lizardpeter/x360-decomp/blob/f6acaf6f17c9fc2fa4fb26d9a9298ef578e80d97/tests/test_system_aux_partition.py
- https://github.com/lizardpeter/x360-decomp/blob/f6acaf6f17c9fc2fa4fb26d9a9298ef578e80d97/services/live/server.py

**Assessment:** this closes a possible false lead: permissive host-side parsing is not a console trust bypass. The open question remains the original 17559 XAM's internal download completion, signature-validation and persistence order. No retail signature bypass or DNS-only code execution has been demonstrated.


## 24. Manifest downloader trace scope and comparison with the EPIX signature path

A further source pass checked whether the public 17559 reconstruction project actually contains the internal implementation of the system-online-manifest downloader or parser, rather than only naming their call sites.

### 24.1 What the source actually exposes

At the pinned lizardpeter/x360-decomp revision f6acaf6f17c9fc2fa4fb26d9a9298ef578e80d97:

- docs/live-service.md records the observed refresh behavior: the logon refresh task loads a cached online manifest or calls the downloader at 0x8168CC38, identified as CGenericDownloader, and then validates a CXamUpdateManifest with an XMNP header, xonm body and system key-0 signature.
- tools/instrument_metro_profile.py adds observations at caller checkpoints: refresh request 0x8168BD60, revision comparison 0x8168BFE0, cached-load result 0x8168D144, and download result 0x8168D158.
- tools/stage_system_aux_partition.py parses the manifest magic/revision and stages a genuine cached manifest. It is a host-side preparation tool, not the retail XAM validator.
- The public search of that repository for CGenericDownloader, ValidateAndAssignBody, and the relevant addresses surfaced the documentation, instrumentation and host-side staging helpers, but not an instruction-level body for the downloader or the retail signature-validation routine.

Therefore the current public evidence identifies the trust policy and caller-level control points, but it does not establish the exact instruction order of download completion, signature verification, file creation/write, and cache publication. The cache-before-verification hypothesis remains unproven; so does any claim that the download path skips verification.

Sources:
- https://github.com/lizardpeter/x360-decomp/blob/f6acaf6f17c9fc2fa4fb26d9a9298ef578e80d97/docs/live-service.md
- https://github.com/lizardpeter/x360-decomp/blob/f6acaf6f17c9fc2fa4fb26d9a9298ef578e80d97/tools/instrument_metro_profile.py
- https://github.com/lizardpeter/x360-decomp/blob/f6acaf6f17c9fc2fa4fb26d9a9298ef578e80d97/tools/stage_system_aux_partition.py

### 24.2 EPIX is not a transferable manifest bypass

The same reconstruction project documents a separate retail EPIX path. The dashboard requests its homepage with flags 0x723; bit 0x100 causes the reader to verify the XSigner signature through XamVerifyXSignerSignature. The unsigned-content acceptance flag 0x2000 is recognized by the reader, but the retail homepage request does not set it. The project's enhanced-build experiment explicitly adds that flag only under an opt-in environment setting; the faithful/retail path remains unchanged.

This demonstrates that an unsigned-content mode exists for a particular dashboard download API, not that it is globally enabled or that it applies to CXamUpdateManifest, XEX loading, STFS packages, or other download consumers. The system-online-manifest path is separately documented as using the system key-0 signature.

Source:
- https://github.com/lizardpeter/x360-decomp/blob/f6acaf6f17c9fc2fa4fb26d9a9298ef578e80d97/enhanced/metro_unsigned_epix.hpp
- https://github.com/lizardpeter/x360-decomp/blob/f6acaf6f17c9fc2fa4fb26d9a9298ef578e80d97/docs/live-service.md

### 24.3 Assessment and next evidence threshold

No new DNS-only execution path has been found. The manifest downloader remains a real network input and a legitimate static-analysis target, but a credible lead now requires one of the following from the exact 17559 retail binary: a demonstrable parser flaw reachable before authentication, a signature-verification error path that accepts invalid data, a cache-publication ordering defect with a later trusted consumer, or a separate caller that intentionally uses weaker validation. Merely controlling DNS, serving a synthetic manifest, or observing permissive host-side tests does not meet that threshold.

Assessment: no safe or evidence-based console experiment is justified at this point. Overall DNS-only unsigned execution remains NO-GO on current public evidence.


## 25. Independent confirmation of EPIX Lua-script signatures and the retail staging-mode limit

A primary technical write-up by Landairé (30 July 2024), describing earlier Xbox 360 retail-console research, independently documents the EPIX/XUI Lua delivery chain and its signature boundary.

### 25.1 What EPIX delivers

The write-up shows that dashboard EPIX manifests describe dynamic marketplace slots and channels. A slot can reference an EPIX item with format LUAXZP and a remote .lzp path; the example references a Beta Announcements Lua script. The article explicitly states that both the EPIX manifest files and the referenced XUI Lua scripts were RSA-signed and could not be modified in their normal retail flow.

This is important because it confirms that EPIX is more than static artwork: it can deliver dashboard Lua scripts. It also confirms that the script delivery is not an unsigned-code route by default. The 17559 reconstruction project's service code separately recognizes .lzp as an EPIX asset type, while its source notes identify .lzp items as Lua tile packages.

Sources:
- https://landaire.net/mitming-the-xbox-360-dashboard-for-rce-and-fun/
- https://github.com/lizardpeter/x360-decomp/blob/f6acaf6f17c9fc2fa4fb26d9a9298ef578e80d97/services/live/epix.py
- https://github.com/lizardpeter/x360-decomp/blob/f6acaf6f17c9fc2fa4fb26d9a9298ef578e80d97/docs/live-service.md

### 25.2 Staging mode is not a DNS-controlled switch

The same article explains that XamSetStagingMode changes a global used by XamVerifyXSignerSignature. It corrects an earlier interpretation: staging mode does not universally disable every signature check. The caller must also supply a flag allowing an untrusted signature in devkit/staging mode. The author notes that the retail dashboard's relevant caller no longer appeared to supply that flag.

This aligns with the pinned 17559 reconstruction evidence: the retail EPIX homepage request uses flags 0x723, requests XSigner verification, and does not set the dashboard's 0x2000 unsigned-content acceptance flag. The enhanced reconstruction adds that flag only as an explicit opt-in modification; it is not stock retail behavior.

Sources:
- https://landaire.net/mitming-the-xbox-360-dashboard-for-rce-and-fun/
- https://github.com/lizardpeter/x360-decomp/blob/f6acaf6f17c9fc2fa4fb26d9a9298ef578e80d97/enhanced/metro_unsigned_epix.hpp
- https://github.com/lizardpeter/x360-decomp/blob/f6acaf6f17c9fc2fa4fb26d9a9298ef578e80d97/docs/live-service.md

### 25.3 DNS implications and assessment

The historical MITM work relied on controlling a network path and mirroring genuine signed manifests and scripts. That can redirect which authentic content a retail dashboard sees, but it does not let a DNS operator forge the RSA/XSigner signature. The article's arbitrary Lua execution result depended on Preview Tool/staging-mode conditions and the appropriate caller flag; it was not achieved by DNS redirection alone on an ordinary retail dashboard.

For this project, the distinction is decisive: EPIX is a proven network-reachable script consumer, but the documented retail 17559 path enforces signature validation. No DNS-only method has been found to set staging mode, supply the missing untrusted-content flag, or bypass XSigner verification on an untouched Trinity console. A signed Lua script is also not equivalent to native unsigned XEX execution.

**Assessment:** EPIX/LUAXZP is now independently corroborated as a real dashboard script-delivery path, but its retail trust boundary remains intact. It is a closed lead for DNS-only unsigned execution unless new evidence identifies a stock-reachable signature-policy defect or a separate weakly validated script consumer. Overall status remains **NO-GO on current public evidence**.


## 26. Audit of network-delivered system-online executable extensions

A separate 17559 network-to-code path exists outside EPIX: XAM's system-online demand-update mechanism downloads dashboard extensions named by the system-online manifest.

### 26.1 Confirmed extension path

The pinned reconstruction documents these system-online extensions:

- `luaext.xex`
- `Dash.Search.lex`
- `Dash.Social.lex`
- `Dash.MP.ContentExplorer.lex`
- `Dash.MP.Core.xex`

The dashboard's demand-update fetcher checks the cache under `\\sap\\online\\20446700\\<name>`. On a cache miss it downloads the extension from `download.xbox.com` using the SHA-1 path named by the system-online manifest, stores it, and does not load it in that same request. A later request hits the cache and reaches `XexLoadImage`. The documented 17559 observation records the initial missing-file status, downloads, and absence of a same-request load.

Sources:
- https://github.com/lizardpeter/x360-decomp/blob/f6acaf6f17c9fc2fa4fb26d9a9298ef578e80d97/docs/live-service.md
- https://github.com/lizardpeter/x360-decomp/blob/f6acaf6f17c9fc2fa4fb26d9a9298ef578e80d97/tools/stage_system_aux_partition.py
- https://github.com/lizardpeter/x360-decomp/blob/f6acaf6f17c9fc2fa4fb26d9a9298ef578e80d97/tools/stage_system_ext_modules.py

### 26.2 Integrity and signature boundary

The system-online manifest is itself a Microsoft system-key-0-signed `XMNP` manifest. It names the expected SHA-1 for each online extension. The reconstruction's Live service checks that a served extension's bytes match the SHA-1 in its URL; its documentation separately states that the retail console checks the downloaded extension's signature. The manifest therefore supplies an authenticated expected digest, while the native module loader retains its own signature policy.

The service's SHA-1 check is only a host-side consistency check; it is not evidence of retail acceptance. Likewise, the project's use of recompiled modules in its hosted reconstruction is a compatibility technique and not proof that retail accepts unsigned modules. The public evidence does not show a hash mismatch accepted by XAM, a signature bypass, or a cache entry loaded before its validation.

Sources:
- https://github.com/lizardpeter/x360-decomp/blob/f6acaf6f17c9fc2fa4fb26d9a9298ef578e80d97/docs/live-service.md
- https://github.com/lizardpeter/x360-decomp/blob/f6acaf6f17c9fc2fa4fb26d9a9298ef578e80d97/services/live/server.py

### 26.3 Assessment

This is a stronger-confirmed network-to-code-loading path than a generic search for remote scripts: the retail dashboard requests named executable modules and later passes cached files to `XexLoadImage`. However, both the expected digest and the code-signing policy are authenticated independently of DNS. DNS redirection can change the network destination, but the evidence does not show it can change the manifest's expected digest or make an unsigned XEX/LEX pass the retail loader.

**Assessment:** confirmed network delivery and subsequent module loading; no demonstrated DNS-only integrity or signature bypass. This path remains closed as an unsigned-code route on current public evidence, though the exact retail instruction-level sequence of download, cache write, digest comparison and loader invocation is still a distinct trace gap.


## 27. Marketplace feed parser: confirmed protocol, unconfirmed client vulnerability

The 17559 reconstruction project documents a Marketplace data path used by `Dash.MP.Core.xex`. Its server-side implementation describes purchase history as:

- `POST /xbos/history.asmx/Query` through gateway service port 9.
- A form-encoded catalog-protocol body containing `UserPuid`, `MachinePuid`, `methodName=PurchaseHistory`, and paired `Names`/`Values` parameters.
- Catalog and purchase-history responses share a query engine whose feed fields include `feed`, `entry`, `totalItems`, and `numItems`.
- The catalog's `FindGames` response is an Atom XML feed with the Atom namespace and Marketplace `live:` metadata.

**Important distinction:** `services/live/marketplace.py` is the reconstruction's server-side response implementation. It is not the retail Xbox client parser and does not establish a memory-safety flaw. The actual retail parser remains a black-box/binary-analysis target.

Sources:
- https://github.com/lizardpeter/x360-decomp/blob/3951c8aba14899d648ce2f7a9c10e864d4d31ab3/services/live/marketplace.py
- https://github.com/lizardpeter/x360-decomp/blob/3951c8aba14899d648ce2f7a9c10e864d4d31ab3/docs/live-service.md

## 28. 17559 Marketplace and search extension inventory

The 17559 system-online module inventory identifies these relevant extensions:

| Module | Role documented by the reconstruction |
|---|---|
| `Dash.MP.Core.xex` | Marketplace core |
| `Dash.MP.ContentExplorer.lex` | Marketplace recommendation slots |
| `Dash.Search.lex` | Bing/search channel |
| `Dash.Social.lex` | Social channel |
| `luaext.xex` | Lua runtime for dashboard Lua tiles |

The pinned module metadata lists `Dash.MP.Core.xex` as 729,088 bytes and `Dash.MP.ContentExplorer.lex` as 1,347,584 bytes. The source hashes and import metadata are recorded in `target.toml` and `tools/stage_system_ext_modules.py` in the reconstruction repository.

A search of the public repository for the exact module names and likely parser terms surfaced module inventory, server behavior, and system staging documentation, but did not surface a source-level decompilation of the retail Marketplace XML/Atom parser. No retail parser flaw has been established.

Sources:
- https://github.com/lizardpeter/x360-decomp/blob/3951c8aba14899d648ce2f7a9c10e864d4d31ab3/tools/stage_system_ext_modules.py
- https://github.com/lizardpeter/x360-decomp/blob/3951c8aba14899d648ce2f7a9c10e864d4d31ab3/target.toml
- https://github.com/lizardpeter/x360-decomp/blob/3951c8aba14899ce2f7a9c10e864d4d31ab3/tools/stage_system_aux_partition.py

## 29. System-online module delivery: authenticated network-to-code path

The 17559 reconstruction documents XAM's demand-update mechanism for system-online extensions. It checks the system auxiliary partition cache under `\\sap\\online\\<version>\\<name>`. On a cache miss, it downloads a module from `download.xbox.com` using the SHA-1 path named by the system-online manifest, caches it, and the documented observed sequence does not load it until a later request.

The system-online manifest is an `XMNP` structure containing an `xonm` body and is signed with Microsoft system key 0. It names the expected extension hashes. The retail trust path therefore includes an authenticated manifest and module-signature validation; DNS control alone does not alter either.

This confirms a network-delivered executable-module path, but not an unsigned-code path. A host-side reconstruction's ability to stage or recompile modules is not evidence that retail 17559 accepts arbitrary modules.

Sources:
- https://github.com/lizardpeter/x360-decomp/blob/3951c8aba14899d648ce2f7a9c10e864d4d31ab3/tools/stage_system_aux_partition.py
- https://github.com/lizardpeter/x360-decomp/blob/3951c8aba14899d648ce2f7a9c10e864d4d31ab3/tools/stage_system_ext_modules.py
- https://github.com/lizardpeter/x360-decomp/blob/3951c8aba14899d648ce2f7a9c10e864d4d31ab3/docs/live-service.md

## 30. EPIX and XMan manifest roots

The 17559-era Live Hive configuration reconstructed by Xenia contains both legacy EPIX roots and newer XMan manifest roots:

- `http://epix.xbox.com`
- `http://epix-preview.xbox.com`
- `https://manifest.xboxlive.com/manifest`
- `https://manifest.xboxlive.com/manifest/preview`

The user previously reported that `epix.xbox.com` did not appear in their NextDNS observations, while `manifest.xboxlive.com` had appeared. This makes the newer manifest host a correlation lead, not proof that a particular EPIX request was made by the console. It may be shared by other dashboard/Live features.

EPIX/LUAXZP can deliver dashboard Lua/XUI content, but the documented retail path validates XSigner/RSA signatures. The historical preview/staging research does not establish that an untouched retail 17559 console accepts unsigned manifests or scripts. DNS redirection cannot forge the signature or bypass HTTPS certificate validation.

Sources:
- https://github.com/landaire/landaire.github.io/blob/59c79b8c79bc628a198cd16075eee26551654932/content/2024-07-30-mitming-the-xbox-360-dashboard-for-rce-and-fun.md
- https://github.com/lizardpeter/x360-decomp/blob/3951c8aba14899d648ce2f7a9c10e864d4d31ab3/docs/live-service.md
- https://github.com/lizardpeter/x360-decomp/blob/3951c8aba14899d648ce2f7a9c10e864d4d31ab3/tools/stage_system_ext_modules.py

## 31. IPTVHaxx: confirmed exploit family, incompatible with project constraints

Research published in December 2026 describes an IPTV-related hypervisor vulnerability affecting retail Xbox 360 dashboards including 17559. The demonstrated chain requires an IPTV-privileged executable to be loaded; the documented retail route uses a supported game/save path and USB payload delivery. A separate HFS+ boot-driver chain also requires USB at startup.

This is relevant evidence that 17559 has software exploit paths, but it is not a DNS-only trigger and does not satisfy the project's no-game/no-USB/no-hardware requirements. It must not be presented as a solution to this project.

Sources:
- https://github.com/landaire/landaire.github.io
- https://www.reddit.com/r/360hacks/
- https://consolemods.org/

## 32. Live Marketplace observation on the target console

**User-reported observation, 2026-12-17:** the Xbox 360 Marketplace opens and loads normally. This confirms that the user can reach the Marketplace UI at the time of testing. It does not yet confirm that an individual game's description, cover art, recommendations, or purchase-history feed all load, and it does not identify the exact network requests responsible.

The Marketplace feed/parser remains a research target because its client-side parsing behavior is not established by the server emulator. The next useful non-invasive observation is to open an individual game listing and note whether its text and artwork render. No malformed feed, DNS rewrite, or modified response should be attempted without first understanding the transport and signature boundaries.

## 33. Cross-console DNS redirection observation: scope limitation

**User-reported observation, 2026-12-17:** on an Xbox Series X, changing DNS allowed BedrockConnect to expose custom Minecraft Bedrock server navigation; official servers were not available through that route. This demonstrates that DNS-based service redirection can influence where a client connects or which server-selection experience it reaches.

It is a different console generation, application, protocol, and trust model. It does not show that Xbox 360 DNS redirection can load unsigned code, bypass TLS, or replace signed dashboard modules. Treat it only as a general proof that the user's DNS configuration can perform hostname-based redirection in at least one separate environment.

## 34. Current project status and evidence threshold

- Target remains an unmodified Trinity Xbox 360 Slim on dashboard 17559.
- Project constraint remains DNS-only, with no USB, game/save trigger, soldering, modchip, or local file-loading step.
- NextDNS rewrite behavior has been verified with harmless test hostnames, but the supplied console log batch did not show those test hostnames.
- Marketplace opens normally on the target console; detailed listing-content behavior is not yet confirmed.
- Marketplace Atom/XML parsing is a legitimate research lead, but the available public source is a server emulator, not the retail parser.
- EPIX/Lua and system-online executable downloads are real network content/code paths, but their documented retail trust checks remain intact.
- ABadAvatar and IPTVHaxx are real software exploit families but require local content, USB, or a game/save path and do not satisfy the project's constraints.
- No DNS-only arbitrary code execution has been demonstrated.

A lead should only be promoted to a plausible exploit when evidence identifies a stock 17559 network request, shows that attacker-controlled bytes reach a specific parser or loader, and demonstrates a reachable trust-boundary failure (for example, an actual signature-validation bypass or memory-safety flaw). Merely resolving a hostname to a different IP, serving a test document, or observing a server emulator is insufficient.


## 35. Marketplace catalog and artwork use plain HTTP: stronger DNS/MITM lead

A separate set of current community implementations gives more concrete detail about the Marketplace's public catalog and artwork endpoints.

### 35.1 Catalog endpoint and feed fields

The Omni360 project independently queries the public 360 catalog using:

`http://catalog.xboxlive.com/Catalog/Catalog.asmx/Query?methodName=FindGames`

Its request uses the same catalog parameter family seen in the 17559 reconstruction: `Locale`, `LegalLocale`, `Store`, `PageSize`, `PageNum`, `DetailView`, `OfferFilterLevel`, `UserTypes`, and `MediaTypes`. It parses Atom `entry` elements and Marketplace fields including `titleId`, `effectiveTitleId`, `fullTitle`, `reducedTitle`, `categories`, `numberOfRatings`, `ratingAggregate`, and `releaseDate`.

A separate XboxChef XBLMarketplace client lists the final dashboard user-agent string as `Xbox Live Client/2.0.17559.0`, and uses the same `catalog.xboxlive.com` host and `/Catalog/Catalog.asmx/Query` route. These are useful independent corroborations of the endpoint/protocol, but neither project is the retail dashboard's parser source.

Sources:
- https://github.com/JustGillin/omni360/blob/1bbed9eeb6f4e2b46c86b17a06f14ea697d9706a/tools/make_catalog_titles.py
- https://github.com/XboxChef/XBLMarketplace-For-PC/blob/5709a9c068c5f5c9a5962567dddc98e80703d28f/Constants.cs
- https://github.com/lizardpeter/x360-decomp/blob/3951c8aba14899d648ce2f7a9c10e864d4d31ab3/services/live/marketplace.py

### 35.2 Transport: plain HTTP is explicitly documented by independent clients

Omni360's `StoreArt.h` explicitly documents catalog details and Marketplace art as plain HTTP. Its `StoreArt.cpp` constructs the same HTTP catalog URL and uses a plain HTTP GET helper for Marketplace image assets. XboxChef's client also identifies the catalog host and download host separately.

The Xenia Live Hive source independently configures `CatalogUriRoot=http://catalog.xboxlive.com` and `CatalogCDNUriRoot=http://catalog-cdn.xboxlive.com`, both on port 80. This is emulator configuration evidence, not a direct packet capture from the user's console, but it aligns with the independent client implementations.

Artwork path documented by Omni360:

`http://download.xbox.com/content/images/66acd000-77fe-1000-9115-d802XXXXXXXX/1033/background.jpg`

The same directory may contain `screenlgN.jpg` screenshot files. Omni360's documentation says its own worker fetches these as plain HTTP. Its separate implementation also parses catalog details and decodes images, but that parser is Omni360's code and must not be mistaken for Microsoft's retail parser.

Sources:
- https://github.com/JustGillin/omni360/blob/1bbed9eeb6f4e2b46c86b17a06f14ea697d9706a/src/StoreArt.h
- https://github.com/JustGillin/omni360/blob/1bbed9eeb6f4e2b46c86b17a06f14ea697d9706a/src/StoreArt.cpp
- https://github.com/phforner0/Xendroid-Plus/blob/6e5400e6a2a5abafbbc17f3e7203e44ab57f2fb3/emulator-core/src/main/cpp/xenia/src/xenia/kernel/xam/xam_live_hive.cc

### 35.3 Security interpretation

Plain HTTP means the catalog/art response is not protected by TLS at that transport layer. On a network path where DNS and routing are controlled, the hostname could in principle be redirected to a test server. This is a stronger candidate for controlled content-substitution research than the HTTPS EPIX/XMan or signed system-module paths.

However, **plain HTTP does not equal code execution**. The evidence still does not establish:
- that the user's specific Marketplace screen on retail 17559 makes a request to this exact host during the observed session;
- the precise retail request URL and response parser implementation;
- whether the retail parser has a memory-safety flaw or unsafe interpretation of any field;
- whether other independent checks constrain accepted data;
- or any route from catalog text/artwork to native code execution.

The Omni360 parser is deliberately bounded in several ways, but that is only its own code. It cannot be used to infer the safety or vulnerability of `Dash.MP.Core.xex`.

### 35.4 Updated lead ranking

Marketplace catalog response handling is now a **stronger network-reachability lead** because the endpoint, request format, XML fields, and plain-HTTP transport are independently corroborated. It remains an **unconfirmed exploit lead** because the retail 17559 parser has not been recovered or shown vulnerable.

The safest next console observation is still ordinary browsing: open one individual game listing and report whether its title/description and cover artwork render. That helps distinguish a working catalog/details path from a home-screen shell. Do not inject malformed XML, replace artwork, or redirect the production catalog hostname yet.


## 36. Marketplace module boundary and signed extension delivery

The 17559 module staging data identifies `Dash.MP.Core.xex` (729,088 bytes; SHA-256 `b47f40d0e53fdb887b8a289c95e955fd81e2165354453a1becb129ec75829631`) as the Marketplace core, and `Dash.MP.ContentExplorer.lex` (1,347,584 bytes; SHA-256 `6ef972c81031f2b557bf9510afeaddc42145bc29b9a0eeddefd980ca52d51ea1`) as recommendation slots. The staging script records PDATA counts and import tables (1,174 and 59 functions respectively), but that is not a full decompilation of the retail XML parser.

More importantly, the system-online manifest names extension modules and XAM downloads missing modules from `download.xbox.com` by SHA-1. The manifest is a signed `XMNP`/`xonm` object verified with system key 0, and the downloaded modules are checked against manifest-listed SHA-1 values. DNS redirection alone therefore cannot replace these modules with arbitrary bytes. This separates the plain-HTTP Marketplace catalog data path from the signed executable-extension delivery path.

Sources: https://github.com/lizardpeter/x360-decomp/blob/3951c8aba14899d648ce2f7a9c10e864d4d31ab3/tools/stage_system_ext_modules.py ; https://github.com/lizardpeter/x360-decomp/blob/3951c8aba14899d648ce2f7a9c10e864d4d31ab3/tools/stage_system_aux_partition.py ; https://github.com/lizardpeter/x360-decomp/blob/3951c8aba14899d648ce2f7a9c10e864d4d31ab3/docs/live-service.md


## 37. Marketplace has separate catalog and purchase-history paths

The retail reconstruction documents two different transports. Catalog browsing / FindGames uses `http://catalog.xboxlive.com/Catalog/Catalog.asmx/Query?methodName=FindGames` and returns Atom XML; independent clients also document this endpoint as plain HTTP. Purchase history is different: `Dash.MP.Core` sends `POST /xbos/history.asmx/Query` through Xbox Live's secure gateway on service port 9, with `methodName=PurchaseHistory` and catalog-protocol Names/Values pairs. That request is inside the gateway association, not a normal DNS-routed request to the catalog host. The reconstruction says catalog and history answers are consumed by the same feed/query engine, but it does not provide a full decompilation of the retail parser.

Implication: the plain-HTTP catalog request is the DNS-relevant data path; purchase-history traffic is not equivalently controllable by DNS. A changed UI/catalog response is not code execution. Full report: `research/37-marketplace-two-network-paths.md`.

Sources: https://github.com/lizardpeter/x360-decomp/blob/3951c8aba14899d648ce2f7a9c10e864d4d31ab3/services/live/marketplace.py ; https://github.com/lizardpeter/x360-decomp/blob/3951c8aba14899d648ce2f7a9c10e864d4d31ab3/docs/live-service.md ; https://github.com/JustGillin/omni360/blob/1bbed9eeb6f4e2b46c86b17a06f14ea697d9706a/tools/make_catalog_titles.py


## 38. Retail Marketplace parser remains unanalyzed

Targeted public-repository searches found the Marketplace wire format and server-side history emulator, but no published function-level decompilation or memory-safety analysis of the retail `Dash.MP.Core.xex` XML/feed parser. The Python service emulator is server-side and must not be mistaken for the console's client parser; Omni360 is an independent catalog client, not the stock dashboard. Thus the HTTP catalog is still a DNS-influenceable data-path lead, but parser vulnerability and code execution remain unproven. Full report: `research/38-retail-marketplace-parser-research-gap.md`.


## 39. Marketplace module artifact check

A second search confirmed the pinned retail MP.Core binary identity and the separate ContentExplorer role, but did not find the obvious MP.Core/ContentExplorer import-table files or a function-level parser analysis at the candidate paths. The aggregate XHTTP import census does not identify calls made by MP.Core. The available `FindGames` references remain server-side reconstruction or independent client code. The retail parser is still untraced. Full report: `research/39-marketplace-module-artifact-check.md`.


## 40. Bing/Search channel path

Archived classic/2012 hub layouts show a BING channel dispatched to `channel://dash.search.lex/ShowIOTD`, with an `ImageURL` parameter pointing to `https://compass-ssl.xboxlive.com/...`. The 17559 `Dash.Search.lex` module is a separately delivered, manifest/hash-validated online extension (266,240-byte source; 290 PDATA functions; imports from dash, XAM, and kernel). DNS alone cannot replace that signed module or bypass TLS for the HTTPS image host. The exact retail request and parser behavior remain unconfirmed. Full report: `research/40-bing-search-channel-path.md`.


## 41. EPIX manifest signature gate

The documented retail 17559 dashboard requests `http://manifest.xboxlive.com/epix/en-US/dashhome.xml` roughly once per minute. Its Epix reader opens the file with signature-verification flags and calls `XamVerifyXSignerSignature` (XAM ordinal `0xB4A`); unsigned manifests are rejected and the dashboard falls back to `dashhome-offline.xml`. DNS redirection cannot forge the required Microsoft XSigner signature. Child assets may have separate validation paths, but their consumers and protections must be established individually. Full report: `research/41-epix-manifest-signature-gate.md`.


## 42. EPIX child-resource boundaries

EPIX layouts reference more than home XML: additional XML, images, video, and packages are fetched as separate child resources. The reconstruction identifies paths on `compass.xboxlive.com` and older `epix.xbox.com/shaXam`; its service maps these by asset ID and content type. The home `dashhome.xml` is signature-checked, but public evidence reviewed so far does not establish whether every child type is signed, hashed, or how each retail parser consumes it. No child-resource exploit is demonstrated. Full report: `research/42-epix-child-resource-boundaries.md`.


## 43. EPIX retail parser trace gap

Pinned 17559 instrumentation identifies the manifest reader (`9232F518`), status return, homepage fallback, slot-condition dispatch, and config-option parser. It does not trace child-resource URL resolution, validation, type dispatch, or consumers. Public `XmlDefReadManifest`/`deepasset` hits are in the server-side reconstruction, not a retail parser decompilation. Child-resource trust remains unknown; no exploit is demonstrated. See `research/43-epix-retail-parser-trace-gap.md`.


## 44. EPIX child-resource type inventory

The reconstructed EPIX service models `.jpg`, `.jpeg`, `.png`, `.wmv`, `.lzp`, and `.xml` child resources, with separate locale/name XML lookup and asset-path routing. `.lzp` is served as opaque `application/octet-stream`; its semantics are unknown. This is server-side reconstruction evidence only, not proof that the retail 17559 client uses each type or how it validates/consumes them. Full report: `research/44-epix-child-resource-types.md`.


## 45. LZP Lua tile package lead

The x360-decomp docs explicitly call `.lzp` resources Lua tile packages in historical 2012 EPIX test layouts (advertising, LiveTV, XpSlot); a 2011 preview names `Dashboard.Slot.Advertising.lzp`. These are preview/test examples, not proof current retail 17559 downloads LZP. `luaext.xex` is a separate signed/hash-checked system-online Lua runtime module. LZP container format, package integrity policy, and retail consumer path remain unknown. See `research/45-lzp-lua-tile-package-lead.md`.


## 46. Current EPIX LZP presence check

The pinned source describes the post-2024/current EPIX layout as the home plus two images, with no LZP mentioned. Explicit LZP tile-package references are attached to historical 2011/2012 preview/test layouts. The 2013 retail 2013 archive has 100 assets, but their extensions were not enumerated in the metadata checked, so LZP presence there remains unknown. No evidence yet that current retail 17559 downloads LZP. See `research/46-current-epix-lzp-presence-check.md`.


## 47. LUAXZP signature and staging-mode gate

Historical EPIX manifests explicitly tag `.lzp` resources as `LUAXZP` Lua/XUI tile packages. The 2024 reverse-engineering write-up says `XamVerifyXSignerSignature` verifies dashboard manifests and Lua scripts; Preview Tool's `XamSetStagingMode` enabled a staging/dev signature exception, but the author notes the dashboard no longer appeared to request that exception. This was a Preview Tool/staging-mode route, not a DNS-only retail route. Retail 17559's home manifest is independently confirmed to use XSigner verification. Exact child-LUAXZP retail call site remains untraced. See `research/47-luaxzp-signature-and-staging-gate.md`.


## 48. Unsigned EPIX override is a local patch, not a DNS bypass

Pinned `lizardpeter/x360-decomp` source `enhanced/metro_unsigned_epix.hpp` documents an opt-in build-time patch for the research dashboard. Stock 17559 requests EPIX home with flags `0x723`; the `0x100` bit invokes XSigner verification. The patch adds `0x2000` (unsigned-content mode) and separately calculates a SHA-1 digest for accepted unsigned content so the manifest reader can detect changes. This explains both the stock trust gate and an implementation detail of controlled modified-environment testing. It does not provide a remote trigger: DNS cannot change the dashboard's request flags or patch its digest buffer. No change to the stock retail DNS-only verdict. Full report: `research/48-unsigned-epix-override-is-local.md`.


## 49. Concrete LUAXZP child-package URLs in archived manifests

Archived EPIX manifests provide concrete `LUAXZP` child-package URL examples. `konroi/XboxArchive`'s archived `exl-HELP-on-360.xml` declares `luaext.xex` with the `LUAXZP` tag and includes an `EcNavToDashApp` action pointing to a historical plain-HTTP `compass.xboxlive.com/assets/...lzp` package, with `param2=LUAXZP`. A community content repository also contains an advertising `deepasset` tagged `LUAXZP`, but its package URL uses HTTPS on `compass-ssl.xbox.com`. These examples establish that manifests can reference Lua/XUI packages as child resources and that at least one historical package URL was plain HTTP. They do not establish a current stock 17559 request, the liveness of the historical URL, or the absence of package-level signature/hash checks. See `research/49-luaxzp-child-package-url-evidence.md`.


#### 7.50 LUAXZP child dispatch and validation gap

Historical archived EPIX XML pairs `EpixCmd` / `EcNavToDashApp` with a `.lzp` URL and `LUAXZP` type tag, including a plain-HTTP Compass URL. Targeted searches in the pinned 17559 `x360-decomp` repository did not expose a retail command handler, package-fetch path, or child-package validation routine. The server-side `EpixCmd` serializer is not the retail dispatcher. Separately, `luaext.xex` is the Lua runtime delivered as a signed system-online extension by SHA-1 from the signed system-online manifest; that does not settle the trust checks for downloaded LUAXZP content. Historical XML is not proof of a current 17559 response or current console request. Verdict remains unchanged: no DNS-only unsigned Lua execution or native code execution demonstrated. See [report 50](50-luaxzp-child-dispatch-and-validation-gap.md).


#### 7.51 LUAXZP signature-verification evidence

A full review of landaire's 2024 dashboard MITM/RCE write-up says `XamVerifyXSignerSignature` verifies dashboard manifest files and Lua scripts. Its correction is important: staging mode alone is not an unconditional bypass; unsigned acceptance requires the caller to pass a particular allow-untrusted flag, and the author says the relevant dashboard path no longer appeared to pass it. Community manifests also show `EcNavToDashApp` paired with a `.lzp` URL and `LUAXZP` type (and a stealth-server example uses a custom `.NiNJA` resource), but this does not disclose retail command implementation. This substantially strengthens the expectation of a signature gate on Lua content, while exact 17559 child-package call site/flags remain unknown. No DNS-only unsigned Lua execution demonstrated. See [report 51](51-luaxzp-signature-verification-evidence.md).

## 62. Retail 17559 MP.Core import and string census

The pinned Dash.MP.Core.xex source and decoded image passed SHA-256, base, size, entry-point, and PDATA-count checks. The decoded module has 1,174 PDATA functions, 312 imports (132 dashboard, 100 XAM, 80 kernel), 2,549 direct imported-thunk call sites, and 395 static string matches. Strings include /marketplacecatalog/v1/product, /Catalog/Catalog.asmx/Query, FindGames, FindGameOffers, HttpGet, HttpPost, and QueryResult. This confirms Marketplace/catalog and HTTP-related code/data are present in MP.Core, but string presence alone does not identify a live request or parser.

The 11 calls selected by the script's broad “network-named” keyword filter include content-management/background-download APIs. The obvious socket-init import is NetDll_WSAStartup at caller 0x9EC24F60; this is not itself evidence of catalog response parsing. No imported HTTP/XML parser API was identified. The generated analyzer covers direct PPC branch-and-link calls to import thunks and static string extraction; it does not yet calculate string xrefs, resolve indirect calls, or trace response buffers/parser calls. Thus report 62 is a verified import/string census, not a parser call graph or vulnerability finding. See research/62-mp-core/mp-core-analysis.md and its TSV tables.

Next: add PPC code/data cross-references for catalog/HTTP strings, disassemble the referencing functions, then trace request construction, response acquisition, bounds/length handling, allocation, and parser dispatch. Preserve the distinction between the NextDNS hostname observation and the static binary evidence. No production DNS rewrite or malformed response testing is justified yet.

## 14. Retail 17559 MP.Core string cross-references and object helpers

Reports 63–67 extend the report-62 census without changing its limits:

- Report 63 cross-references static Marketplace/catalog strings and pointer tables. The table contains `FindGames`, `FindGameOffers`, `/Catalog/Catalog.asmx/Query`, `/marketplacecatalog/v1/product`, `HttpGet`, `HttpPost`, `QueryResult`, and `xParseXml`.
- The `xParseXml` string pointer at `0x9EC4CEE4` is adjacent to a function pointer at `0x9EC4CEE8` resolving to `0x9EC19DC0`. This adjacency is a useful lead but does not prove that this function parses the live HTTP response.
- The `GetResponse` string references in functions `0x9EC0A6F0` and `0x9EC0A880` flow through generic named-property lookup helpers. The inspected operations look like generic property lookup and validation, not direct proof of HTTP response-body consumption.
- The helper trace of `0x9EC19DC0`, `0x9EC19D28`, `0x9EC1A7A0`, `0x9EC1C528`, and related functions shows structured-object construction and field processing. None has yet been proven to consume attacker-controlled Marketplace response bytes.
- Dashboard helper mappings resolved several imported property/object helpers to dashboard ordinals and functions. These are generic object/property routines, not a demonstrated network parser.

Raw pointer table: [MP.Core string pointers](63-mp-core-xrefs/mp-core-string-pointers.tsv). See the numbered 63–67 reports and generated traces for exact disassembly and address evidence.

## 15. Retail 17559 XAM network and XML-download path

Report 68 documents the XAM-side transport investigation:

- XAM source and decoded image identities are pinned; image base is `0x815F0000`, with 13,799 PDATA functions.
- `NetDll_XHttpOpenRequestUsingMemory` is exported at `0x8176BD28`; the dashboard import wrapper is at `0x92247B60`, with direct callers at `0x92436F28` and `0x9288C670`.
- The wrapper forwards through dispatcher `0x9293AFEC`.
- XHTTP request construction at `0x8176F8D0` builds request strings in a bounded internal buffer with a `0x8100` byte cap and observed length/capacity checks. No overflow has been confirmed.
- The XML download start path allocates and initializes an XML object, then `0x81778768` sets up an XHTTP request, response metadata query, and send/receive sequence.
- The response helper path includes buffered and stream-transfer operations, including `0x817726A8`. Existing inspected paths show bounds-aware copies and transfer-length checks, but the complete asynchronous state machine has not been exhaustively audited.
- The XML download path is a confirmed static XAM request setup chain. It is not yet proof that Marketplace catalog responses pass through this XAM XML object or that a vulnerable parser is reached.

The XAM DNS resolver is a separate open target: `NetDll_XNetDnsLookup` at `0x81741150` loads a global pointer at `0x81AC7C04` and branches through `0x81756F00` / `0x81759E70`. Its full resolver implementation remains untraced.

## 16. XML response object vtables — current lead

Report 69 records two XML-related vtable locations:

- `0x815F0B1C`, installed by initializer `0x81777AF8`.
- `0x815F0B78`, installed by initializer `0x81778658`.

The first table contains several small words that match XAM export ordinals, including `0x034D`, `0x0355`, `0x0353`, `0x0350`, `0x0357`, and `0x0351`. These must be resolved through the XAM export map rather than disassembled as absolute addresses.

Scanner correction commit `67aeccef39c33266c99ebaaeb6667ce69f995a8b` now resolves matching ordinals and disassembles the resolved export functions. It also extracts the second vtable. At the time of consolidation, the workflow artifact for that commit had not yet been confirmed, so the corrected output is pending verification.

Do not call these slots callbacks or parser methods until the resolved function bodies and virtual call sites prove their roles. Runtime object reachability and response-data flow are still unknown.

Focused report: [69 — XAM XML response vtable resolution](69-xam-xml-response-vtable-resolution.md).

## 17. Latest static-analysis priorities

1. Verify the corrected vtable workflow artifact and inspect both tables' resolved export functions.
2. Find virtual call sites and trace whether either XML object receives HTTP response bytes or parser results.
3. Trace `NetDll_XNetDnsLookup` through its global resolver pointer and helper branches.
4. Continue the full XHTTP asynchronous response and stream-buffer audit.
5. Keep the MP.Core Marketplace parser path distinct from the generic XAM XML download path unless a concrete call/data-flow link connects them.

**Updated conclusion:** The project has established static Marketplace-related strings and pointer tables in MP.Core, a static XAM XML-download/XHTTP request setup path, and two XML-related object vtables. These are research leads, not a demonstrated vulnerability. No DNS-only exploit, parser flaw, or code execution has been established.


## 18. Vtable address correction (2026-12-19)

A re-check of PPC `lis`/`addi` arithmetic found that the XML object initializers construct `0x81600B1C` and `0x81600B78`, not `0x815F0B1C` and `0x815F0B78`. The earlier vtable extraction read locations 0x10000 bytes too low. Its apparent export-ordinal matches and ASCII-like second-table values are invalid and are withdrawn.

Scanner correction commit `593139e3a02adfffc018b5a343473f9584243e85` now reads the two computed addresses. The corrected workflow output must be inspected before assigning meaning to any entries. The static XHTTP/XML transfer findings remain separate and are not invalidated by this address correction.

See [69 — XAM XML response vtable resolution](69-xam-xml-response-vtable-resolution.md). No vtable method, callback role, parser reachability, or exploit has yet been demonstrated.


## 19. Corrected XML vtable contents and response-buffer methods

The corrected artifact from run `50517335957` was successfully generated and uploaded (artifact `17321576919`), although the workflow's final Git commit step failed because another workflow pushed to `main` concurrently. The artifact is still valid output from the completed analysis step.

At the correctly computed `0x81600B1C`, the table contains absolute XAM code pointers. Notable targets include `0x81777C78`, `0x81777ED0`, `0x81778008`, `0x81778210`, and `0x81778570`. Their disassembly shows span processing, object-state checks, buffer allocation/copying at `+0x904), and range/offset accounting. This is a substantially stronger lead toward a structured response/download buffering object than the previous invalid extraction. It is not yet proof of Marketplace response delivery or an XML parser vulnerability.

The second address `0x81600B78` begins with two code pointers (`0x81778D68`, `0x81778700`), then zero words and path-like ASCII data such as `\\Device\\CdRom0`. Treat it as a two-entry interface followed by adjacent strings, not a 16-entry function table.

Scanner commit `e4b64a8391bb55f455d6cd43acaa3afe00648e4d` expands the vtable target disassembly to complete PDATA bodies. The new run must be checked. Virtual call sites and the network-to-object data flow remain unproven.

See [69 — XAM XML response vtable resolution](69-xam-xml-response-vtable-resolution.md).


## 20. Full XML vtable method disassembly captured

The follow-up scanner run `50517496891` uploaded artifact `17320854780`. It contains complete PDATA disassembly for the main vtable targets: `0x81777C78` (596 bytes), `0x81777ED0` (308), `0x81778008` (348), `0x81778168` (88), `0x81778210` (224), `0x817781C0` (76), `0x81778570` (232), and `0x81778D68` (76). The analysis and artifact upload succeeded; the workflow's final commit failed due to a concurrent push.

This confirms the full-method extraction, not the runtime call graph. Virtual call sites, object reachability, and a link to Marketplace response bytes remain to be established. See report 69.


## 21. XAM XML-download response data flow confirmed (Report 70)

The retail 17559 XAM XML-download API is now traced from setup through response reads:

- `NetDll_XmlDownloadStart` (`0x0097`) calls `0x81776A18`, which allocates a `0x95C` `XXML` object and initializes a primary object at vtable `0x81600B1C` plus a nested response object at `+0x904`, vtable `0x81600B78`.
- `0x81778768` opens an XHTTP session, registers callback `0x817786A8` through `NetDll_XHttpSetStatusCallback` (`0x00CE`), connects, opens a request, queries metadata, and sends the request with the nested object as request context.
- The XHTTP request initializer copies the session callback pointer and flags into the request object. The send path retains the supplied context at request offset `+0xDC`.
- The XHTTP response-read path `0x817726A8` invokes `0x81770E70`, which calls the registered callback with the context, status `0x00080000`, the read buffer, and the byte count. The status value matches the standard WinHTTP `READ_COMPLETE` constant and callback argument contract; the Microsoft API docs and public header mapping are linked in Report 70.
- The XML callback stores the read count and status in the nested object. `NetDll_XmlDownloadContinue` (`0x0098`) forwards to `0x817784E0`, which calls the 692-byte state machine at `0x81778A48`. That function performs XHTTP receive, header-query, and read operations and tracks cumulative/remaining bytes plus a capacity boundary.
- The public accessors return parse time from `+0x958` and received size from `+0x944`.

This establishes a static XHTTP response-data path for the XAM XML-download API. It does **not** establish that Marketplace or `marketplace-xb.xboxlive.com` uses this API, nor that the bytes reach MP.Core's separate `xParseXml` association. No parser vulnerability or code execution is demonstrated.

Next: trace callers of `NetDll_XmlDownloadStart` across dashboard modules, identify the consumer of the continuation buffer, connect or separate this API from MP.Core's parser, and continue auditing buffer ownership/state transitions.

See [70 — XAM XML download HTTP callback and continuation data flow](70-xam-xml-http-callback-dataflow.md).


## 22. MP.Core does not directly import XAM XmlDownload/XHTTP (Report 71)

Inspection of the complete 100-entry XAM import subset for the pinned retail MP.Core image found `NetDll_WSAStartup` and `NetDll_WSACleanup`, but no imports for XAM XmlDownload ordinals `0x0097–0x009B` or the XHTTP session/request/read APIs used by Report 70.

This is a meaningful negative boundary: the Report 70 XAM XML-download response path must not be presented as the Marketplace transport path. The absence of direct imports does not exclude dynamic resolution, a dashboard wrapper, a shared service, or another module, but none is currently proven.

MP.Core still contains catalog route strings, `HttpGet`/`HttpPost` method-table entries, and an `xParseXml`-adjacent function-pointer entry. Those clues point to a separate MP.Core-owned transport/parser trace. The next targets are the method-table dispatch and request-builder functions, the `NetDll_WSAStartup` caller at `0x9EC24F60`, and the `xParseXml` table entry at `0x9EC4CEE4/0x9EC4CEE8`.

See [71 — MP.Core XAM import boundary](71-mpcore-xam-import-boundary.md). No direct Marketplace-to-XAM-XmlDownload link, parser flaw, or DNS-only code execution is established.


## 23. MP.Core xParseXml-adjacent function traced (Report 72)

The pointer-context artifact places the `xParseXml` string at `0x9EC4CEE4` and an adjacent PDATA function pointer `0x9EC19DC0` at `0x9EC4CEE8`. The 192-byte function body calls generic dashboard property/object helpers, constructs an object through `0x9EC19D28`, configures it through `0x9EC1A7A0`, and passes it to another helper. The constructor allocates `0x28E0` bytes, initializes it, and performs an indirect virtual call.

This is a stronger, concrete function-level lead than table adjacency alone, but the semantic label remains unconfirmed: the function is not yet proven to be an XML parser, and the object is not proven to contain live Marketplace response bytes. It does not directly call the XAM XmlDownload/XHTTP API family. The next task is resolving the exact dashboard helper exports, finding table lookup/registration references, and tracing the catalog response into or away from this object.

See [72 — MP.Core xParseXml-adjacent function and object-construction path](72-mpcore-xparsexml-adjacent-object-path.md).
