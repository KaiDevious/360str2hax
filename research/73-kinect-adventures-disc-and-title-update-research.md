# 73 — Kinect Adventures! disc and title-update research

**Target:** retail Xbox 360 Slim Trinity, dashboard 17559  
**Research mode:** public metadata and preserved build records; no console modification or payload execution.

## Identity

Kinect Adventures! is a 2010 Xbox 360 title developed by Good Science Studio and published by Microsoft Game Studios.

- Title ID: `4D5308ED`.
- **User-identified physical disc:** Media ID `6D571F26` (Rev 1), read from the inner-ring marking `6D571F26-L1 1N`; the user separately corrected the mould/stamper marking to `IFPK 4K48`.
- The disc database maps `6D571F26` to mastering code `MS228502W0X11` and labels it Kinect Adventures! (Rev 1). The database entry lists the Rev 1 regional variants; the Media ID is the decisive match here.
- Redump's missing-DMI/SS index lists Media ID `6D571F26` as “Have files, but missing 7 DMI/SS.” This indicates that a disc-image file is represented in its records, but that the preservation record is incomplete with respect to those verification/security-sector components; it must **not** be described as a fully verified Redump dump.
- A prior lookup transcribed a detailed Redump entry as listing L1 `6D571F26-L1 1N`, mould SID `IFPI 4K48`, and ISO hashes (size `7,838,695,424` bytes; CRC-32 `95c32552`; MD5 `dfd787aa5dfe2dc08cc75f78a486a4fe`; SHA-1 `281fd97fdf4e597c46e0590e1ab9ac66b1ffbcbd`). The live disc page could not be independently reopened in this pass, and the reported mould SID differs from the user's corrected transcription `IFPK 4K48` by one character. Treat those detailed pressing/hash fields as **provisional catalog metadata**, not an independently confirmed exact pressing match or verified full-disc image.
- The robust identity currently established is the user's reported Media ID `6D571F26`, which ConsoleMods maps to Kinect Adventures! Rev 1 and mastering code `MS228502W0X11`. The XEX CRC-32 `032728F0` is separately listed for that Title ID/Media ID pair. None of this substitutes for acquiring and hashing the user's own disc image or extracted executable.

- A game-verification list independently associates Title ID `4D5308ED` + Media ID `6D571F26` with XEX CRC-32 `032728F0` and verification date `2010-11-10`. The same list separately associates `6C5090A4` with CRC `AF31C4DB` and date `2011-03-05`; this confirms the earlier 2011 date must not be attributed to the user's Rev 1 Media ID. Treat the verification-list CRC/date as secondary catalog evidence, not a cryptographic identity for the entire disc image.
- Other known disc Media IDs include `6C5090A4` (base/original), `07D0D54E` (Rev 2), `1353A8A0` (Rev 3), `6F0C4542` and `35400105` (Rev 4 regional variants).
- The disc catalog lists additional revisions with media IDs `07D0D54E`, `1353A8A0`, `6F0C4542`, and `35400105` across regional/revision variants.
- The game requires the Kinect sensor for normal gameplay and uses full-body motion/voice interaction.
- Microsoft described the game as containing 20 activities and supporting Kinect body tracking, voice response, and multiplayer.

Sources:
- https://consolemods.org/wiki/Xbox_360:List_of_Every_Xbox_360_Title_ID
- https://consolemods.org/wiki/Xbox_360:List_of_Every_Xbox_360_Disc_part_1
- https://www.scribd.com/document/489032859/id-gier-na-xbox (secondary game-verification list; XEX CRC/date)
- https://wiki.redump.info/Microsoft_Xbox_360_-_Missing_DMI_%26_SS (Redump index; reports 6D571F26 as having files but missing 7 DMI/SS)
- https://news.microsoft.com/source/2010/07/20/new-xbox-360-kinect-sensor-and-kinect-adventures-get-all-your-controller-free-entertainment-in-one-complete-package/

## Rev 1 executable availability and verification lead

A third-party listing explicitly advertises both an ISO and an extracted XEX under Media ID `6D571F26`, matching the user's disc. The page identifies Title ID `4D5308ED` and labels both entries with that Media ID. This is only a discovery lead: no binary was acquired, no hashes were independently checked, and the page is not treated as an authoritative preservation source.

A separate game-verification list independently records:
- Title ID `4D5308ED`
- Media ID `6D571F26`
- XEX CRC-32 `032728F0`
- Verification date `2010-11-10`

The same list's later `2011-03-05` record is for Media ID `6C5090A4`, not the user's Rev 1 disc. Therefore, the earlier 2011 association must not be used to date or identify the user's disc.

**Verification rule:** CRC-32 `032728F0` is a useful first-pass check for the relevant XEX file, but CRC-32 alone is not collision-resistant and does not authenticate the complete disc image. Prefer independently computed SHA-256 hashes for every acquired file and record the extraction method.

Sources:
- https://speedygamesdownloads.com/game/kinect-adventures-iso-xex-xbox-360-region-free/ (unverified third-party listing; not an endorsed acquisition source)
- https://www.scribd.com/document/489032859/id-gier-na-xbox (secondary game-verification list)
- https://consolemods.org/wiki/Xbox_360:List_of_Every_Xbox_360_Disc_part_1

## Title-update records

The No-Intro-derived Xbox 360 title-update catalog records a Kinect Adventures update:

- Package path/name: `6D571F26/TU_16L627D_000000C000000.0000000000083`
- Size: 1,679,360 bytes
- CRC-32: `2f6d01c9`
- SHA-1: `978859026d2f64960f0a6bdfae0f91350e270365`
- MD5: `18ebfc40db3117e3c66b5e9f6254012f`

An alternate record exists:
- `71E80269/TU_16L627D_000000G000000.0000000000084`
- Size: 1,679,360 bytes
- SHA-1: `5a6641ad57bc597eb334c1c96364eb9ef08e97c4`
- MD5: `8f97a0004eee7e8db6e33a3d3ed68a35`

These records establish that at least two title-update package variants are catalogued. They do not establish that either update is installed on the user's disc/console, nor that the update contains a vulnerability.

Sources:
- https://data.spludlow.co.uk/no-intro/unofficial/Unofficial%20-%20Microsoft%20-%20Xbox%20360%20%28Title%20Updates%29/Kinect%20Adventures%20%28World%29%20%28v1%29
- https://data.spludlow.co.uk/no-intro/unofficial/Unofficial%20-%20Microsoft%20-%20Xbox%20360%20%28Title%20Updates%29/Kinect%20Adventures%20%28World%29%20%28v1%29%20%28Alt%29

## Executable-version evidence

An experimental Xenia Canary Kinect branch documents a patch specifically for:
- Title ID `4D5308ED`
- A Rev 2 image whose module hash is `FEF1C9FF272B3BD9`

The same documentation reports that one tester completed all five activities on this title, while a separate version-matched patch can work around a Reflex Ridge loading issue. This is emulator compatibility evidence only; the patch is not a retail-console exploit and the hash is not yet matched to the user's physical disc.

Source:
- https://github.com/ryantimjohn/xenia-canary/blob/kinect/docs/kinect-setup.md

## Preserved prototype material

Hidden Palace lists several Kinect Adventures prototypes, including:
- March 31, 2010 prototype (then titled “Avateers”)
- April 2, 2010 prototype
- June 24, 2010 E3-era minigame builds for Rally Ball, Reflex Ridge, and River Rush
- September 3, 2010 prototype

These builds may be useful for version-diff research if their actual files and hashes become available. The April 2 page currently reports a missing download file, so no prototype binary was inspected in this pass.

Sources:
- https://hiddenpalace.org/Kinect_Adventures!_(Mar_31,_2010_prototype)
- https://hiddenpalace.org/Kinect_Adventures!_(Apr_2,_2010_prototype)
- https://hiddenpalace.org/Kinect_Adventures!_(Jun_24,_2010_Rally_Ball_prototype)
- https://hiddenpalace.org/Kinect_Adventures!_(Jun_24,_2010_Reflex_Ridge_prototype)
- https://hiddenpalace.org/Kinect_Adventures!_(Jun_24,_2010_River_Rush_prototype)

## Prototype and engine research update

Additional public records identify several pre-release builds that could serve as comparison targets if their files and hashes become independently available:

- **March 31, 2010 — “Takehome Beta” / “Avateers”:** Hidden Palace identifies this as a private retail Xbox Live beta. Its page reports the primary download file missing, while an external mirror link is listed; a separate file page records a 692.96 MB 7z archive. No archive was acquired or inspected in this research pass.
- **April 2, 2010:** Hidden Palace records a PartnerNET-origin prototype, released July 8, 2022, with an identifier string shown as `956AE27F8948AEE094891E64D9A44A49A27A1D214D`. The page says the download file is missing. It notes that the build can reach the main menu in a February 7, 2025 Xenia Canary build.
- **June 24, 2010 E3-era minigame prototypes:** Separate Rally Ball, Reflex Ridge, and River Rush builds are catalogued. The River Rush page describes two build folders differing by `override.txt` content (`-RoadShowOC` vs `-RoadShowOC -nolsp`) and reports two XEX files that reach the menu in Xenia Canary tests; the page's download file is currently missing.
- **September 3, 2010 — “Springfield Beta”:** Hidden Palace records a late prototype originating as an Xbox 360 Games on Demand package. Its page lists the download file as missing.

A Xenia game-compatibility issue for Title ID `4D5308ED` labels the game as using **Unreal Engine**, requiring Kinect, and having functional menus before gameplay. The report says the tested Xenia build reaches the Kinect setup screen but cannot complete it without Kinect support. This is useful engine/compatibility context only; it is not evidence of a retail-console vulnerability or of a parser flaw.

Research implication: if prototype binaries are legitimately obtained and their identities verified, compare their XEX imports, module versions, asset/package formats, and parser code against the retail Rev 1 executable. Do not assume a prototype bug survives into Rev 1, and do not substitute a prototype or Rev 2 hash for the user's disc.

Sources:
- https://hiddenpalace.org/Kinect_Adventures!_(Mar_31,_2010_prototype)
- https://hiddenpalace.org/File:Kinect_Adventures!_(Mar_31,_2010_prototype).7z
- https://hiddenpalace.org/Kinect_Adventures!_(Apr_2,_2010_prototype)
- https://hiddenpalace.org/Kinect_Adventures!_(Jun_24,_2010_River_Rush_prototype)
- https://hiddenpalace.org/Kinect_Adventures!_(Sep_3,_2010_prototype)
- https://github.com/xenia-project/game-compatibility/issues/1559

## Security-research assessment

### Confirmed
- The game has a stable title ID and multiple known disc Media IDs/revisions.
- At least two title-update variants are catalogued with distinct hashes.
- A version-specific executable/module hash is documented for an emulator compatibility patch.
- The title uses Kinect motion and voice input; Microsoft also advertised Photo Moments and Living Statues features.

### Not demonstrated
- No vulnerability in the retail game executable or title update has been identified.
- No proof that the game accepts attacker-controlled network data into a vulnerable parser.
- No proof that a game save, Kinect frame, voice input, Photo Moment, or network feature can produce code execution.
- No proof that any game-side issue would transfer to the dashboard or persist after the game exits.
- No title-update package has been downloaded and statically analyzed in this report.
- The user's physical disc is identified as Media ID `6D571F26` (Rev 1), based on the user-reported inner-ring marking `6D571F26-L1 1N`. The user also reported the separate mould/stamper marking `IFPK 4K48`. The catalog associates this Media ID with mastering code `MS228502W0X11`.

### Next offline-analysis targets
1. Match the user's Rev 1 Media ID `6D571F26` to its exact default executable and disc metadata; do not substitute the Rev 2 Xenia hash.
2. Obtain an authorized local file image or legally accessible metadata for that exact revision and verify its hashes.
3. Compare the Rev 1 default executable with the catalogued matching title-update package at function level once the files are available.
4. Inventory parsers and externally influenced inputs: save/profile data, Kinect sensor protocol/input handling, network/photo-sharing features, and title-update-patched routines.
5. Trace any candidate issue to a concrete memory-safety boundary and determine whether it affects only the game process or a privileged system component.

## Project-scope note

This report treats Kinect Adventures! as an additional executable/revision research target. It does not silently change the existing 360str2hax constraint of a DNS-only entry path with no game/save trigger. If the project scope is intentionally changing to allow a game-based entry route, record that as a separate explicit scope revision before testing.

**Verdict:** useful additional binary and update research surface; no exploit or vulnerability confirmed.


## Follow-up: June 24 prototype record details and test correction (2026-12-27)

A fresh read of the current Hidden Palace River Rush and Reflex Ridge pages exposes more detail than the earlier summary:

- The June 24 E3-era preservation set is described as containing **three minigame builds** (Rally Ball, Reflex Ridge, River Rush), each with its corresponding demo. The River Rush and Reflex Ridge pages describe LSP and NO-LSP sub-variants distinguished by `override.txt` (`-RoadShowOC` vs `-RoadShowOC -nolsp`).
- The pages list four associated PDB files and seven XDB files. The named symbols include `SpringfieldGame-XeReleaseLTCG-DebugCon`, `SpringfieldGame-XeReleaseTest`, `SpringfieldGame-XeDebug`, and `SpringfieldGame-XeRelease`. The River Rush page says the present XEX is associated with `SpringfieldGame-XeReleaseLTCG-DebugCon` PDB/XDB metadata. These are useful symbol/build-configuration clues, not proof of a particular source-code version or vulnerability.
- The current River Rush page says its files span dates June 23 through September 9, despite the prototype's June 24 build label. This makes the set a mixed-date preservation target; do not assume every contained file was built on June 24.
- **Important test correction:** the current River Rush and Reflex Ridge pages now report October 17, 2026 Xenia Canary behavior: title/recommendation splash screens, placeholder “MGSFPP09 Title” / “GAME TITLE” presentation, a controller-X NUI troubleshooter prompt, and no normal gameplay. The same pages report that neither LSP nor NO-LSP variant initializes on a real console in the documented test. This supersedes the earlier simplified statement that these builds merely reach a menu in Xenia. The earlier July 15, 2024 Xenia test did reach a menu, but the later test is materially different. Neither result is evidence of exploitability.
- The pages' download links currently resolve to missing files. No binaries or PDB/XDB files were acquired or inspected.

Sources:
- https://hiddenpalace.org/Kinect_Adventures!_(Jun_24,_2010_River_Rush_prototype)
- https://hiddenpalace.org/Kinect_Adventures!_(Jun_24,_2010_Reflex_Ridge_prototype)


## Follow-up correction and late-beta comparison target (2026-12-27)

A direct reread of the current Hidden Palace pages refines the prototype picture:

- The June 24 preservation set contains three game-mode demos (Rally Ball, Reflex Ridge, River Rush). The Rally Ball and River Rush pages explicitly list four associated PDBs and seven XDBs; filenames include `Default`, `Default-DebugConsoleTest`, `SpringfieldGame-XeDebug`, `SpringfieldGame-XeDebugTest`, `SpringfieldGame-XeRelease`, `SpringfieldGame-XeReleaseLTCG-DebugCon`, and `SpringfieldGame-XeReleaseTest`. The present XEX is associated with the `SpringfieldGame-XeReleaseLTCG-DebugCon` PDB/XDB. These are useful build-configuration identifiers, not executable hashes or proof of source availability.
- The files in the June 24 set reportedly span June 23 through September 9. Do not treat the archive as a single-date build.
- **Test results are variant/page-specific.** Rally Ball's current page lists the July 15, 2024 Xenia Canary test (menu reached) and October 17, 2026 Xenia Canary test (placeholder splash/title and NUI troubleshooter prompt), plus a real-console test where neither LSP nor NO-LSP variant initializes. River Rush's current page lists those same tests and additionally a December 21, 2026 Xenia test where tilde opens a dev console; its December 21 retail-console test says both variants boot to a menu when DashLaunch plugins `xbdm.xex` and `HvP2.xex` are used, and tilde opens the dev console with a keyboard. These are prototype/dev-environment observations, not a DNS-only path or a retail exploit. Do not generalize River Rush's December results to Rally Ball or Reflex Ridge.
- The September 3, 2010 **Springfield Beta** page says it is a Games on Demand package, contains almost every final-game level, has an incomplete Adventure Mode (missing voices and possibly cutscenes), and is the first playable beta on a real console. It reportedly weighs about half as much as the final game. The page notes an apparent one-day discrepancy between its September 3 build date and the final game's listed build date. Its download file currently reports missing.
- All cited prototype download links remain missing in the current page records; no executable or symbol file was acquired or inspected.

Sources:
- https://hiddenpalace.org/Kinect_Adventures!_(Jun_24,_2010_Rally_Ball_prototype)
- https://hiddenpalace.org/Kinect_Adventures!_(Jun_24,_2010_River_Rush_prototype)
- https://hiddenpalace.org/Kinect_Adventures!_(Jun_24,_2010_Reflex_Ridge_prototype)
- https://hiddenpalace.org/Kinect_Adventures!_(Sep_3,_2010_prototype)
