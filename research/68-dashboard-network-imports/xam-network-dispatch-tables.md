# Retail 17559 XAM network dispatch table trace

- XAM source SHA-256: 78b3dbd8ae866f4258f5444205486ea9f8451afaa30f469c875dcf345f828467
- XAM decoded SHA-256: f9e44cd6f4b04875ddc5a3b8fd519785ba2b0488b1c4622f818b740ba4064313
- XAM image base: 0x815F0000
- Dispatch table base: 0x81AC7C38
- Dashboard wrapper passes dispatch index: 1
- Selected entry: 0x00000000

| Index | Entry address | Function pointer | PDATA function |
|---:|---:|---:|---|
| 1 | 0x81AC7C38 | 0x00000000 | not in PDATA |
| 2 | 0x81AC7C3C | 0x00000000 | not in PDATA |
| 3 | 0x81AC7C40 | 0x00000000 | not in PDATA |
| 4 | 0x81AC7C44 | 0x00000000 | not in PDATA |
| 5 | 0x81AC7C48 | 0x00000000 | not in PDATA |
| 6 | 0x81AC7C4C | 0x00000000 | not in PDATA |
| 7 | 0x81AC7C50 | 0x00000000 | not in PDATA |
| 8 | 0x81AC7C54 | 0x00000000 | not in PDATA |
| 9 | 0x81AC7C58 | 0x00000000 | not in PDATA |
| 10 | 0x81AC7C5C | 0x00000000 | not in PDATA |
| 11 | 0x81AC7C60 | 0x00000000 | not in PDATA |
| 12 | 0x81AC7C64 | 0x00000000 | not in PDATA |
| 13 | 0x81AC7C68 | 0x00000000 | not in PDATA |
| 14 | 0x81AC7C6C | 0x00000000 | not in PDATA |
| 15 | 0x81AC7C70 | 0x00000000 | not in PDATA |
| 16 | 0x81AC7C74 | 0x00000000 | not in PDATA |

## NetDll_XNetDnsLookup (0x0043)
- Export address: 0x81741150
- PDATA function: not in PDATA

~~~asm
0x81741150  lis      r11, -0x7e54
0x81741154  mr       r7, r6
0x81741158  lwz      r11, 0x7c04(r11)
0x8174115C  cmplwi   cr6, r11, 0
0x81741160  bne      cr6, 0x8174116c
0x81741164  li       r3, 0x276d
0x81741168  blr      
0x8174116C  mr       r6, r5
0x81741170  mr       r5, r4
0x81741174  mr       r4, r3
0x81741178  mr       r3, r11
0x8174117C  b        0x81756f00
0x81741180  lis      r11, -0x7e54
0x81741184  mr       r9, r8
0x81741188  lwz      r11, 0x7c04(r11)
0x8174118C  cmplwi   cr6, r11, 0
0x81741190  bne      cr6, 0x8174119c
0x81741194  li       r3, 0x276d
0x81741198  blr      
0x8174119C  mr       r8, r7
0x817411A0  mr       r7, r6
0x817411A4  mr       r6, r5
0x817411A8  mr       r5, r4
0x817411AC  mr       r4, r3
0x817411B0  mr       r3, r11
0x817411B4  b        0x81759e70
0x817411B8  mflr     r12
0x817411BC  bl       0x8172d3c0
0x817411C0  stwu     r1, -0xc0(r1)
0x817411C4  lis      r11, -0x7e54
0x817411C8  mr       r31, r10
0x817411CC  lwz      r11, 0x7c04(r11)
0x817411D0  cmplwi   cr6, r11, 0
0x817411D4  bne      cr6, 0x817411e0
0x817411D8  li       r3, 0x276d
0x817411DC  b        0x81741230
0x817411E0  mr       r10, r9
0x817411E4  lwz      r30, 0x134(r1)
0x817411E8  mr       r9, r8
0x817411EC  lwz      r29, 0x12c(r1)
~~~

## NetDll_XmlDownloadStart (0x0097)
- Export address: 0x81776B20
- PDATA function: 0x81776B20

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

## NetDll_XHttpOpenRequestUsingMemory (0x00D0)
- Export address: 0x8176BD28
- PDATA function: 0x8176BD28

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

## NetDll_XHttpSendRequest (0x00D1)
- Export address: 0x8176BD80
- PDATA function: not in PDATA

~~~asm
0x8176BD80  lis      r11, -0x7e54
0x8176BD84  slwi     r3, r3, 2
0x8176BD88  addi     r11, r11, 0x7c38
0x8176BD8C  add      r11, r3, r11
0x8176BD90  lwz      r3, -4(r11)
0x8176BD94  b        0x8176a4f8
0x8176BD98  lis      r11, -0x7e54
0x8176BD9C  slwi     r10, r3, 2
0x8176BDA0  addi     r11, r11, 0x7c38
0x8176BDA4  add      r11, r10, r11
0x8176BDA8  lwz      r3, -4(r11)
0x8176BDAC  b        0x8176a640
0x8176BDB0  lis      r11, -0x7e54
0x8176BDB4  slwi     r10, r3, 2
0x8176BDB8  addi     r11, r11, 0x7c38
0x8176BDBC  add      r11, r10, r11
0x8176BDC0  lwz      r3, -4(r11)
0x8176BDC4  b        0x8176a698
0x8176BDC8  lis      r11, -0x7e54
0x8176BDCC  slwi     r10, r3, 2
0x8176BDD0  addi     r11, r11, 0x7c38
0x8176BDD4  add      r11, r10, r11
0x8176BDD8  lwz      r3, -4(r11)
0x8176BDDC  b        0x8176a7b0
0x8176BDE0  lis      r11, -0x7e54
0x8176BDE4  slwi     r10, r3, 2
0x8176BDE8  addi     r11, r11, 0x7c38
0x8176BDEC  add      r11, r10, r11
0x8176BDF0  lwz      r3, -4(r11)
0x8176BDF4  b        0x8176a820
0x8176BDF8  lis      r11, -0x7e54
0x8176BDFC  slwi     r10, r3, 2
0x8176BE00  addi     r11, r11, 0x7c38
0x8176BE04  add      r11, r10, r11
0x8176BE08  lwz      r3, -4(r11)
0x8176BE0C  b        0x8176a880
0x8176BE10  lis      r11, -0x7e54
0x8176BE14  slwi     r10, r3, 2
0x8176BE18  addi     r11, r11, 0x7c38
0x8176BE1C  add      r11, r10, r11
~~~

## NetDll_XHttpReceiveResponse (0x00D2)
- Export address: 0x8176BD98
- PDATA function: not in PDATA

~~~asm
0x8176BD98  lis      r11, -0x7e54
0x8176BD9C  slwi     r10, r3, 2
0x8176BDA0  addi     r11, r11, 0x7c38
0x8176BDA4  add      r11, r10, r11
0x8176BDA8  lwz      r3, -4(r11)
0x8176BDAC  b        0x8176a640
0x8176BDB0  lis      r11, -0x7e54
0x8176BDB4  slwi     r10, r3, 2
0x8176BDB8  addi     r11, r11, 0x7c38
0x8176BDBC  add      r11, r10, r11
0x8176BDC0  lwz      r3, -4(r11)
0x8176BDC4  b        0x8176a698
0x8176BDC8  lis      r11, -0x7e54
0x8176BDCC  slwi     r10, r3, 2
0x8176BDD0  addi     r11, r11, 0x7c38
0x8176BDD4  add      r11, r10, r11
0x8176BDD8  lwz      r3, -4(r11)
0x8176BDDC  b        0x8176a7b0
0x8176BDE0  lis      r11, -0x7e54
0x8176BDE4  slwi     r10, r3, 2
0x8176BDE8  addi     r11, r11, 0x7c38
0x8176BDEC  add      r11, r10, r11
0x8176BDF0  lwz      r3, -4(r11)
0x8176BDF4  b        0x8176a820
0x8176BDF8  lis      r11, -0x7e54
0x8176BDFC  slwi     r10, r3, 2
0x8176BE00  addi     r11, r11, 0x7c38
0x8176BE04  add      r11, r10, r11
0x8176BE08  lwz      r3, -4(r11)
0x8176BE0C  b        0x8176a880
0x8176BE10  lis      r11, -0x7e54
0x8176BE14  slwi     r10, r3, 2
0x8176BE18  addi     r11, r11, 0x7c38
0x8176BE1C  add      r11, r10, r11
0x8176BE20  lwz      r3, -4(r11)
0x8176BE24  b        0x8176aba0
0x8176BE28  lis      r11, -0x7e54
0x8176BE2C  slwi     r10, r3, 2
0x8176BE30  addi     r11, r11, 0x7c38
0x8176BE34  add      r11, r10, r11
~~~

## NetDll_XHttpReadData (0x00D4)
- Export address: 0x8176BDC8
- PDATA function: not in PDATA

~~~asm
0x8176BDC8  lis      r11, -0x7e54
0x8176BDCC  slwi     r10, r3, 2
0x8176BDD0  addi     r11, r11, 0x7c38
0x8176BDD4  add      r11, r10, r11
0x8176BDD8  lwz      r3, -4(r11)
0x8176BDDC  b        0x8176a7b0
0x8176BDE0  lis      r11, -0x7e54
0x8176BDE4  slwi     r10, r3, 2
0x8176BDE8  addi     r11, r11, 0x7c38
0x8176BDEC  add      r11, r10, r11
0x8176BDF0  lwz      r3, -4(r11)
0x8176BDF4  b        0x8176a820
0x8176BDF8  lis      r11, -0x7e54
0x8176BDFC  slwi     r10, r3, 2
0x8176BE00  addi     r11, r11, 0x7c38
0x8176BE04  add      r11, r10, r11
0x8176BE08  lwz      r3, -4(r11)
0x8176BE0C  b        0x8176a880
0x8176BE10  lis      r11, -0x7e54
0x8176BE14  slwi     r10, r3, 2
0x8176BE18  addi     r11, r11, 0x7c38
0x8176BE1C  add      r11, r10, r11
0x8176BE20  lwz      r3, -4(r11)
0x8176BE24  b        0x8176aba0
0x8176BE28  lis      r11, -0x7e54
0x8176BE2C  slwi     r10, r3, 2
0x8176BE30  addi     r11, r11, 0x7c38
0x8176BE34  add      r11, r10, r11
0x8176BE38  lwz      r3, -4(r11)
0x8176BE3C  b        0x8176bbe0
0x8176BE40  lis      r11, -0x7e54
0x8176BE44  slwi     r10, r3, 2
0x8176BE48  addi     r11, r11, 0x7c38
0x8176BE4C  add      r11, r10, r11
0x8176BE50  lwz      r3, -4(r11)
0x8176BE54  b        0x8176a570
0x8176BE58  lis      r11, -0x7e54
0x8176BE5C  slwi     r10, r3, 2
0x8176BE60  addi     r11, r11, 0x7c38
0x8176BE64  add      r11, r10, r11
~~~

## NetDll_XHttpCrackUrl (0x00DC)
- Export address: 0x8176BE88
- PDATA function: 0x8176BE88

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

## XHTTP shared request dispatcher helper (0x8176A398)
- PDATA function: 0x8176A398

~~~asm
0x8176A398  mflr     r12
0x8176A39C  bl       0x8172d3b8
0x8176A3A0  stwu     r1, -0xa0(r1)
0x8176A3A4  mr       r29, r3
0x8176A3A8  lwz      r3, 0(r3)
0x8176A3AC  mr       r28, r5
0x8176A3B0  mr       r30, r6
0x8176A3B4  mr       r27, r7
0x8176A3B8  mr       r26, r8
0x8176A3BC  mr       r25, r9
0x8176A3C0  mr       r24, r10
0x8176A3C4  bl       0x81773170
0x8176A3C8  cmplwi   r3, 0
0x8176A3CC  bne      0x8176a3d8
0x8176A3D0  li       r30, 0x2ef2
0x8176A3D4  b        0x8176a4b4
0x8176A3D8  lwz      r11, 0x20(r3)
0x8176A3DC  cmpwi    cr6, r11, -1
0x8176A3E0  bne      cr6, 0x8176a3ec
0x8176A3E4  li       r30, 6
0x8176A3E8  b        0x8176a4b4
0x8176A3EC  lwz      r11, 0x4e0(r3)
0x8176A3F0  cmplwi   cr6, r11, 0
0x8176A3F4  beq      cr6, 0x8176a400
0x8176A3F8  li       r30, 0xb7
0x8176A3FC  b        0x8176a4b4
0x8176A400  cmplwi   cr6, r30, 0
0x8176A404  bne      cr6, 0x8176a410
0x8176A408  li       r30, 0x57
0x8176A40C  b        0x8176a4b4
0x8176A410  lbz      r11, 0(r30)
0x8176A414  cmplwi   cr6, r11, 0x2f
0x8176A418  beq      cr6, 0x8176a424
0x8176A41C  li       r30, 0x2ee6
0x8176A420  b        0x8176a4b4
0x8176A424  cmplwi   cr6, r24, 0
0x8176A428  bne      cr6, 0x8176a44c
0x8176A42C  lwz      r11, 0xf4(r1)
0x8176A430  cmplwi   cr6, r11, 0
0x8176A434  bne      cr6, 0x8176a408
0x8176A438  bl       0x81772cd8
0x8176A43C  or.      r31, r3, r3
0x8176A440  bne      0x8176a46c
0x8176A444  li       r30, 8
0x8176A448  b        0x8176a4b4
0x8176A44C  lwz      r4, 0xf4(r1)
0x8176A450  cmplwi   cr6, r4, 0x5d0
0x8176A454  blt      cr6, 0x8176a408
0x8176A458  mr       r6, r3
0x8176A45C  li       r5, 1
0x8176A460  mr       r3, r24
0x8176A464  mr       r31, r24
0x8176A468  bl       0x81772978
0x8176A46C  mr       r8, r25
0x8176A470  lwz      r9, 0xfc(r1)
0x8176A474  mr       r7, r26
0x8176A478  mr       r6, r27
0x8176A47C  mr       r5, r30
0x8176A480  mr       r4, r28
0x8176A484  mr       r3, r31
0x8176A488  bl       0x8176f8d0
0x8176A48C  or.      r30, r3, r3
0x8176A490  beq      0x8176a4bc
0x8176A494  cmplwi   cr6, r31, 0
0x8176A498  beq      cr6, 0x8176a4b4
0x8176A49C  cmplwi   cr6, r24, 0
0x8176A4A0  mr       r3, r31
0x8176A4A4  bne      cr6, 0x8176a4b0
0x8176A4A8  bl       0x81772930
0x8176A4AC  b        0x8176a4b4
0x8176A4B0  bl       0x81772860
0x8176A4B4  li       r31, 0
0x8176A4B8  b        0x8176a4e0
0x8176A4BC  mr       r3, r29
0x8176A4C0  addi     r31, r31, 8
0x8176A4C4  bl       0x81769c28
0x8176A4C8  lwz      r11, 0x10(r29)
0x8176A4CC  li       r10, 0
0x8176A4D0  addi     r11, r11, 1
0x8176A4D4  stw      r10, 0xc(r29)
0x8176A4D8  stw      r11, 0x10(r29)
0x8176A4DC  bl       0x81a722c4
0x8176A4E0  mr       r3, r30
0x8176A4E4  bl       0x81722020
0x8176A4E8  mr       r3, r31
0x8176A4EC  addi     r1, r1, 0xa0
0x8176A4F0  b        0x8172d408
~~~

## XML download start helper (0x81776A18)
- PDATA function: 0x81776A18

~~~asm
0x81776A18  mflr     r12
0x81776A1C  bl       0x8172d3c0
0x81776A20  stwu     r1, -0xb0(r1)
0x81776A24  lwz      r11, 0(r4)
0x81776A28  mr       r29, r3
0x81776A2C  mr       r31, r4
0x81776A30  mr       r27, r5
0x81776A34  cmplwi   cr6, r11, 0x48
0x81776A38  bne      cr6, 0x81776a44
0x81776A3C  lwz      r28, 0x38(r4)
0x81776A40  b        0x81776a48
0x81776A44  lwz      r28, 0x48(r31)
0x81776A48  lwz      r11, 0(r29)
0x81776A4C  lis      r4, 0x5858
0x81776A50  li       r3, 0x95c
0x81776A54  addi     r11, r11, -2
0x81776A58  ori      r4, r4, 0x4d4c
0x81776A5C  cntlzw   r11, r11
0x81776A60  rlwinm   r11, r11, 0x1b, 0x1f, 0x1f
0x81776A64  addi     r5, r11, 1
0x81776A68  bl       0x81a72b54
0x81776A6C  or.      r30, r3, r3
0x81776A70  bne      0x81776a80
0x81776A74  lis      r31, -0x7ff9
0x81776A78  ori      r31, r31, 0xe
0x81776A7C  b        0x81776b14
0x81776A80  mr       r3, r30
0x81776A84  lwz      r10, 0x44(r31)
0x81776A88  lwz      r9, 0x38(r31)
0x81776A8C  lwz      r8, 0x34(r31)
0x81776A90  lwz      r7, 0xc(r31)
0x81776A94  lwz      r6, 8(r31)
0x81776A98  lwz      r5, 4(r31)
0x81776A9C  lwz      r4, 0(r29)
0x81776AA0  stw      r28, 0x54(r1)
0x81776AA4  bl       0x817782f0
0x81776AA8  lwz      r11, 0x40(r31)
0x81776AAC  mr       r3, r30
0x81776AB0  stw      r11, 0x428(r30)
0x81776AB4  lhz      r11, 0x1a(r31)
0x81776AB8  lwz      r29, 0x3c(r31)
0x81776ABC  lwz      r28, 0x30(r31)
0x81776AC0  lwz      r26, 0x2c(r31)
0x81776AC4  lwz      r10, 0x28(r31)
0x81776AC8  lwz      r9, 0x24(r31)
0x81776ACC  lwz      r8, 0x20(r31)
0x81776AD0  lwz      r7, 0x1c(r31)
0x81776AD4  lhz      r6, 0x18(r31)
0x81776AD8  lwz      r5, 0x14(r31)
0x81776ADC  lwz      r4, 0x10(r31)
0x81776AE0  sth      r11, 0x6e(r1)
0x81776AE4  stw      r29, 0x64(r1)
0x81776AE8  stw      r28, 0x5c(r1)
0x81776AEC  stw      r26, 0x54(r1)
0x81776AF0  bl       0x81778408
0x81776AF4  or.      r31, r3, r3
0x81776AF8  beq      0x81776b10
0x81776AFC  mr       r3, r30
0x81776B00  bl       0x81778378
0x81776B04  mr       r3, r30
0x81776B08  bl       0x81a72734
0x81776B0C  b        0x81776b14
0x81776B10  stw      r30, 0(r27)
0x81776B14  mr       r3, r31
0x81776B18  addi     r1, r1, 0xb0
0x81776B1C  b        0x8172d410
~~~

## XHTTP URL-cracking helper (0x81775950)
- PDATA function: 0x81775950

~~~asm
0x81775950  mflr     r12
0x81775954  bl       0x8172d3ac
0x81775958  stwu     r1, -0x140(r1)
0x8177595C  mr       r21, r3
0x81775960  mr       r23, r4
0x81775964  mr       r29, r7
0x81775968  cmplwi   cr6, r7, 0
0x8177596C  beq      cr6, 0x81775f14
0x81775970  lwz      r11, 0(r7)
0x81775974  cmplwi   cr6, r11, 0x3c
0x81775978  bne      cr6, 0x81775f14
0x8177597C  li       r27, 0
0x81775980  cmplwi   cr6, r5, 0
0x81775984  bne      cr6, 0x817759ac
0x81775988  mr       r11, r4
0x8177598C  lbz      r10, 0(r11)
0x81775990  addi     r11, r11, 1
0x81775994  cmplwi   cr6, r10, 0
0x81775998  bne      cr6, 0x8177598c
0x8177599C  subf     r11, r23, r11
0x817759A0  addi     r11, r11, -1
0x817759A4  slwi     r26, r11, 0
0x817759A8  b        0x817759d4
0x817759AC  mr       r11, r27
0x817759B0  cmplwi   cr6, r5, 0
0x817759B4  beq      cr6, 0x817759d0
0x817759B8  lbzx     r10, r11, r23
0x817759BC  cmplwi   r10, 0
0x817759C0  beq      0x817759d0
0x817759C4  addi     r11, r11, 1
0x817759C8  cmplw    cr6, r11, r5
0x817759CC  blt      cr6, 0x817759b8
0x817759D0  mr       r26, r11
0x817759D4  rlwinm.  r11, r6, 0, 0, 0
0x817759D8  beq      0x817759e0
0x817759DC  clrlwi   r6, r6, 1
0x817759E0  rlwinm.  r11, r6, 0, 4, 2
0x817759E4  beq      0x817759f0
0x817759E8  li       r26, 0x57
0x817759EC  b        0x81775f20
0x817759F0  lwz      r11, 4(r29)
0x817759F4  mr       r9, r27
0x817759F8  lwz      r10, 8(r29)
0x817759FC  cmplwi   cr6, r11, 0
0x81775A00  stw      r11, 0xb4(r1)
0x81775A04  stw      r10, 0xb8(r1)
0x81775A08  beq      cr6, 0x81775a1c
0x81775A0C  cmplwi   cr6, r10, 0
0x81775A10  beq      cr6, 0x81775a1c
0x81775A14  li       r9, 1
0x81775A18  stb      r27, 0(r11)
0x81775A1C  lwz      r11, 0x10(r29)
0x81775A20  lwz      r10, 0x14(r29)
0x81775A24  cmplwi   cr6, r11, 0
0x81775A28  stw      r11, 0xbc(r1)
0x81775A2C  stw      r10, 0xc0(r1)
0x81775A30  beq      cr6, 0x81775a44
0x81775A34  cmplwi   cr6, r10, 0
0x81775A38  beq      cr6, 0x81775a44
0x81775A3C  li       r9, 1
0x81775A40  stb      r27, 0(r11)
0x81775A44  lwz      r11, 0x1c(r29)
0x81775A48  cmplwi   cr6, r11, 0
0x81775A4C  bne      cr6, 0x81775a74
0x81775A50  lwz      r10, 0x20(r29)
0x81775A54  cmplwi   cr6, r10, 0
0x81775A58  bne      cr6, 0x81775a74
0x81775A5C  lwz      r10, 0x24(r29)
0x81775A60  cmplwi   cr6, r10, 0
0x81775A64  bne      cr6, 0x81775a74
0x81775A68  lwz      r10, 0x28(r29)
0x81775A6C  cmplwi   cr6, r10, 0
0x81775A70  beq      cr6, 0x81775ab0
0x81775A74  lwz      r10, 0x20(r29)
0x81775A78  cmplwi   cr6, r10, 0
0x81775A7C  ble      cr6, 0x81775a8c
0x81775A80  cmplwi   cr6, r11, 0
0x81775A84  beq      cr6, 0x81775a8c
0x81775A88  stb      r27, 0(r11)
0x81775A8C  lwz      r11, 0x28(r29)
0x81775A90  cmplwi   cr6, r11, 0
0x81775A94  ble      cr6, 0x81775aa8
0x81775A98  lwz      r11, 0x24(r29)
0x81775A9C  cmplwi   cr6, r11, 0
0x81775AA0  beq      cr6, 0x81775aa8
0x81775AA4  stb      r27, 0(r11)
0x81775AA8  stw      r27, 0x20(r29)
0x81775AAC  stw      r27, 0x28(r29)
0x81775AB0  lwz      r11, 0x2c(r29)
0x81775AB4  lwz      r10, 0x30(r29)
0x81775AB8  cmplwi   cr6, r11, 0
0x81775ABC  stw      r11, 0xc4(r1)
0x81775AC0  stw      r10, 0xc8(r1)
0x81775AC4  beq      cr6, 0x81775ad8
0x81775AC8  cmplwi   cr6, r10, 0
0x81775ACC  beq      cr6, 0x81775ad8
0x81775AD0  li       r9, 1
0x81775AD4  stb      r27, 0(r11)
0x81775AD8  lwz      r11, 0x34(r29)
0x81775ADC  lwz      r28, 0x38(r29)
0x81775AE0  cmplwi   cr6, r11, 0
0x81775AE4  stw      r11, 0xcc(r1)
0x81775AE8  stw      r28, 0xd0(r1)
0x81775AEC  beq      cr6, 0x81775b00
0x81775AF0  cmplwi   cr6, r28, 0
0x81775AF4  beq      cr6, 0x81775b00
0x81775AF8  li       r9, 1
0x81775AFC  stb      r27, 0(r11)
0x81775B00  lis      r11, -0x7e54
0x81775B04  rlwinm.  r25, r6, 0, 3, 3
0x81775B08  addi     r22, r11, 0x7c38
0x81775B0C  beq      0x81775b9c
0x81775B10  cmpwi    cr6, r9, 0
0x81775B14  beq      cr6, 0x817759e8
0x81775B18  mr       r30, r26
0x81775B1C  cmplwi   cr6, r26, 0
0x81775B20  bne      cr6, 0x81775b44
0x81775B24  mr       r11, r23
0x81775B28  lbz      r10, 0(r11)
0x81775B2C  addi     r11, r11, 1
0x81775B30  cmplwi   cr6, r10, 0
0x81775B34  bne      cr6, 0x81775b28
0x81775B38  subf     r11, r23, r11
0x81775B3C  addi     r11, r11, -1
0x81775B40  slwi     r30, r11, 0
0x81775B44  lwz      r4, 0(r21)
0x81775B48  addi     r31, r30, 1
0x81775B4C  slwi     r11, r4, 2
0x81775B50  mr       r5, r31
0x81775B54  add      r11, r11, r22
0x81775B58  lwz      r11, -4(r11)
0x81775B5C  addi     r3, r11, 8
0x81775B60  bl       0x8176db88
0x81775B64  or.      r24, r3, r3
0x81775B68  bne      0x81775b74
0x81775B6C  li       r26, 8
0x81775B70  b        0x81775f20
0x81775B74  mr       r5, r31
0x81775B78  li       r4, 0
0x81775B7C  mr       r3, r24
0x81775B80  bl       0x8172d4f0
0x81775B84  mr       r5, r30
0x81775B88  mr       r4, r23
0x81775B8C  mr       r3, r24
0x81775B90  bl       0x8172d590
0x81775B94  mr       r30, r24
0x81775B98  b        0x81775ba4
0x81775B9C  mr       r30, r23
0x81775BA0  mr       r24, r27
0x81775BA4  subfic   r11, r28, 0
0x81775BA8  stw      r27, 0x7c(r1)
0x81775BAC  addi     r10, r1, 0xd0
0x81775BB0  stw      r27, 0x74(r1)
0x81775BB4  subfe    r11, r11, r11
0x81775BB8  stw      r27, 0x6c(r1)
0x81775BBC  subfic   r9, r28, 0
0x81775BC0  stw      r27, 0x64(r1)
0x81775BC4  addi     r8, r1, 0xcc
0x81775BC8  subfe    r9, r9, r9
0x81775BCC  and      r11, r11, r10
0x81775BD0  and      r10, r9, r8
0x81775BD4  addi     r7, r1, 0xd8
0x81775BD8  stw      r11, 0x9c(r1)
0x81775BDC  addi     r6, r1, 0xc8
0x81775BE0  stw      r10, 0x94(r1)
0x81775BE4  addi     r9, r1, 0xc4
0x81775BE8  stw      r7, 0xa4(r1)
0x81775BEC  addi     r8, r1, 0xc0
0x81775BF0  stw      r6, 0x8c(r1)
0x81775BF4  addi     r11, r1, 0xb0
0x81775BF8  stw      r9, 0x84(r1)
0x81775BFC  stw      r8, 0x54(r1)
0x81775C00  addi     r10, r1, 0xbc
0x81775C04  addi     r9, r1, 0xb8
0x81775C08  stw      r11, 0x5c(r1)
0x81775C0C  addi     r8, r1, 0xb4
0x81775C10  addi     r7, r1, 0xd4
0x81775C14  li       r6, 0
0x81775C18  mr       r5, r26
0x81775C1C  mr       r4, r30
0x81775C20  mr       r3, r21
0x81775C24  bl       0x817756b0
0x81775C28  or.      r26, r3, r3
0x81775C2C  bne      0x81775eec
0x81775C30  lwz      r3, 4(r29)
0x81775C34  mr       r28, r27
0x81775C38  lwz      r11, 8(r29)
0x81775C3C  cmplwi   cr6, r3, 0
0x81775C40  beq      cr6, 0x81775c8c
0x81775C44  lwz      r31, 0xb8(r1)
0x81775C48  cmplw    cr6, r11, r31
0x81775C4C  ble      cr6, 0x81775c7c
0x81775C50  mr       r5, r31
0x81775C54  lwz      r4, 0xb4(r1)
0x81775C58  bl       0x8172d590
0x81775C5C  lwz      r11, 4(r29)
0x81775C60  cmplwi   cr6, r25, 0
0x81775C64  stbx     r27, r11, r31
0x81775C68  beq      cr6, 0x81775c84
0x81775C6C  li       r4, 0
0x81775C70  lwz      r3, 4(r29)
0x81775C74  bl       0x81775150
0x81775C78  b        0x81775c84
0x81775C7C  addi     r31, r31, 1
0x81775C80  li       r28, 1
0x81775C84  stw      r31, 8(r29)
0x81775C88  b        0x81775cbc
0x81775C8C  cmplwi   cr6, r11, 0
0x81775C90  beq      cr6, 0x81775cbc
0x81775C94  lwz      r11, 0xb4(r1)
0x81775C98  cmplwi   cr6, r11, 0
0x81775C9C  bne      cr6, 0x81775ca8
0x81775CA0  mr       r11, r27
0x81775CA4  b        0x81775cb0
0x81775CA8  subf     r11, r30, r11
0x81775CAC  add      r11, r11, r23
0x81775CB0  lwz      r10, 0xb8(r1)
0x81775CB4  stw      r11, 4(r29)
0x81775CB8  stw      r10, 8(r29)
0x81775CBC  lwz      r3, 0x10(r29)
0x81775CC0  lwz      r11, 0x14(r29)
0x81775CC4  cmplwi   cr6, r3, 0
0x81775CC8  beq      cr6, 0x81775d14
0x81775CCC  lwz      r31, 0xc0(r1)
0x81775CD0  cmplw    cr6, r11, r31
0x81775CD4  ble      cr6, 0x81775d04
0x81775CD8  mr       r5, r31
0x81775CDC  lwz      r4, 0xbc(r1)
0x81775CE0  bl       0x8172d590
0x81775CE4  lwz      r11, 0x10(r29)
0x81775CE8  cmplwi   cr6, r25, 0
0x81775CEC  stbx     r27, r11, r31
0x81775CF0  beq      cr6, 0x81775d0c
0x81775CF4  li       r4, 0
0x81775CF8  lwz      r3, 0x10(r29)
0x81775CFC  bl       0x81775150
0x81775D00  b        0x81775d0c
0x81775D04  addi     r31, r31, 1
0x81775D08  li       r28, 1
0x81775D0C  stw      r31, 0x14(r29)
0x81775D10  b        0x81775d44
0x81775D14  cmplwi   cr6, r11, 0
0x81775D18  beq      cr6, 0x81775d44
0x81775D1C  lwz      r11, 0xbc(r1)
0x81775D20  cmplwi   cr6, r11, 0
0x81775D24  bne      cr6, 0x81775d30
0x81775D28  mr       r11, r27
0x81775D2C  b        0x81775d38
0x81775D30  subf     r11, r30, r11
0x81775D34  add      r11, r11, r23
0x81775D38  lwz      r10, 0xc0(r1)
0x81775D3C  stw      r11, 0x10(r29)
0x81775D40  stw      r10, 0x14(r29)
0x81775D44  lwz      r3, 0x2c(r29)
0x81775D48  lwz      r11, 0x30(r29)
0x81775D4C  cmplwi   cr6, r3, 0
0x81775D50  beq      cr6, 0x81775dc4
0x81775D54  lwz      r31, 0xc8(r1)
0x81775D58  cmplw    cr6, r11, r31
0x81775D5C  ble      cr6, 0x81775db4
0x81775D60  mr       r5, r31
0x81775D64  lwz      r4, 0xc4(r1)
0x81775D68  bl       0x8172d590
0x81775D6C  lwz      r11, 0x2c(r29)
0x81775D70  cmplwi   cr6, r25, 0
0x81775D74  stbx     r27, r11, r31
0x81775D78  beq      cr6, 0x81775dac
0x81775D7C  li       r4, 0
0x81775D80  lwz      r3, 0x2c(r29)
0x81775D84  bl       0x81775150
0x81775D88  lwz      r11, 0x2c(r29)
0x81775D8C  mr       r10, r11
0x81775D90  lbz      r9, 0(r11)
0x81775D94  addi     r11, r11, 1
0x81775D98  cmplwi   cr6, r9, 0
0x81775D9C  bne      cr6, 0x81775d90
0x81775DA0  subf     r11, r10, r11
0x81775DA4  addi     r11, r11, -1
0x81775DA8  slwi     r31, r11, 0
0x81775DAC  stw      r31, 0x30(r29)
0x81775DB0  b        0x81775df4
0x81775DB4  addi     r11, r31, 1
0x81775DB8  li       r28, 1
0x81775DBC  stw      r11, 0x30(r29)
0x81775DC0  b        0x81775df4
0x81775DC4  cmplwi   cr6, r11, 0
0x81775DC8  beq      cr6, 0x81775df4
0x81775DCC  lwz      r11, 0xc4(r1)
0x81775DD0  cmplwi   cr6, r11, 0
0x81775DD4  bne      cr6, 0x81775de0
0x81775DD8  mr       r11, r27
0x81775DDC  b        0x81775de8
0x81775DE0  subf     r11, r30, r11
0x81775DE4  add      r11, r11, r23
0x81775DE8  lwz      r10, 0xc8(r1)
0x81775DEC  stw      r11, 0x2c(r29)
0x81775DF0  stw      r10, 0x30(r29)
0x81775DF4  lwz      r3, 0x34(r29)
0x81775DF8  lwz      r11, 0x38(r29)
0x81775DFC  cmplwi   cr6, r3, 0
0x81775E00  beq      cr6, 0x81775e70
0x81775E04  lwz      r31, 0xd0(r1)
0x81775E08  cmplw    cr6, r11, r31
0x81775E0C  ble      cr6, 0x81775e60
0x81775E10  mr       r5, r31
0x81775E14  lwz      r4, 0xcc(r1)
0x81775E18  bl       0x8172d590
0x81775E1C  lwz      r11, 0x34(r29)
0x81775E20  cmplwi   cr6, r25, 0
0x81775E24  stbx     r27, r11, r31
0x81775E28  beq      cr6, 0x81775e68
0x81775E2C  li       r4, 0
0x81775E30  lwz      r3, 0x34(r29)
0x81775E34  bl       0x81775150
0x81775E38  lwz      r11, 0x34(r29)
0x81775E3C  mr       r10, r11
0x81775E40  lbz      r9, 0(r11)
0x81775E44  addi     r11, r11, 1
0x81775E48  cmplwi   cr6, r9, 0
0x81775E4C  bne      cr6, 0x81775e40
0x81775E50  subf     r11, r10, r11
0x81775E54  addi     r11, r11, -1
0x81775E58  slwi     r31, r11, 0
0x81775E5C  b        0x81775e68
0x81775E60  addi     r31, r31, 1
0x81775E64  li       r28, 1
0x81775E68  stw      r31, 0x38(r29)
0x81775E6C  b        0x81775e90
0x81775E70  cmplwi   cr6, r11, 0
0x81775E74  beq      cr6, 0x81775e90
0x81775E78  lwz      r11, 0xcc(r1)
0x81775E7C  lwz      r10, 0xd0(r1)
0x81775E80  subf     r11, r30, r11
0x81775E84  add      r11, r11, r23
0x81775E88  stw      r10, 0x38(r29)
0x81775E8C  stw      r11, 0x34(r29)
0x81775E90  cmpwi    cr6, r28, 0
0x81775E94  beq      cr6, 0x81775e9c
0x81775E98  li       r26, 0x7a
0x81775E9C  lwz      r11, 0xd4(r1)
0x81775EA0  lhz      r10, 0xb0(r1)
0x81775EA4  cmplwi   r10, 0
0x81775EA8  stw      r11, 0xc(r29)
0x81775EAC  bne      0x81775ee8
0x81775EB0  lwz      r9, 0xd8(r1)
0x81775EB4  cmpwi    cr6, r9, 0
0x81775EB8  bne      cr6, 0x81775ee8
0x81775EBC  cmpwi    cr6, r11, 1
0x81775EC0  beq      cr6, 0x81775ee4
0x81775EC4  cmpwi    cr6, r11, 2
0x81775EC8  beq      cr6, 0x81775edc
0x81775ECC  cmpwi    cr6, r11, 3
0x81775ED0  bne      cr6, 0x81775ee8
0x81775ED4  li       r10, 0x45
0x81775ED8  b        0x81775ee8
0x81775EDC  li       r10, 0x1bb
0x81775EE0  b        0x81775ee8
0x81775EE4  li       r10, 0x50
0x81775EE8  sth      r10, 0x18(r29)
0x81775EEC  cmplwi   cr6, r24, 0
0x81775EF0  beq      cr6, 0x81775f18
0x81775EF4  lwz      r4, 0(r21)
0x81775EF8  mr       r5, r24
0x81775EFC  slwi     r11, r4, 2
0x81775F00  add      r11, r11, r22
0x81775F04  lwz      r11, -4(r11)
0x81775F08  addi     r3, r11, 8
0x81775F0C  bl       0x8176d930
0x81775F10  b        0x81775f18
0x81775F14  li       r26, 0x57
0x81775F18  cmplwi   cr6, r26, 0
0x81775F1C  beq      cr6, 0x81775f28
0x81775F20  mr       r3, r26
0x81775F24  bl       0x81722020
0x81775F28  cntlzw   r11, r26
0x81775F2C  rlwinm   r3, r11, 0x1b, 0x1f, 0x1f
0x81775F30  addi     r1, r1, 0x140
0x81775F34  b        0x8172d3fc
~~~

## Limits

- The table base and dashboard index are derived from the verified XAM and dashboard disassemblies; table entries are static pointers, not proof of runtime selection.
- Some exports have no PDATA record, so bounded windows are shown rather than claiming a full function boundary.
- No request or response is injected; no vulnerability is established by a dispatcher or function pointer alone.
