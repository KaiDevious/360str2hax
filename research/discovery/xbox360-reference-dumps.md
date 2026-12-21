# Xbox 360 reference dump discovery

Generated: 2026-12-21T19:14:49.372659+00:00

## Summary

- Metadata matches: 4
- Websites found: Internet Archive
- Domains found: archive.org
- Search scope: public metadata for NAND/flash dumps, dashboard 17559, system updates, and filesystem dumps.
- Safety: this workflow does not download, unpack, execute, or redistribute dump payloads.
- File inventory: up to 30 relevant Archive entries are expanded using metadata JSON only; payload files are never downloaded.
- Research gaps covered: XML/HTTP response callback and parser path; XNet DNS resolver; XAM vtable/ordinal/symbol mapping; exact 17559 retail files.
- Search quality: targeted query labels are retained per result so repeated broad matches can be distinguished from gap-specific evidence.
- Important: console-specific NAND images may contain unique keys and account/device secrets. Do not upload a personal NAND or KeyVault to this repository or a public workflow.

## Results

### Xbox 360 - System Update ZIPs
- Website: Internet Archive (archive.org)
- Search query: Xbox 360 17559 system update PIRS files
- URL: https://archive.org/details/xbox-360-system-update-zip
- Description: PIRS-format system update files for Xbox 360 distributed by Microsoft for running from a USB. The below URLs (some are still live) are the origin of these files: http://download.microsoft.com/download/8/f/4/8f456817-e264-4207-9b95-6efc990fee98/SystemUpdate_17559_USB.zip http://download.microsoft.com/download/2/e/4/2e457a41-d7d5-4403-888e-07d9a3a914aa/SystemUpdate_17544_USB.zip http://download.microsoft.com/download/F/F/4/FF41F147-CE31-4665-A71B-83F00C0940B8/SystemUpdate_17526_USB.zip http://down
- Archive identifier: xbox-360-system-update-zip
- Media type: software
- Payload downloaded: no

### Xbox 360 - System Updates - su20076000_00000000
- Website: Internet Archive (archive.org)
- Search query: Xbox 360 17559 system update PIRS files
- URL: https://archive.org/details/su20076000_00000000
- Description: All known Xbox 360 System Update files (su20076000_00000000, signed for retail consoles). Obtained from Xbox Live, Online PC downloads, Game Discs, Microsoft CDN, Dashboard Betas, and more. When there are two variants, this repo stores the PIRS-signed variant of the SU (but stores LIVE-signed files if they are the only build available). For the LIVE-signed variants, see https://archive.org/details/xbox-360-system-update-live-files WANTED: 2808, 2857 build size crc32 md5 sha1 2241 1675264 e13ca65
- Archive identifier: su20076000_00000000
- Media type: data
- Payload downloaded: no

### Xbox 360 - System Update CDs
- Website: Internet Archive (archive.org)
- Search query: Xbox 360 17559 system update PIRS files
- URL: https://archive.org/details/xbox-360-system-update-cd
- Description: PIRS-format system update files for Xbox 360 distributed by Microsoft for burning onto a CD to update a console offline. The CD zip for build 13604 is missing, but the files (other than default.xex) should match the corresponding USB zip here: https://archive.org/details/xbox-360-system-update-zip The default.xex file for 13604 may match 13599 or 14699, or may be unique. The CD zip for build 14719 is also missing, but the files will match the corresponding USB zip, and the default.xex file will 
- Archive identifier: xbox-360-system-update-cd
- Media type: software
- Payload downloaded: no

### github.com-SpeedBreakerProject-speedbreaker_-_2026-10-18_05-25-42
- Website: Internet Archive (archive.org)
- Search query: Xbox 360 kernel XAM source headers
- URL: https://archive.org/details/github.com-SpeedBreakerProject-speedbreaker_-_2026-10-18_05-25-42
- Description: Unofficial static recompilation of the Xbox 360 version of Need for Speed: Most Wanted (2005): a native port for Steam Deck, Steam Machine, Steam Frame, Linux and Mac (iPhone/iPad: sideload the experimental IPA or build it yourself). Bring your own disc: no game files included. Not affiliated with EA or Valve. An unofficial static recompilation of the Xbox 360 version of Need for Speed: Most Wanted (2005): a native port, not an emulator. Play your own copy on Steam Deck, Steam Machine and Steam 
- Archive identifier: github.com-SpeedBreakerProject-speedbreaker_-_2026-10-18_05-25-42
- Media type: software
- Payload downloaded: no

## Archive file inventories

### xbox-360-system-update-zip
- URL: https://archive.org/details/xbox-360-system-update-zip
- Metadata retrieved: yes
- Archive file count: 30
- SystemUpdate12611.zip (size=99289451, format=ZIP, sha1=d054377ddfa64ba58a513e0e71b1e80de1961e44)
- SystemUpdate13604USB.zip (size=100449166, format=ZIP, sha1=79e8b0f35b0e3e805e3f5977cae1e6ccaa8a3513)
- SystemUpdate_12625_USB.zip (size=99305805, format=ZIP, sha1=3804e1498cd18fc818dfd37c39e76686984b3d15)
- SystemUpdate_13146_USB.zip (size=99955523, format=ZIP, sha1=96dccba09c5db1afe57184f4db1ffaa1b4272a8e)
- SystemUpdate_13599_USB.zip (size=100444949, format=ZIP, sha1=63d49b9d6862ea9d4a386ed726c3c522db7b2686)
- SystemUpdate_14699_USB.zip (size=93841886, format=ZIP, sha1=071953eaafa1076c7962aca2cdf1e4e61caa82e5)
- SystemUpdate_14717_USB.zip (size=93887319, format=ZIP, sha1=d4a6eae3ce52fb76a4cdaba6ae4817cea2da2072)
- SystemUpdate_14719_USB.zip (size=93885230, format=ZIP, sha1=c948cbb8e7ba6337229a49b2e9410f1b0228a088)
- SystemUpdate_15574_USB.zip (size=93905646, format=ZIP, sha1=682f1cfc9c38ab64dc393ea3833e265f790d6610)
- SystemUpdate_16197_USB.zip (size=113026644, format=ZIP, sha1=bf5adc21cad517545218a03f232886c2b4396a03)
- SystemUpdate_16202_USB.zip (size=113030954, format=ZIP, sha1=aecb1b9bbaec6ce5d9e7ac24d75b3124a9d2b8fe)
- SystemUpdate_16203_USB.zip (size=113028851, format=ZIP, sha1=bdf6c9deec9c2c2008ab14fd76e510dc801d3172)
- SystemUpdate_16537_USB.zip (size=113152227, format=ZIP, sha1=5513adc7077ee757e04eb59910d48f5c2f9beb11)
- SystemUpdate_16547_USB.zip (size=113161740, format=ZIP, sha1=ee581dd3763853f893c851a55ddf24f0385e8abf)
- SystemUpdate_16747_USB.zip (size=115039515, format=ZIP, sha1=63d459a0003a98de38331740ef726f8375fa3916)
- SystemUpdate_16756_USB.zip (size=115038272, format=ZIP, sha1=4a0e79c96bed5dd2638cfc576064601c4ed167b3)
- SystemUpdate_16767_USB.zip (size=115061571, format=ZIP, sha1=d7a20f01fba54555397e04c6b500f31e675a7c5c)
- SystemUpdate_17148_USB.zip (size=115062036, format=ZIP, sha1=916400015b7d705009dba3bf701c42b005862b7c)
- SystemUpdate_17150_USB.zip (size=115061262, format=ZIP, sha1=88c837e225d2e7d2b61806154982965f2ec7d1b9)
- SystemUpdate_17349_USB.zip (size=115137784, format=ZIP, sha1=1321a0927e7dcab5f5786b2aed1910b7f9ee88d2)
- SystemUpdate_17489_USB.zip (size=115987335, format=ZIP, sha1=8970ca1c9ceb6c0e2af64eeec14f96f230c1df32)
- SystemUpdate_17502_USB.zip (size=115987037, format=ZIP, sha1=819981d5c01f93b539ac257e7ba00a17d49fcfa4)
- SystemUpdate_17511_USB.zip (size=115984086, format=ZIP, sha1=7dae8ac20ef560ddc3bc423068210dbad872ba1d)
- SystemUpdate_17526_USB.zip (size=115982292, format=ZIP, sha1=09daa2b72bbb4ecaa11729e0f753ba36df02a74e)
- SystemUpdate_17544_USB.zip (size=115990692, format=ZIP, sha1=b3d4ce5ed4a474df79075cf9ba3780afa1c4204c)
- SystemUpdate_17559_USB.zip (size=115992188, format=ZIP, sha1=3e3cf2908656adf666ddc771aceefc3496e39195)

### su20076000_00000000
- URL: https://archive.org/details/su20076000_00000000
- Metadata retrieved: yes
- Archive file count: 98
- 16525/su20076000_00000000.bin (size=11751424, format=Unknown, sha1=f391b64cb1640066e5f211f2e7ca2888c5f1d53a)
- 17335/su20076000_00000000.bin (size=11784192, format=Unknown, sha1=1c5e09ca4359282317d187f73562430c895c5e74)
- 17559/su20076000_00000000 (size=11862016, format=Unknown, sha1=dab521dfed2cb3d374b6feada4bcc8bfc74f093b)

### xbox-360-system-update-cd
- URL: https://archive.org/details/xbox-360-system-update-cd
- Metadata retrieved: yes
- Archive file count: 35
- $SystemUpdate9199.zip (size=87617727, format=ZIP, sha1=bc1439b3123925702cb72746d7873a87773d5c10)
- $SystemUpdate_12-2007.zip (size=7110438, format=ZIP, sha1=c662de371783ae0880dd1b624454f35f708149a2)
- $SystemUpdate_Fall08.zip (size=78272532, format=ZIP, sha1=47b7d143d898fed8068f813c4187e96d908c6e4d)
- $SystemUpdate_Fall08_7363.zip (size=78271686, format=ZIP, sha1=ba0a22c84fcdf8ebd8917fd7e58376bf95d72b54)
- $SystemUpdate_Fall08_7371.zip (size=78266123, format=ZIP, sha1=a974a1ae628815d7d921e6f3ca3fd3e67c05567b)
- $SystemUpdate_Fall09_8955.zip (size=87602727, format=ZIP, sha1=e6b3c5c73b261578f3ca2bac3498752f75023190)
- SystemUpdate_11-2006.zip (size=6375552, format=ZIP, sha1=1ddc759ca608b0da845c6dd8c1fecba031205a65)
- SystemUpdate_12625_CD.zip (size=99799577, format=ZIP, sha1=5cb16914b98a9b26bc1161ba34e5feb1ab8f7a06)
- SystemUpdate_13146_CD.zip (size=100449225, format=ZIP, sha1=82aa525e28019cabdc83105ad24e0a53d579e5ca)
- SystemUpdate_13599_CD.zip (size=100938651, format=ZIP, sha1=6afb1f46003b3f53eeab97bddc423ca93050c440)
- SystemUpdate_14699_CD.zip (size=94335588, format=ZIP, sha1=742cd20d879957bc5d2ac4a430f9c7246ec0d4d6)
- SystemUpdate_14717_CD.zip (size=94381093, format=ZIP, sha1=1a655e891924559f6f6f0df82efee491987e2870)
- SystemUpdate_15574_CD.zip (size=94399420, format=ZIP, sha1=6c0bf5e4f7e69a8ce2c50fe628dcfe1f2c5ee7cc)
- SystemUpdate_16197_CD.zip (size=113520418, format=ZIP, sha1=69ad10a20f98d2135980540c683354d132dbf910)
- SystemUpdate_16202_CD.zip (size=113524728, format=ZIP, sha1=4f1870967b149071a73cd0ceab545cb328278d64)
- SystemUpdate_16203_CD.zip (size=113522625, format=ZIP, sha1=1088f70dcba957a6d37b950665cbc2bcf85b02c7)
- SystemUpdate_16537_CD.zip (size=113646001, format=ZIP, sha1=5c0baf289d6b142eacc6f60918bd97eddd1b37ea)
- SystemUpdate_16547_CD.zip (size=113655514, format=ZIP, sha1=b6361821fa9d834820e453704a1bb18519bc5dae)
- SystemUpdate_16747_CD.zip (size=115533289, format=ZIP, sha1=2c7e13bccdff4018dcdb0235b850f33483ab931f)
- SystemUpdate_16756_CD.zip (size=115532046, format=ZIP, sha1=87450b23fb30b8fa0591261e68f8f6f5838d62a0)
- SystemUpdate_16767_CD.zip (size=115555345, format=ZIP, sha1=3be2915c29c7c580cecbcb34fd854116c3ca835f)
- SystemUpdate_17148_CD.zip (size=115555810, format=ZIP, sha1=76e53f06b682f8195f95c5a79d091d4ba27af2a8)
- SystemUpdate_17150_CD.zip (size=115555036, format=ZIP, sha1=bb7398cf847a444f5ec7300a2279e6942d58b3ba)
- SystemUpdate_17349_CD.zip (size=115631558, format=ZIP, sha1=1321d5e2f9ffc9d13dae8943817fd2cd74082678)
- SystemUpdate_17489_CD.zip (size=116481109, format=ZIP, sha1=ac581f835aee9b1e54b212125677f7ece5708d6f)
- SystemUpdate_17502_CD.zip (size=116480811, format=ZIP, sha1=0f4f1b729f7eb32a60bebadc96406a4084ca6e55)
- SystemUpdate_17511_CD.zip (size=116477860, format=ZIP, sha1=2514c94dfd11ca1882d3c2c65798358684d9acb3)
- SystemUpdate_17526_CD.zip (size=116476066, format=ZIP, sha1=2ab022024d8fc404397e80778ea3f54c267cb046)
- SystemUpdate_17544_CD.zip (size=116484466, format=ZIP, sha1=19cf78701ca79dbe4e4f397e32c5da5405796f5c)
- SystemUpdate_17559_CD.zip (size=116485962, format=ZIP, sha1=02da5078af44b5e78feca108a439c36ab6af1270)
- systemupdate.zip (size=99783223, format=ZIP, sha1=8370a9d51d2eb59fc943969ba047e7c48a8a64cf)

