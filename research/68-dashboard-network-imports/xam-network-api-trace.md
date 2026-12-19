# Retail 17559 XAM DNS / XML / XHTTP export trace

- PIRS source SHA-256: 8119312192ad3ac41345336c6302a97bc471af2ab6689f04ffe92e9e07bc7c45
- XAM source SHA-256: 78b3dbd8ae866f4258f5444205486ea9f8451afaa30f469c875dcf345f828467
- XAM decoded SHA-256: f9e44cd6f4b04875ddc5a3b8fd519785ba2b0488b1c4622f818b740ba4064313
- PDATA functions: 13799

| Export | Ordinal | Address | Function | Direct calls |
|---|---:|---:|---:|---:|
| NetDll_XNetDnsLookup | 0x0043 | 0x81741150 | — | 0 |
| NetDll_XNetDnsRelease | 0x0044 | 0x81741408 | — | 0 |
| NetDll_XmlDownloadStart | 0x0097 | 0x81776B20 | 0x81776B20 | 1 |
| NetDll_XmlDownloadContinue | 0x0098 | 0x817769B8 | — | 0 |
| NetDll_XmlDownloadStop | 0x0099 | 0x817769C8 | 0x817769C8 | 3 |
| NetDll_XmlDownloadGetParseTime | 0x009A | 0x81776A08 | — | 0 |
| NetDll_XmlDownloadGetReceivedDataSize | 0x009B | 0x81776A10 | — | 0 |
| NetDll_XHttpOpenRequestUsingMemory | 0x00D0 | 0x8176BD28 | 0x8176BD28 | 1 |
| NetDll_XHttpSendRequest | 0x00D1 | 0x8176BD80 | — | 0 |
| NetDll_XHttpReceiveResponse | 0x00D2 | 0x8176BD98 | — | 0 |
| NetDll_XHttpQueryHeaders | 0x00D3 | 0x8176BDB0 | — | 0 |
| NetDll_XHttpReadData | 0x00D4 | 0x8176BDC8 | — | 0 |
| NetDll_XHttpCrackUrlW | 0x00DB | 0x8176BE70 | — | 0 |
| NetDll_XHttpCrackUrl | 0x00DC | 0x8176BE88 | 0x8176BE88 | 1 |

## NetDll_XmlDownloadStart (0x0097)

- Export address: 0x81776B20
- Containing function: 0x81776B20 (size 40, offset 0)

~~~asm
0x81776B20  mflr     r12
0x81776B24  stw      r12, -8(r1)
0x81776B28  stwu     r1, -0x60(r1)
0x81776B2C  stw      r3, 0x50(r1)
0x81776B30  addi     r3, r1, 0x50
0x81776B34  bl       0x81776a18
0x81776B38  addi     r1, r1, 0x60
0x81776B3C  lwz      r12, -8(r1)
0x81776B40  mtlr     r12
0x81776B44  blr      
~~~

Direct calls:
- 0x81776B34 → 0x81776A18 (pdata, internal )

## NetDll_XmlDownloadStop (0x0099)

- Export address: 0x817769C8
- Containing function: 0x817769C8 (size 64, offset 0)

~~~asm
0x817769C8  mflr     r12
0x817769CC  stw      r12, -8(r1)
0x817769D0  std      r31, -0x10(r1)
0x817769D4  stwu     r1, -0x60(r1)
0x817769D8  mr       r3, r4
0x817769DC  mr       r31, r4
0x817769E0  bl       0x81778448
0x817769E4  mr       r3, r31
0x817769E8  bl       0x81778378
0x817769EC  mr       r3, r31
0x817769F0  bl       0x81a72734
0x817769F4  addi     r1, r1, 0x60
0x817769F8  lwz      r12, -8(r1)
0x817769FC  mtlr     r12
0x81776A00  ld       r31, -0x10(r1)
0x81776A04  blr      
~~~

Direct calls:
- 0x817769E0 → 0x81778448 (pdata, internal )
- 0x817769E8 → 0x81778378 (pdata, internal )
- 0x817769F0 → 0x81A72734 (import, xboxkrnl.exe 000F)

## NetDll_XHttpOpenRequestUsingMemory (0x00D0)

- Export address: 0x8176BD28
- Containing function: 0x8176BD28 (size 84, offset 0)

~~~asm
0x8176BD28  mflr     r12
0x8176BD2C  stw      r12, -8(r1)
0x8176BD30  std      r30, -0x18(r1)
0x8176BD34  std      r31, -0x10(r1)
0x8176BD38  stwu     r1, -0x80(r1)
0x8176BD3C  lis      r11, -0x7e54
0x8176BD40  lwz      r31, 0xdc(r1)
0x8176BD44  slwi     r3, r3, 2
0x8176BD48  lwz      r30, 0xd4(r1)
0x8176BD4C  addi     r11, r11, 0x7c38
0x8176BD50  add      r11, r3, r11
0x8176BD54  stw      r31, 0x5c(r1)
0x8176BD58  stw      r30, 0x54(r1)
0x8176BD5C  lwz      r3, -4(r11)
0x8176BD60  bl       0x8176a398
0x8176BD64  addi     r1, r1, 0x80
0x8176BD68  lwz      r12, -8(r1)
0x8176BD6C  mtlr     r12
0x8176BD70  ld       r30, -0x18(r1)
0x8176BD74  ld       r31, -0x10(r1)
0x8176BD78  blr      
~~~

Direct calls:
- 0x8176BD60 → 0x8176A398 (pdata, internal )

## NetDll_XHttpCrackUrl (0x00DC)

- Export address: 0x8176BE88
- Containing function: 0x8176BE88 (size 64, offset 0)

~~~asm
0x8176BE88  mflr     r12
0x8176BE8C  stw      r12, -8(r1)
0x8176BE90  stwu     r1, -0x60(r1)
0x8176BE94  lis      r11, -0x7e54
0x8176BE98  slwi     r10, r3, 2
0x8176BE9C  addi     r11, r11, 0x7c38
0x8176BEA0  addi     r3, r1, 0x50
0x8176BEA4  add      r11, r10, r11
0x8176BEA8  lwz      r11, -4(r11)
0x8176BEAC  lwz      r11, 0(r11)
0x8176BEB0  stw      r11, 0x50(r1)
0x8176BEB4  bl       0x81775950
0x8176BEB8  addi     r1, r1, 0x60
0x8176BEBC  lwz      r12, -8(r1)
0x8176BEC0  mtlr     r12
0x8176BEC4  blr      
~~~

Direct calls:
- 0x8176BEB4 → 0x81775950 (pdata, internal )

## Limits

- Direct call scanning misses indirect calls, callbacks, and dynamically dispatched work.
- The API export implementation is not necessarily the full parser or transport implementation; helper chains may need further tracing.
- No network response is supplied and no console behavior is tested.
