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

## Dispatch-table base references

### 0x8173AA18 (size 108)
- 0x8173AA30 computes 0x81AC7BE4

~~~asm
0x8173AA18  mflr     r12
0x8173AA1C  stw      r12, -8(r1)
0x8173AA20  stwu     r1, -0x60(r1)
0x8173AA24  bl       0x81a722d4
0x8173AA28  lis      r11, -0x7e54
0x8173AA2C  lwz      r9, 0x100(r13)
0x8173AA30  addi     r10, r11, 0x7be4
0x8173AA34  li       r8, 0
0x8173AA38  mr       r6, r10
0x8173AA3C  mfmsr    r7
0x8173AA40  mtmsrd   r13, 1
0x8173AA44  lwarx    r11, 0, r6
0x8173AA48  cmpw     cr6, r11, r8
0x8173AA4C  bne      cr6, 0x8173aa60
0x8173AA50  stwcx.   r9, 0, r6
0x8173AA54  mtmsrd   r7, 1
0x8173AA58  bne      0x8173aa3c
0x8173AA5C  b        0x8173aa68
0x8173AA60  stwcx.   r11, 0, r6
0x8173AA64  mtmsrd   r7, 1
0x8173AA68  mr       r11, r11
0x8173AA6C  cmpwi    cr6, r11, 0
0x8173AA70  bne      cr6, 0x8173aa34
0x8173AA74  addi     r1, r1, 0x60
0x8173AA78  lwz      r12, -8(r1)
0x8173AA7C  mtlr     r12
0x8173AA80  blr      
~~~

### 0x8173AF70 (size 112)
- 0x8173AF88 computes 0x81AC7BE8

~~~asm
0x8173AF70  mflr     r12
0x8173AF74  bl       0x8172d3cc
0x8173AF78  stwu     r1, -0x70(r1)
0x8173AF7C  lis      r11, -0x7e54
0x8173AF80  mr       r30, r10
0x8173AF84  slwi     r10, r3, 2
0x8173AF88  addi     r11, r11, 0x7be8
0x8173AF8C  add      r11, r10, r11
0x8173AF90  lwz      r11, -4(r11)
0x8173AF94  lwz      r3, 0(r11)
0x8173AF98  bl       0x8173d3f0
0x8173AF9C  or.      r31, r3, r3
0x8173AFA0  bne      0x8173afb0
0x8173AFA4  lis      r29, -0x7ff9
0x8173AFA8  ori      r29, r29, 0xe
0x8173AFAC  b        0x8173afd4
0x8173AFB0  mr       r3, r31
0x8173AFB4  bl       0x8173c648
0x8173AFB8  or.      r29, r3, r3
0x8173AFBC  beq      0x8173afcc
0x8173AFC0  mr       r3, r31
0x8173AFC4  bl       0x8173d4f8
0x8173AFC8  b        0x8173afd4
0x8173AFCC  addi     r11, r31, 0x14
0x8173AFD0  stw      r11, 0(r30)
0x8173AFD4  mr       r3, r29
0x8173AFD8  addi     r1, r1, 0x70
0x8173AFDC  b        0x8172d41c
~~~

### 0x8173B010 (size 104)
- 0x8173B024 computes 0x81AC7BE8

~~~asm
0x8173B010  mflr     r12
0x8173B014  bl       0x8172d3c8
0x8173B018  stwu     r1, -0x80(r1)
0x8173B01C  lis      r11, -0x7e54
0x8173B020  slwi     r10, r3, 2
0x8173B024  addi     r11, r11, 0x7be8
0x8173B028  mr       r31, r5
0x8173B02C  add      r11, r10, r11
0x8173B030  mr       r30, r6
0x8173B034  mr       r29, r7
0x8173B038  mr       r28, r8
0x8173B03C  lwz      r11, -4(r11)
0x8173B040  lwz      r3, 0(r11)
0x8173B044  bl       0x8173d6e0
0x8173B048  cmplwi   r3, 0
0x8173B04C  bne      0x8173b05c
0x8173B050  lis      r3, -0x7ff9
0x8173B054  ori      r3, r3, 6
0x8173B058  b        0x8173b070
0x8173B05C  mr       r7, r28
0x8173B060  mr       r6, r29
0x8173B064  mr       r5, r30
0x8173B068  mr       r4, r31
0x8173B06C  bl       0x8173d7f8
0x8173B070  addi     r1, r1, 0x80
0x8173B074  b        0x8172d418
~~~

### 0x8173B078 (size 84)
- 0x8173B094 computes 0x81AC7BE8

~~~asm
0x8173B078  mflr     r12
0x8173B07C  bl       0x8172d3c4
0x8173B080  stwu     r1, -0xb0(r1)
0x8173B084  lis      r11, -0x7e54
0x8173B088  lwz      r31, 0x124(r1)
0x8173B08C  slwi     r3, r3, 2
0x8173B090  lwz      r30, 0x11c(r1)
0x8173B094  addi     r11, r11, 0x7be8
0x8173B098  lwz      r29, 0x114(r1)
0x8173B09C  lwz      r28, 0x10c(r1)
0x8173B0A0  lwz      r27, 0x104(r1)
0x8173B0A4  add      r11, r3, r11
0x8173B0A8  stw      r31, 0x74(r1)
0x8173B0AC  stw      r30, 0x6c(r1)
0x8173B0B0  stw      r29, 0x64(r1)
0x8173B0B4  stw      r28, 0x5c(r1)
0x8173B0B8  lwz      r3, -4(r11)
0x8173B0BC  stw      r27, 0x54(r1)
0x8173B0C0  bl       0x8173ab70
0x8173B0C4  addi     r1, r1, 0xb0
0x8173B0C8  b        0x8172d414
~~~

### 0x8173B100 (size 96)
- 0x8173B114 computes 0x81AC7BE8

~~~asm
0x8173B100  mflr     r12
0x8173B104  bl       0x8172d3cc
0x8173B108  stwu     r1, -0x70(r1)
0x8173B10C  lis      r11, -0x7e54
0x8173B110  slwi     r10, r3, 2
0x8173B114  addi     r11, r11, 0x7be8
0x8173B118  mr       r31, r5
0x8173B11C  add      r11, r10, r11
0x8173B120  mr       r30, r6
0x8173B124  mr       r29, r7
0x8173B128  lwz      r11, -4(r11)
0x8173B12C  lwz      r3, 0(r11)
0x8173B130  bl       0x8173e368
0x8173B134  cmplwi   r3, 0
0x8173B138  bne      0x8173b148
0x8173B13C  lis      r3, -0x7ff9
0x8173B140  ori      r3, r3, 6
0x8173B144  b        0x8173b158
0x8173B148  mr       r6, r29
0x8173B14C  mr       r5, r30
0x8173B150  mr       r4, r31
0x8173B154  bl       0x8173e9f8
0x8173B158  addi     r1, r1, 0x70
0x8173B15C  b        0x8172d41c
~~~

### 0x8173B160 (size 80)
- 0x8173B174 computes 0x81AC7BE8

~~~asm
0x8173B160  mflr     r12
0x8173B164  stw      r12, -8(r1)
0x8173B168  stwu     r1, -0x60(r1)
0x8173B16C  lis      r11, -0x7e54
0x8173B170  slwi     r10, r3, 2
0x8173B174  addi     r11, r11, 0x7be8
0x8173B178  add      r11, r10, r11
0x8173B17C  lwz      r11, -4(r11)
0x8173B180  lwz      r3, 0(r11)
0x8173B184  bl       0x8173e368
0x8173B188  cmplwi   r3, 0
0x8173B18C  bne      0x8173b19c
0x8173B190  lis      r3, -0x7ff9
0x8173B194  ori      r3, r3, 6
0x8173B198  b        0x8173b1a0
0x8173B19C  bl       0x8173eac0
0x8173B1A0  addi     r1, r1, 0x60
0x8173B1A4  lwz      r12, -8(r1)
0x8173B1A8  mtlr     r12
0x8173B1AC  blr      
~~~

### 0x8173B1E0 (size 180)
- 0x8173B1FC computes 0x81AC7BE8

~~~asm
0x8173B1E0  mflr     r12
0x8173B1E4  bl       0x8172d3cc
0x8173B1E8  stwu     r1, -0x70(r1)
0x8173B1EC  mr       r31, r3
0x8173B1F0  bl       0x8173aa18
0x8173B1F4  lis      r11, -0x7e54
0x8173B1F8  slwi     r10, r31, 2
0x8173B1FC  addi     r11, r11, 0x7be8
0x8173B200  add      r30, r10, r11
0x8173B204  lwz      r11, -4(r30)
0x8173B208  cmplwi   cr6, r11, 0
0x8173B20C  bne      cr6, 0x8173b268
0x8173B210  mr       r3, r31
0x8173B214  bl       0x8173a9b8
0x8173B218  or.      r31, r3, r3
0x8173B21C  bne      0x8173b22c
0x8173B220  lis      r29, -0x7ff9
0x8173B224  ori      r29, r29, 0xe
0x8173B228  b        0x8173b23c
0x8173B22C  mr       r3, r31
0x8173B230  bl       0x8173ae98
0x8173B234  or.      r29, r3, r3
0x8173B238  beq      0x8173b260
0x8173B23C  lis      r10, -0x7e54
0x8173B240  li       r11, 0
0x8173B244  stw      r11, 0x7be4(r10)
0x8173B248  bl       0x81a722c4
0x8173B24C  cmplwi   cr6, r31, 0
0x8173B250  beq      cr6, 0x8173b288
0x8173B254  mr       r3, r31
0x8173B258  bl       0x81a72734
0x8173B25C  b        0x8173b288
0x8173B260  stw      r31, -4(r30)
0x8173B264  b        0x8173b274
0x8173B268  lwz      r10, 4(r11)
0x8173B26C  addi     r10, r10, 1
0x8173B270  stw      r10, 4(r11)
0x8173B274  lis      r10, -0x7e54
0x8173B278  li       r11, 0
0x8173B27C  stw      r11, 0x7be4(r10)
0x8173B280  bl       0x81a722c4
0x8173B284  li       r29, 0
0x8173B288  mr       r3, r29
0x8173B28C  addi     r1, r1, 0x70
0x8173B290  b        0x8172d41c
~~~

### 0x8173B298 (size 136)
- 0x8173B2B8 computes 0x81AC7BE8

~~~asm
0x8173B298  mflr     r12
0x8173B29C  stw      r12, -8(r1)
0x8173B2A0  std      r31, -0x10(r1)
0x8173B2A4  stwu     r1, -0x60(r1)
0x8173B2A8  mr       r31, r3
0x8173B2AC  bl       0x8173aa18
0x8173B2B0  lis      r11, -0x7e54
0x8173B2B4  slwi     r10, r31, 2
0x8173B2B8  addi     r11, r11, 0x7be8
0x8173B2BC  add      r11, r10, r11
0x8173B2C0  lwz      r31, -4(r11)
0x8173B2C4  cmplwi   cr6, r31, 0
0x8173B2C8  beq      cr6, 0x8173b2fc
0x8173B2CC  lwz      r10, 4(r31)
0x8173B2D0  addic.   r10, r10, -1
0x8173B2D4  stw      r10, 4(r31)
0x8173B2D8  bne      0x8173b2fc
0x8173B2DC  li       r10, 0
0x8173B2E0  stw      r10, -4(r11)
0x8173B2E4  lwz      r3, 0(r31)
0x8173B2E8  bl       0x8176c020
0x8173B2EC  lwz      r3, 0(r31)
0x8173B2F0  bl       0x81742440
0x8173B2F4  mr       r3, r31
0x8173B2F8  bl       0x81a72734
0x8173B2FC  lis      r10, -0x7e54
0x8173B300  li       r11, 0
0x8173B304  stw      r11, 0x7be4(r10)
0x8173B308  bl       0x81a722c4
0x8173B30C  addi     r1, r1, 0x60
0x8173B310  lwz      r12, -8(r1)
0x8173B314  mtlr     r12
0x8173B318  ld       r31, -0x10(r1)
0x8173B31C  blr      
~~~

### 0x8173B320 (size 124)
- 0x8173B338 computes 0x81AC7BE8

~~~asm
0x8173B320  mflr     r12
0x8173B324  bl       0x8172d3c8
0x8173B328  stwu     r1, -0x80(r1)
0x8173B32C  bl       0x8173aa18
0x8173B330  lis      r11, -0x7e54
0x8173B334  li       r29, 1
0x8173B338  addi     r31, r11, 0x7be8
0x8173B33C  li       r28, 4
0x8173B340  cmpwi    cr6, r29, 2
0x8173B344  beq      cr6, 0x8173b374
0x8173B348  cmpwi    cr6, r29, 3
0x8173B34C  beq      cr6, 0x8173b374
0x8173B350  lwz      r30, 0(r31)
0x8173B354  cmplwi   cr6, r30, 0
0x8173B358  beq      cr6, 0x8173b374
0x8173B35C  lwz      r3, 0(r30)
0x8173B360  bl       0x8176c020
0x8173B364  lwz      r3, 0(r30)
0x8173B368  bl       0x81742440
0x8173B36C  li       r11, 0
0x8173B370  stw      r11, 0(r31)
0x8173B374  addic.   r28, r28, -1
0x8173B378  addi     r29, r29, 1
0x8173B37C  addi     r31, r31, 4
0x8173B380  bne      0x8173b340
0x8173B384  lis      r10, -0x7e54
0x8173B388  li       r11, 0
0x8173B38C  stw      r11, 0x7be4(r10)
0x8173B390  bl       0x81a722c4
0x8173B394  addi     r1, r1, 0x80
0x8173B398  b        0x8172d418
~~~

### 0x8173B630 (size 120)
- 0x8173B654 computes 0x81AC7BE8

~~~asm
0x8173B630  mflr     r12
0x8173B634  stw      r12, -8(r1)
0x8173B638  std      r30, -0x18(r1)
0x8173B63C  std      r31, -0x10(r1)
0x8173B640  stwu     r1, -0x70(r1)
0x8173B644  lwz      r10, 0x908(r3)
0x8173B648  lis      r11, -0x7e54
0x8173B64C  lwz      r9, 0x978(r3)
0x8173B650  mr       r31, r3
0x8173B654  addi     r11, r11, 0x7be8
0x8173B658  slwi     r10, r10, 2
0x8173B65C  cmpwi    cr6, r9, 0
0x8173B660  add      r11, r10, r11
0x8173B664  lwz      r11, -4(r11)
0x8173B668  addi     r30, r11, 8
0x8173B66C  beq      cr6, 0x8173b67c
0x8173B670  mr       r3, r30
0x8173B674  lwz      r4, 0x970(r31)
0x8173B678  bl       0x8173eef0
0x8173B67C  mr       r3, r31
0x8173B680  bl       0x8173d550
0x8173B684  mr       r4, r31
0x8173B688  mr       r3, r30
0x8173B68C  bl       0x8173eef0
0x8173B690  addi     r1, r1, 0x70
0x8173B694  lwz      r12, -8(r1)
0x8173B698  mtlr     r12
0x8173B69C  ld       r30, -0x18(r1)
0x8173B6A0  ld       r31, -0x10(r1)
0x8173B6A4  blr      
~~~

### 0x8173BA78 (size 900)
- 0x8173BAA4 computes 0x81AC7BE8

~~~asm
0x8173BA78  mflr     r12
0x8173BA7C  bl       0x8172d390
0x8173BA80  stwu     r1, -0x190(r1)
0x8173BA84  lis      r11, -0x7e54
0x8173BA88  stw      r9, 0x1d4(r1)
0x8173BA8C  mr       r31, r10
0x8173BA90  stw      r6, 0x1bc(r1)
0x8173BA94  mr       r25, r7
0x8173BA98  stw      r8, 0x1cc(r1)
0x8173BA9C  mr       r7, r9
0x8173BAA0  slwi     r10, r3, 2
0x8173BAA4  addi     r11, r11, 0x7be8
0x8173BAA8  addi     r9, r1, 0xc0
0x8173BAAC  add      r11, r10, r11
0x8173BAB0  stw      r9, 0x84(r1)
0x8173BAB4  addi     r10, r1, 0xdc
0x8173BAB8  addi     r9, r1, 0xd8
0x8173BABC  mr       r27, r5
0x8173BAC0  stw      r10, 0x7c(r1)
0x8173BAC4  mr       r6, r8
0x8173BAC8  stw      r9, 0x74(r1)
0x8173BACC  lwz      r11, -4(r11)
0x8173BAD0  addi     r8, r1, 0xd4
0x8173BAD4  addi     r10, r1, 0xcc
0x8173BAD8  addi     r9, r1, 0xc4
0x8173BADC  stw      r8, 0x6c(r1)
0x8173BAE0  addi     r5, r1, 0xe0
0x8173BAE4  stw      r10, 0x64(r1)
0x8173BAE8  mr       r26, r4
0x8173BAEC  stw      r9, 0x5c(r1)
0x8173BAF0  mr       r16, r3
0x8173BAF4  stw      r5, 0x54(r1)
0x8173BAF8  addi     r29, r11, 8
0x8173BAFC  addi     r10, r1, 0xd0
0x8173BB00  addi     r9, r1, 0xe8
0x8173BB04  stw      r29, 0xc8(r1)
0x8173BB08  addi     r8, r1, 0xe4
0x8173BB0C  mr       r5, r25
0x8173BB10  mr       r4, r27
0x8173BB14  mr       r3, r26
0x8173BB18  li       r24, 0
0x8173BB1C  bl       0x8173b4b8
0x8173BB20  cmplwi   cr6, r31, 0
0x8173BB24  bne      cr6, 0x8173bb58
0x8173BB28  lwz      r30, 0xc0(r1)
0x8173BB2C  li       r11, 1
0x8173BB30  mr       r4, r16
0x8173BB34  mr       r5, r30
0x8173BB38  stw      r11, 0xc0(r1)
0x8173BB3C  mr       r3, r29
0x8173BB40  bl       0x8173eed0
0x8173BB44  or.      r31, r3, r3
0x8173BB48  beq      0x8173bdf0
0x8173BB4C  mr       r11, r30
0x8173BB50  stw      r30, 0x1e4(r1)
0x8173BB54  b        0x8173bb70
0x8173BB58  lwz      r11, 0xc0(r1)
0x8173BB5C  lwz      r10, 0x1e4(r1)
0x8173BB60  stw      r24, 0xc0(r1)
0x8173BB64  cmplw    cr6, r10, r11
0x8173BB68  blt      cr6, 0x8173bdf0
0x8173BB6C  slwi     r11, r10, 0
0x8173BB70  lwz      r5, 0xc4(r1)
0x8173BB74  cmplw    cr6, r11, r5
0x8173BB78  blt      cr6, 0x8173bdd8
0x8173BB7C  li       r4, 0
0x8173BB80  mr       r3, r31
0x8173BB84  add      r14, r5, r31
0x8173BB88  subf     r30, r5, r11
0x8173BB8C  bl       0x8172d4f0
0x8173BB90  lwz      r20, 0xcc(r1)
0x8173BB94  cmplw    cr6, r30, r20
0x8173BB98  blt      cr6, 0x8173bdd8
0x8173BB9C  mr       r5, r20
0x8173BBA0  li       r4, 0
0x8173BBA4  mr       r3, r14
0x8173BBA8  add      r15, r14, r20
0x8173BBAC  subf     r30, r20, r30
0x8173BBB0  bl       0x8172d4f0
0x8173BBB4  lwz      r18, 0xd0(r1)
0x8173BBB8  cmplw    cr6, r30, r18
0x8173BBBC  blt      cr6, 0x8173bdd8
0x8173BBC0  lwz      r23, 0xd4(r1)
0x8173BBC4  subf     r11, r18, r30
0x8173BBC8  add      r17, r15, r18
0x8173BBCC  cmplw    cr6, r11, r23
0x8173BBD0  blt      cr6, 0x8173bdd8
0x8173BBD4  lwz      r28, 0xd8(r1)
0x8173BBD8  subf     r11, r23, r11
0x8173BBDC  add      r19, r17, r23
0x8173BBE0  cmplw    cr6, r11, r28
0x8173BBE4  blt      cr6, 0x8173bdd8
0x8173BBE8  lwz      r30, 0xdc(r1)
0x8173BBEC  subf     r11, r28, r11
0x8173BBF0  add      r22, r19, r28
0x8173BBF4  cmplw    cr6, r11, r30
0x8173BBF8  blt      cr6, 0x8173bdd8
0x8173BBFC  lwz      r10, 0xe0(r1)
0x8173BC00  subf     r29, r30, r11
0x8173BC04  add      r21, r22, r30
0x8173BC08  cmplw    cr6, r29, r10
0x8173BC0C  blt      cr6, 0x8173bdd4
0x8173BC10  cmplw    cr6, r29, r20
0x8173BC14  blt      cr6, 0x8173bdd4
0x8173BC18  li       r5, 0x9b8
0x8173BC1C  lwz      r3, 0xc8(r1)
0x8173BC20  mr       r4, r16
0x8173BC24  bl       0x8173eed0
0x8173BC28  or.      r24, r3, r3
0x8173BC2C  beq      0x8173bdd4
0x8173BC30  stw      r28, 0x94(r1)
0x8173BC34  mr       r9, r29
0x8173BC38  stw      r30, 0xa4(r1)
0x8173BC3C  mr       r10, r15
0x8173BC40  lwz      r11, 0xc4(r1)
0x8173BC44  mr       r8, r21
0x8173BC48  lwz      r30, 0x1ec(r1)
0x8173BC4C  mr       r5, r31
0x8173BC50  lwz      r29, 0x1d4(r1)
0x8173BC54  mr       r4, r16
0x8173BC58  lwz      r28, 0x1cc(r1)
0x8173BC5C  mr       r3, r24
0x8173BC60  lwz      r7, 0xc0(r1)
0x8173BC64  lwz      r6, 0x1e4(r1)
0x8173BC68  stw      r19, 0x8c(r1)
0x8173BC6C  stw      r23, 0x84(r1)
0x8173BC70  stw      r17, 0x7c(r1)
0x8173BC74  stw      r20, 0x74(r1)
0x8173BC78  stw      r22, 0x9c(r1)
0x8173BC7C  stw      r14, 0x6c(r1)
0x8173BC80  stw      r11, 0x64(r1)
0x8173BC84  stw      r29, 0xb4(r1)
0x8173BC88  stw      r28, 0xac(r1)
0x8173BC8C  stw      r30, 0xbc(r1)
0x8173BC90  stw      r31, 0x5c(r1)
0x8173BC94  stw      r18, 0x54(r1)
0x8173BC98  bl       0x8173b830
0x8173BC9C  lis      r23, -0x7ea0
0x8173BCA0  li       r5, 0xd
0x8173BCA4  addi     r30, r23, -0x794
0x8173BCA8  addi     r4, r30, -0x11c
0x8173BCAC  lwz      r31, 0x9a0(r24)
0x8173BCB0  mr       r3, r31
0x8173BCB4  bl       0x8172d590
0x8173BCB8  lwz      r28, 0xe4(r1)
0x8173BCBC  addi     r29, r31, 0xd
0x8173BCC0  mr       r5, r28
0x8173BCC4  mr       r3, r29
0x8173BCC8  mr       r4, r26
0x8173BCCC  bl       0x8172d590
0x8173BCD0  li       r11, 0x23
0x8173BCD4  lwz      r31, 0xe8(r1)
0x8173BCD8  mr       r4, r27
0x8173BCDC  stbux    r11, r29, r28
0x8173BCE0  mr       r5, r31
0x8173BCE4  addi     r29, r29, 1
0x8173BCE8  mr       r3, r29
0x8173BCEC  bl       0x8172d590
0x8173BCF0  add      r29, r29, r31
0x8173BCF4  addi     r4, r30, -0x10c
0x8173BCF8  mr       r3, r29
0x8173BCFC  li       r5, 0x2c
0x8173BD00  bl       0x8172d590
0x8173BD04  addi     r29, r29, 0x2c
0x8173BD08  addi     r4, r30, -0xdc
0x8173BD0C  mr       r3, r29
0x8173BD10  li       r5, 0x94
0x8173BD14  bl       0x8172d590
0x8173BD18  addi     r29, r29, 0x94
0x8173BD1C  mr       r5, r31
0x8173BD20  mr       r3, r29
0x8173BD24  mr       r4, r27
0x8173BD28  bl       0x8172d590
0x8173BD2C  add      r29, r29, r31
0x8173BD30  addi     r4, r30, -0x44
0x8173BD34  mr       r3, r29
0x8173BD38  li       r5, 0xa
0x8173BD3C  bl       0x8172d590
0x8173BD40  addi     r29, r29, 0xa
0x8173BD44  mr       r5, r28
0x8173BD48  mr       r3, r29
0x8173BD4C  mr       r4, r26
0x8173BD50  bl       0x8172d590
0x8173BD54  lwz      r11, -0x38(r30)
0x8173BD58  mr       r5, r25
0x8173BD5C  lwz      r4, 0x1bc(r1)
0x8173BD60  stwux    r11, r29, r28
0x8173BD64  addi     r29, r29, 4
0x8173BD68  mr       r3, r29
0x8173BD6C  bl       0x8172d590
0x8173BD70  addi     r4, r30, -0x30
0x8173BD74  add      r29, r29, r25
0x8173BD78  li       r5, 0xa
0x8173BD7C  mr       r3, r29
0x8173BD80  bl       0x8172d590
0x8173BD84  addi     r29, r29, 0xa
0x8173BD88  mr       r5, r31
0x8173BD8C  mr       r4, r27
0x8173BD90  mr       r3, r29
0x8173BD94  bl       0x8172d590
0x8173BD98  addi     r4, r30, -0x24
0x8173BD9C  add      r30, r29, r31
0x8173BDA0  li       r5, 0x20
0x8173BDA4  mr       r3, r30
0x8173BDA8  bl       0x8172d590
0x8173BDAC  addi     r30, r30, 0x20
0x8173BDB0  mr       r5, r31
0x8173BDB4  mr       r4, r27
0x8173BDB8  mr       r3, r30
0x8173BDBC  bl       0x8172d590
0x8173BDC0  ld       r11, -0x794(r23)
0x8173BDC4  li       r10, 0
0x8173BDC8  stdux    r11, r30, r31
0x8173BDCC  stb      r10, 8(r30)
0x8173BDD0  b        0x8173bdf0
0x8173BDD4  lwz      r29, 0xc8(r1)
0x8173BDD8  lwz      r11, 0xc0(r1)
0x8173BDDC  cmpwi    cr6, r11, 0
0x8173BDE0  beq      cr6, 0x8173bdf0
0x8173BDE4  mr       r4, r31
0x8173BDE8  mr       r3, r29
0x8173BDEC  bl       0x8173eef0
0x8173BDF0  mr       r3, r24
0x8173BDF4  addi     r1, r1, 0x190
0x8173BDF8  b        0x8172d3e0
~~~

### 0x8173C648 (size 964)
- 0x8173C78C computes 0x81AC7BE8

~~~asm
0x8173C648  mflr     r12
0x8173C64C  bl       0x8172d3c0
0x8173C650  stwu     r1, -0xc0(r1)
0x8173C654  li       r26, 0
0x8173C658  li       r5, 0
0x8173C65C  li       r4, 0
0x8173C660  mr       r31, r3
0x8173C664  mr       r27, r26
0x8173C668  bl       0x8185f880
0x8173C66C  or.      r30, r3, r3
0x8173C670  bne      0x8173c980
0x8173C674  mr       r3, r31
0x8173C678  li       r27, 1
0x8173C67C  bl       0x8173c450
0x8173C680  or.      r30, r3, r3
0x8173C684  bne      0x8173c980
0x8173C688  li       r6, 0x11
0x8173C68C  lwz      r3, 0x18(r31)
0x8173C690  li       r5, 2
0x8173C694  li       r4, 2
0x8173C698  bl       0x81741ad8
0x8173C69C  cmpwi    cr6, r3, -1
0x8173C6A0  stw      r3, 0x28(r31)
0x8173C6A4  bne      cr6, 0x8173c6bc
0x8173C6A8  bl       0x817428d8
0x8173C6AC  cmpwi    r3, 0
0x8173C6B0  bgt      0x8173c7c8
0x8173C6B4  mr       r30, r3
0x8173C6B8  b        0x8173c980
0x8173C6BC  addi     r11, r1, 0x70
0x8173C6C0  li       r10, 2
0x8173C6C4  li       r30, 0xa
0x8173C6C8  std      r26, 0(r11)
0x8173C6CC  std      r26, 8(r11)
0x8173C6D0  sth      r10, 0x70(r1)
0x8173C6D4  li       r5, 2
0x8173C6D8  lwz      r3, 0x18(r31)
0x8173C6DC  addi     r4, r1, 0x50
0x8173C6E0  bl       0x81740ec0
0x8173C6E4  lhz      r10, 0x50(r1)
0x8173C6E8  mr       r11, r10
0x8173C6EC  cmplwi   cr6, r10, 0x400
0x8173C6F0  ble      cr6, 0x8173c738
0x8173C6F4  cmplwi   cr6, r10, 0x7fff
0x8173C6F8  bge      cr6, 0x8173c738
0x8173C6FC  cmplwi   cr6, r10, 0x76c
0x8173C700  beq      cr6, 0x8173c738
0x8173C704  sth      r10, 0x72(r1)
0x8173C708  li       r6, 0x10
0x8173C70C  addi     r5, r1, 0x70
0x8173C710  lwz      r4, 0x28(r31)
0x8173C714  lwz      r3, 0x18(r31)
0x8173C718  bl       0x81741bd8
0x8173C71C  cmpwi    r3, 0
0x8173C720  beq      0x8173c740
0x8173C724  bl       0x817428d8
0x8173C728  cmpwi    cr6, r3, 0x2740
0x8173C72C  bne      cr6, 0x8173c7c0
0x8173C730  addi     r30, r30, -1
0x8173C734  sth      r26, 0x50(r1)
0x8173C738  cmplwi   cr6, r30, 0
0x8173C73C  bne      cr6, 0x8173c6d4
0x8173C740  lwz      r11, 0x1c(r31)
0x8173C744  lis      r10, 0
0x8173C748  clrlwi.  r11, r11, 0x1f
0x8173C74C  ori      r29, r10, 0xffff
0x8173C750  bne      0x8173c780
0x8173C754  stw      r27, 0x54(r1)
0x8173C758  li       r8, 4
0x8173C75C  addi     r7, r1, 0x54
0x8173C760  lwz      r4, 0x28(r31)
0x8173C764  li       r6, 0x5802
0x8173C768  lwz      r3, 0x18(r31)
0x8173C76C  mr       r5, r29
0x8173C770  bl       0x81741b48
0x8173C774  cmpwi    r3, 0
0x8173C778  beq      0x8173c780
0x8173C77C  bl       0x817428d8
0x8173C780  lis      r11, -0x7e54
0x8173C784  lwz      r3, 0x18(r31)
0x8173C788  stw      r27, 0x54(r1)
0x8173C78C  addi     r28, r11, 0x7be8
0x8173C790  slwi     r11, r3, 2
0x8173C794  add      r11, r11, r28
0x8173C798  lwz      r11, -4(r11)
0x8173C79C  lwz      r11, 0xc(r11)
0x8173C7A0  cmpwi    cr6, r11, 0
0x8173C7A4  beq      cr6, 0x8173c7d4
0x8173C7A8  bl       0x81810058
0x8173C7AC  or.      r30, r3, r3
0x8173C7B0  blt      0x8173c980
0x8173C7B4  lwz      r3, 0x18(r31)
0x8173C7B8  li       r6, 0x5803
0x8173C7BC  b        0x8173c7d8
0x8173C7C0  cmpwi    cr6, r3, 0
0x8173C7C4  ble      cr6, 0x8173c6b4
0x8173C7C8  clrlwi   r11, r3, 0x10
0x8173C7CC  oris     r30, r11, 0x8007
0x8173C7D0  b        0x8173c980
0x8173C7D4  li       r6, 0x5801
0x8173C7D8  li       r8, 4
0x8173C7DC  lwz      r4, 0x28(r31)
0x8173C7E0  addi     r7, r1, 0x54
0x8173C7E4  mr       r5, r29
0x8173C7E8  bl       0x81741b48
0x8173C7EC  cmpwi    cr6, r3, 0
0x8173C7F0  bne      cr6, 0x8173c6a8
0x8173C7F4  addi     r3, r31, 0x3c
0x8173C7F8  lwz      r4, 0x28(r31)
0x8173C7FC  bl       0x8173bfb8
0x8173C800  or.      r30, r3, r3
0x8173C804  bne      0x8173c980
0x8173C808  li       r6, 0x11
0x8173C80C  lwz      r3, 0x18(r31)
0x8173C810  li       r5, 2
0x8173C814  li       r4, 2
0x8173C818  bl       0x81741ad8
0x8173C81C  mr       r4, r3
0x8173C820  cmpwi    cr6, r3, -1
0x8173C824  stw      r3, 0x2c(r31)
0x8173C828  beq      cr6, 0x8173c6a8
0x8173C82C  stw      r27, 0x58(r1)
0x8173C830  li       r8, 4
0x8173C834  addi     r7, r1, 0x58
0x8173C838  lwz      r3, 0x18(r31)
0x8173C83C  li       r6, 4
0x8173C840  mr       r5, r29
0x8173C844  bl       0x81741b48
0x8173C848  cmpwi    r3, 0
0x8173C84C  bne      0x8173c6a8
0x8173C850  li       r11, 0x76c
0x8173C854  lwz      r4, 0x2c(r31)
0x8173C858  li       r6, 0x10
0x8173C85C  lwz      r3, 0x18(r31)
0x8173C860  sth      r11, 0x72(r1)
0x8173C864  addi     r5, r1, 0x70
0x8173C868  bl       0x81741bd8
0x8173C86C  cmpwi    r3, 0
0x8173C870  bne      0x8173c6a8
0x8173C874  addi     r11, r1, 0x60
0x8173C878  lwz      r4, 0x2c(r31)
0x8173C87C  lis      r10, -0x1001
0x8173C880  lwz      r3, 0x18(r31)
0x8173C884  li       r8, 8
0x8173C888  ori      r10, r10, 0xfffa
0x8173C88C  addi     r7, r1, 0x60
0x8173C890  std      r26, 0(r11)
0x8173C894  stw      r10, 0x60(r1)
0x8173C898  li       r6, 5
0x8173C89C  li       r5, 0
0x8173C8A0  bl       0x81741b48
0x8173C8A4  cmpwi    r3, 0
0x8173C8A8  bne      0x8173c6a8
0x8173C8AC  lwz      r11, 0x1c(r31)
0x8173C8B0  clrlwi.  r11, r11, 0x1f
0x8173C8B4  bne      0x8173c8e4
0x8173C8B8  stw      r27, 0x54(r1)
0x8173C8BC  li       r8, 4
0x8173C8C0  addi     r7, r1, 0x54
0x8173C8C4  lwz      r4, 0x2c(r31)
0x8173C8C8  li       r6, 0x5802
0x8173C8CC  lwz      r3, 0x18(r31)
0x8173C8D0  mr       r5, r29
0x8173C8D4  bl       0x81741b48
0x8173C8D8  cmpwi    r3, 0
0x8173C8DC  beq      0x8173c8e4
0x8173C8E0  bl       0x817428d8
0x8173C8E4  lwz      r3, 0x18(r31)
0x8173C8E8  stw      r27, 0x54(r1)
0x8173C8EC  slwi     r11, r3, 2
0x8173C8F0  add      r11, r11, r28
0x8173C8F4  lwz      r11, -4(r11)
0x8173C8F8  lwz      r11, 0xc(r11)
0x8173C8FC  cmpwi    cr6, r11, 0
0x8173C900  beq      cr6, 0x8173c91c
0x8173C904  bl       0x81810058
0x8173C908  or.      r30, r3, r3
0x8173C90C  blt      0x8173c980
0x8173C910  lwz      r3, 0x18(r31)
0x8173C914  li       r6, 0x5803
0x8173C918  b        0x8173c920
0x8173C91C  li       r6, 0x5801
0x8173C920  li       r8, 4
0x8173C924  lwz      r4, 0x2c(r31)
0x8173C928  addi     r7, r1, 0x54
0x8173C92C  mr       r5, r29
0x8173C930  bl       0x81741b48
0x8173C934  cmpwi    cr6, r3, 0
0x8173C938  bne      cr6, 0x8173c6a8
0x8173C93C  lwz      r11, 0x24(r31)
0x8173C940  cmplwi   cr6, r11, 0
0x8173C944  bne      cr6, 0x8173c950
0x8173C948  stw      r26, 0x34(r31)
0x8173C94C  b        0x8173ca00
0x8173C950  addi     r3, r31, 0x480
0x8173C954  lwz      r4, 0x2c(r31)
0x8173C958  bl       0x8173bfb8
0x8173C95C  or.      r30, r3, r3
0x8173C960  bne      0x8173c980
0x8173C964  addi     r5, r31, 0x920
0x8173C968  lwz      r6, 0x30(r31)
0x8173C96C  addi     r3, r31, 0x8c4
0x8173C970  lwz      r4, 0x28(r31)
0x8173C974  bl       0x8173c128
0x8173C978  or.      r30, r3, r3
0x8173C97C  beq      0x8173ca00
0x8173C980  lwz      r4, 0x2c(r31)
0x8173C984  li       r29, -1
0x8173C988  cmpwi    cr6, r4, -1
0x8173C98C  beq      cr6, 0x8173c99c
0x8173C990  lwz      r3, 0x18(r31)
0x8173C994  bl       0x81741af8
0x8173C998  stw      r29, 0x2c(r31)
0x8173C99C  lwz      r4, 0x28(r31)
0x8173C9A0  cmpwi    cr6, r4, -1
0x8173C9A4  beq      cr6, 0x8173c9b4
0x8173C9A8  lwz      r3, 0x18(r31)
0x8173C9AC  bl       0x81741af8
0x8173C9B0  stw      r29, 0x28(r31)
0x8173C9B4  cmpwi    cr6, r27, 0
0x8173C9B8  beq      cr6, 0x8173ca00
0x8173C9BC  b        0x8173c9e4
0x8173C9C0  lwz      r11, 0x4c(r31)
0x8173C9C4  cmplwi   cr6, r11, 0x103
0x8173C9C8  beq      cr6, 0x8173c9e4
0x8173C9CC  lwz      r11, 0x490(r31)
0x8173C9D0  cmplwi   cr6, r11, 0x103
0x8173C9D4  beq      cr6, 0x8173c9e4
0x8173C9D8  lwz      r11, 0x8d4(r31)
0x8173C9DC  cmplwi   cr6, r11, 0x103
0x8173C9E0  bne      cr6, 0x8173c9f8
0x8173C9E4  li       r4, 0
0x8173C9E8  mr       r3, r31
0x8173C9EC  bl       0x8185fa78
0x8173C9F0  cmpwi    r3, 0
0x8173C9F4  beq      0x8173c9c0
0x8173C9F8  mr       r3, r31
0x8173C9FC  bl       0x8185f9e0
0x8173CA00  mr       r3, r30
0x8173CA04  addi     r1, r1, 0xc0
0x8173CA08  b        0x8172d410
~~~

### 0x8173D3F0 (size 264)
- 0x8173D408 computes 0x81AC7BE8

~~~asm
0x8173D3F0  mflr     r12
0x8173D3F4  bl       0x8172d3ac
0x8173D3F8  stwu     r1, -0xb0(r1)
0x8173D3FC  lis      r11, -0x7e54
0x8173D400  mr       r21, r9
0x8173D404  slwi     r9, r3, 2
0x8173D408  addi     r10, r11, 0x7be8
0x8173D40C  mr       r29, r3
0x8173D410  add      r10, r9, r10
0x8173D414  mr       r28, r4
0x8173D418  mr       r25, r5
0x8173D41C  mr       r24, r6
0x8173D420  mr       r23, r7
0x8173D424  lwz      r10, -4(r10)
0x8173D428  mr       r22, r8
0x8173D42C  mr       r11, r4
0x8173D430  addi     r3, r10, 8
0x8173D434  lbz      r10, 0(r11)
0x8173D438  addi     r11, r11, 1
0x8173D43C  cmplwi   cr6, r10, 0
0x8173D440  bne      cr6, 0x8173d434
0x8173D444  subf     r11, r28, r11
0x8173D448  mulli    r27, r25, 0x194
0x8173D44C  addi     r11, r11, -1
0x8173D450  mr       r4, r29
0x8173D454  slwi     r30, r11, 0
0x8173D458  addi     r26, r30, 0x56
0x8173D45C  add      r11, r27, r26
0x8173D460  addi     r5, r11, 0x920
0x8173D464  bl       0x8173eed0
0x8173D468  or.      r31, r3, r3
0x8173D46C  beq      0x8173d4ec
0x8173D470  mr       r10, r21
0x8173D474  mr       r9, r22
0x8173D478  mr       r8, r23
0x8173D47C  mr       r7, r24
0x8173D480  mr       r6, r25
0x8173D484  mr       r5, r26
0x8173D488  mr       r4, r29
0x8173D48C  mr       r3, r31
0x8173D490  bl       0x8173d1e0
0x8173D494  lis      r11, -0x7ea0
0x8173D498  addi     r29, r31, 0x920
0x8173D49C  addi     r26, r11, -0x6f0
0x8173D4A0  li       r5, 0x52
0x8173D4A4  mr       r4, r26
0x8173D4A8  mr       r3, r29
0x8173D4AC  bl       0x8172d590
0x8173D4B0  addi     r29, r29, 0x52
0x8173D4B4  stw      r30, 0x91c(r31)
0x8173D4B8  mr       r5, r30
0x8173D4BC  stw      r29, 0x918(r31)
0x8173D4C0  mr       r4, r28
0x8173D4C4  mr       r3, r29
0x8173D4C8  bl       0x8172d590
0x8173D4CC  lwz      r11, 0x54(r26)
0x8173D4D0  mr       r5, r27
0x8173D4D4  li       r4, 0
0x8173D4D8  stwx     r11, r29, r30
0x8173D4DC  lwz      r11, 0x30(r31)
0x8173D4E0  add      r11, r11, r31
0x8173D4E4  addi     r3, r11, 0x920
0x8173D4E8  bl       0x8172d4f0
0x8173D4EC  mr       r3, r31
0x8173D4F0  addi     r1, r1, 0xb0
0x8173D4F4  b        0x8172d3fc
~~~

### 0x8173D4F8 (size 88)
- 0x8173D518 computes 0x81AC7BE8

~~~asm
0x8173D4F8  mflr     r12
0x8173D4FC  stw      r12, -8(r1)
0x8173D500  std      r30, -0x18(r1)
0x8173D504  std      r31, -0x10(r1)
0x8173D508  stwu     r1, -0x70(r1)
0x8173D50C  lwz      r10, 0x18(r3)
0x8173D510  lis      r11, -0x7e54
0x8173D514  mr       r30, r3
0x8173D518  addi     r11, r11, 0x7be8
0x8173D51C  slwi     r10, r10, 2
0x8173D520  add      r11, r10, r11
0x8173D524  lwz      r31, -4(r11)
0x8173D528  bl       0x8173d350
0x8173D52C  mr       r4, r30
0x8173D530  addi     r3, r31, 8
0x8173D534  bl       0x8173eef0
0x8173D538  addi     r1, r1, 0x70
0x8173D53C  lwz      r12, -8(r1)
0x8173D540  mtlr     r12
0x8173D544  ld       r30, -0x18(r1)
0x8173D548  ld       r31, -0x10(r1)
0x8173D54C  blr      
~~~

### 0x8173D688 (size 88)
- 0x8173D6A8 computes 0x81AC7BE8

~~~asm
0x8173D688  mflr     r12
0x8173D68C  stw      r12, -8(r1)
0x8173D690  std      r30, -0x18(r1)
0x8173D694  std      r31, -0x10(r1)
0x8173D698  stwu     r1, -0x70(r1)
0x8173D69C  lwz      r10, 0x908(r3)
0x8173D6A0  lis      r11, -0x7e54
0x8173D6A4  mr       r30, r3
0x8173D6A8  addi     r11, r11, 0x7be8
0x8173D6AC  slwi     r10, r10, 2
0x8173D6B0  add      r11, r10, r11
0x8173D6B4  lwz      r31, -4(r11)
0x8173D6B8  bl       0x8173d550
0x8173D6BC  mr       r4, r30
0x8173D6C0  addi     r3, r31, 8
0x8173D6C4  bl       0x8173eef0
0x8173D6C8  addi     r1, r1, 0x70
0x8173D6CC  lwz      r12, -8(r1)
0x8173D6D0  mtlr     r12
0x8173D6D4  ld       r30, -0x18(r1)
0x8173D6D8  ld       r31, -0x10(r1)
0x8173D6DC  blr      
~~~

### 0x8173DD88 (size 164)
- 0x8173DD9C computes 0x81AC7BE8

~~~asm
0x8173DD88  mflr     r12
0x8173DD8C  bl       0x8172d3bc
0x8173DD90  stwu     r1, -0x90(r1)
0x8173DD94  lis      r11, -0x7e54
0x8173DD98  slwi     r10, r3, 2
0x8173DD9C  addi     r11, r11, 0x7be8
0x8173DDA0  mulli    r27, r4, 0x4a4
0x8173DDA4  add      r11, r10, r11
0x8173DDA8  mulli    r26, r5, 0x410
0x8173DDAC  lwz      r11, -4(r11)
0x8173DDB0  mr       r30, r3
0x8173DDB4  addi     r3, r11, 8
0x8173DDB8  add      r11, r26, r27
0x8173DDBC  mr       r29, r4
0x8173DDC0  mr       r28, r5
0x8173DDC4  mr       r4, r30
0x8173DDC8  addi     r5, r11, 0x5a88
0x8173DDCC  mr       r25, r6
0x8173DDD0  bl       0x8173eed0
0x8173DDD4  or.      r31, r3, r3
0x8173DDD8  beq      0x8173de20
0x8173DDDC  mr       r7, r25
0x8173DDE0  mr       r6, r28
0x8173DDE4  mr       r5, r29
0x8173DDE8  mr       r4, r30
0x8173DDEC  mr       r3, r31
0x8173DDF0  bl       0x8173d710
0x8173DDF4  mr       r5, r27
0x8173DDF8  li       r4, 0
0x8173DDFC  addi     r3, r31, 0x5a88
0x8173DE00  bl       0x8172d4f0
0x8173DE04  lwz      r11, 0x974(r31)
0x8173DE08  mr       r5, r26
0x8173DE0C  mulli    r11, r11, 0x4a4
0x8173DE10  add      r11, r11, r31
0x8173DE14  li       r4, 0
0x8173DE18  addi     r3, r11, 0x5a88
0x8173DE1C  bl       0x8172d4f0
0x8173DE20  mr       r3, r31
0x8173DE24  addi     r1, r1, 0x90
0x8173DE28  b        0x8172d40c
~~~

### 0x8173E310 (size 88)
- 0x8173E330 computes 0x81AC7BE8

~~~asm
0x8173E310  mflr     r12
0x8173E314  stw      r12, -8(r1)
0x8173E318  std      r30, -0x18(r1)
0x8173E31C  std      r31, -0x10(r1)
0x8173E320  stwu     r1, -0x70(r1)
0x8173E324  lwz      r10, 0x64f4(r3)
0x8173E328  lis      r11, -0x7e54
0x8173E32C  mr       r30, r3
0x8173E330  addi     r11, r11, 0x7be8
0x8173E334  slwi     r10, r10, 2
0x8173E338  add      r11, r10, r11
0x8173E33C  lwz      r31, -4(r11)
0x8173E340  bl       0x8173de30
0x8173E344  mr       r4, r30
0x8173E348  addi     r3, r31, 8
0x8173E34C  bl       0x8173eef0
0x8173E350  addi     r1, r1, 0x70
0x8173E354  lwz      r12, -8(r1)
0x8173E358  mtlr     r12
0x8173E35C  ld       r30, -0x18(r1)
0x8173E360  ld       r31, -0x10(r1)
0x8173E364  blr      
~~~

### 0x8173EBE0 (size 568)
- 0x8173EBF4 computes 0x81AC7BE8

~~~asm
0x8173EBE0  mflr     r12
0x8173EBE4  bl       0x8172d3a8
0x8173EBE8  stwu     r1, -0xc0(r1)
0x8173EBEC  lis      r11, -0x7e54
0x8173EBF0  slwi     r10, r3, 2
0x8173EBF4  addi     r11, r11, 0x7be8
0x8173EBF8  li       r20, 0
0x8173EBFC  add      r11, r10, r11
0x8173EC00  mr       r26, r3
0x8173EC04  mr       r25, r4
0x8173EC08  mr       r21, r5
0x8173EC0C  mr       r22, r6
0x8173EC10  lwz      r11, -4(r11)
0x8173EC14  mr       r30, r7
0x8173EC18  mr       r24, r8
0x8173EC1C  mr       r28, r20
0x8173EC20  li       r27, 1
0x8173EC24  mr       r29, r20
0x8173EC28  cmplwi   cr6, r7, 0
0x8173EC2C  addi     r3, r11, 8
0x8173EC30  beq      cr6, 0x8173eca0
0x8173EC34  addi     r11, r6, 8
0x8173EC38  mtctr    r7
0x8173EC3C  lwz      r9, -8(r11)
0x8173EC40  mr       r10, r9
0x8173EC44  lbz      r8, 0(r10)
0x8173EC48  addi     r10, r10, 1
0x8173EC4C  cmplwi   cr6, r8, 0
0x8173EC50  bne      cr6, 0x8173ec44
0x8173EC54  subf     r10, r9, r10
0x8173EC58  lwz      r9, -4(r11)
0x8173EC5C  addi     r10, r10, -1
0x8173EC60  cmpwi    cr6, r9, 2
0x8173EC64  slwi     r10, r10, 0
0x8173EC68  add      r10, r10, r28
0x8173EC6C  addi     r28, r10, 1
0x8173EC70  bne      cr6, 0x8173ec8c
0x8173EC74  lwz      r10, 0(r11)
0x8173EC78  add      r29, r10, r29
0x8173EC7C  cmplw    cr6, r10, r27
0x8173EC80  ble      cr6, 0x8173ec98
0x8173EC84  slwi     r27, r10, 0
0x8173EC88  b        0x8173ec98
0x8173EC8C  cmplwi   cr6, r27, 0xc
0x8173EC90  bge      cr6, 0x8173ec98
0x8173EC94  li       r27, 0xc
0x8173EC98  addi     r11, r11, 0x10
0x8173EC9C  bdnz     0x8173ec3c
0x8173ECA0  mr       r11, r21
0x8173ECA4  lbz      r10, 0(r11)
0x8173ECA8  addi     r11, r11, 1
0x8173ECAC  cmplwi   cr6, r10, 0
0x8173ECB0  bne      cr6, 0x8173eca4
0x8173ECB4  subf     r11, r21, r11
0x8173ECB8  mulli    r10, r30, 0x14
0x8173ECBC  addi     r11, r11, -1
0x8173ECC0  mr       r4, r26
0x8173ECC4  slwi     r11, r11, 0
0x8173ECC8  addi     r23, r11, 1
0x8173ECCC  add      r11, r10, r23
0x8173ECD0  add      r11, r11, r29
0x8173ECD4  add      r11, r11, r28
0x8173ECD8  add      r11, r11, r27
0x8173ECDC  addi     r5, r11, 0x6f94
0x8173ECE0  bl       0x8173eed0
0x8173ECE4  or.      r31, r3, r3
0x8173ECE8  beq      0x8173ee0c
0x8173ECEC  li       r10, 0x11c
0x8173ECF0  mr       r9, r29
0x8173ECF4  stw      r24, 0x54(r1)
0x8173ECF8  mr       r8, r28
0x8173ECFC  mr       r7, r27
0x8173ED00  mr       r6, r30
0x8173ED04  mr       r5, r25
0x8173ED08  mr       r4, r26
0x8173ED0C  mr       r3, r31
0x8173ED10  bl       0x8173e480
0x8173ED14  lwz      r11, 0x6e54(r31)
0x8173ED18  lwz      r10, 0x6e58(r31)
0x8173ED1C  mr       r5, r29
0x8173ED20  addi     r11, r11, 0x586
0x8173ED24  lwz      r9, 0x6e5c(r31)
0x8173ED28  li       r4, 0
0x8173ED2C  mulli    r11, r11, 0x14
0x8173ED30  add      r9, r9, r10
0x8173ED34  add      r10, r10, r11
0x8173ED38  add      r11, r9, r11
0x8173ED3C  addi     r29, r31, 0x6e78
0x8173ED40  add      r27, r11, r31
0x8173ED44  add      r28, r10, r31
0x8173ED48  mr       r3, r27
0x8173ED4C  bl       0x8172d4f0
0x8173ED50  cmplwi   cr6, r30, 0
0x8173ED54  beq      cr6, 0x8173edec
0x8173ED58  addi     r11, r22, -8
0x8173ED5C  addi     r10, r29, 0x10
0x8173ED60  lwz      r9, 8(r11)
0x8173ED64  addi     r8, r28, -1
0x8173ED68  addi     r9, r9, -1
0x8173ED6C  lbzu     r7, 1(r9)
0x8173ED70  extsb.   r6, r7
0x8173ED74  stbu     r7, 1(r8)
0x8173ED78  bne      0x8173ed6c
0x8173ED7C  stw      r28, -0x10(r10)
0x8173ED80  lwz      r9, 8(r11)
0x8173ED84  mr       r8, r9
0x8173ED88  lbz      r7, 0(r8)
0x8173ED8C  addi     r8, r8, 1
0x8173ED90  cmplwi   cr6, r7, 0
0x8173ED94  bne      cr6, 0x8173ed88
0x8173ED98  subf     r9, r9, r8
0x8173ED9C  lwz      r8, 0xc(r11)
0x8173EDA0  addi     r9, r9, -1
0x8173EDA4  slwi     r9, r9, 0
0x8173EDA8  stw      r8, -0xc(r10)
0x8173EDAC  add      r9, r9, r28
0x8173EDB0  lwz      r8, 0xc(r11)
0x8173EDB4  cmpwi    cr6, r8, 2
0x8173EDB8  addi     r28, r9, 1
0x8173EDBC  bne      cr6, 0x8173edd0
0x8173EDC0  stw      r27, 0(r10)
0x8173EDC4  lwz      r9, 0x10(r11)
0x8173EDC8  add      r27, r9, r27
0x8173EDCC  b        0x8173edd4
0x8173EDD0  stw      r20, 0(r10)
0x8173EDD4  lwzu     r9, 0x10(r11)
0x8173EDD8  addic.   r30, r30, -1
0x8173EDDC  stw      r20, -4(r10)
0x8173EDE0  stw      r9, -8(r10)
0x8173EDE4  addi     r10, r10, 0x14
0x8173EDE8  bne      0x8173ed60
0x8173EDEC  mr       r3, r27
0x8173EDF0  li       r5, 0x11c
0x8173EDF4  li       r4, 0
0x8173EDF8  bl       0x8172d4f0
0x8173EDFC  addi     r3, r27, 0x11c
0x8173EE00  mr       r5, r23
0x8173EE04  mr       r4, r21
0x8173EE08  bl       0x8172d590
0x8173EE0C  mr       r3, r31
0x8173EE10  addi     r1, r1, 0xc0
0x8173EE14  b        0x8172d3f8
~~~

### 0x8173FD88 (size 176)
- 0x8173FDA0 computes 0x81AC7BFC

~~~asm
0x8173FD88  mflr     r12
0x8173FD8C  bl       0x8172d3cc
0x8173FD90  stwu     r1, -0x80(r1)
0x8173FD94  bl       0x81a722d4
0x8173FD98  lis      r11, -0x7e54
0x8173FD9C  li       r30, 0
0x8173FDA0  addi     r31, r11, 0x7bfc
0x8173FDA4  li       r29, 1
0x8173FDA8  mr       r8, r31
0x8173FDAC  mfmsr    r9
0x8173FDB0  mtmsrd   r13, 1
0x8173FDB4  lwarx    r10, 0, r8
0x8173FDB8  cmpw     cr6, r10, r30
0x8173FDBC  bne      cr6, 0x8173fdd0
0x8173FDC0  stwcx.   r29, 0, r8
0x8173FDC4  mtmsrd   r9, 1
0x8173FDC8  bne      0x8173fdac
0x8173FDCC  b        0x8173fdd8
0x8173FDD0  stwcx.   r10, 0, r8
0x8173FDD4  mtmsrd   r9, 1
0x8173FDD8  mr       r11, r10
0x8173FDDC  b        0x8173fe28
0x8173FDE0  std      r30, 0x50(r1)
0x8173FDE4  addi     r5, r1, 0x50
0x8173FDE8  li       r4, 0
0x8173FDEC  li       r3, 1
0x8173FDF0  bl       0x81a73324
0x8173FDF4  mr       r9, r31
0x8173FDF8  mfmsr    r10
0x8173FDFC  mtmsrd   r13, 1
0x8173FE00  lwarx    r11, 0, r9
0x8173FE04  cmpw     cr6, r11, r30
0x8173FE08  bne      cr6, 0x8173fe1c
0x8173FE0C  stwcx.   r29, 0, r9
0x8173FE10  mtmsrd   r10, 1
0x8173FE14  bne      0x8173fdf8
0x8173FE18  b        0x8173fe24
0x8173FE1C  stwcx.   r11, 0, r9
0x8173FE20  mtmsrd   r10, 1
0x8173FE24  mr       r11, r11
0x8173FE28  cmpwi    cr6, r11, 0
0x8173FE2C  bne      cr6, 0x8173fde0
0x8173FE30  addi     r1, r1, 0x80
0x8173FE34  b        0x8172d41c
~~~

### 0x8173FF78 (size 276)
- 0x8173FFC4 computes 0x81AC7C00

~~~asm
0x8173FF78  mflr     r12
0x8173FF7C  bl       0x8172d3c4
0x8173FF80  stwu     r1, -0xa0(r1)
0x8173FF84  mr       r31, r3
0x8173FF88  mr       r30, r5
0x8173FF8C  mr       r27, r6
0x8173FF90  cmplwi   cr6, r3, 0
0x8173FF94  beq      cr6, 0x81740084
0x8173FF98  addi     r11, r4, 0x6d
0x8173FF9C  slwi     r11, r11, 6
0x8173FFA0  lwzx     r11, r11, r3
0x8173FFA4  cmplwi   cr6, r11, 0
0x8173FFA8  bgt      cr6, 0x8173ffc0
0x8173FFAC  slwi     r11, r4, 6
0x8173FFB0  add      r11, r11, r3
0x8173FFB4  lwz      r11, 0x1b44(r11)
0x8173FFB8  cmplwi   cr6, r11, 0
0x8173FFBC  ble      cr6, 0x81740084
0x8173FFC0  lis      r11, -0x7e54
0x8173FFC4  addi     r29, r11, 0x7c00
0x8173FFC8  mr       r3, r29
0x8173FFCC  bl       0x81763388
0x8173FFD0  mr       r28, r3
0x8173FFD4  addi     r10, r31, 0xcc
0x8173FFD8  mr       r11, r30
0x8173FFDC  addi     r9, r30, 6
0x8173FFE0  lbz      r8, 0(r11)
0x8173FFE4  lbz      r7, 0(r10)
0x8173FFE8  subf.    r8, r7, r8
0x8173FFEC  bne      0x81740000
0x8173FFF0  addi     r11, r11, 1
0x8173FFF4  addi     r10, r10, 1
0x8173FFF8  cmpw     cr6, r11, r9
0x8173FFFC  bne      cr6, 0x8173ffe0
0x81740000  cmpwi    r8, 0
0x81740004  bne      0x81740010
0x81740008  lis      r10, -0x8000
0x8174000C  b        0x81740040
0x81740010  lwz      r11, 0(r30)
0x81740014  cmpwi    cr6, r11, -1
0x81740018  bne      cr6, 0x81740030
0x8174001C  lhz      r11, 4(r30)
0x81740020  cmplwi   cr6, r11, 0xffff
0x81740024  bne      cr6, 0x81740030
0x81740028  lis      r10, -0x7e00
0x8174002C  b        0x81740040
0x81740030  lbz      r11, 0(r30)
0x81740034  clrlwi.  r11, r11, 0x1f
0x81740038  beq      0x81740078
0x8174003C  lis      r10, -0x7800
0x81740040  addis    r9, r27, 1
0x81740044  stw      r10, 0x58(r1)
0x81740048  li       r11, 0
0x8174004C  addi     r9, r9, -0xe
0x81740050  addi     r10, r30, 0xe
0x81740054  sth      r11, 0x56(r1)
0x81740058  sth      r9, 0x54(r1)
0x8174005C  addi     r4, r1, 0x50
0x81740060  stw      r10, 0x50(r1)
0x81740064  mr       r3, r31
0x81740068  stw      r11, 0x5c(r1)
0x8174006C  stw      r11, 0x60(r1)
0x81740070  stw      r11, 0x64(r1)
0x81740074  bl       0x817617a8
0x81740078  mr       r4, r28
0x8174007C  mr       r3, r29
0x81740080  bl       0x81763410
0x81740084  addi     r1, r1, 0xa0
0x81740088  b        0x8172d414
~~~

### 0x81740090 (size 2096)
- 0x817405FC computes 0x81AC7C00

~~~asm
0x81740090  mflr     r12
0x81740094  bl       0x8172d3c4
0x81740098  stwu     r1, -0xe0(r1)
0x8174009C  mr       r30, r3
0x817400A0  mr       r11, r5
0x817400A4  mr       r31, r6
0x817400A8  mr       r28, r7
0x817400AC  cmplwi   cr6, r3, 0
0x817400B0  bne      cr6, 0x817400bc
0x817400B4  li       r3, 0x276d
0x817400B8  b        0x817408b8
0x817400BC  cmplwi   cr6, r11, 0x1389
0x817400C0  bgt      cr6, 0x81740550
0x817400C4  beq      cr6, 0x81740530
0x817400C8  addi     r10, r11, -1
0x817400CC  cmplwi   cr6, r10, 0xa
0x817400D0  bgt      cr6, 0x817407f4
0x817400D4  lis      r12, -0x7ea0
0x817400D8  slwi     r0, r10, 1
0x817400DC  addi     r12, r12, 0x78
0x817400E0  lhzx     r0, r12, r0
0x817400E4  lis      r12, -0x7e8c
0x817400E8  addi     r12, r12, 0xfc
0x817400EC  nop      
0x817400F0  add      r12, r12, r0
0x817400F4  mtctr    r12
0x817400F8  bctr     
0x817400FC  lwz      r11, 0(r28)
0x81740100  cmplwi   cr6, r11, 0xd
0x81740104  blt      cr6, 0x817403a0
0x81740108  slwi     r11, r4, 7
0x8174010C  li       r29, 0
0x81740110  add      r11, r11, r30
0x81740114  stb      r29, 0(r31)
0x81740118  addi     r10, r4, 0x6d
0x8174011C  addi     r11, r11, 0x710
0x81740120  slwi     r10, r10, 6
0x81740124  add      r10, r10, r30
0x81740128  lbz      r9, 0x64(r11)
0x8174012C  stb      r9, 1(r31)
0x81740130  lbz      r9, 0x65(r11)
0x81740134  stb      r9, 6(r31)
0x81740138  lbz      r9, 0x66(r11)
0x8174013C  stb      r9, 7(r31)
0x81740140  lbz      r9, 0x67(r11)
0x81740144  stb      r9, 8(r31)
0x81740148  lbz      r9, 0x68(r11)
0x8174014C  stb      r9, 9(r31)
0x81740150  lbz      r9, 0x69(r11)
0x81740154  stb      r9, 0xa(r31)
0x81740158  lbz      r9, 0x6a(r11)
0x8174015C  stb      r9, 0xb(r31)
0x81740160  lbz      r9, 0x6b(r11)
0x81740164  stb      r9, 0xc(r31)
0x81740168  lbz      r9, 0x30(r10)
0x8174016C  stb      r9, 2(r31)
0x81740170  lbz      r9, 0x31(r10)
0x81740174  stb      r9, 3(r31)
0x81740178  lbz      r9, 0x32(r10)
0x8174017C  stb      r9, 4(r31)
0x81740180  lbz      r9, 0x33(r10)
0x81740184  stb      r9, 5(r31)
0x81740188  lwz      r9, 0(r28)
0x8174018C  cmplwi   cr6, r9, 0x4c
0x81740190  blt      cr6, 0x81740394
0x81740194  stb      r29, 0xd(r31)
0x81740198  li       r9, 0x4c
0x8174019C  stb      r29, 0xe(r31)
0x817401A0  lbz      r8, 0xc0(r30)
0x817401A4  stb      r8, 0xf(r31)
0x817401A8  lbz      r8, 0xc1(r30)
0x817401AC  stb      r8, 0x10(r31)
0x817401B0  lbz      r8, 0xc2(r30)
0x817401B4  stb      r8, 0x11(r31)
0x817401B8  lbz      r8, 0xc3(r30)
0x817401BC  stb      r8, 0x12(r31)
0x817401C0  lbz      r8, 0x758(r30)
0x817401C4  stb      r8, 0x20(r31)
0x817401C8  lbz      r8, 0x759(r30)
0x817401CC  stb      r8, 0x21(r31)
0x817401D0  lbz      r8, 0x75a(r30)
0x817401D4  stb      r8, 0x22(r31)
0x817401D8  lbz      r8, 0x75b(r30)
0x817401DC  stb      r8, 0x23(r31)
0x817401E0  lbz      r8, 0x75c(r30)
0x817401E4  stb      r8, 0x24(r31)
0x817401E8  lbz      r8, 0x75d(r30)
0x817401EC  stb      r8, 0x25(r31)
0x817401F0  lbz      r8, 0x75e(r30)
0x817401F4  stb      r8, 0x26(r31)
0x817401F8  lbz      r8, 0x75f(r30)
0x817401FC  stb      r8, 0x27(r31)
0x81740200  lbz      r8, 0x760(r30)
0x81740204  stb      r8, 0x28(r31)
0x81740208  lbz      r8, 0x761(r30)
0x8174020C  stb      r8, 0x29(r31)
0x81740210  lbz      r8, 0x762(r30)
0x81740214  stb      r8, 0x2a(r31)
0x81740218  lbz      r8, 0x763(r30)
0x8174021C  stb      r8, 0x2b(r31)
0x81740220  lbz      r8, 0x764(r30)
0x81740224  stb      r8, 0x2c(r31)
0x81740228  lbz      r8, 0x765(r30)
0x8174022C  stb      r8, 0x2d(r31)
0x81740230  lbz      r8, 0x766(r30)
0x81740234  stb      r8, 0x2e(r31)
0x81740238  lbz      r8, 0x767(r30)
0x8174023C  stb      r8, 0x2f(r31)
0x81740240  lbz      r8, 0x768(r30)
0x81740244  stb      r8, 0x30(r31)
0x81740248  lbz      r8, 0x769(r30)
0x8174024C  stb      r8, 0x31(r31)
0x81740250  lbz      r8, 0x76a(r30)
0x81740254  stb      r8, 0x32(r31)
0x81740258  lbz      r8, 0x76b(r30)
0x8174025C  stb      r8, 0x33(r31)
0x81740260  lbz      r8, 0x76c(r30)
0x81740264  stb      r8, 0x34(r31)
0x81740268  lbz      r8, 0x76d(r30)
0x8174026C  stb      r8, 0x35(r31)
0x81740270  lbz      r8, 0x76e(r30)
0x81740274  stb      r8, 0x36(r31)
0x81740278  lbz      r8, 0x76f(r30)
0x8174027C  stb      r8, 0x37(r31)
0x81740280  lbz      r8, 0x770(r30)
0x81740284  stb      r8, 0x38(r31)
0x81740288  lbz      r8, 0x771(r30)
0x8174028C  stb      r8, 0x39(r31)
0x81740290  lbz      r8, 0x772(r30)
0x81740294  stb      r8, 0x3a(r31)
0x81740298  lbz      r8, 0x773(r30)
0x8174029C  stb      r8, 0x3b(r31)
0x817402A0  lbz      r8, 0x774(r30)
0x817402A4  stb      r8, 0x3c(r31)
0x817402A8  lbz      r8, 0x775(r30)
0x817402AC  stb      r8, 0x3d(r31)
0x817402B0  lbz      r8, 0x776(r30)
0x817402B4  stb      r8, 0x3e(r31)
0x817402B8  lbz      r8, 0x777(r30)
0x817402BC  stb      r8, 0x3f(r31)
0x817402C0  lbz      r8, 0x778(r30)
0x817402C4  stb      r8, 0x40(r31)
0x817402C8  lbz      r8, 0x6c(r11)
0x817402CC  stb      r8, 0x13(r31)
0x817402D0  lbz      r8, 0x6d(r11)
0x817402D4  stb      r8, 0x14(r31)
0x817402D8  lbz      r8, 0x6e(r11)
0x817402DC  stb      r8, 0x15(r31)
0x817402E0  lbz      r8, 0x6f(r11)
0x817402E4  stb      r8, 0x16(r31)
0x817402E8  lbz      r8, 0x70(r11)
0x817402EC  stb      r8, 0x17(r31)
0x817402F0  lbz      r8, 0x71(r11)
0x817402F4  stb      r8, 0x18(r31)
0x817402F8  lbz      r8, 0x72(r11)
0x817402FC  stb      r8, 0x19(r31)
0x81740300  lbz      r8, 0x73(r11)
0x81740304  stb      r8, 0x1a(r31)
0x81740308  lbz      r8, 0x74(r11)
0x8174030C  stb      r8, 0x1b(r31)
0x81740310  lbz      r8, 0x75(r11)
0x81740314  stb      r8, 0x1c(r31)
0x81740318  lbz      r8, 0x76(r11)
0x8174031C  stb      r8, 0x1d(r31)
0x81740320  lbz      r8, 0x77(r11)
0x81740324  stb      r8, 0x1e(r31)
0x81740328  lbz      r11, 0x78(r11)
0x8174032C  stb      r11, 0x1f(r31)
0x81740330  lbz      r11, 0x34(r10)
0x81740334  stb      r11, 0x41(r31)
0x81740338  lbz      r11, 0x35(r10)
0x8174033C  stb      r11, 0x42(r31)
0x81740340  lbz      r11, 0x36(r10)
0x81740344  stb      r11, 0x43(r31)
0x81740348  lbz      r11, 0x37(r10)
0x8174034C  stb      r11, 0x44(r31)
0x81740350  lbz      r11, 0x38(r10)
0x81740354  stb      r11, 0x45(r31)
0x81740358  lbz      r11, 0x39(r10)
0x8174035C  stb      r11, 0x46(r31)
0x81740360  lbz      r11, 0x3a(r10)
0x81740364  stb      r11, 0x47(r31)
0x81740368  lbz      r11, 0x3b(r10)
0x8174036C  stb      r11, 0x48(r31)
0x81740370  lbz      r11, 0x3c(r10)
0x81740374  stb      r11, 0x49(r31)
0x81740378  lbz      r11, 0x3d(r10)
0x8174037C  stb      r11, 0x4a(r31)
0x81740380  lbz      r11, 0x3e(r10)
0x81740384  stb      r11, 0x4b(r31)
0x81740388  stb      r9, 0(r31)
0x8174038C  stw      r9, 0(r28)
0x81740390  b        0x817408b4
0x81740394  li       r11, 0xd
0x81740398  stb      r11, 0(r31)
0x8174039C  b        0x817403a8
0x817403A0  li       r11, 0xd
0x817403A4  li       r29, 0x2738
0x817403A8  stw      r11, 0(r28)
0x817403AC  b        0x817408b4
0x817403B0  lwz      r11, 0(r28)
0x817403B4  cmplwi   cr6, r11, 8
0x817403B8  blt      cr6, 0x817403d8
0x817403BC  addi     r4, r1, 0x50
0x817403C0  li       r3, -1
0x817403C4  bl       0x81a733d4
0x817403C8  ld       r11, 0x50(r1)
0x817403CC  li       r29, 0
0x817403D0  std      r11, 0(r31)
0x817403D4  b        0x817403dc
0x817403D8  li       r29, 0x2738
0x817403DC  li       r11, 8
0x817403E0  b        0x817403a8
0x817403E4  lwz      r11, 0(r28)
0x817403E8  cmplwi   cr6, r11, 4
0x817403EC  blt      cr6, 0x8174040c
0x817403F0  addi     r4, r1, 0x50
0x817403F4  li       r3, -1
0x817403F8  bl       0x81a733d4
0x817403FC  lwz      r11, 0x80(r1)
0x81740400  li       r29, 0
0x81740404  stw      r11, 0(r31)
0x81740408  b        0x81740410
0x8174040C  li       r29, 0x2738
0x81740410  li       r11, 4
0x81740414  b        0x817403a8
0x81740418  lwz      r11, 0(r28)
0x8174041C  cmplwi   cr6, r11, 8
0x81740420  blt      cr6, 0x817403d8
0x81740424  addi     r4, r1, 0x50
0x81740428  li       r3, -1
0x8174042C  bl       0x81a733d4
0x81740430  ld       r10, 0x70(r1)
0x81740434  ld       r11, 0x78(r1)
0x81740438  ld       r8, 0x68(r1)
0x8174043C  add      r11, r11, r10
0x81740440  ld       r9, 0x60(r1)
0x81740444  add      r11, r11, r8
0x81740448  add      r11, r11, r9
0x8174044C  ld       r10, 0x58(r1)
0x81740450  add      r11, r11, r10
0x81740454  b        0x817403cc
0x81740458  lwz      r11, 0(r28)
0x8174045C  cmplwi   cr6, r11, 4
0x81740460  blt      cr6, 0x8174040c
0x81740464  addi     r4, r1, 0x50
0x81740468  li       r3, -1
0x8174046C  bl       0x81a733d4
0x81740470  lwz      r10, 0x90(r1)
0x81740474  lwz      r11, 0x94(r1)
0x81740478  lwz      r8, 0x8c(r1)
0x8174047C  add      r11, r11, r10
0x81740480  lwz      r9, 0x88(r1)
0x81740484  add      r11, r11, r8
0x81740488  add      r11, r11, r9
0x8174048C  lwz      r10, 0x84(r1)
0x81740490  add      r11, r11, r10
0x81740494  b        0x81740400
0x81740498  lwz      r11, 0(r28)
0x8174049C  cmplwi   cr6, r11, 8
0x817404A0  blt      cr6, 0x817403d8
0x817404A4  slwi     r11, r4, 7
0x817404A8  add      r11, r11, r30
0x817404AC  ld       r11, 0x710(r11)
0x817404B0  b        0x817403cc
0x817404B4  lwz      r11, 0(r28)
0x817404B8  cmplwi   cr6, r11, 4
0x817404BC  blt      cr6, 0x8174040c
0x817404C0  slwi     r11, r4, 7
0x817404C4  add      r11, r11, r30
0x817404C8  lwz      r11, 0x720(r11)
0x817404CC  b        0x81740400
0x817404D0  lwz      r11, 0(r28)
0x817404D4  cmplwi   cr6, r11, 8
0x817404D8  blt      cr6, 0x817403d8
0x817404DC  slwi     r11, r4, 7
0x817404E0  add      r11, r11, r30
0x817404E4  ld       r11, 0x718(r11)
0x817404E8  b        0x817403cc
0x817404EC  lwz      r11, 0(r28)
0x817404F0  cmplwi   cr6, r11, 4
0x817404F4  blt      cr6, 0x8174040c
0x817404F8  slwi     r11, r4, 7
0x817404FC  add      r11, r11, r30
0x81740500  lwz      r11, 0x724(r11)
0x81740504  b        0x81740400
0x81740508  li       r29, 0x271d
0x8174050C  b        0x817408b4
0x81740510  lwz      r11, 0(r28)
0x81740514  cmplwi   cr6, r11, 4
0x81740518  blt      cr6, 0x8174040c
0x8174051C  slwi     r11, r4, 7
0x81740520  add      r11, r11, r30
0x81740524  lhz      r11, 0x772(r11)
0x81740528  rlwinm   r11, r11, 0x1c, 0x1f, 0x1f
0x8174052C  b        0x81740400
0x81740530  lwz      r11, 0(r28)
0x81740534  cmplwi   cr6, r11, 4
0x81740538  blt      cr6, 0x8174040c
0x8174053C  slwi     r11, r4, 7
0x81740540  add      r11, r11, r30
0x81740544  lhz      r11, 0x772(r11)
0x81740548  clrlwi   r11, r11, 0x1f
0x8174054C  b        0x81740400
0x81740550  cmplwi   cr6, r11, 0x2f01
0x81740554  bgt      cr6, 0x817407f4
0x81740558  beq      cr6, 0x817407c0
0x8174055C  addi     r10, r11, -0x138a
0x81740560  cmplwi   cr6, r10, 0xf
0x81740564  bgt      cr6, 0x817407f4
0x81740568  lis      r12, -0x7ea0
0x8174056C  addi     r12, r12, 0x68
0x81740570  lbzx     r0, r12, r10
0x81740574  slwi     r0, r0, 2
0x81740578  lis      r12, -0x7e8c
0x8174057C  nop      
0x81740580  addi     r12, r12, 0x590
0x81740584  add      r12, r12, r0
0x81740588  mtctr    r12
0x8174058C  bctr     
0x81740590  lwz      r11, 0(r28)
0x81740594  cmplwi   cr6, r11, 0x10
0x81740598  blt      cr6, 0x817405d4
0x8174059C  li       r29, 0
0x817405A0  stw      r29, 0(r31)
0x817405A4  stw      r29, 4(r31)
0x817405A8  stw      r29, 8(r31)
0x817405AC  stw      r29, 0xc(r31)
0x817405B0  lwz      r11, 0x1c94(r30)
0x817405B4  stw      r11, 0(r31)
0x817405B8  lwz      r11, 0x154c(r30)
0x817405BC  stw      r11, 4(r31)
0x817405C0  lwz      r11, 0x1550(r30)
0x817405C4  stw      r11, 8(r31)
0x817405C8  lwz      r11, 0x1254(r30)
0x817405CC  stw      r11, 0xc(r31)
0x817405D0  b        0x817405d8
0x817405D4  li       r29, 0x2738
0x817405D8  li       r11, 0x10
0x817405DC  b        0x817403a8
0x817405E0  lwz      r11, 0(r28)
0x817405E4  cmplwi   cr6, r11, 0x18
0x817405E8  blt      cr6, 0x8174063c
0x817405EC  li       r29, 0
0x817405F0  lis      r11, -0x7e54
0x817405F4  std      r29, 0(r31)
0x817405F8  std      r29, 8(r31)
0x817405FC  addi     r27, r11, 0x7c00
0x81740600  std      r29, 0x10(r31)
0x81740604  mr       r3, r27
0x81740608  bl       0x81763388
0x8174060C  ld       r11, 0x790(r30)
0x81740610  mr       r4, r3
0x81740614  mr       r3, r27
0x81740618  std      r11, 0(r31)
0x8174061C  ld       r11, 0x798(r30)
0x81740620  std      r11, 8(r31)
0x81740624  lwz      r11, 0x7a0(r30)
0x81740628  stw      r11, 0x10(r31)
0x8174062C  lwz      r11, 0x7a4(r30)
0x81740630  stw      r11, 0x14(r31)
0x81740634  bl       0x81763410
0x81740638  b        0x81740640
0x8174063C  li       r29, 0x2738
0x81740640  li       r11, 0x18
0x81740644  b        0x817403a8
0x81740648  lwz      r11, 0(r28)
0x8174064C  cmplwi   cr6, r11, 0x14
0x81740650  blt      cr6, 0x81740668
0x81740654  mr       r5, r31
0x81740658  mr       r3, r30
0x8174065C  bl       0x8174ba20
0x81740660  mr       r29, r3
0x81740664  b        0x8174066c
0x81740668  li       r29, 0x2738
0x8174066C  li       r11, 0x14
0x81740670  b        0x817403a8
0x81740674  lwz      r11, 0(r28)
0x81740678  cmplwi   cr6, r11, 0x10
0x8174067C  blt      cr6, 0x817405d4
0x81740680  mr       r5, r31
0x81740684  mr       r3, r30
0x81740688  bl       0x81744560
0x8174068C  mr       r29, r3
0x81740690  b        0x817405d8
0x81740694  lwz      r11, 0(r28)
0x81740698  cmplwi   cr6, r11, 4
0x8174069C  blt      cr6, 0x8174040c
0x817406A0  lwz      r11, 0x1558(r30)
0x817406A4  b        0x81740400
0x817406A8  lwz      r11, 0(r28)
0x817406AC  cmplwi   cr6, r11, 4
0x817406B0  blt      cr6, 0x8174040c
0x817406B4  slwi     r11, r4, 7
0x817406B8  add      r11, r11, r30
0x817406BC  lhz      r11, 0x772(r11)
0x817406C0  rlwinm   r11, r11, 0x1f, 0x1f, 0x1f
0x817406C4  b        0x81740400
0x817406C8  lwz      r11, 0(r28)
0x817406CC  cmplwi   cr6, r11, 4
0x817406D0  blt      cr6, 0x8174040c
0x817406D4  slwi     r11, r4, 7
0x817406D8  add      r11, r11, r30
0x817406DC  lhz      r11, 0x772(r11)
0x817406E0  rlwinm   r11, r11, 0x1e, 0x1f, 0x1f
0x817406E4  b        0x81740400
0x817406E8  lwz      r11, 0(r28)
0x817406EC  cmplwi   cr6, r11, 0x10
0x817406F0  blt      cr6, 0x817405d4
0x817406F4  mr       r4, r31
0x817406F8  mr       r3, r30
0x817406FC  bl       0x81761440
0x81740700  b        0x8174068c
0x81740704  mr       r5, r28
0x81740708  mr       r4, r31
0x8174070C  mr       r3, r30
0x81740710  bl       0x81749ed8
0x81740714  b        0x817408b0
0x81740718  mr       r5, r28
0x8174071C  mr       r4, r31
0x81740720  mr       r3, r30
0x81740724  bl       0x8174c0a0
0x81740728  b        0x817408b0
0x8174072C  lwz      r11, 0(r28)
0x81740730  cmplwi   cr6, r11, 2
0x81740734  blt      cr6, 0x81740748
0x81740738  lhz      r11, 0x9a6(r30)
0x8174073C  li       r29, 0
0x81740740  sth      r11, 0(r31)
0x81740744  b        0x8174074c
0x81740748  li       r29, 0x2738
0x8174074C  li       r11, 2
0x81740750  b        0x817403a8
0x81740754  lwz      r11, 0(r28)
0x81740758  cmplwi   cr6, r11, 4
0x8174075C  blt      cr6, 0x8174040c
0x81740760  mr       r3, r30
0x81740764  bl       0x8174c2c8
0x81740768  stw      r3, 0(r31)
0x8174076C  li       r29, 0
0x81740770  b        0x81740410
0x81740774  lwz      r11, 0(r28)
0x81740778  cmplwi   cr6, r11, 8
0x8174077C  blt      cr6, 0x817403d8
0x81740780  mr       r3, r30
0x81740784  bl       0x8174b4b8
0x81740788  std      r3, 0(r31)
0x8174078C  li       r29, 0
0x81740790  b        0x817403dc
0x81740794  lwz      r11, 0(r28)
0x81740798  cmplwi   cr6, r11, 0x78
0x8174079C  blt      cr6, 0x817407b4
0x817407A0  mr       r4, r31
0x817407A4  mr       r3, r30
0x817407A8  bl       0x81750590
0x817407AC  mr       r29, r3
0x817407B0  b        0x817407b8
0x817407B4  li       r29, 0x2738
0x817407B8  li       r11, 0x78
0x817407BC  b        0x817403a8
0x817407C0  lwz      r11, 0(r28)
0x817407C4  cmplwi   cr6, r11, 1
0x817407C8  blt      cr6, 0x817407e8
0x817407CC  slwi     r11, r4, 7
0x817407D0  li       r29, 0
0x817407D4  add      r11, r11, r30
0x817407D8  lbz      r11, 0x788(r11)
0x817407DC  srwi     r11, r11, 2
0x817407E0  stb      r11, 0(r31)
0x817407E4  b        0x817407ec
0x817407E8  li       r29, 0x2738
0x817407EC  li       r11, 1
0x817407F0  b        0x817403a8
0x817407F4  cmplwi   cr6, r11, 0x2710
0x817407F8  blt      cr6, 0x81740804
0x817407FC  cmplwi   cr6, r11, 0x272f
0x81740800  ble      cr6, 0x81740850
0x81740804  cmplwi   cr6, r11, 0x2af8
0x81740808  blt      cr6, 0x81740814
0x8174080C  cmplwi   cr6, r11, 0x2b5c
0x81740810  ble      cr6, 0x81740850
0x81740814  cmplwi   cr6, r11, 0x2ee0
0x81740818  blt      cr6, 0x81740824
0x8174081C  cmplwi   cr6, r11, 0x2f44
0x81740820  ble      cr6, 0x81740850
0x81740824  cmplwi   cr6, r11, 0x2730
0x81740828  beq      cr6, 0x81740850
0x8174082C  cmplwi   cr6, r11, 0x2732
0x81740830  beq      cr6, 0x81740850
0x81740834  cmplwi   cr6, r11, 0x2733
0x81740838  beq      cr6, 0x81740850
0x8174083C  lis      r12, 0xd03
0x81740840  ori      r12, r12, 0x3ff
0x81740844  and      r10, r11, r12
0x81740848  cmplw    cr6, r11, r10
0x8174084C  bne      cr6, 0x8174089c
0x81740850  mr       r6, r28
0x81740854  lwz      r3, 4(r30)
0x81740858  mr       r5, r31
0x8174085C  mr       r4, r11
0x81740860  bl       0x81a733e4
0x81740864  cmpwi    r3, 0
0x81740868  bne      0x81740874
0x8174086C  li       r29, 0
0x81740870  b        0x817408b4
0x81740874  lis      r11, -0x4000
0x81740878  ori      r11, r11, 0x23
0x8174087C  cmpw     cr6, r3, r11
0x81740880  bne      cr6, 0x8174088c
0x81740884  li       r29, 0x2738
0x81740888  b        0x817408b4
0x8174088C  lis      r11, -0x4000
0x81740890  ori      r11, r11, 2
0x81740894  cmpw     cr6, r3, r11
0x81740898  bne      cr6, 0x817408a4
0x8174089C  li       r29, 0x2726
0x817408A0  b        0x817408b4
0x817408A4  cmpwi    cr6, r3, 0x103
0x817408A8  li       r29, 0x2afa
0x817408AC  beq      cr6, 0x817408b4
0x817408B0  mr       r29, r3
0x817408B4  mr       r3, r29
0x817408B8  addi     r1, r1, 0xe0
0x817408BC  b        0x8172d414
~~~

### 0x81740DE8 (size 216)
- 0x81740E24 computes 0x81AC7C00

~~~asm
0x81740DE8  mflr     r12
0x81740DEC  bl       0x8172d3c4
0x81740DF0  stwu     r1, -0x80(r1)
0x81740DF4  mr       r31, r3
0x81740DF8  mr       r30, r4
0x81740DFC  mr       r29, r5
0x81740E00  cmplwi   cr6, r3, 0
0x81740E04  bne      cr6, 0x81740e10
0x81740E08  li       r3, 0x276d
0x81740E0C  b        0x81740eb8
0x81740E10  li       r3, 0xe
0x81740E14  bl       0x81a72254
0x81740E18  cmpwi    r3, 0
0x81740E1C  beq      0x81740eb0
0x81740E20  lis      r11, -0x7e54
0x81740E24  addi     r28, r11, 0x7c00
0x81740E28  mr       r3, r28
0x81740E2C  bl       0x81763388
0x81740E30  mr       r27, r3
0x81740E34  mr       r4, r30
0x81740E38  mr       r3, r31
0x81740E3C  bl       0x81744c18
0x81740E40  cmplwi   r3, 0
0x81740E44  beq      0x81740e50
0x81740E48  li       r31, 0x2752
0x81740E4C  b        0x81740e98
0x81740E50  clrlwi.  r11, r29, 0x10
0x81740E54  bne      0x81740e6c
0x81740E58  mr       r5, r29
0x81740E5C  mr       r4, r30
0x81740E60  mr       r3, r31
0x81740E64  bl       0x8174c078
0x81740E68  b        0x81740e94
0x81740E6C  cmplwi   cr6, r11, 0x4e7
0x81740E70  ble      cr6, 0x81740ea8
0x81740E74  cmplwi   cr6, r11, 0x4e8
0x81740E78  beq      cr6, 0x81740ea8
0x81740E7C  cmplwi   cr6, r11, 0x4e9
0x81740E80  beq      cr6, 0x81740ea8
0x81740E84  mr       r5, r29
0x81740E88  mr       r4, r30
0x81740E8C  mr       r3, r31
0x81740E90  bl       0x81744bb0
0x81740E94  mr       r31, r3
0x81740E98  mr       r3, r28
0x81740E9C  mr       r4, r27
0x81740EA0  bl       0x81763410
0x81740EA4  b        0x81740eb4
0x81740EA8  li       r31, 0x2740
0x81740EAC  b        0x81740e98
0x81740EB0  li       r31, 0x271d
0x81740EB4  mr       r3, r31
0x81740EB8  addi     r1, r1, 0x80
0x81740EBC  b        0x8172d414
~~~

### 0x81743180 (size 308)
- 0x817431FC computes 0x81AC7C00

~~~asm
0x81743180  mflr     r12
0x81743184  bl       0x8172d3c8
0x81743188  stwu     r1, -0x80(r1)
0x8174318C  mr       r30, r6
0x81743190  mr       r29, r7
0x81743194  cmplwi   cr6, r3, 0
0x81743198  beq      cr6, 0x817431e8
0x8174319C  slwi     r11, r4, 6
0x817431A0  add      r11, r11, r3
0x817431A4  lwz      r11, 0x1b44(r11)
0x817431A8  cmplwi   cr6, r11, 0
0x817431AC  ble      cr6, 0x817431e8
0x817431B0  li       r28, 0
0x817431B4  bl       0x81742e88
0x817431B8  or.      r31, r3, r3
0x817431BC  beq      0x817431f0
0x817431C0  lis      r11, -0x7ffc
0x817431C4  ori      r11, r11, 0x667e
0x817431C8  cmpw     cr6, r30, r11
0x817431CC  beq      cr6, 0x81743268
0x817431D0  lis      r11, 0x4004
0x817431D4  ori      r11, r11, 0x667f
0x817431D8  cmpw     cr6, r30, r11
0x817431DC  beq      cr6, 0x817431f8
0x817431E0  li       r28, 0x273a
0x817431E4  b        0x81743290
0x817431E8  li       r3, 0x276d
0x817431EC  bl       0x81722020
0x817431F0  li       r3, -1
0x817431F4  b        0x817432ac
0x817431F8  lis      r11, -0x7e54
0x817431FC  addi     r30, r11, 0x7c00
0x81743200  mr       r3, r30
0x81743204  bl       0x81763388
0x81743208  lwz      r11, 0x2c(r31)
0x8174320C  mr       r4, r3
0x81743210  rlwinm.  r11, r11, 0, 0x14, 0x14
0x81743214  bne      0x81743254
0x81743218  lwz      r10, 0x3c(r31)
0x8174321C  addi     r11, r31, 0x3c
0x81743220  cmplw    cr6, r10, r11
0x81743224  bne      cr6, 0x81743230
0x81743228  li       r11, 0
0x8174322C  b        0x81743258
0x81743230  subf     r11, r10, r11
0x81743234  subfic   r11, r11, 0
0x81743238  subfe    r11, r11, r11
0x8174323C  and      r11, r11, r10
0x81743240  lwz      r11, 8(r11)
0x81743244  cmplwi   cr6, r11, 0
0x81743248  bne      cr6, 0x81743258
0x8174324C  li       r11, 1
0x81743250  b        0x81743258
0x81743254  lwz      r11, 0x44(r31)
0x81743258  stw      r11, 0(r29)
0x8174325C  mr       r3, r30
0x81743260  bl       0x81763410
0x81743264  b        0x81743290
0x81743268  lwz      r11, 0(r29)
0x8174326C  lis      r10, 0x40
0x81743270  lis      r4, -0x41
0x81743274  subfic   r11, r11, 0
0x81743278  ori      r4, r4, 0xffff
0x8174327C  subfe    r11, r11, r11
0x81743280  mr       r3, r31
0x81743284  and      r11, r11, r10
0x81743288  rlwinm   r5, r11, 0, 9, 9
0x8174328C  bl       0x81742c30
0x81743290  addi     r3, r31, 0x10
0x81743294  bl       0x81a72394
0x81743298  cmpwi    cr6, r28, 0
0x8174329C  beq      cr6, 0x817432a8
0x817432A0  mr       r3, r28
0x817432A4  b        0x817431ec
0x817432A8  li       r3, 0
0x817432AC  addi     r1, r1, 0x80
0x817432B0  b        0x8172d418
~~~

### 0x817437B0 (size 492)
- 0x8174385C computes 0x81AC7C00

~~~asm
0x817437B0  mflr     r12
0x817437B4  bl       0x8172d3c0
0x817437B8  stwu     r1, -0x90(r1)
0x817437BC  lwz      r11, 8(r4)
0x817437C0  mr       r30, r3
0x817437C4  mr       r29, r4
0x817437C8  sth      r5, 0xb6(r1)
0x817437CC  addi     r11, r11, 0x6d
0x817437D0  slwi     r11, r11, 6
0x817437D4  add      r10, r11, r3
0x817437D8  clrlwi.  r11, r5, 0x10
0x817437DC  beq      0x81743834
0x817437E0  lwz      r10, 0x2c(r4)
0x817437E4  li       r28, 0
0x817437E8  rlwinm.  r10, r10, 0, 0x14, 0x14
0x817437EC  bne      0x81743858
0x817437F0  cmplwi   cr6, r11, 0x4e8
0x817437F4  beq      cr6, 0x81743824
0x817437F8  cmplwi   cr6, r11, 0x44
0x817437FC  beq      cr6, 0x81743824
0x81743800  cmplwi   cr6, r11, 0xc02
0x81743804  beq      cr6, 0x81743824
0x81743808  lhz      r10, 0x9a6(r3)
0x8174380C  cmplw    cr6, r11, r10
0x81743810  beq      cr6, 0x81743824
0x81743814  lis      r10, -0x7e58
0x81743818  lhz      r10, 0x6c28(r10)
0x8174381C  cmplw    cr6, r11, r10
0x81743820  bne      cr6, 0x81743858
0x81743824  lis      r3, -0x7ff9
0x81743828  ori      r3, r3, 0x2740
0x8174382C  addi     r1, r1, 0x90
0x81743830  b        0x8172d410
0x81743834  lwz      r11, 0x2c(r29)
0x81743838  rlwinm.  r11, r11, 0, 0x14, 0x14
0x8174383C  beq      0x81743848
0x81743840  lbz      r28, 0x31(r10)
0x81743844  b        0x8174384c
0x81743848  lbz      r28, 0x30(r10)
0x8174384C  cmpwi    cr6, r28, 0xe7
0x81743850  bge      cr6, 0x81743858
0x81743854  li       r28, 0xe7
0x81743858  lis      r11, -0x7e54
0x8174385C  addi     r27, r11, 0x7c00
0x81743860  mr       r3, r27
0x81743864  bl       0x81763388
0x81743868  lhz      r11, 0xb6(r1)
0x8174386C  mr       r26, r3
0x81743870  addi     r31, r30, 0x1c84
0x81743874  cmpwi    cr6, r28, 0
0x81743878  ble      cr6, 0x817438cc
0x8174387C  cmpwi    cr6, r28, 1
0x81743880  bne      cr6, 0x817438a4
0x81743884  li       r4, 2
0x81743888  addi     r3, r1, 0xb6
0x8174388C  bl       0x81a72714
0x81743890  lhz      r11, 0xb6(r1)
0x81743894  mr       r10, r11
0x81743898  cmplwi   cr6, r11, 0x1388
0x8174389C  blt      cr6, 0x81743884
0x817438A0  b        0x817438cc
0x817438A4  lhz      r11, 0x1c80(r30)
0x817438A8  mr       r10, r11
0x817438AC  addi     r10, r10, 1
0x817438B0  sth      r11, 0xb6(r1)
0x817438B4  clrlwi   r10, r10, 0x10
0x817438B8  sth      r10, 0x1c80(r30)
0x817438BC  cmplwi   cr6, r10, 0x4e7
0x817438C0  ble      cr6, 0x817438cc
0x817438C4  li       r10, 0x401
0x817438C8  sth      r10, 0x1c80(r30)
0x817438CC  lwz      r10, 0(r31)
0x817438D0  addi     r28, r28, -1
0x817438D4  cmplw    cr6, r10, r31
0x817438D8  beq      cr6, 0x81743960
0x817438DC  cmplwi   cr6, r10, 0
0x817438E0  beq      cr6, 0x81743960
0x817438E4  lwz      r9, 0x2c(r10)
0x817438E8  rlwinm.  r8, r9, 0, 0x10, 0x10
0x817438EC  beq      0x81743930
0x817438F0  lwz      r8, 0x2c(r29)
0x817438F4  srwi     r7, r9, 0xb
0x817438F8  srwi     r6, r8, 0xb
0x817438FC  xor      r7, r7, r6
0x81743900  clrlwi.  r7, r7, 0x1f
0x81743904  bne      0x81743930
0x81743908  lhz      r7, 0x72(r10)
0x8174390C  clrlwi   r6, r11, 0x10
0x81743910  cmplw    cr6, r7, r6
0x81743914  bne      cr6, 0x81743930
0x81743918  rlwinm.  r9, r9, 0, 7, 7
0x8174391C  bne      0x81743944
0x81743920  rlwinm.  r9, r8, 0, 7, 7
0x81743924  bne      0x81743944
0x81743928  rlwinm.  r9, r8, 0, 8, 8
0x8174392C  beq      0x81743944
0x81743930  lwz      r10, 0(r10)
0x81743934  cmplw    cr6, r10, r31
0x81743938  beq      cr6, 0x81743960
0x8174393C  cmplwi   cr6, r10, 0
0x81743940  bne      cr6, 0x817438e4
0x81743944  cmplwi   cr6, r10, 0
0x81743948  beq      cr6, 0x81743960
0x8174394C  cmpwi    cr6, r28, 0
0x81743950  bgt      cr6, 0x8174387c
0x81743954  lis      r31, -0x7ff9
0x81743958  ori      r31, r31, 0x2740
0x8174395C  b        0x81743988
0x81743960  sth      r11, 0x72(r29)
0x81743964  lis      r5, 0
0x81743968  li       r4, -1
0x8174396C  ori      r5, r5, 0x8000
0x81743970  mr       r3, r29
0x81743974  bl       0x81742c30
0x81743978  lwz      r11, 0x1c94(r30)
0x8174397C  li       r31, 0
0x81743980  addi     r11, r11, 1
0x81743984  stw      r11, 0x1c94(r30)
0x81743988  mr       r3, r27
0x8174398C  mr       r4, r26
0x81743990  bl       0x81763410
0x81743994  mr       r3, r31
0x81743998  b        0x8174382c
~~~

### 0x81743B98 (size 420)
- 0x81743BAC computes 0x81AC7C00

~~~asm
0x81743B98  mflr     r12
0x81743B9C  bl       0x8172d3c0
0x81743BA0  stwu     r1, -0x90(r1)
0x81743BA4  lis      r11, -0x7e54
0x81743BA8  mr       r30, r4
0x81743BAC  addi     r27, r11, 0x7c00
0x81743BB0  mr       r28, r5
0x81743BB4  mr       r3, r27
0x81743BB8  mr       r31, r6
0x81743BBC  li       r29, 0
0x81743BC0  bl       0x81763388
0x81743BC4  lwz      r11, 0x2c(r30)
0x81743BC8  mr       r26, r3
0x81743BCC  rlwinm.  r10, r11, 0, 1, 1
0x81743BD0  beq      0x81743bec
0x81743BD4  mr       r3, r27
0x81743BD8  mr       r4, r26
0x81743BDC  bl       0x81763410
0x81743BE0  li       r3, 0x400
0x81743BE4  addi     r1, r1, 0x90
0x81743BE8  b        0x8172d410
0x81743BEC  rlwinm.  r10, r11, 0, 0x14, 0x14
0x81743BF0  beq      0x81743cb8
0x81743BF4  lwz      r10, 0x58(r30)
0x81743BF8  cmpwi    cr6, r10, 0
0x81743BFC  bge      cr6, 0x81743c28
0x81743C00  cmplwi   cr6, r28, 0x400
0x81743C04  bne      cr6, 0x81743c10
0x81743C08  rlwinm.  r11, r11, 0, 0xd, 0xd
0x81743C0C  bne      0x81743c28
0x81743C10  li       r31, 0x400
0x81743C14  mr       r3, r27
0x81743C18  mr       r4, r26
0x81743C1C  bl       0x81763410
0x81743C20  mr       r3, r31
0x81743C24  b        0x81743be4
0x81743C28  lwz      r11, 0x44(r30)
0x81743C2C  cmplwi   cr6, r11, 0
0x81743C30  beq      cr6, 0x81743c38
0x81743C34  li       r29, 1
0x81743C38  mr       r3, r30
0x81743C3C  bl       0x81764c78
0x81743C40  li       r4, -1
0x81743C44  cmplwi   r3, 0
0x81743C48  beq      0x81743c58
0x81743C4C  lis      r5, 0x400
0x81743C50  bl       0x81742c30
0x81743C54  ori      r29, r29, 8
0x81743C58  lbz      r11, 0xa8(r30)
0x81743C5C  cmplwi   cr6, r11, 7
0x81743C60  blt      cr6, 0x81743c68
0x81743C64  ori      r29, r29, 0x21
0x81743C68  lwz      r11, 0x2c(r30)
0x81743C6C  rlwinm.  r10, r11, 0, 0xf, 0xf
0x81743C70  beq      0x81743ce4
0x81743C74  lwz      r10, 0x80(r30)
0x81743C78  lwz      r9, 0x54(r30)
0x81743C7C  clrlwi   r10, r10, 8
0x81743C80  cmplw    cr6, r9, r10
0x81743C84  bge      cr6, 0x81743c8c
0x81743C88  ori      r29, r29, 2
0x81743C8C  rlwinm.  r10, r28, 0, 0x1b, 0x1b
0x81743C90  beq      0x81743ce4
0x81743C94  rlwinm.  r11, r11, 0, 0xd, 0xd
0x81743C98  bne      0x81743ce4
0x81743C9C  rlwinm.  r11, r28, 0, 3, 3
0x81743CA0  ori      r29, r29, 0x10
0x81743CA4  beq      0x81743ce4
0x81743CA8  lis      r5, 4
0x81743CAC  mr       r3, r30
0x81743CB0  bl       0x81742c30
0x81743CB4  b        0x81743ce4
0x81743CB8  lwz      r10, 0x3c(r30)
0x81743CBC  addi     r11, r30, 0x3c
0x81743CC0  cmplw    cr6, r10, r11
0x81743CC4  beq      cr6, 0x81743ccc
0x81743CC8  li       r29, 1
0x81743CCC  lwz      r11, 0x80(r30)
0x81743CD0  lwz      r10, 0x54(r30)
0x81743CD4  clrlwi   r11, r11, 8
0x81743CD8  cmplw    cr6, r10, r11
0x81743CDC  bge      cr6, 0x81743ce4
0x81743CE0  ori      r29, r29, 2
0x81743CE4  andi.    r9, r28, 0x43b
0x81743CE8  and.     r8, r29, r9
0x81743CEC  bne      0x81743d34
0x81743CF0  cmplwi   cr6, r31, 0
0x81743CF4  beq      cr6, 0x81743d34
0x81743CF8  addi     r11, r31, 8
0x81743CFC  li       r10, 1
0x81743D00  li       r7, 0
0x81743D04  addi     r11, r11, 8
0x81743D08  stb      r10, 8(r31)
0x81743D0C  stw      r7, 0xc(r31)
0x81743D10  addi     r10, r30, 0x30
0x81743D14  stw      r11, 0x10(r31)
0x81743D18  stw      r11, 0x14(r31)
0x81743D1C  stw      r9, 0x18(r31)
0x81743D20  lwz      r11, 0x34(r30)
0x81743D24  stw      r10, 0(r31)
0x81743D28  stw      r11, 4(r31)
0x81743D2C  stw      r31, 0(r11)
0x81743D30  stw      r31, 0x34(r30)
0x81743D34  mr       r31, r8
0x81743D38  b        0x81743c14
~~~

### 0x81743D40 (size 368)
- 0x81743D9C computes 0x81AC7C00
- 0x81743E20 computes 0x81AC7C00

~~~asm
0x81743D40  mflr     r12
0x81743D44  bl       0x8172d3b8
0x81743D48  stwu     r1, -0xa0(r1)
0x81743D4C  mr       r27, r3
0x81743D50  mr       r26, r6
0x81743D54  mr       r30, r7
0x81743D58  cmplwi   cr6, r3, 0
0x81743D5C  beq      cr6, 0x81743dcc
0x81743D60  slwi     r11, r4, 6
0x81743D64  add      r11, r11, r3
0x81743D68  lwz      r11, 0x1b44(r11)
0x81743D6C  cmplwi   cr6, r11, 0
0x81743D70  ble      cr6, 0x81743dcc
0x81743D74  li       r29, 0
0x81743D78  mr       r24, r29
0x81743D7C  bl       0x81742e88
0x81743D80  or.      r31, r3, r3
0x81743D84  beq      0x81743dd4
0x81743D88  andi.    r28, r30, 0x3b
0x81743D8C  lwz      r25, 0x5c(r31)
0x81743D90  cmplwi   r28, 0
0x81743D94  bne      0x81743ddc
0x81743D98  lis      r11, -0x7e54
0x81743D9C  addi     r30, r11, 0x7c00
0x81743DA0  mr       r3, r30
0x81743DA4  bl       0x81763388
0x81743DA8  mr       r6, r3
0x81743DAC  lis      r5, 0x40
0x81743DB0  li       r4, -1
0x81743DB4  mr       r3, r31
0x81743DB8  bl       0x81742c30
0x81743DBC  stw      r29, 0x5c(r31)
0x81743DC0  mr       r3, r30
0x81743DC4  mr       r4, r6
0x81743DC8  b        0x81743e78
0x81743DCC  li       r3, 0x276d
0x81743DD0  bl       0x81722020
0x81743DD4  li       r3, -1
0x81743DD8  b        0x81743ea8
0x81743DDC  cmplwi   cr6, r26, 0
0x81743DE0  beq      cr6, 0x81743e04
0x81743DE4  lis      r11, -0x7ea1
0x81743DE8  addi     r5, r1, 0x50
0x81743DEC  mr       r3, r26
0x81743DF0  lwz      r4, 0x67c(r11)
0x81743DF4  bl       0x81a72644
0x81743DF8  lwz      r30, 0x50(r1)
0x81743DFC  cmpwi    r3, 0
0x81743E00  beq      0x81743e08
0x81743E04  mr       r30, r29
0x81743E08  cmplwi   cr6, r30, 0
0x81743E0C  bne      cr6, 0x81743e18
0x81743E10  li       r24, 0x277b
0x81743E14  b        0x81743e8c
0x81743E18  stw      r29, 4(r30)
0x81743E1C  lis      r11, -0x7e54
0x81743E20  addi     r29, r11, 0x7c00
0x81743E24  mr       r3, r29
0x81743E28  bl       0x81763388
0x81743E2C  mr       r26, r3
0x81743E30  oris     r5, r28, 0x40
0x81743E34  li       r4, -1
0x81743E38  mr       r3, r31
0x81743E3C  bl       0x81742c30
0x81743E40  stw      r30, 0x5c(r31)
0x81743E44  li       r6, 0
0x81743E48  oris     r5, r28, 0x1000
0x81743E4C  mr       r4, r31
0x81743E50  mr       r3, r27
0x81743E54  bl       0x81743b98
0x81743E58  cmplwi   r3, 0
0x81743E5C  beq      0x81743e70
0x81743E60  li       r5, 0
0x81743E64  li       r4, 1
0x81743E68  mr       r3, r30
0x81743E6C  bl       0x81a72234
0x81743E70  mr       r3, r29
0x81743E74  mr       r4, r26
0x81743E78  bl       0x81763410
0x81743E7C  cmplwi   cr6, r25, 0
0x81743E80  beq      cr6, 0x81743e8c
0x81743E84  mr       r3, r25
0x81743E88  bl       0x81a72184
0x81743E8C  addi     r3, r31, 0x10
0x81743E90  bl       0x81a72394
0x81743E94  cmpwi    cr6, r24, 0
0x81743E98  beq      cr6, 0x81743ea4
0x81743E9C  mr       r3, r24
0x81743EA0  b        0x81743dd0
0x81743EA4  li       r3, 0
0x81743EA8  addi     r1, r1, 0xa0
0x81743EAC  b        0x8172d408
~~~

### 0x81743F98 (size 348)
- 0x81743FAC computes 0x81AC7C00

~~~asm
0x81743F98  mflr     r12
0x81743F9C  bl       0x8172d3c4
0x81743FA0  stwu     r1, -0x80(r1)
0x81743FA4  lis      r11, -0x7e54
0x81743FA8  mr       r29, r4
0x81743FAC  addi     r28, r11, 0x7c00
0x81743FB0  mr       r30, r5
0x81743FB4  mr       r3, r28
0x81743FB8  bl       0x81763388
0x81743FBC  lwz      r11, 0x48(r29)
0x81743FC0  mr       r27, r3
0x81743FC4  cmplwi   cr6, r11, 0
0x81743FC8  beq      cr6, 0x81743fd8
0x81743FCC  lis      r30, -0x7ff9
0x81743FD0  ori      r30, r30, 0x2733
0x81743FD4  b        0x817440dc
0x81743FD8  lwz      r11, 0x80(r29)
0x81743FDC  lwz      r10, 0x54(r29)
0x81743FE0  clrlwi   r11, r11, 8
0x81743FE4  cmplw    cr6, r10, r11
0x81743FE8  bge      cr6, 0x81743ff4
0x81743FEC  li       r30, 0
0x81743FF0  b        0x817440dc
0x81743FF4  lwz      r11, 8(r29)
0x81743FF8  li       r8, 0x10
0x81743FFC  lwz      r10, 0x14(r30)
0x81744000  lis      r4, 0x4e45
0x81744004  addi     r9, r11, -2
0x81744008  lwz      r11, 0xc(r30)
0x8174400C  subfic   r10, r10, 0
0x81744010  addi     r11, r11, 3
0x81744014  subfe    r7, r10, r10
0x81744018  cntlzw   r9, r9
0x8174401C  slwi     r10, r11, 3
0x81744020  rlwinm   r9, r9, 0x1b, 0x1f, 0x1f
0x81744024  and      r11, r7, r8
0x81744028  addi     r5, r9, 1
0x8174402C  add      r3, r11, r10
0x81744030  ori      r4, r4, 0x5464
0x81744034  bl       0x81a72b54
0x81744038  or.      r31, r3, r3
0x8174403C  bne      0x8174404c
0x81744040  lis      r30, -0x7ff9
0x81744044  ori      r30, r30, 0x2747
0x81744048  b        0x817440dc
0x8174404C  stw      r31, 0x48(r29)
0x81744050  li       r5, 0x18
0x81744054  mr       r4, r30
0x81744058  mr       r3, r31
0x8174405C  bl       0x8172d590
0x81744060  lwz      r11, 0x14(r30)
0x81744064  addi     r3, r31, 0x18
0x81744068  cmplwi   cr6, r11, 0
0x8174406C  beq      cr6, 0x817440a0
0x81744070  stw      r3, 0x14(r31)
0x81744074  lwz      r11, 0x14(r30)
0x81744078  lwz      r10, 0(r11)
0x8174407C  stw      r10, 0(r3)
0x81744080  lwz      r10, 4(r11)
0x81744084  stw      r10, 4(r3)
0x81744088  lwz      r10, 8(r11)
0x8174408C  stw      r10, 8(r3)
0x81744090  lwz      r11, 0xc(r11)
0x81744094  stw      r11, 0xc(r3)
0x81744098  lwz      r11, 0x14(r31)
0x8174409C  addi     r3, r11, 0x10
0x817440A0  stw      r3, 8(r31)
0x817440A4  lwz      r11, 0xc(r30)
0x817440A8  slwi     r5, r11, 3
0x817440AC  lwz      r4, 8(r30)
0x817440B0  bl       0x8172d590
0x817440B4  lwz      r10, 4(r31)
0x817440B8  li       r11, 0
0x817440BC  li       r30, 0x103
0x817440C0  stw      r11, 4(r10)
0x817440C4  lwz      r10, 4(r31)
0x817440C8  stw      r11, 8(r10)
0x817440CC  lwz      r11, 4(r31)
0x817440D0  stw      r31, 0xc(r11)
0x817440D4  lwz      r11, 4(r31)
0x817440D8  stw      r30, 0(r11)
0x817440DC  mr       r3, r28
0x817440E0  mr       r4, r27
0x817440E4  bl       0x81763410
0x817440E8  mr       r3, r30
0x817440EC  addi     r1, r1, 0x80
0x817440F0  b        0x8172d414
~~~

### 0x81744258 (size 188)
- 0x817442D0 computes 0x81AC7C00

~~~asm
0x81744258  mflr     r12
0x8174425C  bl       0x8172d3c8
0x81744260  stwu     r1, -0xa0(r1)
0x81744264  mr       r28, r6
0x81744268  addi     r6, r1, 0x50
0x8174426C  oris     r5, r5, 0x1000
0x81744270  mr       r29, r3
0x81744274  mr       r30, r4
0x81744278  bl       0x81743b98
0x8174427C  rlwinm.  r11, r3, 0, 0x15, 0x15
0x81744280  bne      0x81744300
0x81744284  cmplwi   cr6, r3, 0
0x81744288  beq      cr6, 0x81744294
0x8174428C  li       r3, 0
0x81744290  b        0x8174430c
0x81744294  addi     r31, r30, 0x10
0x81744298  mr       r3, r31
0x8174429C  bl       0x81a72394
0x817442A0  mr       r5, r28
0x817442A4  addi     r4, r1, 0x58
0x817442A8  mr       r3, r29
0x817442AC  bl       0x81742b70
0x817442B0  addic    r11, r3, -1
0x817442B4  lis      r10, -0x7ff9
0x817442B8  subfe    r11, r11, r11
0x817442BC  ori      r10, r10, 0x274c
0x817442C0  mr       r3, r31
0x817442C4  and      r31, r11, r10
0x817442C8  bl       0x81a72384
0x817442CC  lis      r11, -0x7e54
0x817442D0  addi     r29, r11, 0x7c00
0x817442D4  mr       r3, r29
0x817442D8  bl       0x81763388
0x817442DC  lwz      r11, 0x50(r1)
0x817442E0  lwz      r10, 0x54(r1)
0x817442E4  mr       r4, r3
0x817442E8  mr       r3, r29
0x817442EC  stw      r11, 0(r10)
0x817442F0  stw      r10, 4(r11)
0x817442F4  bl       0x81763410
0x817442F8  cmpwi    cr6, r31, 0
0x817442FC  blt      cr6, 0x81744308
0x81744300  lwz      r3, 0x58(r30)
0x81744304  b        0x8174430c
0x81744308  mr       r3, r31
0x8174430C  addi     r1, r1, 0xa0
0x81744310  b        0x8172d418
~~~

### 0x817445D8 (size 724)
- 0x81744858 computes 0x81AC7C00

~~~asm
0x817445D8  mflr     r12
0x817445DC  bl       0x8172d3a8
0x817445E0  stwu     r1, -0xc0(r1)
0x817445E4  mr       r25, r5
0x817445E8  lwz      r5, 0(r5)
0x817445EC  mr       r29, r4
0x817445F0  bl       0x81742e88
0x817445F4  or.      r20, r3, r3
0x817445F8  bne      0x81744604
0x817445FC  bl       0x8171c888
0x81744600  b        0x817448a4
0x81744604  lwz      r11, 4(r25)
0x81744608  lwz      r22, 0x64(r20)
0x8174460C  lwz      r31, 0x68(r20)
0x81744610  rlwinm.  r10, r11, 0, 0x1c, 0x1c
0x81744614  beq      0x817446bc
0x81744618  rlwinm.  r11, r11, 0, 0x1b, 0x1b
0x8174461C  beq      0x81744628
0x81744620  li       r31, 0x2726
0x81744624  b        0x81744898
0x81744628  lwz      r23, 8(r25)
0x8174462C  li       r26, 0
0x81744630  lwz      r24, 0xc(r25)
0x81744634  li       r30, 0
0x81744638  slwi     r11, r23, 3
0x8174463C  add      r21, r23, r31
0x81744640  add      r5, r11, r24
0x81744644  mr       r8, r24
0x81744648  cmplw    cr6, r24, r5
0x8174464C  bge      cr6, 0x8174476c
0x81744650  slwi     r11, r31, 3
0x81744654  add      r4, r11, r22
0x81744658  mr       r9, r22
0x8174465C  cmplw    cr6, r22, r4
0x81744660  bge      cr6, 0x817446a4
0x81744664  mr       r10, r8
0x81744668  mr       r11, r9
0x8174466C  addi     r6, r9, 8
0x81744670  lbz      r7, 0(r11)
0x81744674  lbz      r3, 0(r10)
0x81744678  subf.    r7, r3, r7
0x8174467C  bne      0x81744690
0x81744680  addi     r11, r11, 1
0x81744684  addi     r10, r10, 1
0x81744688  cmpw     cr6, r11, r6
0x8174468C  bne      cr6, 0x81744670
0x81744690  cmpwi    r7, 0
0x81744694  beq      0x817446b4
0x81744698  addi     r9, r9, 8
0x8174469C  cmplw    cr6, r9, r4
0x817446A0  blt      cr6, 0x81744664
0x817446A4  addi     r8, r8, 8
0x817446A8  cmplw    cr6, r8, r5
0x817446AC  blt      cr6, 0x81744658
0x817446B0  b        0x8174476c
0x817446B4  li       r31, 0x2735
0x817446B8  b        0x81744898
0x817446BC  rlwinm.  r11, r11, 0, 0x1b, 0x1b
0x817446C0  beq      0x81744758
0x817446C4  lwz      r30, 8(r25)
0x817446C8  li       r24, 0
0x817446CC  lwz      r26, 0xc(r25)
0x817446D0  li       r23, 0
0x817446D4  slwi     r11, r30, 3
0x817446D8  subf     r21, r30, r31
0x817446DC  add      r5, r11, r26
0x817446E0  mr       r6, r26
0x817446E4  cmplw    cr6, r26, r5
0x817446E8  bge      cr6, 0x8174476c
0x817446EC  slwi     r11, r31, 3
0x817446F0  add      r4, r11, r22
0x817446F4  mr       r10, r22
0x817446F8  cmplw    cr6, r22, r4
0x817446FC  bge      cr6, 0x817446b4
0x81744700  mr       r9, r6
0x81744704  mr       r11, r10
0x81744708  addi     r7, r10, 8
0x8174470C  lbz      r8, 0(r11)
0x81744710  lbz      r3, 0(r9)
0x81744714  subf.    r8, r3, r8
0x81744718  bne      0x8174472c
0x8174471C  addi     r11, r11, 1
0x81744720  addi     r9, r9, 1
0x81744724  cmpw     cr6, r11, r7
0x81744728  bne      cr6, 0x8174470c
0x8174472C  cmpwi    r8, 0
0x81744730  beq      0x81744740
0x81744734  addi     r10, r10, 8
0x81744738  cmplw    cr6, r10, r4
0x8174473C  blt      cr6, 0x81744700
0x81744740  cmplw    cr6, r10, r4
0x81744744  bge      cr6, 0x817446b4
0x81744748  addi     r6, r6, 8
0x8174474C  cmplw    cr6, r6, r5
0x81744750  blt      cr6, 0x817446f4
0x81744754  b        0x8174476c
0x81744758  lwz      r23, 8(r25)
0x8174475C  mr       r26, r22
0x81744760  lwz      r24, 0xc(r25)
0x81744764  mr       r30, r31
0x81744768  mr       r21, r23
0x8174476C  cmplwi   cr6, r21, 0
0x81744770  beq      cr6, 0x817447a4
0x81744774  addi     r11, r29, -2
0x81744778  lis      r4, 0x4e45
0x8174477C  cntlzw   r11, r11
0x81744780  ori      r4, r4, 0x544f
0x81744784  rlwinm   r11, r11, 0x1b, 0x1f, 0x1f
0x81744788  slwi     r3, r21, 3
0x8174478C  addi     r5, r11, 1
0x81744790  bl       0x81a72b54
0x81744794  or.      r29, r3, r3
0x81744798  bne      0x817447a8
0x8174479C  li       r31, 0x2747
0x817447A0  b        0x81744898
0x817447A4  li       r29, 0
0x817447A8  slwi     r11, r31, 3
0x817447AC  mr       r27, r29
0x817447B0  add      r28, r11, r22
0x817447B4  mr       r31, r22
0x817447B8  cmplw    cr6, r22, r28
0x817447BC  bge      cr6, 0x8174483c
0x817447C0  slwi     r11, r30, 3
0x817447C4  add      r30, r11, r26
0x817447C8  mr       r10, r26
0x817447CC  cmplw    cr6, r26, r30
0x817447D0  bge      cr6, 0x8174481c
0x817447D4  mr       r9, r31
0x817447D8  mr       r11, r10
0x817447DC  addi     r7, r10, 8
0x817447E0  lbz      r8, 0(r11)
0x817447E4  lbz      r6, 0(r9)
0x817447E8  subf.    r8, r6, r8
0x817447EC  bne      0x81744800
0x817447F0  addi     r11, r11, 1
0x817447F4  addi     r9, r9, 1
0x817447F8  cmpw     cr6, r11, r7
0x817447FC  bne      cr6, 0x817447e0
0x81744800  cmpwi    r8, 0
0x81744804  beq      0x81744814
0x81744808  addi     r10, r10, 8
0x8174480C  cmplw    cr6, r10, r30
0x81744810  blt      cr6, 0x817447d4
0x81744814  cmplw    cr6, r10, r30
0x81744818  blt      cr6, 0x81744830
0x8174481C  li       r5, 8
0x81744820  mr       r4, r31
0x81744824  mr       r3, r27
0x81744828  bl       0x8172d590
0x8174482C  addi     r27, r27, 8
0x81744830  addi     r31, r31, 8
0x81744834  cmplw    cr6, r31, r28
0x81744838  blt      cr6, 0x817447c8
0x8174483C  cmplwi   cr6, r23, 0
0x81744840  beq      cr6, 0x81744854
0x81744844  slwi     r5, r23, 3
0x81744848  mr       r4, r24
0x8174484C  mr       r3, r27
0x81744850  bl       0x8172d590
0x81744854  lis      r11, -0x7e54
0x81744858  addi     r31, r11, 0x7c00
0x8174485C  mr       r3, r31
0x81744860  bl       0x81763388
0x81744864  stw      r29, 0x64(r20)
0x81744868  stw      r21, 0x68(r20)
0x8174486C  mr       r4, r3
0x81744870  lwz      r11, 4(r25)
0x81744874  rlwinm   r11, r11, 0, 0x1d, 0x1a
0x81744878  stw      r11, 0x60(r20)
0x8174487C  mr       r3, r31
0x81744880  bl       0x81763410
0x81744884  cmplwi   cr6, r22, 0
0x81744888  beq      cr6, 0x81744894
0x8174488C  mr       r3, r22
0x81744890  bl       0x81a72734
0x81744894  li       r31, 0
0x81744898  addi     r3, r20, 0x10
0x8174489C  bl       0x81a72394
0x817448A0  mr       r3, r31
0x817448A4  addi     r1, r1, 0xc0
0x817448A8  b        0x8172d3f8
~~~

### 0x817448B0 (size 356)
- 0x817448E8 computes 0x81AC7C00

~~~asm
0x817448B0  mflr     r12
0x817448B4  bl       0x8172d3a8
0x817448B8  stwu     r1, -0xc0(r1)
0x817448BC  mr       r30, r4
0x817448C0  mr       r26, r3
0x817448C4  mr       r25, r5
0x817448C8  mulli    r5, r5, 0x28
0x817448CC  li       r4, 0
0x817448D0  mr       r3, r30
0x817448D4  mr       r22, r6
0x817448D8  li       r23, 0
0x817448DC  li       r28, 0
0x817448E0  bl       0x8172d4f0
0x817448E4  lis      r11, -0x7e54
0x817448E8  addi     r27, r11, 0x7c00
0x817448EC  mr       r3, r27
0x817448F0  bl       0x81763388
0x817448F4  lwz      r31, 0x1c84(r26)
0x817448F8  addi     r29, r26, 0x1c84
0x817448FC  mr       r21, r3
0x81744900  cmplw    cr6, r31, r29
0x81744904  beq      cr6, 0x817449f8
0x81744908  addi     r30, r30, 8
0x8174490C  li       r20, 1
0x81744910  li       r24, 2
0x81744914  cmplw    cr6, r28, r25
0x81744918  bge      cr6, 0x817449e0
0x8174491C  lwz      r11, 0xc(r31)
0x81744920  lis      r12, 0x23e0
0x81744924  ori      r12, r12, 0xe380
0x81744928  stw      r11, -8(r30)
0x8174492C  lwz      r11, 8(r31)
0x81744930  stw      r11, -4(r30)
0x81744934  slwi     r11, r11, 0
0x81744938  lwz      r10, 0x2c(r31)
0x8174493C  and      r10, r10, r12
0x81744940  stw      r10, 0(r30)
0x81744944  cmpwi    cr6, r11, 3
0x81744948  bne      cr6, 0x81744950
0x8174494C  stw      r20, -4(r30)
0x81744950  mr       r3, r26
0x81744954  lwz      r4, 8(r31)
0x81744958  lwz      r5, 0x6c(r31)
0x8174495C  bl       0x8174de20
0x81744960  cmpwi    r3, 0
0x81744964  beq      0x81744974
0x81744968  lwz      r11, 0(r30)
0x8174496C  ori      r11, r11, 0x800
0x81744970  stw      r11, 0(r30)
0x81744974  li       r11, 0
0x81744978  stw      r24, 4(r30)
0x8174497C  stw      r11, 0x10(r30)
0x81744980  lwz      r11, 0x6c(r31)
0x81744984  stw      r11, 0x14(r30)
0x81744988  lhz      r11, 0x72(r31)
0x8174498C  sth      r11, 0x18(r30)
0x81744990  lhz      r11, 0x70(r31)
0x81744994  sth      r11, 0x1a(r30)
0x81744998  lwz      r11, 0x2c(r31)
0x8174499C  rlwinm.  r11, r11, 0, 0x14, 0x14
0x817449A0  beq      0x817449bc
0x817449A4  li       r11, 6
0x817449A8  stw      r20, 8(r30)
0x817449AC  stw      r11, 0xc(r30)
0x817449B0  lbz      r11, 0xa8(r31)
0x817449B4  stb      r11, 0x1c(r30)
0x817449B8  b        0x817449e4
0x817449BC  stw      r24, 8(r30)
0x817449C0  lwz      r11, 0x2c(r31)
0x817449C4  rlwinm   r11, r11, 0, 0x13, 0x13
0x817449C8  subfic   r11, r11, 0
0x817449CC  subfe    r11, r11, r11
0x817449D0  andi.    r11, r11, 0xed
0x817449D4  addi     r11, r11, 0x11
0x817449D8  stw      r11, 0xc(r30)
0x817449DC  b        0x817449e4
0x817449E0  li       r23, 0x2747
0x817449E4  lwz      r31, 0(r31)
0x817449E8  addi     r28, r28, 1
0x817449EC  addi     r30, r30, 0x28
0x817449F0  cmplw    cr6, r31, r29
0x817449F4  bne      cr6, 0x81744914
0x817449F8  stw      r28, 0(r22)
0x817449FC  mr       r3, r27
0x81744A00  mr       r4, r21
0x81744A04  bl       0x81763410
0x81744A08  mr       r3, r23
0x81744A0C  addi     r1, r1, 0xc0
0x81744A10  b        0x8172d3f8
~~~

### 0x81744DD8 (size 1176)
- 0x81744E68 computes 0x81AC7C00

~~~asm
0x81744DD8  mflr     r12
0x81744DDC  bl       0x8172d3b4
0x81744DE0  stwu     r1, -0xa0(r1)
0x81744DE4  mr       r29, r3
0x81744DE8  mr       r27, r4
0x81744DEC  mr       r28, r6
0x81744DF0  mr       r31, r7
0x81744DF4  mr       r26, r8
0x81744DF8  mr       r25, r9
0x81744DFC  cmplwi   cr6, r3, 0
0x81744E00  beq      cr6, 0x81744e38
0x81744E04  slwi     r11, r4, 6
0x81744E08  add      r11, r11, r3
0x81744E0C  lwz      r11, 0x1b44(r11)
0x81744E10  cmplwi   cr6, r11, 0
0x81744E14  ble      cr6, 0x81744e38
0x81744E18  li       r23, 0
0x81744E1C  bl       0x81742e88
0x81744E20  or.      r24, r3, r3
0x81744E24  beq      0x81744e40
0x81744E28  cmpwi    cr6, r25, 4
0x81744E2C  bge      cr6, 0x81744e48
0x81744E30  lbz      r30, 0(r26)
0x81744E34  b        0x81744e4c
0x81744E38  li       r3, 0x276d
0x81744E3C  bl       0x81722020
0x81744E40  li       r3, -1
0x81744E44  b        0x81745268
0x81744E48  lwz      r30, 0(r26)
0x81744E4C  cmpwi    cr6, r28, 0
0x81744E50  beq      cr6, 0x817451c8
0x81744E54  cmpwi    cr6, r28, 6
0x81744E58  beq      cr6, 0x8174512c
0x81744E5C  cmplwi   cr6, r28, 0xffff
0x81744E60  bne      cr6, 0x8174525c
0x81744E64  lis      r11, -0x7e54
0x81744E68  addi     r28, r11, 0x7c00
0x81744E6C  mr       r3, r28
0x81744E70  bl       0x81763388
0x81744E74  mr       r25, r3
0x81744E78  cmpwi    cr6, r31, 0x1002
0x81744E7C  bgt      cr6, 0x81744ff4
0x81744E80  beq      cr6, 0x81744fd0
0x81744E84  cmpwi    cr6, r31, -0x81
0x81744E88  beq      cr6, 0x81744fb4
0x81744E8C  cmpwi    cr6, r31, -5
0x81744E90  beq      cr6, 0x81744f88
0x81744E94  cmpwi    cr6, r31, 4
0x81744E98  beq      cr6, 0x81744f4c
0x81744E9C  cmpwi    cr6, r31, 0x20
0x81744EA0  beq      cr6, 0x81744ee8
0x81744EA4  cmpwi    cr6, r31, 0x80
0x81744EA8  beq      cr6, 0x81744ec4
0x81744EAC  cmpwi    cr6, r31, 0x1001
0x81744EB0  bne      cr6, 0x81744f24
0x81744EB4  lwz      r11, 0x84(r24)
0x81744EB8  mr       r5, r30
0x81744EBC  clrlwi   r6, r11, 8
0x81744EC0  b        0x81744fdc
0x81744EC4  lwz      r11, 0x2c(r24)
0x81744EC8  rlwinm.  r11, r11, 0, 0x14, 0x14
0x81744ECC  beq      0x81744f24
0x81744ED0  lhz      r11, 0(r26)
0x81744ED4  addi     r10, r24, 0xac
0x81744ED8  sth      r11, 0xac(r24)
0x81744EDC  lhz      r11, 2(r26)
0x81744EE0  sth      r11, 0xae(r24)
0x81744EE4  b        0x817450f0
0x81744EE8  lwz      r11, 0x2c(r24)
0x81744EEC  rlwinm.  r10, r11, 0, 0x14, 0x14
0x81744EF0  bne      0x81744f24
0x81744EF4  rlwinm.  r11, r11, 0, 0x13, 0x13
0x81744EF8  bne      0x81744f24
0x81744EFC  subfic   r11, r30, 0
0x81744F00  lis      r10, 0x20
0x81744F04  subfe    r11, r11, r11
0x81744F08  lis      r4, -0x21
0x81744F0C  and      r11, r11, r10
0x81744F10  rlwinm   r5, r11, 0, 0xa, 0xa
0x81744F14  ori      r4, r4, 0xffff
0x81744F18  mr       r3, r24
0x81744F1C  bl       0x81742c30
0x81744F20  b        0x817450f0
0x81744F24  mr       r3, r28
0x81744F28  mr       r4, r25
0x81744F2C  bl       0x81763410
0x81744F30  li       r23, 0x273a
0x81744F34  addi     r3, r24, 0x10
0x81744F38  bl       0x81a72394
0x81744F3C  cmpwi    cr6, r23, 0
0x81744F40  beq      cr6, 0x81745264
0x81744F44  mr       r3, r23
0x81744F48  b        0x81744e3c
0x81744F4C  lwz      r11, 0x2c(r24)
0x81744F50  cmpwi    cr6, r30, 0
0x81744F54  rlwinm.  r11, r11, 0, 8, 8
0x81744F58  beq      cr6, 0x81744f78
0x81744F5C  beq      0x81744f70
0x81744F60  mr       r3, r28
0x81744F64  mr       r4, r25
0x81744F68  bl       0x81763410
0x81744F6C  b        0x8174525c
0x81744F70  lis      r11, 0x80
0x81744F74  b        0x81744f7c
0x81744F78  li       r11, 0
0x81744F7C  lis      r4, -0x81
0x81744F80  rlwinm   r5, r11, 0, 8, 8
0x81744F84  b        0x81744f14
0x81744F88  lbz      r11, 0x2c(r24)
0x81744F8C  cmpwi    cr6, r30, 0
0x81744F90  clrlwi.  r11, r11, 0x1f
0x81744F94  beq      cr6, 0x81744fa4
0x81744F98  bne      0x81744f60
0x81744F9C  lis      r11, 0x100
0x81744FA0  b        0x81744fa8
0x81744FA4  li       r11, 0
0x81744FA8  lis      r4, -0x101
0x81744FAC  rlwinm   r5, r11, 0, 7, 7
0x81744FB0  b        0x81744f14
0x81744FB4  lwz      r11, 0x2c(r24)
0x81744FB8  rlwinm.  r11, r11, 0, 0x14, 0x14
0x81744FBC  beq      0x81744f24
0x81744FC0  cntlzw   r11, r30
0x81744FC4  rlwinm   r11, r11, 0x1b, 0x1f, 0x1f
0x81744FC8  sth      r11, 0xac(r24)
0x81744FCC  b        0x817450f0
0x81744FD0  lwz      r11, 0x80(r24)
0x81744FD4  mr       r6, r30
0x81744FD8  clrlwi   r5, r11, 8
0x81744FDC  mr       r4, r24
0x81744FE0  mr       r3, r29
0x81744FE4  bl       0x817432b8
0x81744FE8  or.      r23, r3, r3
0x81744FEC  bge      0x817450f0
0x81744FF0  b        0x81744f60
0x81744FF4  cmpwi    cr6, r31, 0x1005
0x81744FF8  beq      cr6, 0x81745124
0x81744FFC  cmpwi    cr6, r31, 0x1006
0x81745000  beq      cr6, 0x8174511c
0x81745004  cmpwi    cr6, r31, 0x5801
0x81745008  beq      cr6, 0x817450a4
0x8174500C  cmpwi    cr6, r31, 0x5802
0x81745010  beq      cr6, 0x81745088
0x81745014  cmpwi    cr6, r31, 0x5803
0x81745018  bne      cr6, 0x81744f24
0x8174501C  lwz      r11, 0x2c(r24)
0x81745020  rlwinm.  r10, r11, 0, 0x13, 0x13
0x81745024  bne      0x81744f24
0x81745028  rlwinm.  r11, r11, 0, 2, 2
0x8174502C  beq      0x81745038
0x81745030  cmpwi    cr6, r30, 0
0x81745034  bne      cr6, 0x81744f60
0x81745038  mr       r3, r29
0x8174503C  bl       0x8174ae08
0x81745040  cmpwi    r3, 0
0x81745044  bne      0x8174505c
0x81745048  mr       r3, r28
0x8174504C  mr       r4, r25
0x81745050  bl       0x81763410
0x81745054  li       r23, 0x2742
0x81745058  b        0x81744f34
0x8174505C  subfic   r11, r30, 0
0x81745060  lis      r10, 0x2000
0x81745064  subfe    r11, r11, r11
0x81745068  ori      r10, r10, 0x80
0x8174506C  lis      r4, -0x2001
0x81745070  and      r11, r11, r10
0x81745074  ori      r4, r4, 0xff7f
0x81745078  rlwinm   r5, r11, 0, 2, 0x18
0x8174507C  rlwinm   r5, r5, 0, 0x18, 2
0x81745080  clrldi   r5, r5, 0x20
0x81745084  b        0x81744f18
0x81745088  subfic   r11, r30, 0
0x8174508C  li       r10, 0x100
0x81745090  subfe    r11, r11, r11
0x81745094  li       r4, -0x101
0x81745098  and      r11, r11, r10
0x8174509C  rlwinm   r5, r11, 0, 0x17, 0x17
0x817450A0  b        0x81744f18
0x817450A4  lwz      r11, 0x2c(r24)
0x817450A8  rlwinm.  r10, r11, 0, 0x13, 0x13
0x817450AC  bne      0x81744f24
0x817450B0  rlwinm.  r11, r11, 0, 2, 2
0x817450B4  beq      0x817450c0
0x817450B8  cmpwi    cr6, r30, 0
0x817450BC  bne      cr6, 0x81744f60
0x817450C0  cmpwi    cr6, r27, 1
0x817450C4  bne      cr6, 0x81745100
0x817450C8  cmpwi    cr6, r30, 0
0x817450CC  beq      cr6, 0x8174510c
0x817450D0  li       r3, 6
0x817450D4  bl       0x81a72254
0x817450D8  cmpwi    r3, 0
0x817450DC  bne      0x81745100
0x817450E0  lwz      r11, 0xac(r29)
0x817450E4  cmpwi    cr6, r11, 0
0x817450E8  bne      cr6, 0x81745100
0x817450EC  li       r23, 0x271d
0x817450F0  mr       r4, r25
0x817450F4  mr       r3, r28
0x817450F8  bl       0x81763410
0x817450FC  b        0x81744f34
0x81745100  cmpwi    cr6, r30, 0
0x81745104  lis      r11, 0x2000
0x81745108  bne      cr6, 0x81745110
0x8174510C  li       r11, 0
0x81745110  lis      r4, -0x2001
0x81745114  rlwinm   r5, r11, 0, 2, 2
0x81745118  b        0x81744f14
0x8174511C  stw      r30, 0x7c(r24)
0x81745120  b        0x817450f0
0x81745124  stw      r30, 0x78(r24)
0x81745128  b        0x817450f0
0x8174512C  lwz      r11, 0x2c(r24)
0x81745130  rlwinm.  r11, r11, 0, 0x14, 0x14
0x81745134  beq      0x81744f30
0x81745138  cmpwi    cr6, r31, 1
0x8174513C  beq      cr6, 0x817451a0
0x81745140  cmpwi    cr6, r31, 0x5803
0x81745144  beq      cr6, 0x81745188
0x81745148  cmpwi    cr6, r31, 0x5804
0x8174514C  beq      cr6, 0x81745170
0x81745150  cmpwi    cr6, r31, 0x5805
0x81745154  bne      cr6, 0x81744f30
0x81745158  addic    r11, r30, -1
0x8174515C  lbz      r10, 0xb4(r24)
0x81745160  subfe    r11, r11, r30
0x81745164  rlwimi   r10, r11, 7, 0x18, 0x18
0x81745168  stb      r10, 0xb4(r24)
0x8174516C  b        0x81744f34
0x81745170  cmplwi   cr6, r30, 0x58
0x81745174  blt      cr6, 0x8174525c
0x81745178  cmplwi   cr6, r30, 0x5b4
0x8174517C  bgt      cr6, 0x8174525c
0x81745180  stw      r30, 0xfc(r24)
0x81745184  b        0x81744f34
0x81745188  cmplwi   cr6, r30, 0x58
0x8174518C  blt      cr6, 0x8174525c
0x81745190  cmplwi   cr6, r30, 0x5b4
0x81745194  bgt      cr6, 0x8174525c
0x81745198  stw      r30, 0xec(r24)
0x8174519C  b        0x81744f34
0x817451A0  subfic   r11, r30, 0
0x817451A4  lis      r10, 0x200
0x817451A8  subfe    r11, r11, r11
0x817451AC  lis      r4, -0x201
0x817451B0  and      r11, r11, r10
0x817451B4  ori      r4, r4, 0xffff
0x817451B8  mr       r3, r24
0x817451BC  rlwinm   r5, r11, 0, 6, 6
0x817451C0  bl       0x81742c30
0x817451C4  b        0x81744f34
0x817451C8  cmpwi    cr6, r31, 5
0x817451CC  blt      cr6, 0x81744f30
0x817451D0  cmpwi    cr6, r31, 6
0x817451D4  ble      cr6, 0x8174522c
0x817451D8  cmpwi    cr6, r31, 7
0x817451DC  beq      cr6, 0x81745208
0x817451E0  cmpwi    cr6, r31, 0x64
0x817451E4  bne      cr6, 0x81744f30
0x817451E8  cmpwi    cr6, r25, 1
0x817451EC  bne      cr6, 0x8174525c
0x817451F0  lbz      r11, 0(r26)
0x817451F4  cmplwi   cr6, r11, 0x3f
0x817451F8  bgt      cr6, 0x8174525c
0x817451FC  rlwinm   r11, r11, 2, 0x18, 0x1d
0x81745200  stb      r11, 0x80(r24)
0x81745204  b        0x81744f34
0x81745208  cmplwi   cr6, r25, 4
0x8174520C  bne      cr6, 0x8174525c
0x81745210  lwz      r11, 0(r26)
0x81745214  cmplwi   cr6, r11, 0
0x81745218  beq      cr6, 0x8174525c
0x8174521C  cmplwi   cr6, r11, 0xff
0x81745220  bgt      cr6, 0x8174525c
0x81745224  stb      r11, 0x84(r24)
0x81745228  b        0x81744f34
0x8174522C  lwz      r11, 0x2c(r24)
0x81745230  rlwinm.  r11, r11, 0, 0x14, 0x14
0x81745234  bne      0x81744f30
0x81745238  addi     r11, r31, -5
0x8174523C  lwz      r5, 0(r26)
0x81745240  mr       r4, r24
0x81745244  cntlzw   r11, r11
0x81745248  mr       r3, r29
0x8174524C  rlwinm   r6, r11, 0x1b, 0x1f, 0x1f
0x81745250  bl       0x81767d00
0x81745254  or.      r23, r3, r3
0x81745258  bge      0x81744f34
0x8174525C  li       r23, 0x2726
0x81745260  b        0x81744f34
0x81745264  li       r3, 0
0x81745268  addi     r1, r1, 0xa0
0x8174526C  b        0x8172d404
~~~

### 0x817454C0 (size 584)
- 0x8174553C computes 0x81AC7C00

~~~asm
0x817454C0  mflr     r12
0x817454C4  bl       0x8172d3a8
0x817454C8  stwu     r1, -0xc0(r1)
0x817454CC  mr       r28, r3
0x817454D0  mr       r24, r4
0x817454D4  mr       r21, r6
0x817454D8  mr       r20, r7
0x817454DC  li       r30, -1
0x817454E0  cmplwi   cr6, r3, 0
0x817454E4  beq      cr6, 0x817454fc
0x817454E8  slwi     r11, r4, 6
0x817454EC  add      r11, r11, r3
0x817454F0  lwz      r11, 0x1b44(r11)
0x817454F4  cmplwi   cr6, r11, 0
0x817454F8  bgt      cr6, 0x8174550c
0x817454FC  li       r3, 0x276d
0x81745500  bl       0x81722020
0x81745504  li       r3, -1
0x81745508  b        0x81745700
0x8174550C  mr       r4, r24
0x81745510  mr       r3, r28
0x81745514  bl       0x81742e88
0x81745518  or.      r26, r3, r3
0x8174551C  beq      0x81745504
0x81745520  lwz      r11, 0x2c(r26)
0x81745524  rlwinm.  r11, r11, 0, 0x14, 0x14
0x81745528  beq      0x817456e0
0x8174552C  lbz      r11, 0xa8(r26)
0x81745530  cmplwi   cr6, r11, 1
0x81745534  bne      cr6, 0x817456e0
0x81745538  lis      r11, -0x7e54
0x8174553C  addi     r23, r11, 0x7c00
0x81745540  b        0x81745578
0x81745544  mr       r3, r23
0x81745548  mr       r4, r22
0x8174554C  bl       0x81763410
0x81745550  lwz      r11, 0x2c(r26)
0x81745554  rlwinm.  r11, r11, 0, 9, 9
0x81745558  bne      0x817456ac
0x8174555C  li       r6, 0
0x81745560  li       r5, 8
0x81745564  mr       r4, r26
0x81745568  mr       r3, r28
0x8174556C  bl       0x81744258
0x81745570  cmpwi    r3, 0
0x81745574  bne      0x817456b4
0x81745578  mr       r3, r23
0x8174557C  bl       0x81763388
0x81745580  mr       r22, r3
0x81745584  mr       r3, r26
0x81745588  bl       0x81764cb0
0x8174558C  or.      r31, r3, r3
0x81745590  beq      0x81745544
0x81745594  mr       r4, r31
0x81745598  mr       r3, r28
0x8174559C  bl       0x81742df8
0x817455A0  lwz      r11, 0x60(r26)
0x817455A4  stw      r11, 0x60(r31)
0x817455A8  lwz      r29, 0x68(r26)
0x817455AC  cmplwi   cr6, r29, 0
0x817455B0  lwz      r25, 0x64(r26)
0x817455B4  beq      cr6, 0x817455fc
0x817455B8  addi     r11, r24, -2
0x817455BC  slwi     r27, r29, 3
0x817455C0  cntlzw   r11, r11
0x817455C4  lis      r4, 0x4e45
0x817455C8  rlwinm   r11, r11, 0x1b, 0x1f, 0x1f
0x817455CC  ori      r4, r4, 0x544f
0x817455D0  addi     r5, r11, 1
0x817455D4  mr       r3, r27
0x817455D8  bl       0x81a72b54
0x817455DC  or.      r30, r3, r3
0x817455E0  beq      0x817455fc
0x817455E4  mr       r5, r27
0x817455E8  mr       r4, r25
0x817455EC  mr       r3, r30
0x817455F0  bl       0x8172d590
0x817455F4  stw      r30, 0x64(r31)
0x817455F8  stw      r29, 0x68(r31)
0x817455FC  addi     r11, r24, 0x6d
0x81745600  slwi     r11, r11, 6
0x81745604  add      r11, r11, r28
0x81745608  lwz      r10, 0x14(r11)
0x8174560C  lwz      r11, 0x10(r11)
0x81745610  cmplw    cr6, r10, r11
0x81745614  bge      cr6, 0x8174562c
0x81745618  subf     r6, r10, r11
0x8174561C  li       r5, 1
0x81745620  mr       r4, r24
0x81745624  mr       r3, r28
0x81745628  bl       0x81742ce8
0x8174562C  lwz      r11, 0x1c94(r28)
0x81745630  mr       r3, r26
0x81745634  addi     r11, r11, 1
0x81745638  stw      r11, 0x1c94(r28)
0x8174563C  bl       0x81764c78
0x81745640  cmplwi   r3, 0
0x81745644  beq      0x81745658
0x81745648  li       r5, 1
0x8174564C  li       r4, 8
0x81745650  mr       r3, r26
0x81745654  bl       0x817441b0
0x81745658  mr       r3, r23
0x8174565C  mr       r4, r22
0x81745660  bl       0x81763410
0x81745664  li       r11, 0
0x81745668  cmplwi   cr6, r21, 0
0x8174566C  beq      cr6, 0x817456a0
0x81745670  cmplwi   cr6, r20, 0
0x81745674  beq      cr6, 0x817456a0
0x81745678  li       r10, 2
0x8174567C  li       r9, 0x10
0x81745680  sth      r10, 0(r21)
0x81745684  lhz      r10, 0x70(r31)
0x81745688  sth      r10, 2(r21)
0x8174568C  lwz      r10, 0x6c(r31)
0x81745690  stw      r10, 4(r21)
0x81745694  stw      r11, 8(r21)
0x81745698  stw      r11, 0xc(r21)
0x8174569C  stw      r9, 0(r20)
0x817456A0  lwz      r30, 0xc(r31)
0x817456A4  mr       r31, r11
0x817456A8  b        0x817456e4
0x817456AC  li       r31, 0x2733
0x817456B0  b        0x817456e4
0x817456B4  cmpwi    cr6, r3, 0
0x817456B8  blt      cr6, 0x817456d4
0x817456BC  addi     r11, r3, -0x103
0x817456C0  li       r10, 0x3e5
0x817456C4  addic    r11, r11, -1
0x817456C8  subfe    r11, r11, r11
0x817456CC  and      r31, r11, r10
0x817456D0  b        0x817456e4
0x817456D4  bl       0x81a723f4
0x817456D8  mr       r31, r3
0x817456DC  b        0x817456e4
0x817456E0  li       r31, 0x2726
0x817456E4  addi     r3, r26, 0x10
0x817456E8  bl       0x81a72394
0x817456EC  cmpwi    cr6, r31, 0
0x817456F0  beq      cr6, 0x817456fc
0x817456F4  mr       r3, r31
0x817456F8  b        0x81745500
0x817456FC  mr       r3, r30
0x81745700  addi     r1, r1, 0xc0
0x81745704  b        0x8172d3f8
~~~

### 0x81745708 (size 1360)
- 0x817459FC computes 0x81AC7C00

~~~asm
0x81745708  mflr     r12
0x8174570C  bl       0x8172d390
0x81745710  stwu     r1, -0x1f0(r1)
0x81745714  li       r15, 0
0x81745718  mr       r17, r3
0x8174571C  mr       r25, r4
0x81745720  stw      r15, 0x50(r1)
0x81745724  mr       r21, r6
0x81745728  mr       r20, r7
0x8174572C  mr       r22, r8
0x81745730  mr       r29, r9
0x81745734  addi     r14, r1, 0x70
0x81745738  cmplwi   cr6, r3, 0
0x8174573C  beq      cr6, 0x81745754
0x81745740  slwi     r11, r4, 6
0x81745744  add      r11, r11, r3
0x81745748  lwz      r11, 0x1b44(r11)
0x8174574C  cmplwi   cr6, r11, 0
0x81745750  bgt      cr6, 0x81745764
0x81745754  li       r3, 0x276d
0x81745758  bl       0x81722020
0x8174575C  li       r3, -1
0x81745760  b        0x81745c50
0x81745764  cmplwi   cr6, r21, 0
0x81745768  beq      cr6, 0x81745774
0x8174576C  lhz      r30, 2(r21)
0x81745770  b        0x81745778
0x81745774  mr       r30, r15
0x81745778  cmplwi   cr6, r20, 0
0x8174577C  beq      cr6, 0x81745788
0x81745780  lhz      r11, 2(r20)
0x81745784  b        0x8174578c
0x81745788  mr       r11, r15
0x8174578C  add      r31, r11, r30
0x81745790  cmplwi   cr6, r22, 0
0x81745794  beq      cr6, 0x817457a0
0x81745798  lhz      r11, 2(r22)
0x8174579C  b        0x817457a4
0x817457A0  mr       r11, r15
0x817457A4  add.     r19, r11, r31
0x817457A8  bne      0x817457b4
0x817457AC  li       r3, 0x2726
0x817457B0  b        0x81745758
0x817457B4  lis      r11, 0x4e45
0x817457B8  cmpwi    cr6, r19, 3
0x817457BC  ori      r23, r11, 0x5468
0x817457C0  bgt      cr6, 0x817457e0
0x817457C4  li       r5, 0x90
0x817457C8  li       r4, 0
0x817457CC  addi     r3, r1, 0xc0
0x817457D0  bl       0x8172d4f0
0x817457D4  addi     r18, r1, 0xc0
0x817457D8  addi     r16, r1, 0x60
0x817457DC  b        0x81745824
0x817457E0  mr       r5, r23
0x817457E4  mulli    r4, r19, 0x30
0x817457E8  mr       r3, r25
0x817457EC  bl       0x81742bc8
0x817457F0  addi     r11, r25, -2
0x817457F4  mr       r18, r3
0x817457F8  cntlzw   r11, r11
0x817457FC  mr       r4, r23
0x81745800  rlwinm   r11, r11, 0x1b, 0x1f, 0x1f
0x81745804  slwi     r3, r19, 2
0x81745808  addi     r5, r11, 1
0x8174580C  bl       0x81a72b54
0x81745810  mr       r16, r3
0x81745814  cmplwi   cr6, r18, 0
0x81745818  beq      cr6, 0x817459dc
0x8174581C  cmplwi   cr6, r3, 0
0x81745820  beq      cr6, 0x817459dc
0x81745824  li       r8, 0x429
0x81745828  li       r7, 0
0x8174582C  mr       r6, r18
0x81745830  mr       r5, r21
0x81745834  mr       r4, r25
0x81745838  mr       r3, r17
0x8174583C  bl       0x81743a78
0x81745840  or.      r28, r3, r3
0x81745844  bne      0x817459e4
0x81745848  li       r8, 0x412
0x8174584C  mr       r7, r30
0x81745850  mr       r6, r18
0x81745854  mr       r5, r20
0x81745858  mr       r4, r25
0x8174585C  mr       r3, r17
0x81745860  bl       0x81743a78
0x81745864  or.      r28, r3, r3
0x81745868  bne      0x817459e4
0x8174586C  li       r8, 0x400
0x81745870  mr       r7, r31
0x81745874  mr       r6, r18
0x81745878  mr       r5, r22
0x8174587C  mr       r4, r25
0x81745880  mr       r3, r17
0x81745884  bl       0x81743a78
0x81745888  or.      r28, r3, r3
0x8174588C  bne      0x817459e4
0x81745890  cmplwi   cr6, r29, 0
0x81745894  beq      cr6, 0x817459a8
0x81745898  lis      r10, -0x10
0x8174589C  lwa      r11, 0(r29)
0x817458A0  ori      r10, r10, 0xbdc0
0x817458A4  lwa      r9, 4(r29)
0x817458A8  mulld    r11, r11, r10
0x817458AC  subf     r11, r9, r11
0x817458B0  addi     r24, r1, 0x58
0x817458B4  mulli    r11, r11, 0xa
0x817458B8  std      r11, 0x58(r1)
0x817458BC  cmpdi    cr6, r11, 0
0x817458C0  beq      cr6, 0x817459b0
0x817458C4  mr       r28, r15
0x817458C8  mr       r26, r15
0x817458CC  cmpwi    cr6, r19, 0
0x817458D0  ble      cr6, 0x8174593c
0x817458D4  addi     r27, r16, -4
0x817458D8  addi     r31, r18, 0x10
0x817458DC  lwz      r5, 0(r31)
0x817458E0  addi     r30, r31, 4
0x817458E4  lwz      r29, -4(r31)
0x817458E8  cmplwi   cr6, r5, 0
0x817458EC  beq      cr6, 0x8174592c
0x817458F0  mr       r6, r30
0x817458F4  mr       r4, r29
0x817458F8  mr       r3, r17
0x817458FC  bl       0x81743b98
0x81745900  cmplwi   r3, 0
0x81745904  bne      0x8174593c
0x81745908  addi     r11, r30, 8
0x8174590C  li       r10, 1
0x81745910  stwu     r11, 4(r27)
0x81745914  addi     r3, r29, 0x10
0x81745918  lwz      r11, 0(r31)
0x8174591C  rlwimi   r11, r10, 0x1e, 1, 2
0x81745920  stw      r11, 0(r31)
0x81745924  addi     r28, r28, 1
0x81745928  bl       0x81a72394
0x8174592C  addi     r26, r26, 1
0x81745930  addi     r31, r31, 0x30
0x81745934  cmpw     cr6, r26, r19
0x81745938  blt      cr6, 0x817458dc
0x8174593C  cmpw     cr6, r26, r19
0x81745940  bne      cr6, 0x817459b0
0x81745944  cmpwi    cr6, r28, 3
0x81745948  ble      cr6, 0x81745964
0x8174594C  mr       r5, r23
0x81745950  mulli    r4, r28, 0x18
0x81745954  mr       r3, r25
0x81745958  bl       0x81742bc8
0x8174595C  or.      r14, r3, r3
0x81745960  beq      0x817459e0
0x81745964  mr       r10, r14
0x81745968  mr       r9, r24
0x8174596C  li       r8, 0
0x81745970  li       r7, 1
0x81745974  li       r6, 3
0x81745978  li       r5, 1
0x8174597C  mr       r4, r16
0x81745980  mr       r3, r28
0x81745984  bl       0x81a72d14
0x81745988  cmpwi    r3, 0
0x8174598C  blt      0x81745998
0x81745990  cmpw     cr6, r3, r28
0x81745994  blt      cr6, 0x817459b0
0x81745998  cmpwi    cr6, r3, 0x102
0x8174599C  beq      cr6, 0x817459b0
0x817459A0  li       r28, 0x271e
0x817459A4  b        0x817459e4
0x817459A8  mr       r24, r15
0x817459AC  b        0x817458c4
0x817459B0  cmplwi   cr6, r21, 0
0x817459B4  beq      cr6, 0x817459bc
0x817459B8  stw      r15, 0(r21)
0x817459BC  cmplwi   cr6, r20, 0
0x817459C0  beq      cr6, 0x817459c8
0x817459C4  stw      r15, 0(r20)
0x817459C8  cmplwi   cr6, r22, 0
0x817459CC  beq      cr6, 0x817459d4
0x817459D0  stw      r15, 0(r22)
0x817459D4  mr       r28, r15
0x817459D8  b        0x817459e4
0x817459DC  mr       r19, r15
0x817459E0  li       r28, 0x2747
0x817459E4  cmpwi    cr6, r19, 0
0x817459E8  ble      cr6, 0x81745be8
0x817459EC  lis      r11, -0x7e54
0x817459F0  li       r27, 1
0x817459F4  addi     r31, r18, 0x10
0x817459F8  mr       r26, r19
0x817459FC  addi     r25, r11, 0x7c00
0x81745A00  lwz      r11, 0(r31)
0x81745A04  addi     r30, r31, 8
0x81745A08  lwz      r29, -4(r31)
0x81745A0C  cmplwi   cr6, r11, 0
0x81745A10  beq      cr6, 0x81745bd8
0x81745A14  rlwinm.  r11, r11, 0, 2, 2
0x81745A18  bne      0x81745a24
0x81745A1C  addi     r3, r29, 0x10
0x81745A20  bl       0x81a72384
0x81745A24  lwz      r11, 0x2c(r29)
0x81745A28  rlwinm.  r11, r11, 0, 1, 1
0x81745A2C  beq      0x81745a38
0x81745A30  li       r28, 0x2726
0x81745A34  b        0x81745ba0
0x81745A38  cmpwi    cr6, r28, 0
0x81745A3C  bne      cr6, 0x81745ba0
0x81745A40  lwz      r11, 0(r31)
0x81745A44  li       r6, 0
0x81745A48  mr       r4, r29
0x81745A4C  oris     r5, r11, 0x1000
0x81745A50  mr       r3, r17
0x81745A54  bl       0x81743b98
0x81745A58  cmplwi   r3, 0
0x81745A5C  beq      0x81745ba0
0x81745A60  lwz      r10, -0x10(r30)
0x81745A64  lwz      r11, -0x14(r30)
0x81745A68  and.     r10, r10, r3
0x81745A6C  beq      0x81745ae0
0x81745A70  lwz      r7, 0(r11)
0x81745A74  mr       r10, r15
0x81745A78  cmplwi   cr6, r7, 0
0x81745A7C  beq      cr6, 0x81745aa8
0x81745A80  lwz      r8, -0x10(r31)
0x81745A84  addi     r9, r11, 4
0x81745A88  lwz      r6, 0(r9)
0x81745A8C  cmplw    cr6, r6, r8
0x81745A90  beq      cr6, 0x81745aa8
0x81745A94  lwz      r6, 0(r11)
0x81745A98  addi     r10, r10, 1
0x81745A9C  addi     r9, r9, 4
0x81745AA0  cmplw    cr6, r10, r6
0x81745AA4  blt      cr6, 0x81745a88
0x81745AA8  cmplw    cr6, r10, r7
0x81745AAC  bne      cr6, 0x81745ad4
0x81745AB0  cmplwi   cr6, r7, 0x40
0x81745AB4  bge      cr6, 0x81745ad4
0x81745AB8  addi     r10, r10, 1
0x81745ABC  lwz      r9, -0x10(r31)
0x81745AC0  slwi     r10, r10, 2
0x81745AC4  stwx     r9, r10, r11
0x81745AC8  lwz      r10, 0(r11)
0x81745ACC  addi     r10, r10, 1
0x81745AD0  stw      r10, 0(r11)
0x81745AD4  lwz      r10, 0x50(r1)
0x81745AD8  addi     r10, r10, 1
0x81745ADC  stw      r10, 0x50(r1)
0x81745AE0  lwz      r10, 0(r31)
0x81745AE4  rlwinm.  r10, r10, 0, 0, 0
0x81745AE8  beq      0x81745ba0
0x81745AEC  cmpw     cr6, r27, r19
0x81745AF0  bge      cr6, 0x81745ba0
0x81745AF4  subf     r10, r27, r19
0x81745AF8  addi     r8, r30, 0x1c
0x81745AFC  mtctr    r10
0x81745B00  lwz      r10, 8(r8)
0x81745B04  cmplw    cr6, r10, r29
0x81745B08  bne      cr6, 0x81745b98
0x81745B0C  lwz      r10, 0(r8)
0x81745B10  cmplw    cr6, r10, r11
0x81745B14  beq      cr6, 0x81745b98
0x81745B18  lwz      r9, 4(r8)
0x81745B1C  mr       r11, r10
0x81745B20  and.     r10, r9, r3
0x81745B24  beq      0x81745b98
0x81745B28  lwz      r6, 0(r11)
0x81745B2C  mr       r10, r15
0x81745B30  cmplwi   cr6, r6, 0
0x81745B34  beq      cr6, 0x81745b60
0x81745B38  lwz      r7, -4(r8)
0x81745B3C  addi     r9, r11, 4
0x81745B40  lwz      r5, 0(r9)
0x81745B44  cmplw    cr6, r5, r7
0x81745B48  beq      cr6, 0x81745b60
0x81745B4C  lwz      r5, 0(r11)
0x81745B50  addi     r10, r10, 1
0x81745B54  addi     r9, r9, 4
0x81745B58  cmplw    cr6, r10, r5
0x81745B5C  blt      cr6, 0x81745b40
0x81745B60  cmplw    cr6, r10, r6
0x81745B64  bne      cr6, 0x81745b8c
0x81745B68  cmplwi   cr6, r6, 0x40
0x81745B6C  bge      cr6, 0x81745b8c
0x81745B70  addi     r10, r10, 1
0x81745B74  lwz      r9, -4(r8)
0x81745B78  slwi     r10, r10, 2
0x81745B7C  stwx     r9, r10, r11
0x81745B80  lwz      r10, 0(r11)
0x81745B84  addi     r10, r10, 1
0x81745B88  stw      r10, 0(r11)
0x81745B8C  lwz      r10, 0x50(r1)
0x81745B90  addi     r10, r10, 1
0x81745B94  stw      r10, 0x50(r1)
0x81745B98  addi     r8, r8, 0x30
0x81745B9C  bdnz     0x81745b00
0x81745BA0  lwz      r11, 0(r31)
0x81745BA4  rlwinm.  r11, r11, 0, 1, 1
0x81745BA8  beq      0x81745bd0
0x81745BAC  mr       r3, r25
0x81745BB0  bl       0x81763388
0x81745BB4  lwz      r11, 4(r31)
0x81745BB8  lwz      r10, 0(r30)
0x81745BBC  mr       r4, r3
0x81745BC0  mr       r3, r25
0x81745BC4  stw      r11, 0(r10)
0x81745BC8  stw      r10, 4(r11)
0x81745BCC  bl       0x81763410
0x81745BD0  addi     r3, r29, 0x10
0x81745BD4  bl       0x81a72394
0x81745BD8  addic.   r26, r26, -1
0x81745BDC  addi     r27, r27, 1
0x81745BE0  addi     r31, r31, 0x30
0x81745BE4  bne      0x81745a00
0x81745BE8  addi     r11, r1, 0x70
0x81745BEC  cmplw    cr6, r14, r11
0x81745BF0  beq      cr6, 0x81745c04
0x81745BF4  cmplwi   cr6, r14, 0
0x81745BF8  beq      cr6, 0x81745c04
0x81745BFC  mr       r3, r14
0x81745C00  bl       0x81a72734
0x81745C04  addi     r11, r1, 0xc0
0x81745C08  cmplw    cr6, r18, r11
0x81745C0C  beq      cr6, 0x81745c20
0x81745C10  cmplwi   cr6, r18, 0
0x81745C14  beq      cr6, 0x81745c20
0x81745C18  mr       r3, r18
0x81745C1C  bl       0x81a72734
0x81745C20  addi     r11, r1, 0x60
0x81745C24  cmplw    cr6, r16, r11
0x81745C28  beq      cr6, 0x81745c3c
0x81745C2C  cmplwi   cr6, r16, 0
0x81745C30  beq      cr6, 0x81745c3c
0x81745C34  mr       r3, r16
0x81745C38  bl       0x81a72734
0x81745C3C  cmpwi    cr6, r28, 0
0x81745C40  beq      cr6, 0x81745c4c
0x81745C44  mr       r3, r28
0x81745C48  b        0x81745758
0x81745C4C  lwz      r3, 0x50(r1)
0x81745C50  addi     r1, r1, 0x1f0
0x81745C54  b        0x8172d3e0
~~~

### 0x81745C58 (size 308)
- 0x81745CD8 computes 0x81AC7C00

~~~asm
0x81745C58  mflr     r12
0x81745C5C  bl       0x8172d3bc
0x81745C60  stwu     r1, -0x90(r1)
0x81745C64  mr       r30, r3
0x81745C68  mr       r31, r6
0x81745C6C  mr       r26, r7
0x81745C70  mr       r29, r8
0x81745C74  mr       r25, r9
0x81745C78  cmplwi   cr6, r3, 0
0x81745C7C  beq      cr6, 0x81745c94
0x81745C80  slwi     r11, r4, 6
0x81745C84  add      r11, r11, r3
0x81745C88  lwz      r11, 0x1b44(r11)
0x81745C8C  cmplwi   cr6, r11, 0
0x81745C90  bgt      cr6, 0x81745ca4
0x81745C94  li       r3, 0x276d
0x81745C98  bl       0x81722020
0x81745C9C  li       r3, 0
0x81745CA0  b        0x81745d84
0x81745CA4  mr       r3, r30
0x81745CA8  bl       0x81742e88
0x81745CAC  or.      r27, r3, r3
0x81745CB0  beq      0x81745c9c
0x81745CB4  lwz      r11, 0(r31)
0x81745CB8  cmplwi   cr6, r11, 0x103
0x81745CBC  bne      cr6, 0x81745d2c
0x81745CC0  cmpwi    cr6, r29, 0
0x81745CC4  beq      cr6, 0x81745d2c
0x81745CC8  li       r4, -1
0x81745CCC  lwz      r3, 0x10(r31)
0x81745CD0  bl       0x81722138
0x81745CD4  lis      r11, -0x7e54
0x81745CD8  addi     r29, r11, 0x7c00
0x81745CDC  mr       r3, r29
0x81745CE0  bl       0x81763388
0x81745CE4  lwz      r11, 0(r31)
0x81745CE8  mr       r28, r3
0x81745CEC  cmplwi   cr6, r11, 0x103
0x81745CF0  bne      cr6, 0x81745d20
0x81745CF4  lwz      r11, 4(r31)
0x81745CF8  lis      r10, -0x7ff9
0x81745CFC  li       r7, 0
0x81745D00  lwz      r5, 0xc(r31)
0x81745D04  addic    r11, r11, -1
0x81745D08  ori      r10, r10, 0x2777
0x81745D0C  subfe    r11, r11, r11
0x81745D10  mr       r4, r27
0x81745D14  mr       r3, r30
0x81745D18  and      r6, r11, r10
0x81745D1C  bl       0x81744318
0x81745D20  mr       r3, r29
0x81745D24  mr       r4, r28
0x81745D28  bl       0x81763410
0x81745D2C  lwz      r3, 0(r31)
0x81745D30  cmpwi    cr6, r3, 0x103
0x81745D34  beq      cr6, 0x81745d58
0x81745D38  cmpwi    cr6, r3, 0
0x81745D3C  blt      cr6, 0x81745d60
0x81745D40  lwz      r11, 4(r31)
0x81745D44  stw      r11, 0(r26)
0x81745D48  lwz      r11, 8(r31)
0x81745D4C  li       r31, 0
0x81745D50  stw      r11, 0(r25)
0x81745D54  b        0x81745d68
0x81745D58  li       r31, 0x3e4
0x81745D5C  b        0x81745d68
0x81745D60  bl       0x81a723f4
0x81745D64  mr       r31, r3
0x81745D68  addi     r3, r27, 0x10
0x81745D6C  bl       0x81a72394
0x81745D70  cmpwi    cr6, r31, 0
0x81745D74  beq      cr6, 0x81745d80
0x81745D78  mr       r3, r31
0x81745D7C  b        0x81745c98
0x81745D80  li       r3, 1
0x81745D84  addi     r1, r1, 0x90
0x81745D88  b        0x8172d40c
~~~

### 0x81745D90 (size 184)
- 0x81745DE0 computes 0x81AC7C00

~~~asm
0x81745D90  mflr     r12
0x81745D94  bl       0x8172d3c8
0x81745D98  stwu     r1, -0x80(r1)
0x81745D9C  mr       r30, r3
0x81745DA0  cmplwi   cr6, r3, 0
0x81745DA4  beq      cr6, 0x81745dbc
0x81745DA8  slwi     r11, r4, 6
0x81745DAC  add      r11, r11, r3
0x81745DB0  lwz      r11, 0x1b44(r11)
0x81745DB4  cmplwi   cr6, r11, 0
0x81745DB8  bgt      cr6, 0x81745dcc
0x81745DBC  li       r3, 0x276d
0x81745DC0  bl       0x81722020
0x81745DC4  li       r3, -1
0x81745DC8  b        0x81745e40
0x81745DCC  mr       r3, r30
0x81745DD0  bl       0x81742e88
0x81745DD4  or.      r31, r3, r3
0x81745DD8  beq      0x81745dc4
0x81745DDC  lis      r11, -0x7e54
0x81745DE0  addi     r29, r11, 0x7c00
0x81745DE4  mr       r3, r29
0x81745DE8  bl       0x81763388
0x81745DEC  lis      r6, -0x7ff9
0x81745DF0  mr       r28, r3
0x81745DF4  lwz      r5, 0x38(r31)
0x81745DF8  ori      r6, r6, 0x2777
0x81745DFC  li       r7, 0
0x81745E00  mr       r4, r31
0x81745E04  mr       r3, r30
0x81745E08  bl       0x81744318
0x81745E0C  lis      r6, -0x7ff9
0x81745E10  li       r7, 0
0x81745E14  lwz      r5, 0x48(r31)
0x81745E18  ori      r6, r6, 0x2777
0x81745E1C  mr       r4, r31
0x81745E20  mr       r3, r30
0x81745E24  bl       0x81744318
0x81745E28  mr       r3, r29
0x81745E2C  mr       r4, r28
0x81745E30  bl       0x81763410
0x81745E34  addi     r3, r31, 0x10
0x81745E38  bl       0x81a72394
0x81745E3C  li       r3, 0
0x81745E40  addi     r1, r1, 0x80
0x81745E44  b        0x8172d418
~~~

### 0x81745E48 (size 692)
- 0x8174602C computes 0x81AC7C00

~~~asm
0x81745E48  mflr     r12
0x81745E4C  bl       0x8172d3c0
0x81745E50  stwu     r1, -0xe0(r1)
0x81745E54  li       r29, 0
0x81745E58  lwz      r11, 0x2c(r4)
0x81745E5C  mr       r27, r3
0x81745E60  mr       r30, r4
0x81745E64  stw      r29, 0x60(r1)
0x81745E68  mr       r31, r5
0x81745E6C  stw      r29, 0x64(r1)
0x81745E70  rlwinm.  r10, r11, 0, 0x14, 0x14
0x81745E74  stw      r29, 0x68(r1)
0x81745E78  mr       r26, r29
0x81745E7C  stw      r29, 0x6c(r1)
0x81745E80  stw      r29, 0x70(r1)
0x81745E84  beq      0x81745e9c
0x81745E88  rlwinm.  r10, r11, 0, 0xf, 0xf
0x81745E8C  bne      0x81745eb0
0x81745E90  lis      r3, -0x7ff9
0x81745E94  ori      r3, r3, 0x2749
0x81745E98  b        0x817460f4
0x81745E9C  rlwinm.  r10, r11, 0, 0x10, 0x10
0x81745EA0  bne      0x81745eb0
0x81745EA4  lis      r3, -0x7ff9
0x81745EA8  ori      r3, r3, 0x2726
0x81745EAC  b        0x817460f4
0x81745EB0  rlwinm.  r11, r11, 0, 0x11, 0x11
0x81745EB4  beq      0x81745ed4
0x81745EB8  lwz      r11, 0x58(r30)
0x81745EBC  cmpwi    cr6, r11, 0
0x81745EC0  blt      cr6, 0x81745ecc
0x81745EC4  lis      r11, -0x7ff9
0x81745EC8  ori      r11, r11, 0x274a
0x81745ECC  mr       r3, r11
0x81745ED0  b        0x817460f4
0x81745ED4  lwz      r28, 4(r31)
0x81745ED8  cmplwi   cr6, r28, 0
0x81745EDC  beq      cr6, 0x81745f24
0x81745EE0  lwz      r3, 0x10(r28)
0x81745EE4  cmplwi   cr6, r3, 0
0x81745EE8  beq      cr6, 0x81745f24
0x81745EEC  lis      r11, -0x7ea1
0x81745EF0  addi     r5, r1, 0x50
0x81745EF4  lwz      r4, 0x67c(r11)
0x81745EF8  bl       0x81a72644
0x81745EFC  addic    r11, r3, -1
0x81745F00  lwz      r10, 0x50(r1)
0x81745F04  subfe    r11, r11, r11
0x81745F08  and      r11, r11, r10
0x81745F0C  stw      r11, 0(r31)
0x81745F10  cmplwi   cr6, r11, 0
0x81745F14  bne      cr6, 0x81745f28
0x81745F18  lis      r3, -0x7ff9
0x81745F1C  ori      r3, r3, 0x277b
0x81745F20  b        0x817460f4
0x81745F24  stw      r29, 0(r31)
0x81745F28  lwz      r10, 0x2c(r30)
0x81745F2C  rlwinm.  r9, r10, 0x15, 0x1f, 0x1f
0x81745F30  bne      0x81745f44
0x81745F34  lwz      r8, 0x3c(r30)
0x81745F38  addi     r11, r30, 0x3c
0x81745F3C  subf     r11, r8, r11
0x81745F40  b        0x81745f48
0x81745F44  lwz      r11, 0x44(r30)
0x81745F48  cntlzw   r11, r11
0x81745F4C  rlwinm   r11, r11, 0x1b, 0x1f, 0x1f
0x81745F50  cmpwi    cr6, r11, 0
0x81745F54  beq      cr6, 0x81745fc8
0x81745F58  cmplwi   cr6, r28, 0
0x81745F5C  bne      cr6, 0x81745fc8
0x81745F60  rlwinm.  r11, r10, 0, 9, 9
0x81745F64  beq      0x81745f88
0x81745F68  cmplwi   cr6, r9, 0
0x81745F6C  beq      cr6, 0x81745f7c
0x81745F70  lbz      r11, 0xa8(r30)
0x81745F74  cmplwi   cr6, r11, 7
0x81745F78  bge      cr6, 0x81745fc8
0x81745F7C  lis      r3, -0x7ff9
0x81745F80  ori      r3, r3, 0x2733
0x81745F84  b        0x817460f4
0x81745F88  addi     r9, r1, 0x60
0x81745F8C  lwz      r10, 8(r31)
0x81745F90  addi     r8, r1, 0x88
0x81745F94  stw      r29, 0x8c(r1)
0x81745F98  stw      r9, 4(r31)
0x81745F9C  li       r11, 1
0x81745FA0  stw      r8, 0(r31)
0x81745FA4  oris     r10, r10, 0x8000
0x81745FA8  addi     r9, r1, 0x90
0x81745FAC  stb      r11, 0x88(r1)
0x81745FB0  addi     r8, r1, 0x90
0x81745FB4  stw      r10, 8(r31)
0x81745FB8  stw      r9, 0x90(r1)
0x81745FBC  addi     r26, r1, 0x80
0x81745FC0  stw      r8, 0x94(r1)
0x81745FC4  stw      r11, 0x98(r1)
0x81745FC8  lwz      r11, 0x2c(r30)
0x81745FCC  mr       r6, r26
0x81745FD0  mr       r5, r31
0x81745FD4  rlwinm.  r11, r11, 0, 0x14, 0x14
0x81745FD8  mr       r4, r30
0x81745FDC  mr       r3, r27
0x81745FE0  bne      0x81745fec
0x81745FE4  bl       0x817679f0
0x81745FE8  b        0x81745ff0
0x81745FEC  bl       0x81765760
0x81745FF0  mr       r29, r3
0x81745FF4  cmpwi    cr6, r3, 0x103
0x81745FF8  bne      cr6, 0x817460b0
0x81745FFC  cmplwi   cr6, r28, 0
0x81746000  bne      cr6, 0x817460f0
0x81746004  addi     r29, r30, 0x10
0x81746008  mr       r3, r29
0x8174600C  bl       0x81a72394
0x81746010  mr       r3, r27
0x81746014  lwz      r5, 0x7c(r30)
0x81746018  lwz      r4, 0(r31)
0x8174601C  bl       0x81742b70
0x81746020  mr       r3, r29
0x81746024  bl       0x81a72384
0x81746028  lis      r11, -0x7e54
0x8174602C  addi     r29, r11, 0x7c00
0x81746030  mr       r3, r29
0x81746034  bl       0x81763388
0x81746038  lwz      r11, 0x60(r1)
0x8174603C  mr       r28, r3
0x81746040  cmplwi   cr6, r11, 0x103
0x81746044  bne      cr6, 0x81746078
0x81746048  lwz      r11, 0x2c(r30)
0x8174604C  lis      r6, -0x7ff9
0x81746050  rlwinm.  r11, r11, 0, 1, 1
0x81746054  beq      0x81746060
0x81746058  ori      r6, r6, 0x2736
0x8174605C  b        0x81746064
0x81746060  ori      r6, r6, 0x274c
0x81746064  li       r7, 0
0x81746068  lwz      r5, 0x6c(r1)
0x8174606C  mr       r4, r30
0x81746070  mr       r3, r27
0x81746074  bl       0x81744318
0x81746078  lwz      r11, 0(r26)
0x8174607C  mr       r3, r29
0x81746080  lwz      r10, 4(r26)
0x81746084  mr       r4, r28
0x81746088  stw      r11, 0(r10)
0x8174608C  stw      r10, 4(r11)
0x81746090  bl       0x81763410
0x81746094  lwz      r11, 0xc(r31)
0x81746098  lwz      r10, 0x64(r1)
0x8174609C  stw      r10, 0(r11)
0x817460A0  lwz      r11, 0x68(r1)
0x817460A4  lwz      r29, 0x60(r1)
0x817460A8  stw      r11, 8(r31)
0x817460AC  b        0x817460f0
0x817460B0  cmplwi   cr6, r28, 0
0x817460B4  beq      cr6, 0x817460f0
0x817460B8  lwz      r11, 8(r31)
0x817460BC  stw      r11, 8(r28)
0x817460C0  lwz      r11, 0xc(r31)
0x817460C4  lwz      r11, 0(r11)
0x817460C8  stw      r11, 4(r28)
0x817460CC  stw      r29, 0(r28)
0x817460D0  lwz      r3, 0(r31)
0x817460D4  cmplwi   cr6, r3, 0
0x817460D8  beq      cr6, 0x817460f0
0x817460DC  li       r5, 0
0x817460E0  li       r4, 0
0x817460E4  bl       0x81a72234
0x817460E8  lwz      r3, 0(r31)
0x817460EC  bl       0x81a72184
0x817460F0  mr       r3, r29
0x817460F4  addi     r1, r1, 0xe0
0x817460F8  b        0x8172d410
~~~

### 0x81746AC0 (size 256)
- 0x81746AD4 computes 0x81AC7C00

~~~asm
0x81746AC0  mflr     r12
0x81746AC4  bl       0x8172d3c0
0x81746AC8  stwu     r1, -0xa0(r1)
0x81746ACC  lis      r11, -0x7e54
0x81746AD0  mr       r30, r3
0x81746AD4  addi     r28, r11, 0x7c00
0x81746AD8  mr       r31, r4
0x81746ADC  mr       r3, r28
0x81746AE0  mr       r29, r5
0x81746AE4  mr       r27, r6
0x81746AE8  bl       0x81763388
0x81746AEC  lwz      r11, 0x2c(r31)
0x81746AF0  mr       r26, r3
0x81746AF4  mr       r3, r30
0x81746AF8  rlwinm.  r11, r11, 0, 0x14, 0x14
0x81746AFC  beq      0x81746b20
0x81746B00  mr       r5, r29
0x81746B04  mr       r4, r31
0x81746B08  bl       0x81766b30
0x81746B0C  cmpwi    r3, 0
0x81746B10  bne      0x81746b54
0x81746B14  lis      r5, 0x1000
0x81746B18  ori      r5, r5, 0x6000
0x81746B1C  b        0x81746b90
0x81746B20  lwz      r11, 0x88(r31)
0x81746B24  addi     r10, r1, 0x50
0x81746B28  lwz      r9, 0x8c(r31)
0x81746B2C  li       r5, 4
0x81746B30  lwz      r8, 0x90(r31)
0x81746B34  addi     r4, r1, 0x50
0x81746B38  lwz      r7, 0x94(r31)
0x81746B3C  addi     r6, r31, 0x88
0x81746B40  stw      r11, 0(r10)
0x81746B44  stw      r9, 4(r10)
0x81746B48  stw      r8, 8(r10)
0x81746B4C  stw      r7, 0xc(r10)
0x81746B50  bl       0x817678e8
0x81746B54  lwz      r11, 0(r31)
0x81746B58  mr       r5, r27
0x81746B5C  lwz      r10, 4(r31)
0x81746B60  mr       r4, r31
0x81746B64  mr       r3, r30
0x81746B68  stw      r11, 0(r10)
0x81746B6C  stw      r10, 4(r11)
0x81746B70  lwz      r11, 0x1c94(r30)
0x81746B74  addi     r11, r11, 1
0x81746B78  stw      r11, 0x1c94(r30)
0x81746B7C  bl       0x81746390
0x81746B80  lwz      r11, 0x2c(r31)
0x81746B84  rlwinm.  r11, r11, 0, 5, 5
0x81746B88  beq      0x81746ba0
0x81746B8C  lis      r5, 0x800
0x81746B90  li       r4, -1
0x81746B94  mr       r3, r31
0x81746B98  bl       0x81742c30
0x81746B9C  b        0x81746bac
0x81746BA0  mr       r4, r31
0x81746BA4  mr       r3, r30
0x81746BA8  bl       0x81742fc0
0x81746BAC  mr       r4, r26
0x81746BB0  mr       r3, r28
0x81746BB4  bl       0x81763410
0x81746BB8  addi     r1, r1, 0xa0
0x81746BBC  b        0x8172d410
~~~

### 0x817470B8 (size 496)
- 0x81747134 computes 0x81AC7C00

~~~asm
0x817470B8  mflr     r12
0x817470BC  bl       0x8172d3bc
0x817470C0  stwu     r1, -0xa0(r1)
0x817470C4  mr       r26, r3
0x817470C8  cmplwi   cr6, r3, 0
0x817470CC  beq      cr6, 0x817470e4
0x817470D0  slwi     r11, r4, 6
0x817470D4  add      r11, r11, r3
0x817470D8  lwz      r11, 0x1b44(r11)
0x817470DC  cmplwi   cr6, r11, 0
0x817470E0  bgt      cr6, 0x817470f4
0x817470E4  li       r3, 0x276d
0x817470E8  bl       0x81722020
0x817470EC  li       r3, -1
0x817470F0  b        0x8174711c
0x817470F4  mr       r3, r26
0x817470F8  bl       0x81742e88
0x817470FC  or.      r31, r3, r3
0x81747100  bne      0x81747124
0x81747104  lis      r3, -0x7ff9
0x81747108  ori      r3, r3, 0x2736
0x8174710C  bl       0x81a723f4
0x81747110  cmpwi    r3, 0
0x81747114  bne      0x817470e8
0x81747118  li       r3, 0
0x8174711C  addi     r1, r1, 0xa0
0x81747120  b        0x8172d40c
0x81747124  lwz      r10, 0x30(r31)
0x81747128  addi     r28, r31, 0x30
0x8174712C  lis      r11, -0x7e54
0x81747130  li       r30, 0
0x81747134  addi     r29, r11, 0x7c00
0x81747138  cmplw    cr6, r10, r28
0x8174713C  beq      cr6, 0x817471f4
0x81747140  addi     r11, r1, 0x54
0x81747144  stw      r30, 0x50(r1)
0x81747148  mr       r3, r29
0x8174714C  stw      r30, 0(r11)
0x81747150  bl       0x81763388
0x81747154  lis      r4, -0x4001
0x81747158  mr       r27, r3
0x8174715C  lis      r5, 0x4000
0x81747160  ori      r4, r4, 0xffff
0x81747164  mr       r3, r31
0x81747168  bl       0x81742c30
0x8174716C  lis      r11, -0x7ff9
0x81747170  li       r5, 1
0x81747174  ori      r11, r11, 0x2736
0x81747178  li       r4, 0x43b
0x8174717C  stw      r11, 0x58(r31)
0x81747180  bl       0x817441b0
0x81747184  mr       r3, r29
0x81747188  mr       r4, r27
0x8174718C  bl       0x81763410
0x81747190  li       r25, 0x2710
0x81747194  addi     r27, r31, 0x10
0x81747198  mr       r3, r27
0x8174719C  bl       0x81a72394
0x817471A0  lis      r11, 1
0x817471A4  ld       r10, 0x50(r1)
0x817471A8  addi     r5, r1, 0x50
0x817471AC  ori      r11, r11, 0x86a0
0x817471B0  li       r4, 0
0x817471B4  subf     r11, r11, r10
0x817471B8  li       r3, 1
0x817471BC  std      r11, 0x50(r1)
0x817471C0  bl       0x81a73324
0x817471C4  mr       r3, r27
0x817471C8  bl       0x81a72384
0x817471CC  lwz      r11, 0(r28)
0x817471D0  cmplw    cr6, r11, r28
0x817471D4  beq      cr6, 0x817471e0
0x817471D8  addic.   r25, r25, -1
0x817471DC  bne      0x81747198
0x817471E0  cmplwi   cr6, r25, 0
0x817471E4  bne      cr6, 0x817471f4
0x817471E8  lis      r3, -0x7ff9
0x817471EC  ori      r3, r3, 0x274c
0x817471F0  b        0x8174710c
0x817471F4  mr       r3, r29
0x817471F8  lwz      r28, 0x64(r31)
0x817471FC  bl       0x81763388
0x81747200  lwz      r11, 8(r31)
0x81747204  lwz      r10, 0xc(r31)
0x81747208  li       r9, -1
0x8174720C  slwi     r11, r11, 6
0x81747210  stw      r30, 0x64(r31)
0x81747214  rlwinm   r10, r10, 2, 0x12, 0x1d
0x81747218  stw      r30, 0x68(r31)
0x8174721C  add      r11, r11, r26
0x81747220  mr       r27, r3
0x81747224  addi     r3, r31, 0x10
0x81747228  lwz      r11, 0x1b68(r11)
0x8174722C  stwx     r30, r11, r10
0x81747230  stw      r9, 0xc(r31)
0x81747234  bl       0x81a72394
0x81747238  li       r5, 0
0x8174723C  li       r4, -0x201
0x81747240  mr       r3, r31
0x81747244  bl       0x81742c30
0x81747248  lwz      r11, 0x2c(r31)
0x8174724C  rlwinm.  r11, r11, 0, 4, 4
0x81747250  beq      0x81747264
0x81747254  mr       r4, r31
0x81747258  mr       r3, r26
0x8174725C  bl       0x81742fc0
0x81747260  b        0x81747288
0x81747264  lis      r4, -0x401
0x81747268  li       r5, 0
0x8174726C  ori      r4, r4, 0xffff
0x81747270  mr       r3, r31
0x81747274  bl       0x81742c30
0x81747278  li       r6, 0
0x8174727C  mr       r4, r31
0x81747280  mr       r3, r26
0x81747284  bl       0x81746ac0
0x81747288  mr       r3, r29
0x8174728C  mr       r4, r27
0x81747290  bl       0x81763410
0x81747294  cmplwi   cr6, r28, 0
0x81747298  beq      cr6, 0x81747118
0x8174729C  mr       r3, r28
0x817472A0  bl       0x81a72734
0x817472A4  b        0x81747118
~~~

### 0x817476F0 (size 392)
- 0x81747704 computes 0x81AC7C00

~~~asm
0x817476F0  mflr     r12
0x817476F4  bl       0x8172d3b4
0x817476F8  stwu     r1, -0xc0(r1)
0x817476FC  lis      r11, -0x7e54
0x81747700  addi     r10, r3, 0x1c84
0x81747704  addi     r24, r11, 0x7c00
0x81747708  addi     r11, r3, 0x1c8c
0x8174770C  stw      r10, 0x50(r1)
0x81747710  mr       r29, r3
0x81747714  mr       r3, r24
0x81747718  stw      r11, 0x54(r1)
0x8174771C  li       r25, 0
0x81747720  bl       0x81763388
0x81747724  mr       r23, r3
0x81747728  addi     r27, r1, 0x50
0x8174772C  addi     r31, r1, 0x60
0x81747730  li       r26, 2
0x81747734  lwz      r28, 0(r27)
0x81747738  stw      r31, 0(r31)
0x8174773C  stw      r31, 4(r31)
0x81747740  b        0x817477ac
0x81747744  mr       r30, r11
0x81747748  lwz      r11, 0(r11)
0x8174774C  lwz      r10, 8(r30)
0x81747750  cmpwi    cr6, r10, 3
0x81747754  bne      cr6, 0x817477b0
0x81747758  lwz      r10, 0x2c(r30)
0x8174775C  rlwinm.  r10, r10, 0, 0x16, 0x16
0x81747760  beq      0x817477b0
0x81747764  cmpwi    cr6, r25, 0
0x81747768  blt      cr6, 0x81747784
0x8174776C  mr       r6, r31
0x81747770  li       r5, 1
0x81747774  mr       r4, r30
0x81747778  mr       r3, r29
0x8174777C  bl       0x817472a8
0x81747780  mr       r25, r3
0x81747784  lis      r4, -0x401
0x81747788  li       r5, 0
0x8174778C  ori      r4, r4, 0xfdff
0x81747790  mr       r3, r30
0x81747794  bl       0x81742c30
0x81747798  li       r6, 0
0x8174779C  li       r5, 1
0x817477A0  mr       r4, r30
0x817477A4  mr       r3, r29
0x817477A8  bl       0x81746ac0
0x817477AC  lwz      r11, 0(r28)
0x817477B0  cmplw    cr6, r11, r28
0x817477B4  bne      cr6, 0x81747744
0x817477B8  addic.   r26, r26, -1
0x817477BC  addi     r31, r31, 8
0x817477C0  addi     r27, r27, 4
0x817477C4  bne      0x81747734
0x817477C8  addi     r28, r1, 0x50
0x817477CC  addi     r30, r1, 0x60
0x817477D0  li       r27, 2
0x817477D4  b        0x81747844
0x817477D8  lwz      r31, 0(r30)
0x817477DC  cmpwi    cr6, r25, 0
0x817477E0  blt      cr6, 0x8174781c
0x817477E4  lwz      r11, 0(r31)
0x817477E8  mr       r4, r31
0x817477EC  lwz      r10, 4(r31)
0x817477F0  mr       r3, r29
0x817477F4  stw      r11, 0(r10)
0x817477F8  stw      r10, 4(r11)
0x817477FC  bl       0x81742df8
0x81747800  lwz      r11, 0(r28)
0x81747804  lwz      r10, 4(r11)
0x81747808  stw      r11, 0(r31)
0x8174780C  stw      r10, 4(r31)
0x81747810  stw      r31, 0(r10)
0x81747814  stw      r31, 4(r11)
0x81747818  b        0x81747844
0x8174781C  lis      r4, -0x401
0x81747820  li       r5, 0
0x81747824  ori      r4, r4, 0xfdff
0x81747828  mr       r3, r31
0x8174782C  bl       0x81742c30
0x81747830  li       r6, 0
0x81747834  li       r5, 1
0x81747838  mr       r4, r31
0x8174783C  mr       r3, r29
0x81747840  bl       0x81746ac0
0x81747844  lwz      r11, 0(r30)
0x81747848  cmplw    cr6, r11, r30
0x8174784C  bne      cr6, 0x817477d8
0x81747850  addic.   r27, r27, -1
0x81747854  addi     r30, r30, 8
0x81747858  addi     r28, r28, 4
0x8174785C  bne      0x81747844
0x81747860  mr       r3, r24
0x81747864  mr       r4, r23
0x81747868  bl       0x81763410
0x8174786C  mr       r3, r25
0x81747870  addi     r1, r1, 0xc0
0x81747874  b        0x8172d404
~~~

### 0x81747878 (size 484)
- 0x81747974 computes 0x81AC7C00

~~~asm
0x81747878  mflr     r12
0x8174787C  bl       0x8172d3c0
0x81747880  stwu     r1, -0x90(r1)
0x81747884  mr       r30, r3
0x81747888  mr       r26, r4
0x8174788C  mr       r31, r6
0x81747890  mr       r28, r7
0x81747894  cmplwi   cr6, r3, 0
0x81747898  beq      cr6, 0x817478b0
0x8174789C  slwi     r11, r4, 6
0x817478A0  add      r11, r11, r3
0x817478A4  lwz      r11, 0x1b44(r11)
0x817478A8  cmplwi   cr6, r11, 0
0x817478AC  bgt      cr6, 0x817478b8
0x817478B0  li       r3, 0x276d
0x817478B4  b        0x81747a4c
0x817478B8  cmpwi    cr6, r5, 0
0x817478BC  beq      cr6, 0x817478d0
0x817478C0  cmpwi    cr6, r5, 2
0x817478C4  beq      cr6, 0x817478d0
0x817478C8  li       r3, 0x273f
0x817478CC  b        0x81747a4c
0x817478D0  cmpwi    cr6, r31, 0
0x817478D4  beq      cr6, 0x817478f0
0x817478D8  cmpwi    cr6, r31, 1
0x817478DC  beq      cr6, 0x817478f0
0x817478E0  cmpwi    cr6, r31, 2
0x817478E4  beq      cr6, 0x817478f0
0x817478E8  li       r3, 0x273c
0x817478EC  b        0x81747a4c
0x817478F0  cmpwi    cr6, r28, 0
0x817478F4  beq      cr6, 0x81747910
0x817478F8  cmpwi    cr6, r28, 6
0x817478FC  beq      cr6, 0x81747910
0x81747900  cmpwi    cr6, r28, 0x11
0x81747904  beq      cr6, 0x81747910
0x81747908  cmpwi    cr6, r28, 0xfe
0x8174790C  bne      cr6, 0x81747968
0x81747910  cmpwi    cr6, r31, 0
0x81747914  bne      cr6, 0x81747930
0x81747918  cmpwi    cr6, r28, 0x11
0x8174791C  beq      cr6, 0x8174792c
0x81747920  cmpwi    cr6, r28, 0xfe
0x81747924  li       r31, 1
0x81747928  bne      cr6, 0x81747930
0x8174792C  li       r31, 2
0x81747930  cmpwi    cr6, r28, 0
0x81747934  bne      cr6, 0x81747948
0x81747938  cmpwi    cr6, r31, 2
0x8174793C  li       r28, 0x11
0x81747940  beq      cr6, 0x81747948
0x81747944  li       r28, 6
0x81747948  addi     r11, r31, -1
0x8174794C  addi     r10, r28, -6
0x81747950  cntlzw   r11, r11
0x81747954  cntlzw   r10, r10
0x81747958  rlwinm   r11, r11, 0x1b, 0x1f, 0x1f
0x8174795C  rlwinm   r10, r10, 0x1b, 0x1f, 0x1f
0x81747960  cmpw     cr6, r11, r10
0x81747964  beq      cr6, 0x81747970
0x81747968  li       r3, 0x273b
0x8174796C  b        0x81747a4c
0x81747970  lis      r11, -0x7e54
0x81747974  addi     r29, r11, 0x7c00
0x81747978  mr       r3, r29
0x8174797C  bl       0x81763388
0x81747980  mr       r27, r3
0x81747984  cmpwi    cr6, r31, 1
0x81747988  li       r5, 0
0x8174798C  mr       r4, r26
0x81747990  mr       r3, r30
0x81747994  bne      cr6, 0x817479a0
0x81747998  bl       0x81746f90
0x8174799C  b        0x817479a4
0x817479A0  bl       0x81744c50
0x817479A4  mr       r31, r3
0x817479A8  cmplwi   cr6, r3, 0
0x817479AC  beq      cr6, 0x81747a3c
0x817479B0  mr       r4, r3
0x817479B4  mr       r3, r30
0x817479B8  bl       0x81742df8
0x817479BC  li       r4, -1
0x817479C0  cmpwi    cr6, r28, 0xfe
0x817479C4  bne      cr6, 0x817479d4
0x817479C8  li       r5, 0x1000
0x817479CC  mr       r3, r31
0x817479D0  bl       0x81742c30
0x817479D4  slwi     r11, r26, 7
0x817479D8  add      r11, r11, r30
0x817479DC  lhz      r11, 0x772(r11)
0x817479E0  clrlwi.  r11, r11, 0x1f
0x817479E4  beq      0x81747a00
0x817479E8  li       r5, 0x6000
0x817479EC  mr       r3, r31
0x817479F0  bl       0x81742c30
0x817479F4  lis      r11, -0x7ff9
0x817479F8  ori      r11, r11, 0x274a
0x817479FC  stw      r11, 0x58(r31)
0x81747A00  lwz      r10, 0x1c88(r30)
0x81747A04  addi     r11, r30, 0x1c84
0x81747A08  mr       r3, r29
0x81747A0C  stw      r11, 0(r31)
0x81747A10  mr       r4, r27
0x81747A14  stw      r10, 4(r31)
0x81747A18  stw      r31, 0(r10)
0x81747A1C  stw      r31, 0x1c88(r30)
0x81747A20  lwz      r11, 0x1c94(r30)
0x81747A24  addi     r11, r11, 1
0x81747A28  stw      r11, 0x1c94(r30)
0x81747A2C  lwz      r31, 0xc(r31)
0x81747A30  bl       0x81763410
0x81747A34  mr       r3, r31
0x81747A38  b        0x81747a54
0x81747A3C  mr       r3, r29
0x81747A40  mr       r4, r27
0x81747A44  bl       0x81763410
0x81747A48  li       r3, 0x2747
0x81747A4C  bl       0x81722020
0x81747A50  li       r3, -1
0x81747A54  addi     r1, r1, 0x90
0x81747A58  b        0x8172d410
~~~

### 0x81747A60 (size 644)
- 0x81747A88 computes 0x81AC7C00

~~~asm
0x81747A60  mflr     r12
0x81747A64  bl       0x8172d3b8
0x81747A68  stwu     r1, -0xa0(r1)
0x81747A6C  lwz      r11, 0(r3)
0x81747A70  mr       r30, r3
0x81747A74  mr       r25, r4
0x81747A78  mr       r28, r6
0x81747A7C  rlwinm.  r11, r11, 0, 5, 5
0x81747A80  beq      0x81747cdc
0x81747A84  lis      r11, -0x7e54
0x81747A88  addi     r26, r11, 0x7c00
0x81747A8C  mr       r3, r26
0x81747A90  bl       0x81763388
0x81747A94  lwz      r31, 0x1c84(r30)
0x81747A98  addi     r29, r30, 0x1c84
0x81747A9C  addi     r11, r1, 0x50
0x81747AA0  addi     r10, r1, 0x50
0x81747AA4  li       r27, -1
0x81747AA8  stw      r11, 0x50(r1)
0x81747AAC  stw      r10, 0x54(r1)
0x81747AB0  mr       r24, r3
0x81747AB4  cmplw    cr6, r31, r29
0x81747AB8  beq      cr6, 0x81747b84
0x81747ABC  lwz      r11, 8(r31)
0x81747AC0  cmpw     cr6, r11, r25
0x81747AC4  bne      cr6, 0x81747b30
0x81747AC8  lwz      r11, 0xc(r31)
0x81747ACC  cmpwi    cr6, r11, -1
0x81747AD0  lwz      r11, 0x2c(r31)
0x81747AD4  rlwinm.  r11, r11, 0, 0x16, 0x16
0x81747AD8  beq      cr6, 0x81747afc
0x81747ADC  beq      0x81747af4
0x81747AE0  addi     r6, r1, 0x50
0x81747AE4  li       r5, 3
0x81747AE8  mr       r4, r31
0x81747AEC  mr       r3, r30
0x81747AF0  bl       0x817472a8
0x81747AF4  stw      r27, 0xc(r31)
0x81747AF8  b        0x81747b00
0x81747AFC  bne      0x81747b30
0x81747B00  lis      r4, -0x401
0x81747B04  li       r5, 0
0x81747B08  ori      r4, r4, 0xffff
0x81747B0C  mr       r3, r31
0x81747B10  bl       0x81742c30
0x81747B14  mr       r6, r28
0x81747B18  li       r5, 1
0x81747B1C  mr       r4, r31
0x81747B20  mr       r3, r30
0x81747B24  bl       0x81746ac0
0x81747B28  lwz      r31, 0(r29)
0x81747B2C  b        0x81747b34
0x81747B30  lwz      r31, 0(r31)
0x81747B34  cmplw    cr6, r31, r29
0x81747B38  bne      cr6, 0x81747abc
0x81747B3C  lwz      r11, 0x50(r1)
0x81747B40  addi     r10, r1, 0x50
0x81747B44  cmplw    cr6, r11, r10
0x81747B48  lwz      r10, 0x54(r1)
0x81747B4C  beq      cr6, 0x81747b84
0x81747B50  mr       r9, r10
0x81747B54  stw      r11, 0(r10)
0x81747B58  stw      r10, 4(r11)
0x81747B5C  addi     r11, r1, 0x50
0x81747B60  lwz      r8, 0(r10)
0x81747B64  addi     r10, r1, 0x50
0x81747B68  lwz      r7, 0x1c88(r30)
0x81747B6C  stw      r8, 0(r7)
0x81747B70  stw      r7, 4(r8)
0x81747B74  stw      r29, 0(r9)
0x81747B78  stw      r11, 0x50(r1)
0x81747B7C  stw      r10, 0x54(r1)
0x81747B80  stw      r9, 0x1c88(r30)
0x81747B84  lwz      r31, 0x1c8c(r30)
0x81747B88  addi     r29, r30, 0x1c8c
0x81747B8C  cmplw    cr6, r31, r29
0x81747B90  beq      cr6, 0x81747c1c
0x81747B94  lwz      r11, 8(r31)
0x81747B98  cmpw     cr6, r11, r25
0x81747B9C  bne      cr6, 0x81747c08
0x81747BA0  lwz      r11, 0xc(r31)
0x81747BA4  cmpwi    cr6, r11, -1
0x81747BA8  lwz      r11, 0x2c(r31)
0x81747BAC  rlwinm.  r11, r11, 0, 0x16, 0x16
0x81747BB0  beq      cr6, 0x81747bd4
0x81747BB4  beq      0x81747bcc
0x81747BB8  addi     r6, r1, 0x50
0x81747BBC  li       r5, 3
0x81747BC0  mr       r4, r31
0x81747BC4  mr       r3, r30
0x81747BC8  bl       0x817472a8
0x81747BCC  stw      r27, 0xc(r31)
0x81747BD0  b        0x81747bd8
0x81747BD4  bne      0x81747c08
0x81747BD8  lis      r4, -0x401
0x81747BDC  li       r5, 0
0x81747BE0  ori      r4, r4, 0xffff
0x81747BE4  mr       r3, r31
0x81747BE8  bl       0x81742c30
0x81747BEC  mr       r6, r28
0x81747BF0  li       r5, 1
0x81747BF4  mr       r4, r31
0x81747BF8  mr       r3, r30
0x81747BFC  bl       0x81746ac0
0x81747C00  lwz      r31, 0(r29)
0x81747C04  b        0x81747c0c
0x81747C08  lwz      r31, 0(r31)
0x81747C0C  cmplw    cr6, r31, r29
0x81747C10  bne      cr6, 0x81747b94
0x81747C14  lwz      r10, 0x54(r1)
0x81747C18  lwz      r11, 0x50(r1)
0x81747C1C  addi     r9, r1, 0x50
0x81747C20  cmplw    cr6, r11, r9
0x81747C24  beq      cr6, 0x81747c4c
0x81747C28  stw      r11, 0(r10)
0x81747C2C  mr       r9, r10
0x81747C30  stw      r10, 4(r11)
0x81747C34  lwz      r11, 0x1c90(r30)
0x81747C38  lwz      r10, 0(r10)
0x81747C3C  stw      r10, 0(r11)
0x81747C40  stw      r11, 4(r10)
0x81747C44  stw      r29, 0(r9)
0x81747C48  stw      r9, 0x1c90(r30)
0x81747C4C  addi     r11, r25, 0x6d
0x81747C50  slwi     r11, r11, 6
0x81747C54  add      r31, r11, r30
0x81747C58  addi     r29, r31, 0x18
0x81747C5C  lwz      r30, 0x18(r31)
0x81747C60  b        0x81747c84
0x81747C64  mr       r11, r30
0x81747C68  lwz      r30, 0(r30)
0x81747C6C  mr       r3, r11
0x81747C70  lwz      r10, 0(r11)
0x81747C74  lwz      r9, 4(r11)
0x81747C78  stw      r10, 0(r9)
0x81747C7C  stw      r9, 4(r10)
0x81747C80  bl       0x81a72734
0x81747C84  cmplw    cr6, r30, r29
0x81747C88  bne      cr6, 0x81747c64
0x81747C8C  li       r28, 0
0x81747C90  lwz      r30, 0x20(r31)
0x81747C94  addi     r29, r31, 0x20
0x81747C98  stw      r28, 8(r31)
0x81747C9C  b        0x81747cc0
0x81747CA0  mr       r11, r30
0x81747CA4  lwz      r30, 0(r30)
0x81747CA8  mr       r3, r11
0x81747CAC  lwz      r10, 0(r11)
0x81747CB0  lwz      r9, 4(r11)
0x81747CB4  stw      r10, 0(r9)
0x81747CB8  stw      r9, 4(r10)
0x81747CBC  bl       0x81a72734
0x81747CC0  cmplw    cr6, r30, r29
0x81747CC4  bne      cr6, 0x81747ca0
0x81747CC8  stw      r28, 0xc(r31)
0x81747CCC  mr       r3, r26
0x81747CD0  stw      r28, 0x14(r31)
0x81747CD4  mr       r4, r24
0x81747CD8  bl       0x81763410
0x81747CDC  addi     r1, r1, 0xa0
0x81747CE0  b        0x8172d408
~~~

### 0x81747CE8 (size 204)
- 0x81747CFC computes 0x81AC7C00

~~~asm
0x81747CE8  mflr     r12
0x81747CEC  bl       0x8172d3c0
0x81747CF0  stwu     r1, -0x90(r1)
0x81747CF4  lis      r11, -0x7e54
0x81747CF8  mr       r31, r3
0x81747CFC  addi     r27, r11, 0x7c00
0x81747D00  mr       r30, r4
0x81747D04  mr       r3, r27
0x81747D08  mr       r29, r5
0x81747D0C  mr       r28, r6
0x81747D10  bl       0x81763388
0x81747D14  lwz      r11, 0(r31)
0x81747D18  mr       r26, r3
0x81747D1C  rlwinm.  r11, r11, 0, 5, 5
0x81747D20  beq      0x81747d6c
0x81747D24  mr       r5, r29
0x81747D28  mr       r4, r30
0x81747D2C  mr       r3, r31
0x81747D30  bl       0x817507c0
0x81747D34  mr       r6, r28
0x81747D38  mr       r5, r29
0x81747D3C  mr       r4, r30
0x81747D40  mr       r3, r31
0x81747D44  bl       0x81747a60
0x81747D48  addi     r11, r30, 0x6d
0x81747D4C  slwi     r11, r11, 6
0x81747D50  add      r28, r11, r31
0x81747D54  lwz      r3, 0x28(r28)
0x81747D58  cmplwi   cr6, r3, 0
0x81747D5C  beq      cr6, 0x81747d6c
0x81747D60  bl       0x81a72734
0x81747D64  li       r11, 0
0x81747D68  stw      r11, 0x28(r28)
0x81747D6C  cmpwi    cr6, r29, 0
0x81747D70  beq      cr6, 0x81747d80
0x81747D74  lis      r4, 0x4000
0x81747D78  mr       r3, r31
0x81747D7C  bl       0x817424b0
0x81747D80  mr       r5, r29
0x81747D84  mr       r4, r30
0x81747D88  mr       r3, r31
0x81747D8C  bl       0x81751588
0x81747D90  mr       r3, r27
0x81747D94  mr       r4, r26
0x81747D98  bl       0x81763410
0x81747D9C  cmpwi    cr6, r29, 0
0x81747DA0  beq      cr6, 0x81747dac
0x81747DA4  mr       r3, r31
0x81747DA8  bl       0x81749b88
0x81747DAC  addi     r1, r1, 0x90
0x81747DB0  b        0x8172d410
~~~

### 0x81747E60 (size 716)
- 0x81748064 computes 0x81AC7C00

~~~asm
0x81747E60  mflr     r12
0x81747E64  bl       0x8172d3bc
0x81747E68  stwu     r1, -0x90(r1)
0x81747E6C  mr       r29, r3
0x81747E70  mr       r30, r4
0x81747E74  bl       0x8174c530
0x81747E78  or.      r31, r3, r3
0x81747E7C  blt      0x81748118
0x81747E80  lwz      r11, 0(r30)
0x81747E84  lis      r5, 0x4e45
0x81747E88  lwz      r10, 8(r30)
0x81747E8C  addi     r11, r11, 0x6d
0x81747E90  ori      r5, r5, 0x544c
0x81747E94  slwi     r11, r11, 6
0x81747E98  lbz      r9, 2(r10)
0x81747E9C  add      r31, r11, r29
0x81747EA0  addi     r11, r31, 0x18
0x81747EA4  addi     r10, r31, 0x20
0x81747EA8  stb      r9, 0x30(r31)
0x81747EAC  lwz      r9, 8(r30)
0x81747EB0  lbz      r9, 3(r9)
0x81747EB4  stb      r9, 0x31(r31)
0x81747EB8  lwz      r9, 8(r30)
0x81747EBC  lbz      r9, 4(r9)
0x81747EC0  stb      r9, 0x32(r31)
0x81747EC4  lwz      r9, 8(r30)
0x81747EC8  lbz      r9, 5(r9)
0x81747ECC  stb      r9, 0x33(r31)
0x81747ED0  lwz      r9, 8(r30)
0x81747ED4  lbz      r9, 0x41(r9)
0x81747ED8  stb      r9, 0x34(r31)
0x81747EDC  lwz      r9, 8(r30)
0x81747EE0  lbz      r9, 0x42(r9)
0x81747EE4  stb      r9, 0x35(r31)
0x81747EE8  lwz      r9, 8(r30)
0x81747EEC  lbz      r9, 0x43(r9)
0x81747EF0  stb      r9, 0x36(r31)
0x81747EF4  lwz      r9, 8(r30)
0x81747EF8  lbz      r9, 0x44(r9)
0x81747EFC  stb      r9, 0x37(r31)
0x81747F00  lwz      r9, 8(r30)
0x81747F04  lbz      r9, 0x45(r9)
0x81747F08  stb      r9, 0x38(r31)
0x81747F0C  lwz      r9, 8(r30)
0x81747F10  lbz      r9, 0x46(r9)
0x81747F14  stb      r9, 0x39(r31)
0x81747F18  lwz      r9, 8(r30)
0x81747F1C  lbz      r9, 0x47(r9)
0x81747F20  stb      r9, 0x3a(r31)
0x81747F24  lwz      r9, 8(r30)
0x81747F28  lbz      r9, 0x48(r9)
0x81747F2C  stb      r9, 0x3b(r31)
0x81747F30  lwz      r9, 8(r30)
0x81747F34  lbz      r9, 0x49(r9)
0x81747F38  stb      r9, 0x3c(r31)
0x81747F3C  lwz      r9, 8(r30)
0x81747F40  lbz      r9, 0x4a(r9)
0x81747F44  stb      r9, 0x3d(r31)
0x81747F48  lwz      r9, 8(r30)
0x81747F4C  lbz      r9, 0x4b(r9)
0x81747F50  stb      r9, 0x3e(r31)
0x81747F54  stw      r11, 0x18(r31)
0x81747F58  stw      r11, 0x1c(r31)
0x81747F5C  stw      r10, 0x20(r31)
0x81747F60  stw      r10, 0x24(r31)
0x81747F64  lwz      r3, 0(r30)
0x81747F68  lbz      r11, 0x31(r31)
0x81747F6C  lbz      r10, 0x30(r31)
0x81747F70  add      r11, r11, r10
0x81747F74  slwi     r4, r11, 2
0x81747F78  bl       0x81742bc8
0x81747F7C  stw      r3, 0x28(r31)
0x81747F80  cmplwi   r3, 0
0x81747F84  bne      0x81747f94
0x81747F88  lis      r31, -0x7ff9
0x81747F8C  ori      r31, r31, 0x2747
0x81747F90  b        0x81748104
0x81747F94  li       r4, 4
0x81747F98  addi     r3, r31, 0x2c
0x81747F9C  bl       0x81a72714
0x81747FA0  lwz      r11, 4(r30)
0x81747FA4  cmpwi    cr6, r11, 0
0x81747FA8  beq      cr6, 0x81747fe0
0x81747FAC  addi     r11, r29, 0x1c84
0x81747FB0  addi     r10, r29, 0x1c8c
0x81747FB4  li       r9, 0x401
0x81747FB8  stw      r11, 0x1c84(r29)
0x81747FBC  stw      r11, 0x1c88(r29)
0x81747FC0  lis      r4, 0x400
0x81747FC4  stw      r10, 0x1c8c(r29)
0x81747FC8  mr       r3, r29
0x81747FCC  stw      r10, 0x1c90(r29)
0x81747FD0  sth      r9, 0x1c80(r29)
0x81747FD4  bl       0x817424b0
0x81747FD8  li       r11, 1
0x81747FDC  stw      r11, 0x1c94(r29)
0x81747FE0  lwz      r11, 8(r30)
0x81747FE4  li       r27, 0
0x81747FE8  li       r26, 0
0x81747FEC  li       r25, 0
0x81747FF0  lbz      r11, 1(r11)
0x81747FF4  rlwinm.  r10, r11, 0, 0x1e, 0x1e
0x81747FF8  beq      0x81748000
0x81747FFC  lbz      r27, 0x30(r31)
0x81748000  rlwinm.  r11, r11, 0, 0x1d, 0x1d
0x81748004  beq      0x8174800c
0x81748008  lbz      r26, 0x31(r31)
0x8174800C  lwz      r11, 0(r30)
0x81748010  cmpwi    cr6, r11, 1
0x81748014  bne      cr6, 0x8174805c
0x81748018  lwz      r11, 0x1c08(r29)
0x8174801C  cmplw    cr6, r11, r27
0x81748020  ble      cr6, 0x81748030
0x81748024  mr       r27, r11
0x81748028  li       r10, 1
0x8174802C  b        0x81748038
0x81748030  addic    r10, r11, -1
0x81748034  subfe    r10, r10, r11
0x81748038  lwz      r11, 0x1c0c(r29)
0x8174803C  cmplw    cr6, r11, r26
0x81748040  ble      cr6, 0x81748050
0x81748044  mr       r26, r11
0x81748048  li       r25, 1
0x8174804C  b        0x8174805c
0x81748050  addic    r9, r11, -1
0x81748054  subfe    r11, r9, r11
0x81748058  or       r25, r11, r10
0x8174805C  lis      r11, -0x7e54
0x81748060  cmplwi   cr6, r27, 0
0x81748064  addi     r31, r11, 0x7c00
0x81748068  beq      cr6, 0x817480b0
0x8174806C  mr       r3, r31
0x81748070  bl       0x81763388
0x81748074  mr       r28, r3
0x81748078  mr       r6, r27
0x8174807C  lwz      r4, 0(r30)
0x81748080  li       r5, 0
0x81748084  mr       r3, r29
0x81748088  bl       0x81742ce8
0x8174808C  cmpwi    r3, 0
0x81748090  mr       r3, r31
0x81748094  mr       r4, r28
0x81748098  bne      0x817480ac
0x8174809C  lis      r31, -0x7ff9
0x817480A0  ori      r31, r31, 0x2747
0x817480A4  bl       0x81763410
0x817480A8  b        0x81748104
0x817480AC  bl       0x81763410
0x817480B0  cmplwi   cr6, r26, 0
0x817480B4  beq      cr6, 0x817480ec
0x817480B8  mr       r3, r31
0x817480BC  bl       0x81763388
0x817480C0  mr       r28, r3
0x817480C4  mr       r6, r26
0x817480C8  lwz      r4, 0(r30)
0x817480CC  li       r5, 1
0x817480D0  mr       r3, r29
0x817480D4  bl       0x81742ce8
0x817480D8  cmpwi    r3, 0
0x817480DC  mr       r3, r31
0x817480E0  mr       r4, r28
0x817480E4  beq      0x8174809c
0x817480E8  bl       0x81763410
0x817480EC  cmpwi    cr6, r25, 0
0x817480F0  beq      cr6, 0x81748120
0x817480F4  mr       r3, r29
0x817480F8  bl       0x817476f0
0x817480FC  or.      r31, r3, r3
0x81748100  bge      0x81748120
0x81748104  li       r6, 1
0x81748108  lwz      r5, 4(r30)
0x8174810C  mr       r3, r29
0x81748110  lwz      r4, 0(r30)
0x81748114  bl       0x81747ce8
0x81748118  mr       r3, r31
0x8174811C  b        0x81748124
0x81748120  li       r3, 0
0x81748124  addi     r1, r1, 0x90
0x81748128  b        0x8172d40c
~~~

### 0x81748718 (size 388)
- 0x8174872C computes 0x81AC7C00

~~~asm
0x81748718  mflr     r12
0x8174871C  bl       0x8172d3c0
0x81748720  stwu     r1, -0x90(r1)
0x81748724  lis      r11, -0x7e54
0x81748728  mr       r29, r3
0x8174872C  addi     r28, r11, 0x7c00
0x81748730  addi     r10, r4, 0x27
0x81748734  mr       r3, r28
0x81748738  mr       r27, r5
0x8174873C  mr       r26, r4
0x81748740  srwi     r31, r10, 5
0x81748744  bl       0x81763388
0x81748748  mr       r4, r3
0x8174874C  cmplwi   cr6, r31, 5
0x81748750  bgt      cr6, 0x81748868
0x81748754  addi     r11, r31, -1
0x81748758  cmplwi   cr6, r11, 5
0x8174875C  bgt      cr6, 0x81748788
0x81748760  addi     r10, r11, 2
0x81748764  slwi     r10, r10, 3
0x81748768  add      r10, r10, r29
0x8174876C  lwz      r9, 0(r10)
0x81748770  cmplw    cr6, r9, r10
0x81748774  bne      cr6, 0x8174879c
0x81748778  addi     r11, r11, 1
0x8174877C  addi     r10, r10, 8
0x81748780  cmplwi   cr6, r11, 5
0x81748784  ble      cr6, 0x8174876c
0x81748788  mr       r3, r28
0x8174878C  bl       0x81763410
0x81748790  li       r3, 0
0x81748794  addi     r1, r1, 0x90
0x81748798  b        0x8172d410
0x8174879C  addi     r11, r11, 2
0x817487A0  slwi     r11, r11, 3
0x817487A4  lwzx     r11, r11, r29
0x817487A8  addi     r10, r11, -8
0x817487AC  lwz      r11, 8(r10)
0x817487B0  addi     r30, r10, 8
0x817487B4  lwz      r9, 0xc(r10)
0x817487B8  stw      r11, 0(r9)
0x817487BC  stw      r9, 4(r11)
0x817487C0  lhz      r11, 4(r10)
0x817487C4  cmplw    cr6, r11, r31
0x817487C8  ble      cr6, 0x81748840
0x817487CC  rlwinm   r9, r31, 5, 0xb, 0x1a
0x817487D0  subf     r8, r31, r11
0x817487D4  add      r11, r9, r10
0x817487D8  clrlwi   r9, r8, 0x10
0x817487DC  clrlwi   r8, r31, 0x10
0x817487E0  li       r7, 0
0x817487E4  sth      r8, 4(r10)
0x817487E8  cmplwi   cr6, r9, 5
0x817487EC  sth      r8, 6(r11)
0x817487F0  sth      r9, 4(r11)
0x817487F4  lhz      r8, 2(r10)
0x817487F8  sth      r8, 2(r11)
0x817487FC  addi     r8, r9, -1
0x81748800  stb      r7, 1(r11)
0x81748804  ble      cr6, 0x8174880c
0x81748808  li       r8, 5
0x8174880C  addi     r8, r8, 2
0x81748810  addi     r7, r11, 8
0x81748814  slwi     r8, r8, 3
0x81748818  add      r8, r8, r29
0x8174881C  lwz      r6, 0(r8)
0x81748820  stw      r8, 0xc(r11)
0x81748824  stw      r6, 8(r11)
0x81748828  stw      r7, 4(r6)
0x8174882C  stw      r7, 0(r8)
0x81748830  lhz      r8, 4(r11)
0x81748834  rotlwi   r8, r8, 5
0x81748838  add      r11, r8, r11
0x8174883C  sth      r9, 6(r11)
0x81748840  slwi     r11, r31, 5
0x81748844  sth      r27, 2(r10)
0x81748848  li       r9, 1
0x8174884C  subf     r11, r26, r11
0x81748850  stb      r9, 1(r10)
0x81748854  mr       r3, r28
0x81748858  stb      r11, 0(r10)
0x8174885C  bl       0x81763410
0x81748860  mr       r3, r30
0x81748864  b        0x81748794
0x81748868  lwz      r11, 0x38(r29)
0x8174886C  addi     r9, r29, 0x38
0x81748870  cmplw    cr6, r11, r9
0x81748874  beq      cr6, 0x81748788
0x81748878  clrlwi   r8, r31, 0x10
0x8174887C  lhz      r7, -4(r11)
0x81748880  addi     r10, r11, -8
0x81748884  cmplw    cr6, r8, r7
0x81748888  ble      cr6, 0x817487ac
0x8174888C  lwz      r11, 0(r11)
0x81748890  cmplw    cr6, r11, r9
0x81748894  bne      cr6, 0x8174887c
0x81748898  b        0x81748788
~~~

### 0x817488F0 (size 272)
- 0x81748904 computes 0x81AC7C00

~~~asm
0x817488F0  mflr     r12
0x817488F4  bl       0x8172d3cc
0x817488F8  stwu     r1, -0x70(r1)
0x817488FC  lis      r11, -0x7e54
0x81748900  mr       r29, r3
0x81748904  addi     r30, r11, 0x7c00
0x81748908  addi     r31, r4, -8
0x8174890C  mr       r3, r30
0x81748910  bl       0x81763388
0x81748914  lhz      r11, 6(r31)
0x81748918  li       r9, 0
0x8174891C  lhz      r10, 4(r31)
0x81748920  rotlwi   r11, r11, 5
0x81748924  stb      r9, 1(r31)
0x81748928  mr       r4, r3
0x8174892C  subf     r11, r11, r31
0x81748930  lbz      r9, 1(r11)
0x81748934  cmplwi   r9, 0
0x81748938  bne      0x81748960
0x8174893C  lwz      r8, 8(r11)
0x81748940  clrlwi   r9, r10, 0x10
0x81748944  lwz      r7, 0xc(r11)
0x81748948  mr       r31, r11
0x8174894C  stw      r8, 0(r7)
0x81748950  stw      r7, 4(r8)
0x81748954  lhz      r8, 4(r11)
0x81748958  add      r9, r8, r9
0x8174895C  sth      r9, 4(r11)
0x81748960  lhz      r11, 4(r31)
0x81748964  rotlwi   r11, r11, 5
0x81748968  add      r11, r11, r31
0x8174896C  lbz      r9, 1(r11)
0x81748970  cmplwi   r9, 0
0x81748974  bne      0x81748998
0x81748978  lwz      r9, 8(r11)
0x8174897C  lwz      r8, 0xc(r11)
0x81748980  stw      r9, 0(r8)
0x81748984  stw      r8, 4(r9)
0x81748988  lhz      r11, 4(r11)
0x8174898C  lhz      r9, 4(r31)
0x81748990  add      r11, r11, r9
0x81748994  sth      r11, 4(r31)
0x81748998  lhz      r11, 4(r31)
0x8174899C  clrlwi   r9, r10, 0x10
0x817489A0  mr       r10, r11
0x817489A4  cmplw    cr6, r11, r9
0x817489A8  beq      cr6, 0x817489b8
0x817489AC  slwi     r10, r10, 5
0x817489B0  add      r10, r10, r31
0x817489B4  sth      r11, 6(r10)
0x817489B8  lhz      r11, 4(r31)
0x817489BC  cmplwi   cr6, r11, 5
0x817489C0  addi     r11, r11, -1
0x817489C4  ble      cr6, 0x817489cc
0x817489C8  li       r11, 5
0x817489CC  addi     r11, r11, 2
0x817489D0  addi     r10, r31, 8
0x817489D4  slwi     r11, r11, 3
0x817489D8  mr       r3, r30
0x817489DC  add      r11, r11, r29
0x817489E0  lwz      r9, 0(r11)
0x817489E4  stw      r11, 0xc(r31)
0x817489E8  stw      r9, 8(r31)
0x817489EC  stw      r10, 4(r9)
0x817489F0  stw      r10, 0(r11)
0x817489F4  bl       0x81763410
0x817489F8  addi     r1, r1, 0x70
0x817489FC  b        0x8172d41c
~~~

### 0x81749040 (size 176)
- 0x81749054 computes 0x81AC7C00

~~~asm
0x81749040  mflr     r12
0x81749044  bl       0x8172d3c4
0x81749048  stwu     r1, -0x80(r1)
0x8174904C  lis      r11, -0x7e54
0x81749050  mr       r31, r3
0x81749054  addi     r28, r11, 0x7c00
0x81749058  mr       r3, r28
0x8174905C  bl       0x81763388
0x81749060  lis      r10, -0x7ea1
0x81749064  lwz      r11, 0x58(r31)
0x81749068  addi     r30, r31, 0x50
0x8174906C  lwz      r4, 0x50(r31)
0x81749070  mr       r27, r3
0x81749074  addi     r29, r11, 1
0x81749078  lwz      r11, 0x46c(r10)
0x8174907C  lwz      r11, 0x10(r11)
0x81749080  stw      r29, 0x58(r31)
0x81749084  stw      r11, 0x5c(r31)
0x81749088  b        0x817490cc
0x8174908C  lwz      r11, 8(r4)
0x81749090  cmplw    cr6, r29, r11
0x81749094  blt      cr6, 0x817490d4
0x81749098  lwz      r11, 0(r4)
0x8174909C  li       r10, 0
0x817490A0  lwz      r9, 4(r4)
0x817490A4  li       r8, -1
0x817490A8  stw      r11, 0(r9)
0x817490AC  stw      r9, 4(r11)
0x817490B0  lwz      r3, 0x10(r4)
0x817490B4  stw      r10, 0(r4)
0x817490B8  stw      r8, 8(r4)
0x817490BC  lwz      r11, 0xc(r4)
0x817490C0  mtctr    r11
0x817490C4  bctrl    
0x817490C8  lwz      r4, 0(r30)
0x817490CC  cmplw    cr6, r4, r30
0x817490D0  bne      cr6, 0x8174908c
0x817490D4  mr       r3, r31
0x817490D8  bl       0x81760838
0x817490DC  mr       r3, r28
0x817490E0  mr       r4, r27
0x817490E4  bl       0x81763410
0x817490E8  addi     r1, r1, 0x80
0x817490EC  b        0x8172d414
~~~

### 0x817490F0 (size 140)
- 0x8174913C computes 0x81AC7C00

~~~asm
0x817490F0  mflr     r12
0x817490F4  bl       0x8172d3c4
0x817490F8  stwu     r1, -0x80(r1)
0x817490FC  lwz      r11, 0(r3)
0x81749100  mr       r31, r3
0x81749104  rlwinm.  r11, r11, 0, 0x17, 0x17
0x81749108  bne      0x81749174
0x8174910C  li       r4, 0x100
0x81749110  bl       0x817424b0
0x81749114  lwz      r11, 0(r31)
0x81749118  rlwinm.  r11, r11, 0, 0x19, 0x19
0x8174911C  beq      0x81749174
0x81749120  lwz      r30, 4(r31)
0x81749124  cmplwi   cr6, r30, 0
0x81749128  beq      cr6, 0x81749164
0x8174912C  li       r11, 0
0x81749130  lis      r10, -0x7e54
0x81749134  stw      r11, 4(r31)
0x81749138  lis      r29, -0x7e54
0x8174913C  addi     r28, r10, 0x7c00
0x81749140  li       r4, 0
0x81749144  mr       r3, r28
0x81749148  lbz      r27, 0x7c18(r29)
0x8174914C  bl       0x81763410
0x81749150  mr       r3, r30
0x81749154  bl       0x81a73434
0x81749158  mr       r3, r28
0x8174915C  bl       0x81763388
0x81749160  stb      r27, 0x7c18(r29)
0x81749164  addi     r3, r31, 0x28
0x81749168  bl       0x81a72be4
0x8174916C  addi     r3, r31, 8
0x81749170  bl       0x81a73424
0x81749174  addi     r1, r1, 0x80
0x81749178  b        0x8172d414
~~~

### 0x81749210 (size 144)
- 0x81749224 computes 0x81AC7C00

~~~asm
0x81749210  mflr     r12
0x81749214  bl       0x8172d3cc
0x81749218  stwu     r1, -0x80(r1)
0x8174921C  lis      r11, -0x7e54
0x81749220  mr       r31, r3
0x81749224  addi     r29, r11, 0x7c00
0x81749228  mr       r30, r4
0x8174922C  mr       r3, r29
0x81749230  bl       0x81763388
0x81749234  lwz      r11, 0xa8(r31)
0x81749238  mr       r4, r3
0x8174923C  cmpwi    cr6, r11, 0
0x81749240  bne      cr6, 0x8174924c
0x81749244  li       r10, 0xff
0x81749248  b        0x81749264
0x8174924C  add      r10, r11, r30
0x81749250  li       r9, 0x1a
0x81749254  addic    r8, r10, -1
0x81749258  srwi     r10, r10, 0x1f
0x8174925C  subfze   r10, r10
0x81749260  and      r10, r10, r9
0x81749264  add      r11, r11, r30
0x81749268  stw      r10, 0x50(r1)
0x8174926C  mr       r3, r29
0x81749270  stw      r11, 0xa8(r31)
0x81749274  bl       0x81763410
0x81749278  lwz      r11, 0x50(r1)
0x8174927C  cmplwi   cr6, r11, 0
0x81749280  beq      cr6, 0x81749298
0x81749284  li       r6, 4
0x81749288  lwz      r3, 4(r31)
0x8174928C  addi     r5, r1, 0x50
0x81749290  li       r4, 0x2731
0x81749294  bl       0x81a733f4
0x81749298  addi     r1, r1, 0x80
0x8174929C  b        0x8172d41c
~~~

### 0x81749390 (size 148)
- 0x817493D0 computes 0x81AC7C00

~~~asm
0x81749390  mflr     r12
0x81749394  bl       0x8172d3c4
0x81749398  stwu     r1, -0x80(r1)
0x8174939C  lwz      r11, 0xa4(r3)
0x817493A0  lis      r28, -0x7e54
0x817493A4  mr       r30, r3
0x817493A8  addi     r11, r11, 1
0x817493AC  mr       r31, r4
0x817493B0  stw      r11, 0xa4(r3)
0x817493B4  lbz      r29, 0x7c18(r28)
0x817493B8  mr       r11, r29
0x817493BC  cmplwi   cr6, r29, 2
0x817493C0  bgt      cr6, 0x817493c8
0x817493C4  li       r11, 2
0x817493C8  lis      r10, -0x7e54
0x817493CC  clrlwi   r4, r11, 0x18
0x817493D0  addi     r27, r10, 0x7c00
0x817493D4  mr       r3, r27
0x817493D8  bl       0x81763410
0x817493DC  lwz      r9, 8(r31)
0x817493E0  lhz      r11, 4(r31)
0x817493E4  mr       r7, r31
0x817493E8  rlwinm   r10, r9, 0xf, 0x1c, 0x1c
0x817493EC  lwz      r8, 0(r31)
0x817493F0  rlwinm   r6, r9, 0xf, 0x1c, 0x1c
0x817493F4  lwz      r3, 4(r30)
0x817493F8  add      r10, r11, r10
0x817493FC  subf     r11, r6, r8
0x81749400  addi     r6, r10, 0xe
0x81749404  addi     r5, r11, -0xe
0x81749408  rlwinm   r4, r9, 5, 0x1f, 0x1f
0x8174940C  bl       0x81a73444
0x81749410  mr       r3, r27
0x81749414  bl       0x81763388
0x81749418  stb      r29, 0x7c18(r28)
0x8174941C  addi     r1, r1, 0x80
0x81749420  b        0x8172d414
~~~

### 0x81749428 (size 184)
- 0x8174943C computes 0x81AC7C00

~~~asm
0x81749428  mflr     r12
0x8174942C  bl       0x8172d3b8
0x81749430  stwu     r1, -0xb0(r1)
0x81749434  lis      r11, -0x7e54
0x81749438  mr       r27, r3
0x8174943C  addi     r30, r11, 0x7c00
0x81749440  li       r31, 0
0x81749444  mr       r3, r30
0x81749448  mr       r25, r4
0x8174944C  mr       r24, r5
0x81749450  mr       r29, r7
0x81749454  mr       r28, r31
0x81749458  bl       0x81763388
0x8174945C  mr       r26, r3
0x81749460  cmpwi    cr6, r29, 1
0x81749464  beq      cr6, 0x81749498
0x81749468  cmpwi    cr6, r29, 3
0x8174946C  bne      cr6, 0x81749478
0x81749470  lis      r28, 0x800
0x81749474  b        0x81749498
0x81749478  cmpwi    cr6, r29, 4
0x8174947C  bne      cr6, 0x81749488
0x81749480  lis      r28, 0x200
0x81749484  b        0x81749498
0x81749488  lwz      r11, 0xa8(r27)
0x8174948C  cmpwi    cr6, r11, 0
0x81749490  beq      cr6, 0x817494cc
0x81749494  lis      r28, 0x1000
0x81749498  addis    r11, r24, 1
0x8174949C  stw      r28, 0x58(r1)
0x817494A0  addi     r10, r25, 0xe
0x817494A4  sth      r31, 0x56(r1)
0x817494A8  addi     r11, r11, -0xe
0x817494AC  stw      r31, 0x5c(r1)
0x817494B0  stw      r10, 0x50(r1)
0x817494B4  addi     r4, r1, 0x50
0x817494B8  sth      r11, 0x54(r1)
0x817494BC  mr       r3, r27
0x817494C0  stw      r31, 0x60(r1)
0x817494C4  stw      r31, 0x64(r1)
0x817494C8  bl       0x817617a8
0x817494CC  mr       r4, r26
0x817494D0  mr       r3, r30
0x817494D4  bl       0x81763410
0x817494D8  addi     r1, r1, 0xb0
0x817494DC  b        0x8172d408
~~~

### 0x817494E0 (size 100)
- 0x817494F4 computes 0x81AC7C00

~~~asm
0x817494E0  mflr     r12
0x817494E4  bl       0x8172d3c8
0x817494E8  stwu     r1, -0x80(r1)
0x817494EC  lis      r11, -0x7e54
0x817494F0  mr       r31, r3
0x817494F4  addi     r29, r11, 0x7c00
0x817494F8  mr       r30, r4
0x817494FC  mr       r3, r29
0x81749500  bl       0x81763388
0x81749504  lwz      r11, 0x14(r30)
0x81749508  mr       r4, r30
0x8174950C  mr       r28, r3
0x81749510  lwz      r3, 0x10(r30)
0x81749514  mtctr    r11
0x81749518  bctrl    
0x8174951C  lwz      r11, 0xa4(r31)
0x81749520  mr       r3, r31
0x81749524  addi     r11, r11, -1
0x81749528  stw      r11, 0xa4(r31)
0x8174952C  bl       0x81760950
0x81749530  mr       r3, r29
0x81749534  mr       r4, r28
0x81749538  bl       0x81763410
0x8174953C  addi     r1, r1, 0x80
0x81749540  b        0x8172d418
~~~

### 0x81749548 (size 64)
- 0x8174955C computes 0x81AC7C00

~~~asm
0x81749548  mflr     r12
0x8174954C  bl       0x8172d3cc
0x81749550  stwu     r1, -0x70(r1)
0x81749554  lis      r11, -0x7e54
0x81749558  mr       r31, r3
0x8174955C  addi     r30, r11, 0x7c00
0x81749560  mr       r3, r30
0x81749564  bl       0x81763388
0x81749568  mr       r29, r3
0x8174956C  mr       r3, r31
0x81749570  bl       0x81760948
0x81749574  mr       r3, r30
0x81749578  mr       r4, r29
0x8174957C  bl       0x81763410
0x81749580  addi     r1, r1, 0x70
0x81749584  b        0x8172d41c
~~~

### 0x81749ED8 (size 328)
- 0x81749F18 computes 0x81AC7C00

~~~asm
0x81749ED8  mflr     r12
0x81749EDC  bl       0x8172d3c0
0x81749EE0  stwu     r1, -0x90(r1)
0x81749EE4  lwz      r28, 0(r5)
0x81749EE8  mr       r29, r3
0x81749EEC  mr       r31, r4
0x81749EF0  mr       r26, r5
0x81749EF4  li       r30, 0
0x81749EF8  cmplwi   cr6, r28, 0x18
0x81749EFC  blt      cr6, 0x81749f14
0x81749F00  lwz      r30, 8(r4)
0x81749F04  mr       r5, r28
0x81749F08  li       r4, 0
0x81749F0C  mr       r3, r31
0x81749F10  bl       0x8172d4f0
0x81749F14  lis      r11, -0x7e54
0x81749F18  addi     r27, r11, 0x7c00
0x81749F1C  mr       r3, r27
0x81749F20  bl       0x81763388
0x81749F24  mr       r6, r3
0x81749F28  cmplwi   cr6, r30, 0
0x81749F2C  beq      cr6, 0x81749f98
0x81749F30  mr       r4, r30
0x81749F34  mr       r3, r29
0x81749F38  bl       0x81749cb8
0x81749F3C  cmplwi   r3, 0
0x81749F40  bne      0x81749f4c
0x81749F44  li       r30, 0x2743
0x81749F48  b        0x81749f90
0x81749F4C  cmplwi   cr6, r28, 0x18
0x81749F50  blt      cr6, 0x81749f8c
0x81749F54  lhz      r11, 0xc(r3)
0x81749F58  li       r30, 0
0x81749F5C  stw      r11, 0(r31)
0x81749F60  lhz      r11, 0xe(r3)
0x81749F64  stw      r11, 4(r31)
0x81749F68  lwz      r11, 0x10(r3)
0x81749F6C  stw      r11, 8(r31)
0x81749F70  lwz      r11, 0x14(r3)
0x81749F74  stw      r11, 0xc(r31)
0x81749F78  lwz      r11, 0x18(r3)
0x81749F7C  stw      r11, 0x10(r31)
0x81749F80  lwz      r11, 0xc4(r29)
0x81749F84  stw      r11, 0x14(r31)
0x81749F88  b        0x81749f90
0x81749F8C  li       r30, 0x2738
0x81749F90  li       r8, 0x18
0x81749F94  b        0x8174a004
0x81749F98  lwz      r11, 0x1238(r29)
0x81749F9C  addi     r9, r29, 0x1238
0x81749FA0  li       r8, 0
0x81749FA4  li       r30, 0
0x81749FA8  cmplw    cr6, r11, r9
0x81749FAC  beq      cr6, 0x8174a004
0x81749FB0  addi     r10, r31, -4
0x81749FB4  addi     r8, r8, 0x18
0x81749FB8  cmplw    cr6, r8, r28
0x81749FBC  bgt      cr6, 0x81749ff4
0x81749FC0  lhz      r7, 0xc(r11)
0x81749FC4  stw      r7, 4(r10)
0x81749FC8  lhz      r7, 0xe(r11)
0x81749FCC  stw      r7, 8(r10)
0x81749FD0  lwz      r7, 0x10(r11)
0x81749FD4  stw      r7, 0xc(r10)
0x81749FD8  lwz      r7, 0x14(r11)
0x81749FDC  stw      r7, 0x10(r10)
0x81749FE0  lwz      r7, 0x18(r11)
0x81749FE4  stw      r7, 0x14(r10)
0x81749FE8  lwz      r7, 0xc4(r29)
0x81749FEC  stwu     r7, 0x18(r10)
0x81749FF0  b        0x81749ff8
0x81749FF4  li       r30, 0x2738
0x81749FF8  lwz      r11, 0(r11)
0x81749FFC  cmplw    cr6, r11, r9
0x8174A000  bne      cr6, 0x81749fb4
0x8174A004  stw      r8, 0(r26)
0x8174A008  mr       r3, r27
0x8174A00C  mr       r4, r6
0x8174A010  bl       0x81763410
0x8174A014  mr       r3, r30
0x8174A018  addi     r1, r1, 0x90
0x8174A01C  b        0x8172d410
~~~

### 0x8174AC90 (size 376)
- 0x8174ACA4 computes 0x81AC7C00

~~~asm
0x8174AC90  mflr     r12
0x8174AC94  bl       0x8172d3c4
0x8174AC98  stwu     r1, -0x80(r1)
0x8174AC9C  lis      r11, -0x7e54
0x8174ACA0  mr       r31, r3
0x8174ACA4  addi     r28, r11, 0x7c00
0x8174ACA8  mr       r30, r4
0x8174ACAC  mr       r3, r28
0x8174ACB0  bl       0x81763388
0x8174ACB4  mr       r27, r3
0x8174ACB8  li       r5, 0x24
0x8174ACBC  li       r4, 0
0x8174ACC0  mr       r3, r30
0x8174ACC4  bl       0x8172d4f0
0x8174ACC8  lwz      r11, 0xc4(r31)
0x8174ACCC  addi     r3, r30, 0xa
0x8174ACD0  addi     r4, r31, 0xcc
0x8174ACD4  li       r5, 6
0x8174ACD8  stw      r11, 0(r30)
0x8174ACDC  bl       0x8172d590
0x8174ACE0  li       r11, 1
0x8174ACE4  li       r29, 0
0x8174ACE8  stb      r11, 0x20(r30)
0x8174ACEC  lwz      r11, 0x1230(r31)
0x8174ACF0  clrlwi.  r11, r11, 0x1f
0x8174ACF4  beq      0x8174adf0
0x8174ACF8  lbz      r11, 0x9a0(r31)
0x8174ACFC  cmplwi   cr6, r11, 5
0x8174AD00  bne      cr6, 0x8174ad0c
0x8174AD04  li       r29, 4
0x8174AD08  b        0x8174ad40
0x8174AD0C  cmplwi   cr6, r11, 0xc
0x8174AD10  beq      cr6, 0x8174ad3c
0x8174AD14  cmplwi   cr6, r11, 0xd
0x8174AD18  beq      cr6, 0x8174ad3c
0x8174AD1C  cmplwi   cr6, r11, 0xe
0x8174AD20  beq      cr6, 0x8174ad3c
0x8174AD24  cmplwi   cr6, r11, 0x16
0x8174AD28  bne      cr6, 0x8174ad34
0x8174AD2C  li       r29, 0x30
0x8174AD30  b        0x8174ad40
0x8174AD34  li       r29, 2
0x8174AD38  b        0x8174ad40
0x8174AD3C  li       r29, 8
0x8174AD40  lwz      r11, 0x9a8(r31)
0x8174AD44  cmplwi   cr6, r11, 0
0x8174AD48  beq      cr6, 0x8174ad50
0x8174AD4C  ori      r29, r29, 0x20
0x8174AD50  lwz      r11, 0x9b8(r31)
0x8174AD54  cmplwi   cr6, r11, 0
0x8174AD58  beq      cr6, 0x8174ad60
0x8174AD5C  ori      r29, r29, 0x40
0x8174AD60  lwz      r11, 0x1560(r31)
0x8174AD64  cmplwi   cr6, r11, 6
0x8174AD68  blt      cr6, 0x8174ade0
0x8174AD6C  lwz      r11, 0x1564(r31)
0x8174AD70  cmplwi   cr6, r11, 0
0x8174AD74  beq      cr6, 0x8174ade0
0x8174AD78  lwz      r11, 0xe0(r11)
0x8174AD7C  stw      r11, 4(r30)
0x8174AD80  lhz      r10, 0x9f6(r31)
0x8174AD84  cmplwi   r10, 0
0x8174AD88  beq      0x8174adbc
0x8174AD8C  lhz      r11, 0x9a4(r31)
0x8174AD90  rlwinm.  r11, r11, 0, 0x17, 0x17
0x8174AD94  beq      0x8174adbc
0x8174AD98  lwz      r11, 0x9f8(r31)
0x8174AD9C  cmplwi   cr6, r11, 0
0x8174ADA0  beq      cr6, 0x8174adb4
0x8174ADA4  lwz      r9, 0x1564(r31)
0x8174ADA8  lwz      r9, 0xe0(r9)
0x8174ADAC  cmplw    cr6, r11, r9
0x8174ADB0  bne      cr6, 0x8174adbc
0x8174ADB4  sth      r10, 8(r30)
0x8174ADB8  b        0x8174adc8
0x8174ADBC  lwz      r11, 0x1564(r31)
0x8174ADC0  lhz      r11, 0xe4(r11)
0x8174ADC4  sth      r11, 8(r30)
0x8174ADC8  lwz      r11, 0x1564(r31)
0x8174ADCC  addi     r3, r30, 0x10
0x8174ADD0  li       r5, 0x14
0x8174ADD4  addi     r4, r11, 0xcc
0x8174ADD8  bl       0x8172d590
0x8174ADDC  ori      r29, r29, 0x80
0x8174ADE0  lwz      r11, 0x1230(r31)
0x8174ADE4  rlwinm.  r11, r11, 0, 0, 0
0x8174ADE8  beq      0x8174adf0
0x8174ADEC  ori      r29, r29, 0x8000
0x8174ADF0  mr       r3, r28
0x8174ADF4  mr       r4, r27
0x8174ADF8  bl       0x81763410
0x8174ADFC  mr       r3, r29
0x8174AE00  addi     r1, r1, 0x80
0x8174AE04  b        0x8172d414
~~~

### 0x8174AE08 (size 112)
- 0x8174AE24 computes 0x81AC7C00

~~~asm
0x8174AE08  mflr     r12
0x8174AE0C  stw      r12, -8(r1)
0x8174AE10  std      r30, -0x18(r1)
0x8174AE14  std      r31, -0x10(r1)
0x8174AE18  stwu     r1, -0x70(r1)
0x8174AE1C  lis      r11, -0x7e54
0x8174AE20  mr       r31, r3
0x8174AE24  addi     r30, r11, 0x7c00
0x8174AE28  mr       r3, r30
0x8174AE2C  bl       0x81763388
0x8174AE30  lwz      r11, 0x1560(r31)
0x8174AE34  mr       r4, r3
0x8174AE38  cmplwi   cr6, r11, 6
0x8174AE3C  blt      cr6, 0x8174ae50
0x8174AE40  lwz      r11, 0x1564(r31)
0x8174AE44  li       r31, 1
0x8174AE48  cmplwi   cr6, r11, 0
0x8174AE4C  bne      cr6, 0x8174ae54
0x8174AE50  li       r31, 0
0x8174AE54  mr       r3, r30
0x8174AE58  bl       0x81763410
0x8174AE5C  mr       r3, r31
0x8174AE60  addi     r1, r1, 0x70
0x8174AE64  lwz      r12, -8(r1)
0x8174AE68  mtlr     r12
0x8174AE6C  ld       r30, -0x18(r1)
0x8174AE70  ld       r31, -0x10(r1)
0x8174AE74  blr      
~~~

### 0x8174AF90 (size 88)
- 0x8174AFA4 computes 0x81AC7C00

~~~asm
0x8174AF90  mflr     r12
0x8174AF94  bl       0x8172d3cc
0x8174AF98  stwu     r1, -0x70(r1)
0x8174AF9C  lis      r11, -0x7e54
0x8174AFA0  mr       r30, r3
0x8174AFA4  addi     r29, r11, 0x7c00
0x8174AFA8  mr       r31, r4
0x8174AFAC  mr       r3, r29
0x8174AFB0  bl       0x81763388
0x8174AFB4  mr       r4, r3
0x8174AFB8  cmplwi   cr6, r31, 4
0x8174AFBC  bge      cr6, 0x8174afe0
0x8174AFC0  mulli    r11, r31, 0x168
0x8174AFC4  add      r11, r11, r30
0x8174AFC8  lwz      r31, 0x1574(r11)
0x8174AFCC  mr       r3, r29
0x8174AFD0  bl       0x81763410
0x8174AFD4  mr       r3, r31
0x8174AFD8  addi     r1, r1, 0x70
0x8174AFDC  b        0x8172d41c
0x8174AFE0  li       r31, 0
0x8174AFE4  b        0x8174afcc
~~~

### 0x8174AFE8 (size 280)
- 0x8174AFFC computes 0x81AC7C00

~~~asm
0x8174AFE8  mflr     r12
0x8174AFEC  bl       0x8172d3c0
0x8174AFF0  stwu     r1, -0x90(r1)
0x8174AFF4  lis      r11, -0x7e54
0x8174AFF8  mr       r28, r3
0x8174AFFC  addi     r27, r11, 0x7c00
0x8174B000  mr       r29, r4
0x8174B004  mr       r3, r27
0x8174B008  mr       r30, r5
0x8174B00C  mr       r31, r6
0x8174B010  bl       0x81763388
0x8174B014  mr       r26, r3
0x8174B018  cmplwi   cr6, r29, 4
0x8174B01C  bge      cr6, 0x8174b0f8
0x8174B020  mulli    r11, r29, 0x168
0x8174B024  add      r11, r11, r28
0x8174B028  mr       r29, r31
0x8174B02C  addi     r28, r11, 0x1568
0x8174B030  cmplwi   cr6, r31, 0
0x8174B034  beq      cr6, 0x8174b0dc
0x8174B038  lwz      r11, 0(r30)
0x8174B03C  rlwinm   r10, r11, 0x1e, 0x1b, 0x1f
0x8174B040  clrlwi   r9, r11, 0x1e
0x8174B044  addi     r8, r10, 2
0x8174B048  addi     r31, r9, 1
0x8174B04C  slwi     r9, r8, 2
0x8174B050  cmplw    cr6, r31, r29
0x8174B054  add      r4, r9, r28
0x8174B058  bgt      cr6, 0x8174b0dc
0x8174B05C  add      r9, r31, r10
0x8174B060  cmplwi   cr6, r9, 0xf
0x8174B064  bgt      cr6, 0x8174b0dc
0x8174B068  lwz      r9, 0(r4)
0x8174B06C  rlwinm.  r8, r9, 0, 0, 0x17
0x8174B070  beq      0x8174b090
0x8174B074  rlwinm   r7, r9, 0x1e, 0x1b, 0x1f
0x8174B078  cmplw    cr6, r7, r10
0x8174B07C  bne      cr6, 0x8174b0dc
0x8174B080  clrlwi   r10, r9, 0x1e
0x8174B084  addi     r9, r31, -1
0x8174B088  cmplw    cr6, r10, r9
0x8174B08C  bne      cr6, 0x8174b0dc
0x8174B090  cmplwi   cr6, r8, 0
0x8174B094  beq      cr6, 0x8174b0a8
0x8174B098  slwi     r5, r31, 2
0x8174B09C  mr       r3, r30
0x8174B0A0  bl       0x8172d590
0x8174B0A4  b        0x8174b0cc
0x8174B0A8  clrlwi   r11, r11, 0x19
0x8174B0AC  cmplwi   cr6, r31, 1
0x8174B0B0  stw      r11, 0(r30)
0x8174B0B4  ble      cr6, 0x8174b0cc
0x8174B0B8  addi     r11, r31, -1
0x8174B0BC  li       r4, 0
0x8174B0C0  slwi     r5, r11, 2
0x8174B0C4  addi     r3, r30, 4
0x8174B0C8  bl       0x8172d4f0
0x8174B0CC  slwi     r11, r31, 2
0x8174B0D0  subf.    r29, r31, r29
0x8174B0D4  add      r30, r11, r30
0x8174B0D8  bne      0x8174b038
0x8174B0DC  li       r31, 1
0x8174B0E0  mr       r3, r27
0x8174B0E4  mr       r4, r26
0x8174B0E8  bl       0x81763410
0x8174B0EC  mr       r3, r31
0x8174B0F0  addi     r1, r1, 0x90
0x8174B0F4  b        0x8172d410
0x8174B0F8  li       r31, 0
0x8174B0FC  b        0x8174b0e0
~~~

### 0x8174B100 (size 280)
- 0x8174B114 computes 0x81AC7C00

~~~asm
0x8174B100  mflr     r12
0x8174B104  bl       0x8172d3c0
0x8174B108  stwu     r1, -0x90(r1)
0x8174B10C  lis      r11, -0x7e54
0x8174B110  mr       r28, r3
0x8174B114  addi     r27, r11, 0x7c00
0x8174B118  mr       r29, r4
0x8174B11C  mr       r3, r27
0x8174B120  mr       r30, r5
0x8174B124  mr       r31, r6
0x8174B128  bl       0x81763388
0x8174B12C  mr       r26, r3
0x8174B130  cmplwi   cr6, r29, 4
0x8174B134  bge      cr6, 0x8174b210
0x8174B138  mulli    r11, r29, 0x168
0x8174B13C  add      r11, r11, r28
0x8174B140  mr       r29, r31
0x8174B144  addi     r28, r11, 0x1568
0x8174B148  li       r8, 0
0x8174B14C  cmplwi   cr6, r31, 0
0x8174B150  beq      cr6, 0x8174b1f4
0x8174B154  lwz      r9, 0(r30)
0x8174B158  rlwinm   r11, r9, 0x1e, 0x1b, 0x1f
0x8174B15C  clrlwi   r10, r9, 0x1e
0x8174B160  addi     r7, r11, 2
0x8174B164  addi     r31, r10, 1
0x8174B168  slwi     r10, r7, 2
0x8174B16C  rlwinm   r9, r9, 0, 0, 0x17
0x8174B170  add      r3, r10, r28
0x8174B174  cmplw    cr6, r31, r29
0x8174B178  bgt      cr6, 0x8174b1c0
0x8174B17C  cmplwi   cr6, r9, 0
0x8174B180  beq      cr6, 0x8174b1b0
0x8174B184  add      r11, r31, r11
0x8174B188  cmplwi   cr6, r11, 0xf
0x8174B18C  bgt      cr6, 0x8174b1b0
0x8174B190  lwz      r11, 0(r3)
0x8174B194  rlwinm   r11, r11, 0, 0, 0x17
0x8174B198  cmplw    cr6, r9, r11
0x8174B19C  ble      cr6, 0x8174b1b0
0x8174B1A0  slwi     r5, r31, 2
0x8174B1A4  mr       r4, r30
0x8174B1A8  bl       0x8172d590
0x8174B1AC  li       r8, 1
0x8174B1B0  slwi     r11, r31, 2
0x8174B1B4  subf.    r29, r31, r29
0x8174B1B8  add      r30, r11, r30
0x8174B1BC  bne      0x8174b154
0x8174B1C0  cmpwi    cr6, r8, 0
0x8174B1C4  beq      cr6, 0x8174b1f4
0x8174B1C8  addi     r31, r28, 0x4c
0x8174B1CC  li       r30, 3
0x8174B1D0  lwz      r3, 0(r31)
0x8174B1D4  cmplwi   cr6, r3, 0
0x8174B1D8  beq      cr6, 0x8174b1e8
0x8174B1DC  li       r5, 0
0x8174B1E0  li       r4, 1
0x8174B1E4  bl       0x81a72234
0x8174B1E8  addic.   r30, r30, -1
0x8174B1EC  addi     r31, r31, 4
0x8174B1F0  bne      0x8174b1d0
0x8174B1F4  li       r31, 1
0x8174B1F8  mr       r3, r27
0x8174B1FC  mr       r4, r26
0x8174B200  bl       0x81763410
0x8174B204  mr       r3, r31
0x8174B208  addi     r1, r1, 0x90
0x8174B20C  b        0x8172d410
0x8174B210  li       r31, 0
0x8174B214  b        0x8174b1f8
~~~

### 0x8174B218 (size 208)
- 0x8174B22C computes 0x81AC7C00

~~~asm
0x8174B218  mflr     r12
0x8174B21C  bl       0x8172d3c4
0x8174B220  stwu     r1, -0x90(r1)
0x8174B224  lis      r11, -0x7e54
0x8174B228  mr       r29, r3
0x8174B22C  addi     r28, r11, 0x7c00
0x8174B230  mr       r31, r4
0x8174B234  mr       r3, r28
0x8174B238  mr       r30, r5
0x8174B23C  bl       0x81763388
0x8174B240  mr       r27, r3
0x8174B244  cmplwi   cr6, r31, 4
0x8174B248  bge      cr6, 0x8174b2b0
0x8174B24C  mulli    r11, r31, 0x168
0x8174B250  add      r11, r11, r29
0x8174B254  cmplwi   cr6, r30, 0
0x8174B258  addi     r29, r11, 0x1568
0x8174B25C  beq      cr6, 0x8174b280
0x8174B260  lis      r11, -0x7ea1
0x8174B264  addi     r5, r1, 0x50
0x8174B268  mr       r3, r30
0x8174B26C  lwz      r4, 0x67c(r11)
0x8174B270  bl       0x81a72644
0x8174B274  lwz      r10, 0x50(r1)
0x8174B278  cmpwi    r3, 0
0x8174B27C  beq      0x8174b284
0x8174B280  li       r10, 0
0x8174B284  li       r31, 0
0x8174B288  addi     r11, r29, 0x4c
0x8174B28C  lwz      r9, 0(r11)
0x8174B290  cmplwi   cr6, r9, 0
0x8174B294  beq      cr6, 0x8174b2c8
0x8174B298  addi     r31, r31, 1
0x8174B29C  addi     r11, r11, 4
0x8174B2A0  cmpwi    cr6, r31, 3
0x8174B2A4  blt      cr6, 0x8174b28c
0x8174B2A8  mr       r3, r10
0x8174B2AC  bl       0x81a72184
0x8174B2B0  mr       r3, r28
0x8174B2B4  mr       r4, r27
0x8174B2B8  bl       0x81763410
0x8174B2BC  li       r3, 0
0x8174B2C0  addi     r1, r1, 0x90
0x8174B2C4  b        0x8172d414
0x8174B2C8  addi     r11, r31, 0x13
0x8174B2CC  mr       r3, r28
0x8174B2D0  slwi     r11, r11, 2
0x8174B2D4  mr       r4, r27
0x8174B2D8  stwx     r10, r11, r29
0x8174B2DC  bl       0x81763410
0x8174B2E0  addi     r3, r31, 1
0x8174B2E4  b        0x8174b2c0
~~~

### 0x8174B2E8 (size 148)
- 0x8174B2FC computes 0x81AC7C00

~~~asm
0x8174B2E8  mflr     r12
0x8174B2EC  bl       0x8172d3c4
0x8174B2F0  stwu     r1, -0x80(r1)
0x8174B2F4  lis      r11, -0x7e54
0x8174B2F8  mr       r29, r3
0x8174B2FC  addi     r28, r11, 0x7c00
0x8174B300  mr       r31, r4
0x8174B304  mr       r3, r28
0x8174B308  mr       r30, r5
0x8174B30C  bl       0x81763388
0x8174B310  mr       r27, r3
0x8174B314  cmplwi   cr6, r31, 4
0x8174B318  bge      cr6, 0x8174b374
0x8174B31C  cmplwi   cr6, r30, 0
0x8174B320  beq      cr6, 0x8174b374
0x8174B324  cmplwi   cr6, r30, 3
0x8174B328  bgt      cr6, 0x8174b374
0x8174B32C  mulli    r11, r31, 0x168
0x8174B330  add      r11, r11, r29
0x8174B334  addi     r10, r30, 0x12
0x8174B338  addi     r31, r11, 0x1568
0x8174B33C  slwi     r30, r10, 2
0x8174B340  lwzx     r3, r30, r31
0x8174B344  cmplwi   cr6, r3, 0
0x8174B348  beq      cr6, 0x8174b374
0x8174B34C  bl       0x81a72184
0x8174B350  li       r11, 0
0x8174B354  li       r29, 1
0x8174B358  stwx     r11, r30, r31
0x8174B35C  mr       r3, r28
0x8174B360  mr       r4, r27
0x8174B364  bl       0x81763410
0x8174B368  mr       r3, r29
0x8174B36C  addi     r1, r1, 0x80
0x8174B370  b        0x8172d414
0x8174B374  li       r29, 0
0x8174B378  b        0x8174b35c
~~~

### 0x8174B380 (size 120)
- 0x8174B394 computes 0x81AC7C00

~~~asm
0x8174B380  mflr     r12
0x8174B384  bl       0x8172d3c4
0x8174B388  stwu     r1, -0x80(r1)
0x8174B38C  lis      r11, -0x7e54
0x8174B390  mr       r31, r3
0x8174B394  addi     r29, r11, 0x7c00
0x8174B398  mr       r30, r4
0x8174B39C  mr       r3, r29
0x8174B3A0  bl       0x81763388
0x8174B3A4  lwz      r4, 0x1b2c(r31)
0x8174B3A8  mr       r27, r3
0x8174B3AC  lwz      r11, 4(r4)
0x8174B3B0  cmplwi   cr6, r11, 0
0x8174B3B4  bne      cr6, 0x8174b3d4
0x8174B3B8  li       r28, 0
0x8174B3BC  mr       r3, r29
0x8174B3C0  mr       r4, r27
0x8174B3C4  bl       0x81763410
0x8174B3C8  mr       r3, r28
0x8174B3CC  addi     r1, r1, 0x80
0x8174B3D0  b        0x8172d414
0x8174B3D4  li       r5, 0x12c
0x8174B3D8  mr       r3, r30
0x8174B3DC  bl       0x8172d590
0x8174B3E0  lwz      r10, 0x1b2c(r31)
0x8174B3E4  li       r11, 8
0x8174B3E8  li       r28, 1
0x8174B3EC  lwbrx    r11, r10, r11
0x8174B3F0  stw      r11, 8(r30)
0x8174B3F4  b        0x8174b3bc
~~~

### 0x8174B3F8 (size 72)
- 0x8174B40C computes 0x81AC7C00

~~~asm
0x8174B3F8  mflr     r12
0x8174B3FC  bl       0x8172d3cc
0x8174B400  stwu     r1, -0x80(r1)
0x8174B404  lis      r11, -0x7e54
0x8174B408  mr       r31, r3
0x8174B40C  addi     r30, r11, 0x7c00
0x8174B410  mr       r3, r30
0x8174B414  bl       0x81763388
0x8174B418  mr       r29, r3
0x8174B41C  addi     r3, r1, 0x50
0x8174B420  bl       0x81a72414
0x8174B424  ld       r11, 0x50(r1)
0x8174B428  mr       r3, r30
0x8174B42C  mr       r4, r29
0x8174B430  std      r11, 0x1540(r31)
0x8174B434  bl       0x81763410
0x8174B438  addi     r1, r1, 0x80
0x8174B43C  b        0x8172d41c
~~~

### 0x8174B440 (size 116)
- 0x8174B454 computes 0x81AC7C00

~~~asm
0x8174B440  mflr     r12
0x8174B444  bl       0x8172d3c8
0x8174B448  stwu     r1, -0x80(r1)
0x8174B44C  lis      r11, -0x7e54
0x8174B450  mr       r28, r3
0x8174B454  addi     r30, r11, 0x7c00
0x8174B458  mr       r31, r4
0x8174B45C  mr       r3, r30
0x8174B460  mr       r29, r5
0x8174B464  bl       0x81763388
0x8174B468  lwz      r11, 0x1564(r28)
0x8174B46C  mr       r4, r3
0x8174B470  cmplwi   cr6, r11, 0
0x8174B474  beq      cr6, 0x8174b484
0x8174B478  lwz      r10, 4(r11)
0x8174B47C  lwz      r11, 0xc8(r11)
0x8174B480  b        0x8174b48c
0x8174B484  li       r10, 0
0x8174B488  li       r11, 0
0x8174B48C  cmplwi   cr6, r31, 0
0x8174B490  beq      cr6, 0x8174b498
0x8174B494  stw      r10, 0(r31)
0x8174B498  cmplwi   cr6, r29, 0
0x8174B49C  beq      cr6, 0x8174b4a4
0x8174B4A0  stw      r11, 0(r29)
0x8174B4A4  mr       r3, r30
0x8174B4A8  bl       0x81763410
0x8174B4AC  addi     r1, r1, 0x80
0x8174B4B0  b        0x8172d418
~~~

### 0x8174B4B8 (size 132)
- 0x8174B4D4 computes 0x81AC7C00

~~~asm
0x8174B4B8  mflr     r12
0x8174B4BC  stw      r12, -8(r1)
0x8174B4C0  std      r30, -0x18(r1)
0x8174B4C4  std      r31, -0x10(r1)
0x8174B4C8  stwu     r1, -0x70(r1)
0x8174B4CC  lis      r11, -0x7e54
0x8174B4D0  mr       r31, r3
0x8174B4D4  addi     r30, r11, 0x7c00
0x8174B4D8  mr       r3, r30
0x8174B4DC  bl       0x81763388
0x8174B4E0  lwz      r11, 0x1564(r31)
0x8174B4E4  mr       r4, r3
0x8174B4E8  cmplwi   cr6, r11, 0
0x8174B4EC  beq      cr6, 0x8174b514
0x8174B4F0  lbz      r10, 2(r11)
0x8174B4F4  cmplwi   cr6, r10, 6
0x8174B4F8  blt      cr6, 0x8174b514
0x8174B4FC  addi     r11, r11, 0x50
0x8174B500  li       r10, 4
0x8174B504  lwbrx    r31, 0, r11
0x8174B508  lwbrx    r11, r10, r11
0x8174B50C  rldimi   r31, r11, 0x20, 0
0x8174B510  b        0x8174b518
0x8174B514  li       r31, 0
0x8174B518  mr       r3, r30
0x8174B51C  bl       0x81763410
0x8174B520  mr       r3, r31
0x8174B524  addi     r1, r1, 0x70
0x8174B528  lwz      r12, -8(r1)
0x8174B52C  mtlr     r12
0x8174B530  ld       r30, -0x18(r1)
0x8174B534  ld       r31, -0x10(r1)
0x8174B538  blr      
~~~

### 0x8174B650 (size 80)
- 0x8174B664 computes 0x81AC7C00

~~~asm
0x8174B650  mflr     r12
0x8174B654  bl       0x8172d3c8
0x8174B658  stwu     r1, -0x80(r1)
0x8174B65C  lis      r11, -0x7e54
0x8174B660  mr       r30, r3
0x8174B664  addi     r31, r11, 0x7c00
0x8174B668  mr       r28, r4
0x8174B66C  mr       r3, r31
0x8174B670  bl       0x81763388
0x8174B674  lwz      r29, 0x1548(r30)
0x8174B678  mr       r4, r3
0x8174B67C  cmpwi    cr6, r28, 0
0x8174B680  beq      cr6, 0x8174b68c
0x8174B684  li       r11, 0
0x8174B688  stw      r11, 0x1548(r30)
0x8174B68C  mr       r3, r31
0x8174B690  bl       0x81763410
0x8174B694  mr       r3, r29
0x8174B698  addi     r1, r1, 0x80
0x8174B69C  b        0x8172d418
~~~

### 0x8174B860 (size 444)
- 0x8174B878 computes 0x81AC7C00

~~~asm
0x8174B860  mflr     r12
0x8174B864  bl       0x8172d3a0
0x8174B868  stwu     r1, -0xd0(r1)
0x8174B86C  lis      r11, -0x7e54
0x8174B870  stw      r4, 0xec(r1)
0x8174B874  lis      r10, -0x4000
0x8174B878  addi     r20, r11, 0x7c00
0x8174B87C  mr       r31, r3
0x8174B880  ori      r19, r10, 0x225
0x8174B884  mr       r3, r20
0x8174B888  mr       r27, r4
0x8174B88C  mr       r21, r5
0x8174B890  mr       r30, r19
0x8174B894  li       r29, 0xc
0x8174B898  bl       0x81763388
0x8174B89C  li       r26, 0
0x8174B8A0  mr       r18, r3
0x8174B8A4  mr       r11, r26
0x8174B8A8  addi     r10, r31, 0x1268
0x8174B8AC  lhz      r9, -4(r10)
0x8174B8B0  li       r28, 1
0x8174B8B4  lbz      r25, 0xef(r1)
0x8174B8B8  li       r22, 0x5e
0x8174B8BC  lbz      r24, 0xee(r1)
0x8174B8C0  cmplwi   r9, 0
0x8174B8C4  lbz      r23, 0xed(r1)
0x8174B8C8  bne      0x8174b8dc
0x8174B8CC  cmplw    cr6, r11, r29
0x8174B8D0  bge      cr6, 0x8174b8e8
0x8174B8D4  mr       r29, r11
0x8174B8D8  b        0x8174b8e8
0x8174B8DC  lwz      r9, 0(r10)
0x8174B8E0  cmplw    cr6, r9, r27
0x8174B8E4  beq      cr6, 0x8174b8fc
0x8174B8E8  addi     r11, r11, 1
0x8174B8EC  addi     r10, r10, 0x38
0x8174B8F0  cmplwi   cr6, r11, 0xc
0x8174B8F4  blt      cr6, 0x8174b8ac
0x8174B8F8  b        0x8174b970
0x8174B8FC  mulli    r11, r11, 0x38
0x8174B900  add      r11, r11, r31
0x8174B904  cmpwi    cr6, r21, 0
0x8174B908  lhz      r10, 0x1264(r11)
0x8174B90C  beq      cr6, 0x8174b920
0x8174B910  addi     r10, r10, 1
0x8174B914  li       r29, 0xc
0x8174B918  sth      r10, 0x1264(r11)
0x8174B91C  b        0x8174b96c
0x8174B920  addis    r10, r10, 1
0x8174B924  addi     r4, r11, 0x1264
0x8174B928  addi     r10, r10, -1
0x8174B92C  clrlwi.  r10, r10, 0x10
0x8174B930  sth      r10, 0x1264(r11)
0x8174B934  bne      0x8174b96c
0x8174B938  mr       r3, r31
0x8174B93C  bl       0x817695e0
0x8174B940  clrlwi   r11, r23, 0x19
0x8174B944  stb      r24, 0x54(r1)
0x8174B948  li       r5, 0
0x8174B94C  stb      r28, 0x50(r1)
0x8174B950  addi     r4, r1, 0x50
0x8174B954  stb      r26, 0x51(r1)
0x8174B958  stb      r22, 0x52(r1)
0x8174B95C  stb      r11, 0x53(r1)
0x8174B960  stb      r25, 0x55(r1)
0x8174B964  lwz      r3, 4(r31)
0x8174B968  bl       0x81a73484
0x8174B96C  mr       r30, r26
0x8174B970  cmpwi    cr6, r21, 0
0x8174B974  beq      cr6, 0x8174b9ec
0x8174B978  cmplwi   cr6, r29, 0xc
0x8174B97C  bge      cr6, 0x8174b9ec
0x8174B980  mulli    r11, r29, 0x38
0x8174B984  add      r11, r11, r31
0x8174B988  mr       r3, r31
0x8174B98C  addi     r29, r11, 0x1264
0x8174B990  mr       r4, r29
0x8174B994  stw      r27, 0x1268(r11)
0x8174B998  sth      r28, 0x1264(r11)
0x8174B99C  bl       0x81769728
0x8174B9A0  or.      r30, r3, r3
0x8174B9A4  blt      0x8174b9e8
0x8174B9A8  clrlwi   r11, r23, 0x19
0x8174B9AC  stb      r24, 0x54(r1)
0x8174B9B0  stb      r25, 0x55(r1)
0x8174B9B4  mr       r5, r21
0x8174B9B8  stb      r28, 0x50(r1)
0x8174B9BC  addi     r4, r1, 0x50
0x8174B9C0  stb      r26, 0x51(r1)
0x8174B9C4  stb      r22, 0x52(r1)
0x8174B9C8  stb      r11, 0x53(r1)
0x8174B9CC  lwz      r3, 4(r31)
0x8174B9D0  bl       0x81a73484
0x8174B9D4  or.      r30, r3, r3
0x8174B9D8  bge      0x8174b9ec
0x8174B9DC  mr       r4, r29
0x8174B9E0  mr       r3, r31
0x8174B9E4  bl       0x817695e0
0x8174B9E8  sth      r26, 0(r29)
0x8174B9EC  cmpw     cr6, r30, r19
0x8174B9F0  bne      cr6, 0x8174ba04
0x8174B9F4  cmpwi    cr6, r21, 0
0x8174B9F8  beq      cr6, 0x8174ba04
0x8174B9FC  lis      r30, -0x7ff9
0x8174BA00  ori      r30, r30, 0x2747
0x8174BA04  mr       r3, r20
0x8174BA08  mr       r4, r18
0x8174BA0C  bl       0x81763410
0x8174BA10  mr       r3, r30
0x8174BA14  addi     r1, r1, 0xd0
0x8174BA18  b        0x8172d3f0
~~~

### 0x8174BA20 (size 260)
- 0x8174BA34 computes 0x81AC7C00

~~~asm
0x8174BA20  mflr     r12
0x8174BA24  bl       0x8172d3c4
0x8174BA28  stwu     r1, -0x90(r1)
0x8174BA2C  lis      r11, -0x7e54
0x8174BA30  mr       r30, r3
0x8174BA34  addi     r28, r11, 0x7c00
0x8174BA38  mr       r29, r4
0x8174BA3C  mr       r3, r28
0x8174BA40  mr       r31, r5
0x8174BA44  bl       0x81763388
0x8174BA48  mr       r27, r3
0x8174BA4C  addi     r5, r1, 0x50
0x8174BA50  mr       r4, r31
0x8174BA54  mr       r3, r30
0x8174BA58  bl       0x8174a098
0x8174BA5C  cmplwi   r3, 0
0x8174BA60  bne      0x8174ba7c
0x8174BA64  mr       r3, r28
0x8174BA68  mr       r4, r27
0x8174BA6C  bl       0x81763410
0x8174BA70  li       r3, 0x2726
0x8174BA74  addi     r1, r1, 0x90
0x8174BA78  b        0x8172d414
0x8174BA7C  lwz      r11, 0x50(r1)
0x8174BA80  cmpw     cr6, r29, r11
0x8174BA84  beq      cr6, 0x8174baa0
0x8174BA88  li       r31, 0x2726
0x8174BA8C  mr       r3, r28
0x8174BA90  mr       r4, r27
0x8174BA94  bl       0x81763410
0x8174BA98  mr       r3, r31
0x8174BA9C  b        0x8174ba74
0x8174BAA0  lwz      r30, 0x1554(r30)
0x8174BAA4  li       r29, 0
0x8174BAA8  b        0x8174babc
0x8174BAAC  lwz      r11, 4(r30)
0x8174BAB0  cmplw    cr6, r11, r3
0x8174BAB4  beq      cr6, 0x8174bac8
0x8174BAB8  lwz      r30, 0(r30)
0x8174BABC  cmplwi   cr6, r30, 0
0x8174BAC0  bne      cr6, 0x8174baac
0x8174BAC4  mr       r30, r29
0x8174BAC8  cmplwi   cr6, r30, 0
0x8174BACC  beq      cr6, 0x8174bb10
0x8174BAD0  lwz      r11, 0xc(r30)
0x8174BAD4  lwz      r10, 0xc(r31)
0x8174BAD8  cmplw    cr6, r11, r10
0x8174BADC  bgt      cr6, 0x8174baf8
0x8174BAE0  slwi     r5, r11, 2
0x8174BAE4  lwz      r3, 0x10(r31)
0x8174BAE8  addi     r4, r30, 0x10
0x8174BAEC  bl       0x8172d590
0x8174BAF0  mr       r11, r29
0x8174BAF4  b        0x8174bafc
0x8174BAF8  li       r11, 0x2747
0x8174BAFC  lwz      r10, 8(r30)
0x8174BB00  stw      r10, 8(r31)
0x8174BB04  lwz      r10, 0xc(r30)
0x8174BB08  stw      r10, 0xc(r31)
0x8174BB0C  b        0x8174bb1c
0x8174BB10  stw      r29, 8(r31)
0x8174BB14  mr       r11, r29
0x8174BB18  stw      r29, 0xc(r31)
0x8174BB1C  mr       r31, r11
0x8174BB20  b        0x8174ba8c
~~~

### 0x8174BB28 (size 752)
- 0x8174BB3C computes 0x81AC7C00

~~~asm
0x8174BB28  mflr     r12
0x8174BB2C  bl       0x8172d3a0
0x8174BB30  stwu     r1, -0xd0(r1)
0x8174BB34  lis      r11, -0x7e54
0x8174BB38  mr       r20, r3
0x8174BB3C  addi     r19, r11, 0x7c00
0x8174BB40  mr       r30, r4
0x8174BB44  mr       r3, r19
0x8174BB48  mr       r31, r5
0x8174BB4C  bl       0x81763388
0x8174BB50  mr       r18, r3
0x8174BB54  addi     r5, r1, 0x50
0x8174BB58  mr       r4, r31
0x8174BB5C  mr       r3, r20
0x8174BB60  bl       0x8174a098
0x8174BB64  or.      r22, r3, r3
0x8174BB68  bne      0x8174bb84
0x8174BB6C  mr       r3, r19
0x8174BB70  mr       r4, r18
0x8174BB74  bl       0x81763410
0x8174BB78  li       r3, 0x2726
0x8174BB7C  addi     r1, r1, 0xd0
0x8174BB80  b        0x8172d3f0
0x8174BB84  lwz      r11, 0x50(r1)
0x8174BB88  cmpw     cr6, r30, r11
0x8174BB8C  bne      cr6, 0x8174bb6c
0x8174BB90  lwz      r11, 0x1554(r20)
0x8174BB94  b        0x8174bba8
0x8174BB98  lwz      r10, 4(r11)
0x8174BB9C  cmplw    cr6, r10, r22
0x8174BBA0  beq      cr6, 0x8174bbc8
0x8174BBA4  lwz      r11, 0(r11)
0x8174BBA8  cmplwi   cr6, r11, 0
0x8174BBAC  bne      cr6, 0x8174bb98
0x8174BBB0  li       r21, 0
0x8174BBB4  cmplwi   cr6, r21, 0
0x8174BBB8  beq      cr6, 0x8174bbd0
0x8174BBBC  lwz      r29, 0xc(r21)
0x8174BBC0  addi     r28, r21, 0x10
0x8174BBC4  b        0x8174bbd8
0x8174BBC8  mr       r21, r11
0x8174BBCC  b        0x8174bbb4
0x8174BBD0  li       r28, 0
0x8174BBD4  li       r29, 0
0x8174BBD8  lwz      r11, 8(r31)
0x8174BBDC  rlwinm.  r10, r11, 0, 0x1c, 0x1c
0x8174BBE0  beq      0x8174bc74
0x8174BBE4  rlwinm.  r11, r11, 0, 0x1b, 0x1b
0x8174BBE8  beq      0x8174bc04
0x8174BBEC  li       r31, 0x2726
0x8174BBF0  mr       r3, r19
0x8174BBF4  mr       r4, r18
0x8174BBF8  bl       0x81763410
0x8174BBFC  mr       r3, r31
0x8174BC00  b        0x8174bb7c
0x8174BC04  lwz      r23, 0xc(r31)
0x8174BC08  li       r27, 0
0x8174BC0C  lwz      r24, 0x10(r31)
0x8174BC10  li       r25, 0
0x8174BC14  slwi     r11, r23, 2
0x8174BC18  add      r26, r23, r29
0x8174BC1C  add      r11, r11, r24
0x8174BC20  mr       r9, r24
0x8174BC24  cmplw    cr6, r24, r11
0x8174BC28  bge      cr6, 0x8174bd00
0x8174BC2C  slwi     r10, r29, 2
0x8174BC30  add      r8, r10, r28
0x8174BC34  mr       r10, r28
0x8174BC38  cmplw    cr6, r28, r8
0x8174BC3C  bge      cr6, 0x8174bc5c
0x8174BC40  lwz      r7, 0(r9)
0x8174BC44  lwz      r6, 0(r10)
0x8174BC48  cmplw    cr6, r6, r7
0x8174BC4C  beq      cr6, 0x8174bc6c
0x8174BC50  addi     r10, r10, 4
0x8174BC54  cmplw    cr6, r10, r8
0x8174BC58  blt      cr6, 0x8174bc44
0x8174BC5C  addi     r9, r9, 4
0x8174BC60  cmplw    cr6, r9, r11
0x8174BC64  blt      cr6, 0x8174bc34
0x8174BC68  b        0x8174bd00
0x8174BC6C  li       r31, 0x2735
0x8174BC70  b        0x8174bbf0
0x8174BC74  rlwinm.  r11, r11, 0, 0x1b, 0x1b
0x8174BC78  beq      0x8174bcec
0x8174BC7C  lwz      r25, 0xc(r31)
0x8174BC80  li       r24, 0
0x8174BC84  lwz      r27, 0x10(r31)
0x8174BC88  li       r23, 0
0x8174BC8C  slwi     r11, r25, 2
0x8174BC90  subf     r26, r25, r29
0x8174BC94  add      r10, r11, r27
0x8174BC98  mr       r9, r27
0x8174BC9C  cmplw    cr6, r27, r10
0x8174BCA0  bge      cr6, 0x8174bd00
0x8174BCA4  slwi     r11, r29, 2
0x8174BCA8  add      r8, r11, r28
0x8174BCAC  mr       r11, r28
0x8174BCB0  cmplw    cr6, r28, r8
0x8174BCB4  bge      cr6, 0x8174bc6c
0x8174BCB8  lwz      r7, 0(r9)
0x8174BCBC  lwz      r6, 0(r11)
0x8174BCC0  cmplw    cr6, r6, r7
0x8174BCC4  beq      cr6, 0x8174bcd4
0x8174BCC8  addi     r11, r11, 4
0x8174BCCC  cmplw    cr6, r11, r8
0x8174BCD0  blt      cr6, 0x8174bcbc
0x8174BCD4  cmplw    cr6, r11, r8
0x8174BCD8  bge      cr6, 0x8174bc6c
0x8174BCDC  addi     r9, r9, 4
0x8174BCE0  cmplw    cr6, r9, r10
0x8174BCE4  blt      cr6, 0x8174bcac
0x8174BCE8  b        0x8174bd00
0x8174BCEC  lwz      r23, 0xc(r31)
0x8174BCF0  mr       r27, r28
0x8174BCF4  lwz      r24, 0x10(r31)
0x8174BCF8  mr       r25, r29
0x8174BCFC  mr       r26, r23
0x8174BD00  addi     r11, r30, -2
0x8174BD04  addi     r10, r26, 4
0x8174BD08  cntlzw   r11, r11
0x8174BD0C  lis      r4, 0x4e45
0x8174BD10  rlwinm   r11, r11, 0x1b, 0x1f, 0x1f
0x8174BD14  ori      r4, r4, 0x544e
0x8174BD18  addi     r5, r11, 1
0x8174BD1C  slwi     r3, r10, 2
0x8174BD20  bl       0x81a72b54
0x8174BD24  or.      r30, r3, r3
0x8174BD28  bne      0x8174bd34
0x8174BD2C  li       r31, 0x2747
0x8174BD30  b        0x8174bbf0
0x8174BD34  slwi     r11, r29, 2
0x8174BD38  stw      r22, 4(r30)
0x8174BD3C  lwz      r10, 8(r31)
0x8174BD40  rlwinm   r10, r10, 0, 0x1d, 0x1a
0x8174BD44  add      r9, r11, r28
0x8174BD48  stw      r10, 8(r30)
0x8174BD4C  stw      r26, 0xc(r30)
0x8174BD50  addi     r3, r30, 0x10
0x8174BD54  mr       r10, r28
0x8174BD58  cmplw    cr6, r28, r9
0x8174BD5C  bge      cr6, 0x8174bdb0
0x8174BD60  slwi     r11, r25, 2
0x8174BD64  add      r8, r11, r27
0x8174BD68  mr       r11, r27
0x8174BD6C  cmplw    cr6, r27, r8
0x8174BD70  bge      cr6, 0x8174bd98
0x8174BD74  lwz      r7, 0(r10)
0x8174BD78  lwz      r6, 0(r11)
0x8174BD7C  cmplw    cr6, r6, r7
0x8174BD80  beq      cr6, 0x8174bd90
0x8174BD84  addi     r11, r11, 4
0x8174BD88  cmplw    cr6, r11, r8
0x8174BD8C  blt      cr6, 0x8174bd78
0x8174BD90  cmplw    cr6, r11, r8
0x8174BD94  blt      cr6, 0x8174bda4
0x8174BD98  lwz      r11, 0(r10)
0x8174BD9C  stw      r11, 0(r3)
0x8174BDA0  addi     r3, r3, 4
0x8174BDA4  addi     r10, r10, 4
0x8174BDA8  cmplw    cr6, r10, r9
0x8174BDAC  blt      cr6, 0x8174bd68
0x8174BDB0  cmplwi   cr6, r23, 0
0x8174BDB4  beq      cr6, 0x8174bdc4
0x8174BDB8  slwi     r5, r23, 2
0x8174BDBC  mr       r4, r24
0x8174BDC0  bl       0x8172d590
0x8174BDC4  cmplwi   cr6, r21, 0
0x8174BDC8  beq      cr6, 0x8174bdf8
0x8174BDCC  lwz      r11, 0x1554(r20)
0x8174BDD0  cmplw    cr6, r11, r21
0x8174BDD4  beq      cr6, 0x8174be0c
0x8174BDD8  mr       r10, r11
0x8174BDDC  lwz      r11, 0(r11)
0x8174BDE0  cmplw    cr6, r11, r21
0x8174BDE4  bne      cr6, 0x8174bdd8
0x8174BDE8  lwz      r11, 0(r21)
0x8174BDEC  stw      r11, 0(r10)
0x8174BDF0  mr       r3, r21
0x8174BDF4  bl       0x81a72734
0x8174BDF8  lwz      r11, 0x1554(r20)
0x8174BDFC  li       r31, 0
0x8174BE00  stw      r11, 0(r30)
0x8174BE04  stw      r30, 0x1554(r20)
0x8174BE08  b        0x8174bbf0
0x8174BE0C  lwz      r11, 0(r21)
0x8174BE10  stw      r11, 0x1554(r20)
0x8174BE14  b        0x8174bdf0
~~~

### 0x8174BE18 (size 252)
- 0x8174BE50 computes 0x81AC7C00

~~~asm
0x8174BE18  mflr     r12
0x8174BE1C  bl       0x8172d3bc
0x8174BE20  stwu     r1, -0x90(r1)
0x8174BE24  mr       r31, r4
0x8174BE28  mr       r27, r3
0x8174BE2C  mr       r28, r5
0x8174BE30  mulli    r5, r5, 0x28
0x8174BE34  li       r4, 0
0x8174BE38  mr       r3, r31
0x8174BE3C  mr       r25, r6
0x8174BE40  li       r26, 0
0x8174BE44  li       r29, 0
0x8174BE48  bl       0x8172d4f0
0x8174BE4C  lis      r11, -0x7e54
0x8174BE50  addi     r30, r11, 0x7c00
0x8174BE54  mr       r3, r30
0x8174BE58  bl       0x81763388
0x8174BE5C  mr       r4, r3
0x8174BE60  li       r9, 0
0x8174BE64  slwi     r11, r9, 7
0x8174BE68  add      r11, r11, r27
0x8174BE6C  addi     r10, r11, 0x790
0x8174BE70  lhz      r10, 0x7f0(r11)
0x8174BE74  lwz      r8, 0x7e8(r11)
0x8174BE78  cmplwi   r10, 0
0x8174BE7C  beq      0x8174bef0
0x8174BE80  mtctr    r10
0x8174BE84  cmplw    cr6, r29, r28
0x8174BE88  bge      cr6, 0x8174bee0
0x8174BE8C  ld       r11, 0(r8)
0x8174BE90  addi     r10, r9, 1
0x8174BE94  stw      r10, 8(r31)
0x8174BE98  std      r11, 0(r31)
0x8174BE9C  lwz      r11, 0xf0(r8)
0x8174BEA0  cmplwi   cr6, r11, 0
0x8174BEA4  beq      cr6, 0x8174bed8
0x8174BEA8  lwz      r10, 0xc(r31)
0x8174BEAC  ori      r10, r10, 1
0x8174BEB0  stw      r10, 0xc(r31)
0x8174BEB4  lwz      r7, 0x38(r11)
0x8174BEB8  stw      r7, 0x10(r31)
0x8174BEBC  lwz      r7, 0x30(r11)
0x8174BEC0  stw      r7, 0x14(r31)
0x8174BEC4  lwz      r11, 8(r11)
0x8174BEC8  cmpwi    cr6, r11, 0
0x8174BECC  beq      cr6, 0x8174bed8
0x8174BED0  ori      r11, r10, 2
0x8174BED4  stw      r11, 0xc(r31)
0x8174BED8  addi     r31, r31, 0x28
0x8174BEDC  b        0x8174bee4
0x8174BEE0  li       r26, 0x2747
0x8174BEE4  addi     r29, r29, 1
0x8174BEE8  addi     r8, r8, 0xf4
0x8174BEEC  bdnz     0x8174be84
0x8174BEF0  addi     r9, r9, 1
0x8174BEF4  cmplwi   cr6, r9, 4
0x8174BEF8  blt      cr6, 0x8174be64
0x8174BEFC  stw      r29, 0(r25)
0x8174BF00  mr       r3, r30
0x8174BF04  bl       0x81763410
0x8174BF08  mr       r3, r26
0x8174BF0C  addi     r1, r1, 0x90
0x8174BF10  b        0x8172d40c
~~~

### 0x8174BF18 (size 352)
- 0x8174BF50 computes 0x81AC7C00

~~~asm
0x8174BF18  mflr     r12
0x8174BF1C  bl       0x8172d3ac
0x8174BF20  stwu     r1, -0xb0(r1)
0x8174BF24  mr       r31, r4
0x8174BF28  mr       r30, r3
0x8174BF2C  mr       r24, r5
0x8174BF30  mulli    r5, r5, 0x88
0x8174BF34  li       r4, 0
0x8174BF38  mr       r3, r31
0x8174BF3C  mr       r22, r6
0x8174BF40  li       r23, 0
0x8174BF44  li       r28, 0
0x8174BF48  bl       0x8172d4f0
0x8174BF4C  lis      r11, -0x7e54
0x8174BF50  addi     r25, r11, 0x7c00
0x8174BF54  mr       r3, r25
0x8174BF58  bl       0x81763388
0x8174BF5C  lwz      r29, 0x1250(r30)
0x8174BF60  mr       r21, r3
0x8174BF64  b        0x8174c054
0x8174BF68  lwz      r11, 0x58(r29)
0x8174BF6C  addi     r27, r29, 0x7c
0x8174BF70  lwz      r10, 0x5c(r29)
0x8174BF74  cmplwi   cr6, r11, 0
0x8174BF78  beq      cr6, 0x8174c050
0x8174BF7C  addi     r30, r10, 0xa0
0x8174BF80  mr       r26, r11
0x8174BF84  cmplw    cr6, r28, r24
0x8174BF88  bge      cr6, 0x8174c038
0x8174BF8C  addi     r11, r29, 0x74
0x8174BF90  stw      r11, 0(r31)
0x8174BF94  lwz      r11, 4(r29)
0x8174BF98  stw      r11, 4(r31)
0x8174BF9C  lbz      r11, 0(r27)
0x8174BFA0  stw      r11, 8(r31)
0x8174BFA4  lwz      r10, -0x8c(r30)
0x8174BFA8  rlwinm   r10, r10, 8, 0x12, 0x17
0x8174BFAC  or       r11, r10, r11
0x8174BFB0  stw      r11, 8(r31)
0x8174BFB4  lwz      r11, 0x60(r29)
0x8174BFB8  stw      r11, 0x18(r31)
0x8174BFBC  lwz      r11, 0(r30)
0x8174BFC0  stw      r11, 0x1c(r31)
0x8174BFC4  lwz      r11, 4(r30)
0x8174BFC8  stw      r11, 0x20(r31)
0x8174BFCC  lwz      r11, -8(r30)
0x8174BFD0  stw      r11, 0x24(r31)
0x8174BFD4  lwz      r11, 0x44(r29)
0x8174BFD8  stw      r11, 0x28(r31)
0x8174BFDC  lwz      r11, -0x90(r30)
0x8174BFE0  stw      r11, 0xc(r31)
0x8174BFE4  lhz      r11, -0x92(r30)
0x8174BFE8  sth      r11, 0x10(r31)
0x8174BFEC  lbz      r11, -0x94(r30)
0x8174BFF0  stb      r11, 0x12(r31)
0x8174BFF4  lbz      r11, -0x93(r30)
0x8174BFF8  stb      r11, 0x13(r31)
0x8174BFFC  lwz      r11, -0xc(r30)
0x8174C000  cmplwi   cr6, r11, 0
0x8174C004  beq      cr6, 0x8174c010
0x8174C008  lwz      r11, 4(r11)
0x8174C00C  stw      r11, 0x14(r31)
0x8174C010  addi     r4, r30, -0x88
0x8174C014  addi     r3, r31, 0x2c
0x8174C018  li       r5, 8
0x8174C01C  bl       0x8172d590
0x8174C020  addi     r4, r30, -0x80
0x8174C024  addi     r3, r31, 0x34
0x8174C028  li       r5, 0x24
0x8174C02C  bl       0x8172d590
0x8174C030  addi     r31, r31, 0x88
0x8174C034  b        0x8174c03c
0x8174C038  li       r23, 0x2747
0x8174C03C  addic.   r26, r26, -1
0x8174C040  addi     r28, r28, 1
0x8174C044  addi     r30, r30, 0xac
0x8174C048  addi     r27, r27, 0x18
0x8174C04C  bne      0x8174bf84
0x8174C050  lwz      r29, 0(r29)
0x8174C054  cmplwi   cr6, r29, 0
0x8174C058  bne      cr6, 0x8174bf68
0x8174C05C  stw      r28, 0(r22)
0x8174C060  mr       r3, r25
0x8174C064  mr       r4, r21
0x8174C068  bl       0x81763410
0x8174C06C  mr       r3, r23
0x8174C070  addi     r1, r1, 0xb0
0x8174C074  b        0x8172d3fc
~~~

### 0x8174C158 (size 208)
- 0x8174C190 computes 0x81AC7C00

~~~asm
0x8174C158  mflr     r12
0x8174C15C  bl       0x8172d3bc
0x8174C160  stwu     r1, -0x90(r1)
0x8174C164  mr       r31, r3
0x8174C168  li       r3, 6
0x8174C16C  mr       r29, r4
0x8174C170  mr       r28, r5
0x8174C174  bl       0x81a72254
0x8174C178  cmpwi    r3, 0
0x8174C17C  bne      0x8174c18c
0x8174C180  li       r3, 0x271d
0x8174C184  addi     r1, r1, 0x90
0x8174C188  b        0x8172d40c
0x8174C18C  lis      r11, -0x7e54
0x8174C190  addi     r26, r11, 0x7c00
0x8174C194  mr       r3, r26
0x8174C198  bl       0x81763388
0x8174C19C  mr       r25, r3
0x8174C1A0  lwz      r3, 0x1b78(r31)
0x8174C1A4  cmplwi   cr6, r3, 0
0x8174C1A8  beq      cr6, 0x8174c1b0
0x8174C1AC  bl       0x81a72734
0x8174C1B0  li       r27, 0
0x8174C1B4  cmplwi   cr6, r29, 0
0x8174C1B8  stw      r27, 0x1b78(r31)
0x8174C1BC  stw      r27, 0x1b74(r31)
0x8174C1C0  beq      cr6, 0x8174c220
0x8174C1C4  cmplwi   cr6, r28, 0
0x8174C1C8  bne      cr6, 0x8174c1e4
0x8174C1CC  li       r31, 0x57
0x8174C1D0  mr       r3, r26
0x8174C1D4  mr       r4, r25
0x8174C1D8  bl       0x81763410
0x8174C1DC  mr       r3, r31
0x8174C1E0  b        0x8174c184
0x8174C1E4  slwi     r30, r29, 3
0x8174C1E8  lis      r4, 0x4e45
0x8174C1EC  li       r5, 1
0x8174C1F0  ori      r4, r4, 0x5452
0x8174C1F4  mr       r3, r30
0x8174C1F8  bl       0x81a72b54
0x8174C1FC  stw      r3, 0x1b78(r31)
0x8174C200  cmplwi   r3, 0
0x8174C204  bne      0x8174c210
0x8174C208  li       r31, 8
0x8174C20C  b        0x8174c1d0
0x8174C210  stw      r29, 0x1b74(r31)
0x8174C214  mr       r5, r30
0x8174C218  mr       r4, r28
0x8174C21C  bl       0x8172d590
0x8174C220  mr       r31, r27
0x8174C224  b        0x8174c1d0
~~~

### 0x8174C228 (size 160)
- 0x8174C24C computes 0x81AC7C00

~~~asm
0x8174C228  mflr     r12
0x8174C22C  bl       0x8172d3cc
0x8174C230  stwu     r1, -0x70(r1)
0x8174C234  lwz      r11, 0x1b78(r3)
0x8174C238  mr       r31, r3
0x8174C23C  mr       r29, r4
0x8174C240  cmplwi   cr6, r11, 0
0x8174C244  beq      cr6, 0x8174c2ac
0x8174C248  lis      r11, -0x7e54
0x8174C24C  addi     r30, r11, 0x7c00
0x8174C250  mr       r3, r30
0x8174C254  bl       0x81763388
0x8174C258  lwz      r7, 0x1b74(r31)
0x8174C25C  mr       r4, r3
0x8174C260  li       r6, 0
0x8174C264  cmplwi   cr6, r7, 0
0x8174C268  beq      cr6, 0x8174c2a4
0x8174C26C  lwz      r10, 0x1b78(r31)
0x8174C270  li       r11, 0
0x8174C274  lwz      r8, 0(r29)
0x8174C278  add      r9, r11, r10
0x8174C27C  lwzx     r5, r11, r10
0x8174C280  lwz      r9, 4(r9)
0x8174C284  and      r5, r5, r9
0x8174C288  and      r9, r9, r8
0x8174C28C  cmplw    cr6, r5, r9
0x8174C290  beq      cr6, 0x8174c2b8
0x8174C294  addi     r6, r6, 1
0x8174C298  addi     r11, r11, 8
0x8174C29C  cmplw    cr6, r6, r7
0x8174C2A0  blt      cr6, 0x8174c278
0x8174C2A4  mr       r3, r30
0x8174C2A8  bl       0x81763410
0x8174C2AC  li       r3, 0
0x8174C2B0  addi     r1, r1, 0x70
0x8174C2B4  b        0x8172d41c
0x8174C2B8  mr       r3, r30
0x8174C2BC  bl       0x81763410
0x8174C2C0  li       r3, 1
0x8174C2C4  b        0x8174c2b0
~~~

### 0x8174CBA8 (size 152)
- 0x8174CBC4 computes 0x81AC7C00

~~~asm
0x8174CBA8  mflr     r12
0x8174CBAC  bl       0x8172d3c8
0x8174CBB0  stwu     r1, -0x80(r1)
0x8174CBB4  lhz      r10, 0x9a4(r3)
0x8174CBB8  lis      r11, -0x7e54
0x8174CBBC  mr       r31, r3
0x8174CBC0  clrlwi.  r10, r10, 0x1d
0x8174CBC4  addi     r30, r11, 0x7c00
0x8174CBC8  beq      0x8174cbec
0x8174CBCC  mr       r3, r30
0x8174CBD0  bl       0x81763388
0x8174CBD4  lhz      r11, 0x9a4(r31)
0x8174CBD8  mr       r4, r3
0x8174CBDC  rlwinm   r11, r11, 0, 0, 0x1c
0x8174CBE0  mr       r3, r30
0x8174CBE4  sth      r11, 0x9a4(r31)
0x8174CBE8  bl       0x81763410
0x8174CBEC  mr       r3, r31
0x8174CBF0  bl       0x81747db8
0x8174CBF4  lis      r10, -0x7e58
0x8174CBF8  li       r11, 0xc02
0x8174CBFC  li       r29, 0
0x8174CC00  mr       r3, r30
0x8174CC04  sth      r11, 0x6c28(r10)
0x8174CC08  stw      r29, 0x1548(r31)
0x8174CC0C  bl       0x81763388
0x8174CC10  mr       r28, r3
0x8174CC14  lwz      r3, 0x1b78(r31)
0x8174CC18  cmplwi   cr6, r3, 0
0x8174CC1C  beq      cr6, 0x8174cc24
0x8174CC20  bl       0x81a72734
0x8174CC24  stw      r29, 0x1b78(r31)
0x8174CC28  mr       r3, r30
0x8174CC2C  stw      r29, 0x1b74(r31)
0x8174CC30  mr       r4, r28
0x8174CC34  bl       0x81763410
0x8174CC38  addi     r1, r1, 0x80
0x8174CC3C  b        0x8172d418
~~~

### 0x8174D638 (size 348)
- 0x8174D68C computes 0x81AC7C00

~~~asm
0x8174D638  mflr     r12
0x8174D63C  bl       0x8172d3b8
0x8174D640  stwu     r1, -0xa0(r1)
0x8174D644  lwz      r10, 0(r4)
0x8174D648  mr       r27, r3
0x8174D64C  mr       r31, r4
0x8174D650  rlwinm.  r11, r10, 0, 0, 0x1b
0x8174D654  beq      0x8174d660
0x8174D658  li       r3, 0x2726
0x8174D65C  b        0x8174d78c
0x8174D660  lwz      r11, 4(r31)
0x8174D664  clrlwi   r29, r10, 0x10
0x8174D668  cmplwi   cr6, r11, 0xffff
0x8174D66C  clrlwi   r26, r11, 0x10
0x8174D670  ble      cr6, 0x8174d678
0x8174D674  li       r26, -1
0x8174D678  lwz      r11, 8(r31)
0x8174D67C  cmplwi   cr6, r11, 0
0x8174D680  stw      r11, 0x50(r1)
0x8174D684  beq      cr6, 0x8174d658
0x8174D688  lis      r11, -0x7e54
0x8174D68C  addi     r25, r11, 0x7c00
0x8174D690  mr       r3, r25
0x8174D694  bl       0x81763388
0x8174D698  clrlwi.  r11, r29, 0x1f
0x8174D69C  mr       r24, r3
0x8174D6A0  clrlwi   r28, r29, 0x10
0x8174D6A4  beq      0x8174d700
0x8174D6A8  mr       r3, r27
0x8174D6AC  lwz      r4, 0x50(r1)
0x8174D6B0  bl       0x81749cb8
0x8174D6B4  or.      r4, r3, r3
0x8174D6B8  beq      0x8174d754
0x8174D6BC  li       r31, 0
0x8174D6C0  stw      r31, 0x1240(r27)
0x8174D6C4  stw      r31, 0x1244(r27)
0x8174D6C8  lwz      r11, 0(r4)
0x8174D6CC  lwz      r10, 4(r4)
0x8174D6D0  stw      r11, 0(r10)
0x8174D6D4  stw      r10, 4(r11)
0x8174D6D8  lhz      r10, 0xc(r4)
0x8174D6DC  lwz      r11, 8(r4)
0x8174D6E0  addic.   r11, r11, -1
0x8174D6E4  ori      r10, r10, 1
0x8174D6E8  stw      r11, 8(r4)
0x8174D6EC  sth      r10, 0xc(r4)
0x8174D6F0  bne      0x8174d77c
0x8174D6F4  addi     r3, r27, 0x828
0x8174D6F8  bl       0x817488f0
0x8174D6FC  b        0x8174d77c
0x8174D700  lwz      r11, 0x10(r31)
0x8174D704  addi     r3, r1, 0x50
0x8174D708  lwz      r30, 0xc(r31)
0x8174D70C  lwz      r31, 0x14(r31)
0x8174D710  stw      r11, 0x54(r1)
0x8174D714  bl       0x817498c8
0x8174D718  cmpwi    r3, 0
0x8174D71C  bne      0x8174d728
0x8174D720  rlwinm.  r11, r28, 0, 0x1d, 0x1d
0x8174D724  beq      0x8174d754
0x8174D728  nor      r11, r30, r30
0x8174D72C  addi     r10, r11, 1
0x8174D730  and.     r11, r10, r11
0x8174D734  bne      0x8174d754
0x8174D738  addi     r3, r1, 0x54
0x8174D73C  bl       0x817498c8
0x8174D740  cmpwi    r3, 0
0x8174D744  beq      0x8174d754
0x8174D748  lwz      r11, 0xc4(r27)
0x8174D74C  cmplw    cr6, r31, r11
0x8174D750  beq      cr6, 0x8174d75c
0x8174D754  li       r31, 0x2726
0x8174D758  b        0x8174d77c
0x8174D75C  mr       r8, r26
0x8174D760  lwz      r6, 0x54(r1)
0x8174D764  mr       r7, r29
0x8174D768  lwz      r4, 0x50(r1)
0x8174D76C  mr       r5, r30
0x8174D770  mr       r3, r27
0x8174D774  bl       0x81749d48
0x8174D778  li       r31, 0
0x8174D77C  mr       r3, r25
0x8174D780  mr       r4, r24
0x8174D784  bl       0x81763410
0x8174D788  mr       r3, r31
0x8174D78C  addi     r1, r1, 0xa0
0x8174D790  b        0x8172d408
~~~

### 0x8174D798 (size 504)
- 0x8174D86C computes 0x81AC7C00

~~~asm
0x8174D798  mflr     r12
0x8174D79C  bl       0x8172d3bc
0x8174D7A0  stwu     r1, -0x170(r1)
0x8174D7A4  lbz      r11, 0(r6)
0x8174D7A8  mr       r28, r3
0x8174D7AC  mr       r31, r5
0x8174D7B0  rlwinm   r11, r11, 0, 0, 0x1a
0x8174D7B4  mr       r29, r6
0x8174D7B8  mr       r25, r7
0x8174D7BC  cmplwi   cr6, r11, 0x80
0x8174D7C0  beq      cr6, 0x8174d848
0x8174D7C4  cmplwi   cr6, r11, 0xe0
0x8174D7C8  beq      cr6, 0x8174d814
0x8174D7CC  cmplwi   cr6, r11, 0
0x8174D7D0  beq      cr6, 0x8174d7e8
0x8174D7D4  cmplwi   cr6, r11, 0x40
0x8174D7D8  beq      cr6, 0x8174d7e8
0x8174D7DC  li       r3, 0x2726
0x8174D7E0  addi     r1, r1, 0x170
0x8174D7E4  b        0x8172d40c
0x8174D7E8  li       r3, 0xe
0x8174D7EC  bl       0x81a72254
0x8174D7F0  lbz      r11, 0(r29)
0x8174D7F4  cmpwi    r3, 0
0x8174D7F8  beq      0x8174d80c
0x8174D7FC  rlwinm   r11, r11, 0, 0, 0x1a
0x8174D800  cmplwi   cr6, r11, 0x40
0x8174D804  beq      cr6, 0x8174d814
0x8174D808  b        0x8174d7dc
0x8174D80C  rlwinm.  r11, r11, 0, 0, 0x1a
0x8174D810  bne      0x8174d7dc
0x8174D814  cmplwi   cr6, r11, 0x80
0x8174D818  beq      cr6, 0x8174d848
0x8174D81C  cmplwi   cr6, r11, 0xe0
0x8174D820  beq      cr6, 0x8174d848
0x8174D824  li       r4, 0x60
0x8174D828  addi     r3, r1, 0x70
0x8174D82C  bl       0x81a72714
0x8174D830  li       r6, 0
0x8174D834  addi     r5, r1, 0xd0
0x8174D838  addi     r4, r1, 0x70
0x8174D83C  li       r3, 0
0x8174D840  bl       0x81a733b4
0x8174D844  b        0x8174d868
0x8174D848  li       r5, 0x60
0x8174D84C  li       r4, 0
0x8174D850  addi     r3, r1, 0x70
0x8174D854  bl       0x8172d4f0
0x8174D858  li       r5, 0x60
0x8174D85C  li       r4, 0
0x8174D860  addi     r3, r1, 0xd0
0x8174D864  bl       0x8172d4f0
0x8174D868  lis      r11, -0x7e54
0x8174D86C  addi     r27, r11, 0x7c00
0x8174D870  mr       r3, r27
0x8174D874  bl       0x81763388
0x8174D878  slwi     r11, r31, 7
0x8174D87C  mr       r26, r3
0x8174D880  add      r11, r11, r28
0x8174D884  addi     r30, r11, 0x710
0x8174D888  lwz      r11, 0x768(r11)
0x8174D88C  cmplwi   cr6, r11, 0
0x8174D890  bne      cr6, 0x8174d8ac
0x8174D894  li       r30, 0x276d
0x8174D898  mr       r3, r27
0x8174D89C  mr       r4, r26
0x8174D8A0  bl       0x81763410
0x8174D8A4  mr       r3, r30
0x8174D8A8  b        0x8174d7e0
0x8174D8AC  addi     r5, r1, 0x60
0x8174D8B0  mr       r4, r29
0x8174D8B4  mr       r3, r28
0x8174D8B8  bl       0x8174a098
0x8174D8BC  cmplwi   r3, 0
0x8174D8C0  beq      0x8174d8cc
0x8174D8C4  li       r30, 0x2735
0x8174D8C8  b        0x8174d898
0x8174D8CC  lbz      r10, 0x65(r30)
0x8174D8D0  lhz      r11, 0x60(r30)
0x8174D8D4  cmplw    cr6, r11, r10
0x8174D8D8  bne      cr6, 0x8174d8e4
0x8174D8DC  li       r30, 0x2776
0x8174D8E0  b        0x8174d898
0x8174D8E4  addi     r9, r11, 1
0x8174D8E8  lwz      r10, 0x58(r30)
0x8174D8EC  mulli    r11, r11, 0xf4
0x8174D8F0  sth      r9, 0x60(r30)
0x8174D8F4  add      r31, r11, r10
0x8174D8F8  li       r5, 8
0x8174D8FC  mr       r4, r29
0x8174D900  mr       r3, r31
0x8174D904  bl       0x8172d590
0x8174D908  addi     r30, r31, 0x30
0x8174D90C  addi     r4, r1, 0x70
0x8174D910  li       r5, 0x60
0x8174D914  mr       r3, r30
0x8174D918  bl       0x8172d590
0x8174D91C  addi     r3, r31, 0x90
0x8174D920  addi     r4, r1, 0xd0
0x8174D924  li       r5, 0x60
0x8174D928  bl       0x8172d590
0x8174D92C  lbz      r11, 0(r29)
0x8174D930  rlwinm   r11, r11, 0, 0, 0x1a
0x8174D934  cmplwi   cr6, r11, 0x80
0x8174D938  bne      cr6, 0x8174d948
0x8174D93C  mr       r10, r30
0x8174D940  li       r11, 0x10
0x8174D944  b        0x8174d950
0x8174D948  li       r10, 0
0x8174D94C  li       r11, 0
0x8174D950  li       r9, 0x18
0x8174D954  stw      r11, 0x54(r1)
0x8174D958  addi     r8, r31, 0x18
0x8174D95C  li       r7, 0x10
0x8174D960  addi     r6, r31, 8
0x8174D964  mr       r5, r25
0x8174D968  mr       r4, r29
0x8174D96C  mr       r3, r28
0x8174D970  bl       0x8174a128
0x8174D974  li       r11, 0
0x8174D978  li       r30, 0
0x8174D97C  stw      r11, 0xf0(r31)
0x8174D980  lwz      r11, 0x1550(r28)
0x8174D984  addi     r11, r11, 1
0x8174D988  stw      r11, 0x1550(r28)
0x8174D98C  b        0x8174d898
~~~

### 0x8174D990 (size 444)
- 0x8174DA10 computes 0x81AC7C00

~~~asm
0x8174D990  mflr     r12
0x8174D994  bl       0x8172d3b8
0x8174D998  stwu     r1, -0xa0(r1)
0x8174D99C  mr       r29, r3
0x8174D9A0  mr       r27, r4
0x8174D9A4  mr       r30, r5
0x8174D9A8  mr       r28, r6
0x8174D9AC  mr       r25, r7
0x8174D9B0  cmplwi   cr6, r6, 0
0x8174D9B4  beq      cr6, 0x8174d9c8
0x8174D9B8  li       r5, 0x24
0x8174D9BC  li       r4, 0
0x8174D9C0  mr       r3, r6
0x8174D9C4  bl       0x8172d4f0
0x8174D9C8  cmplwi   cr6, r25, 0
0x8174D9CC  beq      cr6, 0x8174d9e0
0x8174D9D0  li       r5, 8
0x8174D9D4  li       r4, 0
0x8174D9D8  mr       r3, r25
0x8174D9DC  bl       0x8172d4f0
0x8174D9E0  lis      r11, 0x7f00
0x8174D9E4  ori      r11, r11, 1
0x8174D9E8  cmplw    cr6, r30, r11
0x8174D9EC  bne      cr6, 0x8174da0c
0x8174D9F0  cmplwi   cr6, r28, 0
0x8174D9F4  beq      cr6, 0x8174da04
0x8174D9F8  mr       r4, r28
0x8174D9FC  mr       r3, r29
0x8174DA00  bl       0x8174ac90
0x8174DA04  li       r3, 0
0x8174DA08  b        0x8174db44
0x8174DA0C  lis      r11, -0x7e54
0x8174DA10  addi     r26, r11, 0x7c00
0x8174DA14  mr       r3, r26
0x8174DA18  bl       0x81763388
0x8174DA1C  mr       r24, r3
0x8174DA20  addi     r5, r1, 0x50
0x8174DA24  mr       r4, r30
0x8174DA28  mr       r3, r29
0x8174DA2C  bl       0x8174a5a0
0x8174DA30  or.      r31, r3, r3
0x8174DA34  beq      0x8174dad4
0x8174DA38  lbz      r11, 2(r31)
0x8174DA3C  cmplwi   cr6, r11, 1
0x8174DA40  beq      cr6, 0x8174dad4
0x8174DA44  lwz      r11, 0x50(r1)
0x8174DA48  cmpw     cr6, r27, r11
0x8174DA4C  beq      cr6, 0x8174da74
0x8174DA50  cmpwi    cr6, r11, 2
0x8174DA54  beq      cr6, 0x8174da60
0x8174DA58  li       r31, 0x2726
0x8174DA5C  b        0x8174db20
0x8174DA60  mr       r4, r31
0x8174DA64  mr       r3, r29
0x8174DA68  bl       0x8174aa28
0x8174DA6C  cmpwi    r3, 0
0x8174DA70  beq      0x8174da58
0x8174DA74  lhz      r11, 0(r31)
0x8174DA78  andi.    r11, r11, 0x24
0x8174DA7C  cmplwi   r11, 0
0x8174DA80  bne      0x8174da58
0x8174DA84  cmplwi   cr6, r28, 0
0x8174DA88  beq      cr6, 0x8174da9c
0x8174DA8C  addi     r4, r31, 0xcc
0x8174DA90  li       r5, 0x24
0x8174DA94  mr       r3, r28
0x8174DA98  bl       0x8172d590
0x8174DA9C  cmplwi   cr6, r25, 0
0x8174DAA0  beq      cr6, 0x8174dac4
0x8174DAA4  lwz      r4, 0xc8(r31)
0x8174DAA8  cmplwi   cr6, r4, 0
0x8174DAAC  bne      cr6, 0x8174dab8
0x8174DAB0  li       r31, 0x2afc
0x8174DAB4  b        0x8174db20
0x8174DAB8  li       r5, 8
0x8174DABC  mr       r3, r25
0x8174DAC0  bl       0x8172d590
0x8174DAC4  mr       r3, r26
0x8174DAC8  mr       r4, r24
0x8174DACC  bl       0x81763410
0x8174DAD0  b        0x8174da04
0x8174DAD4  cmplwi   cr6, r30, 0
0x8174DAD8  beq      cr6, 0x8174dae4
0x8174DADC  rlwinm.  r11, r30, 0, 0, 7
0x8174DAE0  beq      0x8174db34
0x8174DAE4  rlwinm   r11, r30, 0, 0, 3
0x8174DAE8  lis      r10, -0x2000
0x8174DAEC  cmplw    cr6, r11, r10
0x8174DAF0  beq      cr6, 0x8174db34
0x8174DAF4  cmpwi    cr6, r30, -1
0x8174DAF8  beq      cr6, 0x8174db34
0x8174DAFC  cmplwi   cr6, r28, 0
0x8174DB00  beq      cr6, 0x8174db34
0x8174DB04  mr       r5, r28
0x8174DB08  mr       r4, r30
0x8174DB0C  mr       r3, r29
0x8174DB10  bl       0x81761398
0x8174DB14  cmpwi    r3, 0
0x8174DB18  beq      0x8174db34
0x8174DB1C  li       r31, 0
0x8174DB20  mr       r3, r26
0x8174DB24  mr       r4, r24
0x8174DB28  bl       0x81763410
0x8174DB2C  mr       r3, r31
0x8174DB30  b        0x8174db44
0x8174DB34  mr       r3, r26
0x8174DB38  mr       r4, r24
0x8174DB3C  bl       0x81763410
0x8174DB40  li       r3, 0x2726
0x8174DB44  addi     r1, r1, 0xa0
0x8174DB48  b        0x8172d408
~~~

### 0x8174DB50 (size 164)
- 0x8174DB64 computes 0x81AC7C00

~~~asm
0x8174DB50  mflr     r12
0x8174DB54  bl       0x8172d3c4
0x8174DB58  stwu     r1, -0x90(r1)
0x8174DB5C  lis      r11, -0x7e54
0x8174DB60  mr       r28, r3
0x8174DB64  addi     r31, r11, 0x7c00
0x8174DB68  mr       r30, r4
0x8174DB6C  mr       r3, r31
0x8174DB70  mr       r27, r5
0x8174DB74  mr       r29, r6
0x8174DB78  bl       0x81763388
0x8174DB7C  mr       r6, r3
0x8174DB80  addi     r5, r1, 0x50
0x8174DB84  mr       r4, r27
0x8174DB88  mr       r3, r28
0x8174DB8C  bl       0x8174a5a0
0x8174DB90  cmplwi   r3, 0
0x8174DB94  beq      0x8174dbdc
0x8174DB98  lhz      r11, 0(r3)
0x8174DB9C  rlwinm.  r11, r11, 0, 0x1d, 0x1d
0x8174DBA0  beq      0x8174dbdc
0x8174DBA4  lwz      r11, 0x50(r1)
0x8174DBA8  cmpw     cr6, r30, r11
0x8174DBAC  beq      cr6, 0x8174dbb8
0x8174DBB0  cmpwi    cr6, r11, 2
0x8174DBB4  bne      cr6, 0x8174dbdc
0x8174DBB8  cmplwi   cr6, r29, 0
0x8174DBBC  beq      cr6, 0x8174dbc8
0x8174DBC0  lwz      r11, 0xbc(r3)
0x8174DBC4  stw      r11, 0(r29)
0x8174DBC8  mr       r3, r31
0x8174DBCC  mr       r4, r6
0x8174DBD0  bl       0x81763410
0x8174DBD4  li       r3, 0
0x8174DBD8  b        0x8174dbec
0x8174DBDC  mr       r4, r6
0x8174DBE0  mr       r3, r31
0x8174DBE4  bl       0x81763410
0x8174DBE8  li       r3, 0x2726
0x8174DBEC  addi     r1, r1, 0x90
0x8174DBF0  b        0x8172d414
~~~

### 0x8174DC60 (size 212)
- 0x8174DC74 computes 0x81AC7C00

~~~asm
0x8174DC60  mflr     r12
0x8174DC64  bl       0x8172d3c8
0x8174DC68  stwu     r1, -0x80(r1)
0x8174DC6C  lis      r11, -0x7e54
0x8174DC70  mr       r31, r3
0x8174DC74  addi     r29, r11, 0x7c00
0x8174DC78  mr       r30, r4
0x8174DC7C  mr       r3, r29
0x8174DC80  mr       r28, r5
0x8174DC84  bl       0x81763388
0x8174DC88  mr       r6, r3
0x8174DC8C  addi     r5, r1, 0x50
0x8174DC90  mr       r4, r28
0x8174DC94  mr       r3, r31
0x8174DC98  bl       0x8174a5a0
0x8174DC9C  or.      r4, r3, r3
0x8174DCA0  beq      0x8174dce0
0x8174DCA4  lwz      r11, 0x50(r1)
0x8174DCA8  cmpw     cr6, r30, r11
0x8174DCAC  beq      cr6, 0x8174dcf8
0x8174DCB0  cmpwi    cr6, r11, 2
0x8174DCB4  beq      cr6, 0x8174dcd0
0x8174DCB8  mr       r3, r29
0x8174DCBC  mr       r4, r6
0x8174DCC0  bl       0x81763410
0x8174DCC4  li       r3, 3
0x8174DCC8  addi     r1, r1, 0x80
0x8174DCCC  b        0x8172d418
0x8174DCD0  mr       r3, r31
0x8174DCD4  bl       0x8174aa28
0x8174DCD8  cmpwi    r3, 0
0x8174DCDC  bne      0x8174dcf8
0x8174DCE0  li       r31, 3
0x8174DCE4  mr       r3, r29
0x8174DCE8  mr       r4, r6
0x8174DCEC  bl       0x81763410
0x8174DCF0  mr       r3, r31
0x8174DCF4  b        0x8174dcc8
0x8174DCF8  lbz      r11, 2(r4)
0x8174DCFC  cmplwi   cr6, r11, 2
0x8174DD00  bne      cr6, 0x8174dd0c
0x8174DD04  li       r31, 0
0x8174DD08  b        0x8174dce4
0x8174DD0C  cmplwi   cr6, r11, 3
0x8174DD10  blt      cr6, 0x8174dd24
0x8174DD14  cmplwi   cr6, r11, 5
0x8174DD18  bgt      cr6, 0x8174dd24
0x8174DD1C  li       r31, 1
0x8174DD20  b        0x8174dce4
0x8174DD24  cmplwi   cr6, r11, 6
0x8174DD28  blt      cr6, 0x8174dce0
0x8174DD2C  li       r31, 2
0x8174DD30  b        0x8174dce4
~~~

### 0x8174DF18 (size 224)
- 0x8174DF6C computes 0x81AC7C00

~~~asm
0x8174DF18  mflr     r12
0x8174DF1C  bl       0x8172d3c8
0x8174DF20  stwu     r1, -0x80(r1)
0x8174DF24  mr       r29, r3
0x8174DF28  mr       r31, r5
0x8174DF2C  mr       r28, r6
0x8174DF30  cmplwi   cr6, r5, 0
0x8174DF34  beq      cr6, 0x8174dfa0
0x8174DF38  rlwinm   r11, r5, 0, 0, 7
0x8174DF3C  lis      r10, 0x7f00
0x8174DF40  cmplw    cr6, r11, r10
0x8174DF44  beq      cr6, 0x8174dfa0
0x8174DF48  cmpwi    cr6, r5, -1
0x8174DF4C  beq      cr6, 0x8174dfa0
0x8174DF50  rlwinm   r10, r5, 0, 0, 3
0x8174DF54  lis      r9, -0x2000
0x8174DF58  cmplw    cr6, r10, r9
0x8174DF5C  beq      cr6, 0x8174dfa0
0x8174DF60  cmplwi   cr6, r11, 0
0x8174DF64  bne      cr6, 0x8174dfa0
0x8174DF68  lis      r11, -0x7e54
0x8174DF6C  addi     r30, r11, 0x7c00
0x8174DF70  mr       r3, r30
0x8174DF74  bl       0x81763388
0x8174DF78  mr       r6, r3
0x8174DF7C  addi     r5, r1, 0x50
0x8174DF80  mr       r4, r31
0x8174DF84  mr       r3, r29
0x8174DF88  bl       0x8174a5a0
0x8174DF8C  cmplwi   r3, 0
0x8174DF90  bne      0x8174dfac
0x8174DF94  mr       r3, r30
0x8174DF98  mr       r4, r6
0x8174DF9C  bl       0x81763410
0x8174DFA0  li       r3, 0
0x8174DFA4  addi     r1, r1, 0x80
0x8174DFA8  b        0x8172d418
0x8174DFAC  lbz      r11, 2(r3)
0x8174DFB0  cmplwi   cr6, r11, 1
0x8174DFB4  bne      cr6, 0x8174dfd0
0x8174DFB8  li       r31, 0
0x8174DFBC  mr       r3, r30
0x8174DFC0  mr       r4, r6
0x8174DFC4  bl       0x81763410
0x8174DFC8  mr       r3, r31
0x8174DFCC  b        0x8174dfa4
0x8174DFD0  cmpwi    cr6, r28, 0
0x8174DFD4  beq      cr6, 0x8174dfe0
0x8174DFD8  lhz      r11, 0xba(r3)
0x8174DFDC  b        0x8174dfe4
0x8174DFE0  lhz      r11, 0xb8(r3)
0x8174DFE4  addi     r11, r11, -0x10
0x8174DFE8  cntlzw   r11, r11
0x8174DFEC  rlwinm   r11, r11, 0x1b, 0x1f, 0x1f
0x8174DFF0  mr       r31, r11
0x8174DFF4  b        0x8174dfbc
~~~

### 0x8174E360 (size 92)
- 0x8174E378 computes 0x81AC7C00

~~~asm
0x8174E360  mflr     r12
0x8174E364  bl       0x8172d3cc
0x8174E368  stwu     r1, -0x70(r1)
0x8174E36C  mr       r31, r3
0x8174E370  bl       0x817603e0
0x8174E374  lis      r11, -0x7e54
0x8174E378  addi     r30, r11, 0x7c00
0x8174E37C  mr       r3, r30
0x8174E380  bl       0x81763388
0x8174E384  mr       r29, r3
0x8174E388  mr       r3, r31
0x8174E38C  li       r4, 0
0x8174E390  bl       0x8174cc40
0x8174E394  mr       r3, r30
0x8174E398  mr       r4, r29
0x8174E39C  bl       0x81763410
0x8174E3A0  mr       r3, r31
0x8174E3A4  bl       0x817696b8
0x8174E3A8  lis      r4, 0x80
0x8174E3AC  mr       r3, r31
0x8174E3B0  bl       0x817424b0
0x8174E3B4  addi     r1, r1, 0x70
0x8174E3B8  b        0x8172d41c
~~~

### 0x8174F390 (size 192)
- 0x8174F3A4 computes 0x81AC7C00

~~~asm
0x8174F390  mflr     r12
0x8174F394  bl       0x8172d3b8
0x8174F398  stwu     r1, -0xb0(r1)
0x8174F39C  lis      r11, -0x7e54
0x8174F3A0  mr       r29, r3
0x8174F3A4  addi     r25, r11, 0x7c00
0x8174F3A8  mr       r31, r4
0x8174F3AC  mr       r3, r25
0x8174F3B0  mr       r26, r5
0x8174F3B4  mr       r28, r6
0x8174F3B8  bl       0x81763388
0x8174F3BC  slwi     r11, r31, 7
0x8174F3C0  lis      r6, -0x8000
0x8174F3C4  add      r11, r11, r29
0x8174F3C8  lis      r5, 0x4e45
0x8174F3CC  li       r27, 0
0x8174F3D0  mr       r24, r3
0x8174F3D4  li       r10, 0
0x8174F3D8  stw      r27, 0x5c(r1)
0x8174F3DC  li       r9, 0
0x8174F3E0  stw      r27, 0x54(r1)
0x8174F3E4  li       r8, 0
0x8174F3E8  addi     r7, r28, -0xe
0x8174F3EC  ori      r6, r6, 1
0x8174F3F0  ori      r5, r5, 0x5472
0x8174F3F4  mr       r4, r31
0x8174F3F8  addi     r3, r11, 0x728
0x8174F3FC  bl       0x81749688
0x8174F400  or.      r30, r3, r3
0x8174F404  bne      0x8174f424
0x8174F408  li       r27, 0x2747
0x8174F40C  mr       r3, r25
0x8174F410  mr       r4, r24
0x8174F414  bl       0x81763410
0x8174F418  mr       r3, r27
0x8174F41C  addi     r1, r1, 0xb0
0x8174F420  b        0x8172d408
0x8174F424  mr       r3, r30
0x8174F428  bl       0x81748b00
0x8174F42C  mr       r4, r26
0x8174F430  mr       r5, r28
0x8174F434  bl       0x8172d590
0x8174F438  li       r6, 0
0x8174F43C  mr       r5, r30
0x8174F440  mr       r4, r31
0x8174F444  mr       r3, r29
0x8174F448  bl       0x8174cdf8
0x8174F44C  b        0x8174f40c
~~~

### 0x8174F9E0 (size 212)
- 0x8174F9F4 computes 0x81AC7C00

~~~asm
0x8174F9E0  mflr     r12
0x8174F9E4  bl       0x8172d3b4
0x8174F9E8  stwu     r1, -0xa0(r1)
0x8174F9EC  lis      r11, -0x7e54
0x8174F9F0  mr       r30, r3
0x8174F9F4  addi     r24, r11, 0x7c00
0x8174F9F8  mr       r31, r4
0x8174F9FC  mr       r3, r24
0x8174FA00  bl       0x81763388
0x8174FA04  lwz      r11, 0x1558(r30)
0x8174FA08  mr       r23, r3
0x8174FA0C  cmplw    cr6, r11, r31
0x8174FA10  beq      cr6, 0x8174faa0
0x8174FA14  andc     r11, r11, r31
0x8174FA18  stw      r31, 0x1558(r30)
0x8174FA1C  li       r29, 1
0x8174FA20  clrlwi   r25, r11, 0x1e
0x8174FA24  addi     r28, r30, 0x7f6
0x8174FA28  li       r26, 4
0x8174FA2C  cmpwi    cr6, r29, 2
0x8174FA30  rlwinm.  r11, r25, 0, 0x1e, 0x1e
0x8174FA34  beq      cr6, 0x8174fa3c
0x8174FA38  clrlwi.  r11, r25, 0x1f
0x8174FA3C  beq      0x8174fa90
0x8174FA40  lwz      r31, -0xa(r28)
0x8174FA44  cmplwi   cr6, r31, 0
0x8174FA48  beq      cr6, 0x8174fa90
0x8174FA4C  lbz      r27, 0(r28)
0x8174FA50  cmplwi   r27, 0
0x8174FA54  beq      0x8174fa90
0x8174FA58  lbz      r11, 2(r31)
0x8174FA5C  cmplwi   r11, 0
0x8174FA60  beq      0x8174fa84
0x8174FA64  lhz      r11, 0(r31)
0x8174FA68  rlwinm.  r11, r11, 0, 0x17, 0x17
0x8174FA6C  beq      0x8174fa84
0x8174FA70  li       r6, 0
0x8174FA74  mr       r5, r31
0x8174FA78  mr       r4, r29
0x8174FA7C  mr       r3, r30
0x8174FA80  bl       0x8174f4d0
0x8174FA84  addic.   r27, r27, -1
0x8174FA88  addi     r31, r31, 0x138
0x8174FA8C  bne      0x8174fa58
0x8174FA90  addic.   r26, r26, -1
0x8174FA94  addi     r29, r29, 1
0x8174FA98  addi     r28, r28, 0x80
0x8174FA9C  bne      0x8174fa2c
0x8174FAA0  mr       r3, r24
0x8174FAA4  mr       r4, r23
0x8174FAA8  bl       0x81763410
0x8174FAAC  addi     r1, r1, 0xa0
0x8174FAB0  b        0x8172d404
~~~

### 0x8174FAB8 (size 268)
- 0x8174FAD8 computes 0x81AC7C00

~~~asm
0x8174FAB8  mflr     r12
0x8174FABC  bl       0x8172d3c4
0x8174FAC0  stwu     r1, -0x90(r1)
0x8174FAC4  lis      r11, -0x7e54
0x8174FAC8  stw      r5, 0xb4(r1)
0x8174FACC  mr       r30, r3
0x8174FAD0  mr       r28, r4
0x8174FAD4  mr       r27, r6
0x8174FAD8  addi     r31, r11, 0x7c00
0x8174FADC  cmplwi   cr6, r5, 0
0x8174FAE0  beq      cr6, 0x8174fb70
0x8174FAE4  rlwinm.  r11, r5, 0, 0, 7
0x8174FAE8  bne      0x8174fb70
0x8174FAEC  mr       r3, r31
0x8174FAF0  bl       0x81763388
0x8174FAF4  mr       r29, r3
0x8174FAF8  addi     r5, r1, 0x50
0x8174FAFC  lwz      r4, 0xb4(r1)
0x8174FB00  mr       r3, r30
0x8174FB04  bl       0x8174a5a0
0x8174FB08  or.      r4, r3, r3
0x8174FB0C  bne      0x8174fb24
0x8174FB10  mr       r3, r31
0x8174FB14  mr       r4, r29
0x8174FB18  bl       0x81763410
0x8174FB1C  li       r3, 1
0x8174FB20  b        0x8174fbbc
0x8174FB24  lbz      r11, 2(r4)
0x8174FB28  cmplwi   cr6, r11, 1
0x8174FB2C  beq      cr6, 0x8174fb10
0x8174FB30  lwz      r11, 0x50(r1)
0x8174FB34  cmpw     cr6, r28, r11
0x8174FB38  beq      cr6, 0x8174fb54
0x8174FB3C  cmpwi    cr6, r11, 2
0x8174FB40  bne      cr6, 0x8174fb10
0x8174FB44  mr       r3, r30
0x8174FB48  bl       0x8174aa28
0x8174FB4C  cmpwi    r3, 0
0x8174FB50  beq      0x8174fb10
0x8174FB54  li       r6, 0
0x8174FB58  addi     r5, r1, 0xb4
0x8174FB5C  mr       r3, r30
0x8174FB60  bl       0x8174aaa0
0x8174FB64  mr       r3, r31
0x8174FB68  mr       r4, r29
0x8174FB6C  bl       0x81763410
0x8174FB70  cmpwi    cr6, r27, 0
0x8174FB74  beq      cr6, 0x8174fbb8
0x8174FB78  addi     r3, r1, 0xb4
0x8174FB7C  bl       0x81748370
0x8174FB80  cmpwi    r3, 0
0x8174FB84  bne      0x8174fbb8
0x8174FB88  mr       r3, r31
0x8174FB8C  bl       0x81763388
0x8174FB90  mr       r29, r3
0x8174FB94  mr       r4, r28
0x8174FB98  lwz      r5, 0xb4(r1)
0x8174FB9C  mr       r3, r30
0x8174FBA0  bl       0x8174de20
0x8174FBA4  cmpwi    r3, 0
0x8174FBA8  mr       r3, r31
0x8174FBAC  mr       r4, r29
0x8174FBB0  beq      0x8174fb18
0x8174FBB4  bl       0x81763410
0x8174FBB8  li       r3, 0
0x8174FBBC  addi     r1, r1, 0x90
0x8174FBC0  b        0x8172d414
~~~

### 0x8174FBC8 (size 828)
- 0x8174FCE4 computes 0x81AC7C00

~~~asm
0x8174FBC8  mflr     r12
0x8174FBCC  bl       0x8172d3b4
0x8174FBD0  stwu     r1, -0xb0(r1)
0x8174FBD4  lwz      r11, 0x1560(r3)
0x8174FBD8  mr       r31, r3
0x8174FBDC  lwz      r30, 0x1b18(r3)
0x8174FBE0  mr       r25, r4
0x8174FBE4  mr       r24, r5
0x8174FBE8  mr       r23, r6
0x8174FBEC  li       r27, 0
0x8174FBF0  cmplwi   cr6, r11, 3
0x8174FBF4  bne      cr6, 0x8174fcd8
0x8174FBF8  li       r11, 2
0x8174FBFC  lhbrx    r11, r30, r11
0x8174FC00  cmplwi   cr6, r11, 0x11c
0x8174FC04  ble      cr6, 0x8174fc24
0x8174FC08  li       r8, 0x100
0x8174FC0C  addi     r7, r30, 0x948
0x8174FC10  li       r6, 0x10
0x8174FC14  addi     r5, r30, 0xc
0x8174FC18  addi     r4, r11, -0x1c
0x8174FC1C  addi     r3, r30, 0x1c
0x8174FC20  bl       0x81679780
0x8174FC24  addi     r28, r30, 0x11c
0x8174FC28  li       r11, 4
0x8174FC2C  li       r5, 0x800
0x8174FC30  li       r4, 0
0x8174FC34  stw      r11, 0x1560(r31)
0x8174FC38  mr       r3, r28
0x8174FC3C  stw      r27, 0xa48(r30)
0x8174FC40  addi     r29, r30, 0xa48
0x8174FC44  bl       0x8172d4f0
0x8174FC48  lwz      r11, 4(r30)
0x8174FC4C  cmplwi   cr6, r11, 0
0x8174FC50  beq      cr6, 0x8174fcd8
0x8174FC54  lis      r11, -0x7e58
0x8174FC58  addi     r7, r1, 0x50
0x8174FC5C  addi     r3, r11, 0x6c40
0x8174FC60  li       r6, 0
0x8174FC64  li       r5, 0
0x8174FC68  li       r4, 0x40
0x8174FC6C  bl       0x81a72554
0x8174FC70  cmpwi    r3, 0
0x8174FC74  blt      0x8174fccc
0x8174FC78  lwz      r4, 0x50(r1)
0x8174FC7C  mr       r9, r29
0x8174FC80  lwz      r11, 4(r30)
0x8174FC84  li       r8, 0
0x8174FC88  addi     r7, r1, 0x58
0x8174FC8C  rldicr   r11, r11, 0xb, 0x3f
0x8174FC90  li       r6, 0x800
0x8174FC94  stw      r4, 0xa50(r30)
0x8174FC98  mr       r5, r28
0x8174FC9C  std      r11, 0x58(r1)
0x8174FCA0  li       r3, 2
0x8174FCA4  bl       0x81a73544
0x8174FCA8  li       r11, 0x103
0x8174FCAC  or.      r4, r3, r3
0x8174FCB0  stw      r11, 0(r29)
0x8174FCB4  bne      0x8174fcc4
0x8174FCB8  lis      r3, -0x4000
0x8174FCBC  ori      r3, r3, 0x9a
0x8174FCC0  b        0x8174fcd4
0x8174FCC4  lwz      r3, 0x50(r1)
0x8174FCC8  bl       0x81a73534
0x8174FCCC  cmpwi    cr6, r3, 0x103
0x8174FCD0  beq      cr6, 0x8174fcd8
0x8174FCD4  stw      r3, 0(r29)
0x8174FCD8  lwz      r10, 0x1560(r31)
0x8174FCDC  lis      r11, -0x7e54
0x8174FCE0  cmplwi   cr6, r10, 4
0x8174FCE4  addi     r26, r11, 0x7c00
0x8174FCE8  bne      cr6, 0x8174fe74
0x8174FCEC  lwz      r11, 0xa48(r30)
0x8174FCF0  cmpwi    cr6, r11, 0x103
0x8174FCF4  beq      cr6, 0x8174fe74
0x8174FCF8  cmpwi    cr6, r11, 0
0x8174FCFC  blt      cr6, 0x8174fd58
0x8174FD00  lhz      r11, 8(r30)
0x8174FD04  cmplwi   cr6, r11, 0x800
0x8174FD08  bge      cr6, 0x8174fd34
0x8174FD0C  add      r3, r11, r30
0x8174FD10  li       r10, 0x14
0x8174FD14  addi     r9, r30, 0x920
0x8174FD18  li       r8, 0
0x8174FD1C  li       r7, 0
0x8174FD20  li       r6, 0
0x8174FD24  li       r5, 0
0x8174FD28  subfic   r4, r11, 0x800
0x8174FD2C  addi     r3, r3, 0x11c
0x8174FD30  bl       0x81a72454
0x8174FD34  lhz      r11, 0xa(r30)
0x8174FD38  cmplwi   cr6, r11, 0x7ec
0x8174FD3C  bgt      cr6, 0x8174fd64
0x8174FD40  add      r11, r11, r30
0x8174FD44  addi     r3, r30, 0x934
0x8174FD48  addi     r4, r11, 0x11c
0x8174FD4C  li       r5, 0x14
0x8174FD50  bl       0x8172d590
0x8174FD54  b        0x8174fd64
0x8174FD58  li       r10, 0x45
0x8174FD5C  stw      r11, 0x921(r30)
0x8174FD60  stb      r10, 0x920(r30)
0x8174FD64  lwz      r3, 0xa50(r30)
0x8174FD68  cmplwi   cr6, r3, 0
0x8174FD6C  beq      cr6, 0x8174fd78
0x8174FD70  bl       0x81a72184
0x8174FD74  stw      r27, 0xa50(r30)
0x8174FD78  mr       r3, r26
0x8174FD7C  bl       0x81763388
0x8174FD80  li       r11, 5
0x8174FD84  lwz      r10, 0x1564(r31)
0x8174FD88  mr       r28, r3
0x8174FD8C  stw      r11, 0x1560(r31)
0x8174FD90  mr       r7, r27
0x8174FD94  addi     r11, r31, 0x7ec
0x8174FD98  lwz      r9, 0(r11)
0x8174FD9C  addi     r6, r11, -0x5c
0x8174FDA0  cmplw    cr6, r10, r9
0x8174FDA4  blt      cr6, 0x8174fdbc
0x8174FDA8  lbz      r8, 0xa(r11)
0x8174FDAC  mulli    r8, r8, 0x138
0x8174FDB0  add      r9, r8, r9
0x8174FDB4  cmplw    cr6, r10, r9
0x8174FDB8  ble      cr6, 0x8174fdfc
0x8174FDBC  addi     r7, r7, 1
0x8174FDC0  addi     r11, r11, 0x80
0x8174FDC4  cmplwi   cr6, r7, 4
0x8174FDC8  blt      cr6, 0x8174fd98
0x8174FDCC  mr       r11, r27
0x8174FDD0  subf     r11, r31, r11
0x8174FDD4  lhz      r9, 0(r10)
0x8174FDD8  addi     r11, r11, -0x790
0x8174FDDC  rlwinm.  r9, r9, 0, 0x1d, 0x1d
0x8174FDE0  srawi    r11, r11, 7
0x8174FDE4  addi     r29, r11, 1
0x8174FDE8  slwi     r11, r29, 7
0x8174FDEC  add      r9, r11, r31
0x8174FDF0  beq      0x8174fe04
0x8174FDF4  lbz      r11, 0x780(r9)
0x8174FDF8  b        0x8174fe08
0x8174FDFC  mr       r11, r6
0x8174FE00  b        0x8174fdd0
0x8174FE04  lbz      r11, 0x77e(r9)
0x8174FE08  stb      r11, 3(r10)
0x8174FE0C  lwz      r11, 0x1564(r31)
0x8174FE10  lwz      r8, 0x58(r31)
0x8174FE14  lhz      r10, 0(r11)
0x8174FE18  rlwinm.  r10, r10, 0, 0x1d, 0x1d
0x8174FE1C  beq      0x8174fe28
0x8174FE20  lbz      r10, 0x781(r9)
0x8174FE24  b        0x8174fe2c
0x8174FE28  lbz      r10, 0x77f(r9)
0x8174FE2C  clrlwi   r10, r10, 0x18
0x8174FE30  addi     r4, r11, 0x34
0x8174FE34  mulli    r11, r10, 5
0x8174FE38  add      r5, r11, r8
0x8174FE3C  mr       r3, r31
0x8174FE40  bl       0x817484a0
0x8174FE44  li       r10, 0
0x8174FE48  li       r9, 0
0x8174FE4C  lwz      r5, 0x1564(r31)
0x8174FE50  li       r8, 0x128
0x8174FE54  addi     r7, r30, 0x920
0x8174FE58  li       r6, 0xa53
0x8174FE5C  mr       r4, r29
0x8174FE60  mr       r3, r31
0x8174FE64  bl       0x8174ed98
0x8174FE68  mr       r3, r26
0x8174FE6C  mr       r4, r28
0x8174FE70  bl       0x81763410
0x8174FE74  mr       r3, r26
0x8174FE78  bl       0x81763388
0x8174FE7C  mr       r30, r3
0x8174FE80  cmplwi   cr6, r25, 0
0x8174FE84  beq      cr6, 0x8174fec4
0x8174FE88  lwz      r11, 0x1564(r31)
0x8174FE8C  cmplwi   cr6, r11, 0
0x8174FE90  beq      cr6, 0x8174feb4
0x8174FE94  lwz      r10, 0x1560(r31)
0x8174FE98  cmplwi   cr6, r10, 6
0x8174FE9C  blt      cr6, 0x8174feb4
0x8174FEA0  addi     r4, r11, 0xcc
0x8174FEA4  li       r5, 0x14
0x8174FEA8  mr       r3, r25
0x8174FEAC  bl       0x8172d590
0x8174FEB0  b        0x8174fec4
0x8174FEB4  li       r5, 0x14
0x8174FEB8  li       r4, 0
0x8174FEBC  mr       r3, r25
0x8174FEC0  bl       0x8172d4f0
0x8174FEC4  cmplwi   cr6, r24, 0
0x8174FEC8  beq      cr6, 0x8174fed8
0x8174FECC  lhz      r11, 0x9a4(r31)
0x8174FED0  rlwinm   r11, r11, 0x1d, 0x1f, 0x1f
0x8174FED4  stw      r11, 0(r24)
0x8174FED8  cmplwi   cr6, r23, 0
0x8174FEDC  beq      cr6, 0x8174fee8
0x8174FEE0  lwz      r11, 0x1b14(r31)
0x8174FEE4  stw      r11, 0(r23)
0x8174FEE8  mr       r3, r26
0x8174FEEC  lwz      r31, 0x1560(r31)
0x8174FEF0  mr       r4, r30
0x8174FEF4  bl       0x81763410
0x8174FEF8  mr       r3, r31
0x8174FEFC  addi     r1, r1, 0xb0
0x8174FF00  b        0x8172d404
~~~

### 0x8174FF08 (size 556)
- 0x8174FF1C computes 0x81AC7C00

~~~asm
0x8174FF08  mflr     r12
0x8174FF0C  bl       0x8172d3a8
0x8174FF10  stwu     r1, -0xc0(r1)
0x8174FF14  lis      r11, -0x7e54
0x8174FF18  mr       r29, r3
0x8174FF1C  addi     r21, r11, 0x7c00
0x8174FF20  mr       r31, r4
0x8174FF24  mr       r3, r21
0x8174FF28  mr       r30, r5
0x8174FF2C  mr       r27, r6
0x8174FF30  mr       r26, r7
0x8174FF34  mr       r25, r8
0x8174FF38  mr       r23, r9
0x8174FF3C  mr       r22, r10
0x8174FF40  bl       0x81763388
0x8174FF44  mr       r20, r3
0x8174FF48  cmplwi   cr6, r31, 4
0x8174FF4C  bge      cr6, 0x8175012c
0x8174FF50  cmplwi   cr6, r26, 0x100
0x8174FF54  bgt      cr6, 0x8175012c
0x8174FF58  mulli    r11, r31, 0x168
0x8174FF5C  add      r11, r11, r29
0x8174FF60  add      r28, r31, r29
0x8174FF64  addi     r31, r11, 0x1568
0x8174FF68  li       r24, 0
0x8174FF6C  lwz      r11, 0x15ac(r11)
0x8174FF70  cmplw    cr6, r11, r30
0x8174FF74  beq      cr6, 0x8174ff8c
0x8174FF78  stw      r30, 0x44(r31)
0x8174FF7C  lbz      r11, 0x1b08(r28)
0x8174FF80  ori      r11, r11, 1
0x8174FF84  stb      r11, 0x1b08(r28)
0x8174FF88  stw      r24, 0x1b0c(r29)
0x8174FF8C  addi     r3, r31, 0x58
0x8174FF90  mr       r10, r27
0x8174FF94  mr       r11, r3
0x8174FF98  addi     r9, r3, 8
0x8174FF9C  lbz      r8, 0(r11)
0x8174FFA0  lbz      r7, 0(r10)
0x8174FFA4  subf.    r8, r7, r8
0x8174FFA8  bne      0x8174ffbc
0x8174FFAC  addi     r11, r11, 1
0x8174FFB0  addi     r10, r10, 1
0x8174FFB4  cmpw     cr6, r11, r9
0x8174FFB8  bne      cr6, 0x8174ff9c
0x8174FFBC  cmpwi    r8, 0
0x8174FFC0  beq      0x8174ffe0
0x8174FFC4  li       r5, 8
0x8174FFC8  mr       r4, r27
0x8174FFCC  bl       0x8172d590
0x8174FFD0  lbz      r11, 0x1b08(r28)
0x8174FFD4  ori      r11, r11, 2
0x8174FFD8  stb      r11, 0x1b08(r28)
0x8174FFDC  stw      r24, 0x1b0c(r29)
0x8174FFE0  lwz      r11, 0x60(r31)
0x8174FFE4  cmplw    cr6, r26, r11
0x8174FFE8  bne      cr6, 0x8175002c
0x8174FFEC  mr       r10, r25
0x8174FFF0  addi     r11, r31, 0x64
0x8174FFF4  mr       r9, r24
0x8174FFF8  cmplwi   r26, 0
0x8174FFFC  beq      0x81750024
0x81750000  add      r8, r11, r26
0x81750004  lbz      r9, 0(r11)
0x81750008  lbz      r7, 0(r10)
0x8175000C  subf.    r9, r7, r9
0x81750010  bne      0x81750024
0x81750014  addi     r11, r11, 1
0x81750018  addi     r10, r10, 1
0x8175001C  cmpw     cr6, r11, r8
0x81750020  bne      cr6, 0x81750004
0x81750024  cmpwi    r9, 0
0x81750028  beq      0x81750058
0x8175002C  stw      r26, 0x60(r31)
0x81750030  cmplwi   cr6, r26, 0
0x81750034  beq      cr6, 0x81750048
0x81750038  mr       r5, r26
0x8175003C  mr       r4, r25
0x81750040  addi     r3, r31, 0x64
0x81750044  bl       0x8172d590
0x81750048  lbz      r11, 0x1b08(r28)
0x8175004C  ori      r11, r11, 4
0x81750050  stb      r11, 0x1b08(r28)
0x81750054  stw      r24, 0x1b0c(r29)
0x81750058  lwz      r11, 0x48(r31)
0x8175005C  cmplw    cr6, r11, r23
0x81750060  beq      cr6, 0x81750078
0x81750064  stw      r23, 0x48(r31)
0x81750068  lbz      r11, 0x1b08(r28)
0x8175006C  ori      r11, r11, 8
0x81750070  stb      r11, 0x1b08(r28)
0x81750074  stw      r24, 0x1b0c(r29)
0x81750078  cmpwi    cr6, r22, 0
0x8175007C  beq      cr6, 0x81750108
0x81750080  lwz      r5, 0x1564(r29)
0x81750084  cmplwi   cr6, r5, 0
0x81750088  beq      cr6, 0x81750108
0x8175008C  lwz      r11, 0x1560(r29)
0x81750090  cmplwi   cr6, r11, 6
0x81750094  blt      cr6, 0x81750108
0x81750098  lwz      r11, 0x1b10(r29)
0x8175009C  cmplwi   cr6, r11, 0
0x817500A0  bne      cr6, 0x817500b0
0x817500A4  lwz      r11, 0x1b08(r29)
0x817500A8  cmplwi   cr6, r11, 0
0x817500AC  beq      cr6, 0x81750108
0x817500B0  mr       r8, r24
0x817500B4  addi     r11, r29, 0x7ec
0x817500B8  lwz      r10, 0(r11)
0x817500BC  addi     r7, r11, -0x5c
0x817500C0  cmplw    cr6, r5, r10
0x817500C4  blt      cr6, 0x817500dc
0x817500C8  lbz      r9, 0xa(r11)
0x817500CC  mulli    r9, r9, 0x138
0x817500D0  add      r10, r9, r10
0x817500D4  cmplw    cr6, r5, r10
0x817500D8  ble      cr6, 0x81750124
0x817500DC  addi     r8, r8, 1
0x817500E0  addi     r11, r11, 0x80
0x817500E4  cmplwi   cr6, r8, 4
0x817500E8  blt      cr6, 0x817500b8
0x817500EC  mr       r11, r24
0x817500F0  subf     r11, r29, r11
0x817500F4  mr       r3, r29
0x817500F8  addi     r11, r11, -0x790
0x817500FC  srawi    r11, r11, 7
0x81750100  addi     r4, r11, 1
0x81750104  bl       0x8174eec0
0x81750108  li       r31, 1
0x8175010C  mr       r3, r21
0x81750110  mr       r4, r20
0x81750114  bl       0x81763410
0x81750118  mr       r3, r31
0x8175011C  addi     r1, r1, 0xc0
0x81750120  b        0x8172d3f8
0x81750124  mr       r11, r7
0x81750128  b        0x817500f0
0x8175012C  li       r31, 0
0x81750130  b        0x8175010c
~~~

### 0x81750138 (size 260)
- 0x8175014C computes 0x81AC7C00

~~~asm
0x81750138  mflr     r12
0x8175013C  bl       0x8172d3c4
0x81750140  stwu     r1, -0x90(r1)
0x81750144  lis      r11, -0x7e54
0x81750148  mr       r31, r3
0x8175014C  addi     r28, r11, 0x7c00
0x81750150  mr       r29, r4
0x81750154  mr       r3, r28
0x81750158  mr       r30, r5
0x8175015C  bl       0x81763388
0x81750160  lwz      r11, 0x1564(r31)
0x81750164  mr       r27, r3
0x81750168  cmplwi   cr6, r11, 0
0x8175016C  beq      cr6, 0x81750220
0x81750170  cmpwi    cr6, r30, 0
0x81750174  beq      cr6, 0x81750204
0x81750178  lwz      r10, 0x1b2c(r31)
0x8175017C  li       r9, 0
0x81750180  li       r8, 0
0x81750184  addi     r11, r31, 0x7ec
0x81750188  stw      r9, 0x130(r10)
0x8175018C  lwz      r5, 0x1564(r31)
0x81750190  lwz      r10, 0(r11)
0x81750194  addi     r7, r11, -0x5c
0x81750198  cmplw    cr6, r5, r10
0x8175019C  blt      cr6, 0x817501b4
0x817501A0  lbz      r9, 0xa(r11)
0x817501A4  mulli    r9, r9, 0x138
0x817501A8  add      r10, r9, r10
0x817501AC  cmplw    cr6, r5, r10
0x817501B0  ble      cr6, 0x81750234
0x817501B4  addi     r8, r8, 1
0x817501B8  addi     r11, r11, 0x80
0x817501BC  cmplwi   cr6, r8, 4
0x817501C0  blt      cr6, 0x81750190
0x817501C4  li       r11, 0
0x817501C8  lbz      r10, 2(r5)
0x817501CC  cmplwi   cr6, r10, 6
0x817501D0  blt      cr6, 0x81750204
0x817501D4  stw      r29, 0x54(r1)
0x817501D8  subf     r11, r31, r11
0x817501DC  li       r10, 0
0x817501E0  addi     r11, r11, -0x790
0x817501E4  li       r9, 0
0x817501E8  srawi    r11, r11, 7
0x817501EC  li       r8, 4
0x817501F0  addi     r7, r1, 0x54
0x817501F4  li       r6, 0x1053
0x817501F8  addi     r4, r11, 1
0x817501FC  mr       r3, r31
0x81750200  bl       0x8174ed98
0x81750204  lwz      r3, 0x1b2c(r31)
0x81750208  lwz      r11, 4(r3)
0x8175020C  cmplw    cr6, r11, r29
0x81750210  bne      cr6, 0x81750220
0x81750214  li       r5, 0x12c
0x81750218  li       r4, 0
0x8175021C  bl       0x8172d4f0
0x81750220  mr       r4, r27
0x81750224  mr       r3, r28
0x81750228  bl       0x81763410
0x8175022C  addi     r1, r1, 0x90
0x81750230  b        0x8172d414
0x81750234  mr       r11, r7
0x81750238  b        0x817501c8
~~~

### 0x81750240 (size 244)
- 0x81750254 computes 0x81AC7C00

~~~asm
0x81750240  mflr     r12
0x81750244  bl       0x8172d3c0
0x81750248  stwu     r1, -0x90(r1)
0x8175024C  lis      r11, -0x7e54
0x81750250  mr       r31, r3
0x81750254  addi     r27, r11, 0x7c00
0x81750258  mr       r30, r4
0x8175025C  mr       r3, r27
0x81750260  mr       r29, r5
0x81750264  mr       r28, r6
0x81750268  bl       0x81763388
0x8175026C  lwz      r11, 0x1564(r31)
0x81750270  mr       r26, r3
0x81750274  cmplwi   cr6, r11, 0
0x81750278  beq      cr6, 0x81750318
0x8175027C  lwz      r11, 0x1b2c(r31)
0x81750280  mr       r5, r28
0x81750284  mr       r4, r29
0x81750288  stw      r30, 0x130(r11)
0x8175028C  lwz      r11, 0x1b2c(r31)
0x81750290  addi     r3, r11, 0x134
0x81750294  bl       0x8172d590
0x81750298  lwz      r5, 0x1564(r31)
0x8175029C  li       r8, 0
0x817502A0  addi     r11, r31, 0x7ec
0x817502A4  lwz      r10, 0(r11)
0x817502A8  addi     r7, r11, -0x5c
0x817502AC  cmplw    cr6, r5, r10
0x817502B0  blt      cr6, 0x817502c8
0x817502B4  lbz      r9, 0xa(r11)
0x817502B8  mulli    r9, r9, 0x138
0x817502BC  add      r10, r9, r10
0x817502C0  cmplw    cr6, r5, r10
0x817502C4  ble      cr6, 0x8175032c
0x817502C8  addi     r8, r8, 1
0x817502CC  addi     r11, r11, 0x80
0x817502D0  cmplwi   cr6, r8, 4
0x817502D4  blt      cr6, 0x817502a4
0x817502D8  li       r11, 0
0x817502DC  lbz      r10, 2(r5)
0x817502E0  cmplwi   cr6, r10, 6
0x817502E4  blt      cr6, 0x81750318
0x817502E8  subf     r11, r31, r11
0x817502EC  lwz      r7, 0x1b2c(r31)
0x817502F0  li       r10, 0
0x817502F4  addi     r11, r11, -0x790
0x817502F8  li       r9, 0
0x817502FC  srawi    r11, r11, 7
0x81750300  li       r8, 0x404
0x81750304  addi     r7, r7, 0x130
0x81750308  li       r6, 0xf53
0x8175030C  addi     r4, r11, 1
0x81750310  mr       r3, r31
0x81750314  bl       0x8174ed98
0x81750318  mr       r4, r26
0x8175031C  mr       r3, r27
0x81750320  bl       0x81763410
0x81750324  addi     r1, r1, 0x90
0x81750328  b        0x8172d410
0x8175032C  mr       r11, r7
0x81750330  b        0x817502dc
~~~

### 0x81750338 (size 372)
- 0x817503A0 computes 0x81AC7C00

~~~asm
0x81750338  mflr     r12
0x8175033C  bl       0x8172d3b8
0x81750340  stwu     r1, -0xa0(r1)
0x81750344  lwz      r11, 0x1560(r3)
0x81750348  mr       r31, r3
0x8175034C  li       r27, 0
0x81750350  cmplwi   cr6, r11, 4
0x81750354  bne      cr6, 0x8175039c
0x81750358  lwz      r10, 0x1b18(r3)
0x8175035C  lwz      r11, 0x58(r3)
0x81750360  addi     r9, r11, 0x19
0x81750364  lwz      r8, 0xa48(r10)
0x81750368  b        0x8175037c
0x8175036C  cmplw    cr6, r11, r9
0x81750370  bgt      cr6, 0x81750384
0x81750374  lwz      r8, 0x1b18(r31)
0x81750378  lwz      r8, 0xa48(r8)
0x8175037C  cmpwi    cr6, r8, 0x103
0x81750380  beq      cr6, 0x8175036c
0x81750384  lwz      r3, 0xa50(r10)
0x81750388  cmplwi   cr6, r3, 0
0x8175038C  beq      cr6, 0x8175039c
0x81750390  bl       0x81a72184
0x81750394  lwz      r11, 0x1b18(r31)
0x81750398  stw      r27, 0xa50(r11)
0x8175039C  lis      r11, -0x7e54
0x817503A0  addi     r25, r11, 0x7c00
0x817503A4  mr       r3, r25
0x817503A8  bl       0x81763388
0x817503AC  lwz      r11, 0x1b1c(r31)
0x817503B0  lis      r10, 0x4000
0x817503B4  stw      r27, 0x1560(r31)
0x817503B8  rlwinm   r11, r11, 0, 0, 3
0x817503BC  stw      r27, 0x1564(r31)
0x817503C0  mr       r24, r3
0x817503C4  cmplw    cr6, r11, r10
0x817503C8  bne      cr6, 0x817503d0
0x817503CC  stw      r27, 0x1b1c(r31)
0x817503D0  addi     r29, r31, 0x15b4
0x817503D4  stw      r27, 0x1b28(r31)
0x817503D8  li       r26, 4
0x817503DC  mr       r30, r29
0x817503E0  li       r28, 3
0x817503E4  lwz      r3, 0(r30)
0x817503E8  cmplwi   cr6, r3, 0
0x817503EC  beq      cr6, 0x817503f4
0x817503F0  bl       0x81a72184
0x817503F4  addic.   r28, r28, -1
0x817503F8  addi     r30, r30, 4
0x817503FC  bne      0x817503e4
0x81750400  addic.   r26, r26, -1
0x81750404  addi     r29, r29, 0x168
0x81750408  bne      0x817503dc
0x8175040C  li       r5, 0x5a0
0x81750410  li       r4, 0
0x81750414  addi     r3, r31, 0x1568
0x81750418  bl       0x8172d4f0
0x8175041C  lwz      r3, 0x1b18(r31)
0x81750420  li       r11, -1
0x81750424  stw      r27, 0x1b08(r31)
0x81750428  stw      r27, 0x1b0c(r31)
0x8175042C  cmplwi   cr6, r3, 0
0x81750430  stw      r27, 0x1b10(r31)
0x81750434  stw      r11, 0x1b14(r31)
0x81750438  beq      cr6, 0x81750448
0x8175043C  li       r5, 0xa54
0x81750440  li       r4, 0
0x81750444  bl       0x8172d4f0
0x81750448  lwz      r3, 0x1b2c(r31)
0x8175044C  cmplwi   cr6, r3, 0
0x81750450  beq      cr6, 0x81750460
0x81750454  li       r5, 0x534
0x81750458  li       r4, 0
0x8175045C  bl       0x8172d4f0
0x81750460  lis      r4, 0x2000
0x81750464  li       r5, 1
0x81750468  ori      r4, r4, 0x80
0x8175046C  mr       r3, r31
0x81750470  bl       0x81744488
0x81750474  mr       r11, r27
0x81750478  addi     r30, r11, 1
0x8175047C  li       r5, 1
0x81750480  mr       r4, r30
0x81750484  mr       r3, r31
0x81750488  bl       0x8174f6b8
0x8175048C  mr       r11, r30
0x81750490  cmplwi   cr6, r30, 4
0x81750494  blt      cr6, 0x81750478
0x81750498  mr       r3, r25
0x8175049C  mr       r4, r24
0x817504A0  bl       0x81763410
0x817504A4  addi     r1, r1, 0xa0
0x817504A8  b        0x8172d408
~~~

### 0x817504B0 (size 220)
- 0x817504E8 computes 0x81AC7C00

~~~asm
0x817504B0  mflr     r12
0x817504B4  bl       0x8172d3ac
0x817504B8  stwu     r1, -0xb0(r1)
0x817504BC  mr       r30, r4
0x817504C0  mr       r28, r3
0x817504C4  mr       r26, r5
0x817504C8  mulli    r5, r5, 0x78
0x817504CC  li       r4, 0
0x817504D0  mr       r3, r30
0x817504D4  mr       r22, r6
0x817504D8  li       r23, 0
0x817504DC  li       r24, 0
0x817504E0  bl       0x8172d4f0
0x817504E4  lis      r11, -0x7e54
0x817504E8  addi     r27, r11, 0x7c00
0x817504EC  mr       r3, r27
0x817504F0  bl       0x81763388
0x817504F4  mr       r21, r3
0x817504F8  li       r29, 0
0x817504FC  slwi     r11, r29, 7
0x81750500  add      r11, r11, r28
0x81750504  addi     r10, r11, 0x790
0x81750508  lwz      r31, 0x7ec(r11)
0x8175050C  lbz      r25, 0x7f6(r11)
0x81750510  cmplwi   cr6, r31, 0
0x81750514  beq      cr6, 0x81750564
0x81750518  cmplwi   cr6, r25, 0
0x8175051C  beq      cr6, 0x81750564
0x81750520  lbz      r11, 2(r31)
0x81750524  cmplwi   r11, 0
0x81750528  beq      0x81750558
0x8175052C  cmplw    cr6, r24, r26
0x81750530  bge      cr6, 0x81750550
0x81750534  mr       r6, r30
0x81750538  addi     r5, r29, 1
0x8175053C  mr       r4, r31
0x81750540  mr       r3, r28
0x81750544  bl       0x8174e230
0x81750548  addi     r30, r30, 0x78
0x8175054C  b        0x81750554
0x81750550  li       r23, 0x2747
0x81750554  addi     r24, r24, 1
0x81750558  addic.   r25, r25, -1
0x8175055C  addi     r31, r31, 0x138
0x81750560  bne      0x81750520
0x81750564  addi     r29, r29, 1
0x81750568  cmplwi   cr6, r29, 4
0x8175056C  blt      cr6, 0x817504fc
0x81750570  stw      r24, 0(r22)
0x81750574  mr       r3, r27
0x81750578  mr       r4, r21
0x8175057C  bl       0x81763410
0x81750580  mr       r3, r23
0x81750584  addi     r1, r1, 0xb0
0x81750588  b        0x8172d3fc
~~~

### 0x81750590 (size 136)
- 0x817505BC computes 0x81AC7C00

~~~asm
0x81750590  mflr     r12
0x81750594  bl       0x8172d3c4
0x81750598  stwu     r1, -0x90(r1)
0x8175059C  mr       r31, r4
0x817505A0  lwz      r27, 0(r4)
0x817505A4  mr       r30, r3
0x817505A8  li       r5, 0x78
0x817505AC  li       r4, 0
0x817505B0  mr       r3, r31
0x817505B4  bl       0x8172d4f0
0x817505B8  lis      r11, -0x7e54
0x817505BC  addi     r29, r11, 0x7c00
0x817505C0  mr       r3, r29
0x817505C4  bl       0x81763388
0x817505C8  mr       r28, r3
0x817505CC  addi     r5, r1, 0x50
0x817505D0  mr       r4, r27
0x817505D4  mr       r3, r30
0x817505D8  bl       0x8174a5a0
0x817505DC  or.      r4, r3, r3
0x817505E0  beq      0x817505fc
0x817505E4  mr       r6, r31
0x817505E8  lwz      r5, 0x50(r1)
0x817505EC  mr       r3, r30
0x817505F0  bl       0x8174e230
0x817505F4  li       r31, 0
0x817505F8  b        0x81750600
0x817505FC  li       r31, 0x2726
0x81750600  mr       r3, r29
0x81750604  mr       r4, r28
0x81750608  bl       0x81763410
0x8175060C  mr       r3, r31
0x81750610  addi     r1, r1, 0x90
0x81750614  b        0x8172d414
~~~

### 0x81750618 (size 420)
- 0x8175062C computes 0x81AC7C00

~~~asm
0x81750618  mflr     r12
0x8175061C  bl       0x8172d3b8
0x81750620  stwu     r1, -0xb0(r1)
0x81750624  lis      r11, -0x7e54
0x81750628  mr       r27, r3
0x8175062C  addi     r25, r11, 0x7c00
0x81750630  mr       r31, r5
0x81750634  mr       r3, r25
0x81750638  mr       r30, r6
0x8175063C  bl       0x81763388
0x81750640  mr       r24, r3
0x81750644  cmplwi   cr6, r31, 0
0x81750648  beq      cr6, 0x817506d4
0x8175064C  lwz      r11, 0(r31)
0x81750650  cmplwi   cr6, r11, 0x10
0x81750654  bge      cr6, 0x81750660
0x81750658  li       r31, 0x2726
0x8175065C  b        0x817507a4
0x81750660  lwz      r11, 0x77c(r27)
0x81750664  addi     r26, r27, 0x77c
0x81750668  cmplwi   cr6, r11, 0
0x8175066C  ble      cr6, 0x81750678
0x81750670  li       r31, 0x2735
0x81750674  b        0x817507a4
0x81750678  lis      r11, -0x71fc
0x8175067C  ld       r11, -0x79d0(r11)
0x81750680  rlwinm   r11, r11, 0, 0x1e, 0x1e
0x81750684  cmpldi   cr6, r11, 0
0x81750688  li       r11, 1
0x8175068C  bne      cr6, 0x81750694
0x81750690  li       r11, 0
0x81750694  clrlwi.  r11, r11, 0x18
0x81750698  bne      0x817506a4
0x8175069C  li       r31, 0x271d
0x817506A0  b        0x817507a4
0x817506A4  lwz      r11, 0(r31)
0x817506A8  addi     r10, r1, 0x50
0x817506AC  lwz      r9, 4(r31)
0x817506B0  li       r8, 0x10
0x817506B4  lwz      r7, 8(r31)
0x817506B8  lwz      r6, 0xc(r31)
0x817506BC  stw      r11, 0(r10)
0x817506C0  stw      r9, 4(r10)
0x817506C4  stw      r7, 8(r10)
0x817506C8  stw      r6, 0xc(r10)
0x817506CC  stw      r8, 0x50(r1)
0x817506D0  b        0x817506f8
0x817506D4  lwz      r11, 0x77c(r27)
0x817506D8  addi     r26, r27, 0x77c
0x817506DC  cmplwi   cr6, r11, 0
0x817506E0  beq      cr6, 0x817507a0
0x817506E4  addi     r11, r1, 0x50
0x817506E8  li       r10, 0
0x817506EC  li       r9, 0
0x817506F0  std      r10, 0(r11)
0x817506F4  std      r9, 8(r11)
0x817506F8  clrlwi.  r11, r30, 0x1f
0x817506FC  beq      0x8175077c
0x81750700  li       r4, 0
0x81750704  mr       r3, r27
0x81750708  bl       0x817443c0
0x8175070C  li       r11, 0
0x81750710  addi     r31, r27, 0x7ec
0x81750714  lwz      r10, 0(r31)
0x81750718  addi     r28, r11, 1
0x8175071C  cmplwi   cr6, r10, 0
0x81750720  beq      cr6, 0x8175076c
0x81750724  lbz      r10, 0xa(r31)
0x81750728  lwz      r11, 0(r31)
0x8175072C  mulli    r10, r10, 0x138
0x81750730  add      r29, r10, r11
0x81750734  mr       r30, r11
0x81750738  cmplw    cr6, r11, r29
0x8175073C  bge      cr6, 0x8175076c
0x81750740  lbz      r11, 2(r30)
0x81750744  cmplwi   r11, 0
0x81750748  beq      0x81750760
0x8175074C  lis      r6, 0x500
0x81750750  mr       r5, r30
0x81750754  mr       r4, r28
0x81750758  mr       r3, r27
0x8175075C  bl       0x8174f4d0
0x81750760  addi     r30, r30, 0x138
0x81750764  cmplw    cr6, r30, r29
0x81750768  blt      cr6, 0x81750740
0x8175076C  mr       r11, r28
0x81750770  addi     r31, r31, 0x80
0x81750774  cmplwi   cr6, r28, 4
0x81750778  blt      cr6, 0x81750714
0x8175077C  addi     r11, r1, 0x50
0x81750780  lwz      r10, 0(r11)
0x81750784  lwz      r9, 4(r11)
0x81750788  lwz      r8, 8(r11)
0x8175078C  lwz      r11, 0xc(r11)
0x81750790  stw      r10, 0(r26)
0x81750794  stw      r9, 4(r26)
0x81750798  stw      r8, 8(r26)
0x8175079C  stw      r11, 0xc(r26)
0x817507A0  li       r31, 0
0x817507A4  mr       r3, r25
0x817507A8  mr       r4, r24
0x817507AC  bl       0x81763410
0x817507B0  mr       r3, r31
0x817507B4  addi     r1, r1, 0xb0
0x817507B8  b        0x8172d408
~~~

### 0x817507C0 (size 180)
- 0x81750820 computes 0x81AC7C00

~~~asm
0x817507C0  mflr     r12
0x817507C4  bl       0x8172d3cc
0x817507C8  stwu     r1, -0x70(r1)
0x817507CC  lwz      r11, 0(r3)
0x817507D0  mr       r31, r3
0x817507D4  mr       r30, r5
0x817507D8  rlwinm.  r10, r11, 0, 0xa, 0xa
0x817507DC  beq      0x8175085c
0x817507E0  rlwinm.  r11, r11, 0, 7, 7
0x817507E4  bne      0x8175085c
0x817507E8  li       r5, 0
0x817507EC  bl       0x8174f6b8
0x817507F0  cmpwi    cr6, r30, 0
0x817507F4  beq      cr6, 0x8175080c
0x817507F8  li       r6, 0
0x817507FC  li       r5, 0
0x81750800  li       r4, 0
0x81750804  mr       r3, r31
0x81750808  bl       0x8175d6e8
0x8175080C  li       r4, 1
0x81750810  mr       r3, r31
0x81750814  bl       0x81761988
0x81750818  lis      r11, -0x7e54
0x8175081C  lis      r10, -0x7e54
0x81750820  addi     r29, r11, 0x7c00
0x81750824  mr       r3, r29
0x81750828  lbz      r4, 0x7c18(r10)
0x8175082C  bl       0x81763410
0x81750830  mr       r3, r31
0x81750834  bl       0x81748658
0x81750838  mr       r3, r29
0x8175083C  bl       0x81763388
0x81750840  cmpwi    cr6, r30, 0
0x81750844  beq      cr6, 0x8175086c
0x81750848  mr       r3, r31
0x8175084C  bl       0x8175df68
0x81750850  lis      r4, 0x100
0x81750854  mr       r3, r31
0x81750858  bl       0x817424b0
0x8175085C  cmpwi    cr6, r30, 0
0x81750860  beq      cr6, 0x8175086c
0x81750864  mr       r3, r31
0x81750868  bl       0x817607e0
0x8175086C  addi     r1, r1, 0x70
0x81750870  b        0x8172d41c
~~~

### 0x81751058 (size 1032)
- 0x81751158 computes 0x81AC7C00

~~~asm
0x81751058  mflr     r12
0x8175105C  bl       0x8172d3a0
0x81751060  stwu     r1, -0x1b0(r1)
0x81751064  li       r21, 0
0x81751068  mr       r25, r3
0x8175106C  mr       r27, r4
0x81751070  mr       r23, r5
0x81751074  mr       r29, r6
0x81751078  mr       r30, r7
0x8175107C  mr       r26, r8
0x81751080  mr       r18, r9
0x81751084  cmplwi   cr6, r8, 0
0x81751088  mr       r24, r21
0x8175108C  mr       r20, r21
0x81751090  beq      cr6, 0x8175114c
0x81751094  lbz      r11, 0(r7)
0x81751098  rlwinm   r11, r11, 0, 0, 0x1a
0x8175109C  cmplwi   cr6, r11, 0x80
0x817510A0  beq      cr6, 0x81751128
0x817510A4  cmplwi   cr6, r11, 0xe0
0x817510A8  beq      cr6, 0x817510f4
0x817510AC  cmplwi   cr6, r11, 0
0x817510B0  beq      cr6, 0x817510c8
0x817510B4  cmplwi   cr6, r11, 0x40
0x817510B8  beq      cr6, 0x817510c8
0x817510BC  li       r3, 0x2726
0x817510C0  addi     r1, r1, 0x1b0
0x817510C4  b        0x8172d3f0
0x817510C8  li       r3, 0xe
0x817510CC  bl       0x81a72254
0x817510D0  lbz      r11, 0(r30)
0x817510D4  cmpwi    r3, 0
0x817510D8  beq      0x817510ec
0x817510DC  rlwinm   r11, r11, 0, 0, 0x1a
0x817510E0  cmplwi   cr6, r11, 0x40
0x817510E4  beq      cr6, 0x817510f4
0x817510E8  b        0x817510bc
0x817510EC  rlwinm.  r11, r11, 0, 0, 0x1a
0x817510F0  bne      0x817510bc
0x817510F4  cmplwi   cr6, r11, 0x80
0x817510F8  beq      cr6, 0x81751128
0x817510FC  cmplwi   cr6, r11, 0xe0
0x81751100  beq      cr6, 0x81751128
0x81751104  li       r4, 0x60
0x81751108  addi     r3, r1, 0x70
0x8175110C  bl       0x81a72714
0x81751110  li       r6, 0
0x81751114  addi     r5, r1, 0xd0
0x81751118  addi     r4, r1, 0x70
0x8175111C  li       r3, 0
0x81751120  bl       0x81a733b4
0x81751124  b        0x81751154
0x81751128  li       r5, 0x60
0x8175112C  li       r4, 0
0x81751130  addi     r3, r1, 0x70
0x81751134  bl       0x8172d4f0
0x81751138  li       r5, 0x60
0x8175113C  li       r4, 0
0x81751140  addi     r3, r1, 0xd0
0x81751144  bl       0x8172d4f0
0x81751148  b        0x81751154
0x8175114C  stw      r21, 0x70(r1)
0x81751150  stw      r21, 0xd0(r1)
0x81751154  lis      r11, -0x7e54
0x81751158  addi     r22, r11, 0x7c00
0x8175115C  mr       r3, r22
0x81751160  bl       0x81763388
0x81751164  slwi     r11, r23, 7
0x81751168  mr       r19, r3
0x8175116C  add      r11, r11, r25
0x81751170  addi     r31, r11, 0x710
0x81751174  lwz      r11, 0x768(r11)
0x81751178  cmplwi   cr6, r11, 0
0x8175117C  bne      cr6, 0x81751198
0x81751180  li       r31, 0x276d
0x81751184  mr       r3, r22
0x81751188  mr       r4, r19
0x8175118C  bl       0x81763410
0x81751190  mr       r3, r31
0x81751194  b        0x817510c0
0x81751198  addi     r5, r1, 0x60
0x8175119C  mr       r4, r29
0x817511A0  mr       r3, r25
0x817511A4  bl       0x8174a098
0x817511A8  or.      r28, r3, r3
0x817511AC  bne      0x817511b8
0x817511B0  li       r31, 0x2726
0x817511B4  b        0x81751184
0x817511B8  lwz      r11, 0x60(r1)
0x817511BC  cmpw     cr6, r23, r11
0x817511C0  bne      cr6, 0x817511b0
0x817511C4  cmplwi   cr6, r30, 0
0x817511C8  beq      cr6, 0x817511ec
0x817511CC  addi     r5, r1, 0x60
0x817511D0  mr       r4, r30
0x817511D4  mr       r3, r25
0x817511D8  bl       0x8174a098
0x817511DC  or.      r24, r3, r3
0x817511E0  cmplwi   cr6, r26, 0
0x817511E4  bne      0x81751204
0x817511E8  beq      cr6, 0x817511b0
0x817511EC  mr       r3, r25
0x817511F0  lwz      r4, 0xf0(r28)
0x817511F4  bl       0x81759ca0
0x817511F8  stw      r21, 0xf0(r28)
0x817511FC  lwz      r3, 0x1554(r25)
0x81751200  b        0x81751234
0x81751204  beq      cr6, 0x81751210
0x81751208  li       r31, 0x2735
0x8175120C  b        0x81751184
0x81751210  lwz      r11, 0x60(r1)
0x81751214  cmpw     cr6, r27, r11
0x81751218  bne      cr6, 0x817511b0
0x8175121C  cmplw    cr6, r24, r28
0x81751220  b        0x817511e8
0x81751224  lwz      r11, 4(r3)
0x81751228  cmplw    cr6, r11, r28
0x8175122C  beq      cr6, 0x81751240
0x81751230  lwz      r3, 0(r3)
0x81751234  cmplwi   cr6, r3, 0
0x81751238  bne      cr6, 0x81751224
0x8175123C  mr       r3, r21
0x81751240  cmplwi   cr6, r26, 0
0x81751244  beq      cr6, 0x817512d0
0x81751248  li       r5, 8
0x8175124C  mr       r4, r30
0x81751250  mr       r3, r28
0x81751254  mr       r24, r28
0x81751258  bl       0x8172d590
0x8175125C  addi     r31, r28, 0x30
0x81751260  addi     r4, r1, 0x70
0x81751264  li       r5, 0x60
0x81751268  mr       r3, r31
0x8175126C  bl       0x8172d590
0x81751270  addi     r3, r28, 0x90
0x81751274  addi     r4, r1, 0xd0
0x81751278  li       r5, 0x60
0x8175127C  bl       0x8172d590
0x81751280  lbz      r11, 0(r30)
0x81751284  rlwinm   r11, r11, 0, 0, 0x1a
0x81751288  cmplwi   cr6, r11, 0x80
0x8175128C  bne      cr6, 0x8175129c
0x81751290  mr       r10, r31
0x81751294  li       r11, 0x10
0x81751298  b        0x817512a4
0x8175129C  mr       r10, r21
0x817512A0  mr       r11, r21
0x817512A4  li       r9, 0x18
0x817512A8  stw      r11, 0x54(r1)
0x817512AC  addi     r8, r28, 0x18
0x817512B0  li       r7, 0x10
0x817512B4  addi     r6, r28, 8
0x817512B8  mr       r5, r26
0x817512BC  mr       r4, r30
0x817512C0  mr       r3, r25
0x817512C4  bl       0x8174a128
0x817512C8  li       r26, 0x121
0x817512CC  b        0x81751394
0x817512D0  lhz      r11, 0x60(r31)
0x817512D4  cmplwi   cr6, r3, 0
0x817512D8  lwz      r10, 0x58(r31)
0x817512DC  addis    r11, r11, 1
0x817512E0  addi     r11, r11, -1
0x817512E4  clrlwi   r9, r11, 0x10
0x817512E8  mulli    r11, r9, 0xf4
0x817512EC  sth      r9, 0x60(r31)
0x817512F0  add      r26, r11, r10
0x817512F4  beq      cr6, 0x81751364
0x817512F8  cmplwi   cr6, r24, 0
0x817512FC  beq      cr6, 0x81751334
0x81751300  lwz      r11, 0x1554(r25)
0x81751304  b        0x81751318
0x81751308  lwz      r10, 4(r11)
0x8175130C  cmplw    cr6, r10, r24
0x81751310  beq      cr6, 0x81751324
0x81751314  lwz      r11, 0(r11)
0x81751318  cmplwi   cr6, r11, 0
0x8175131C  bne      cr6, 0x81751308
0x81751320  mr       r11, r21
0x81751324  cmplwi   cr6, r11, 0
0x81751328  bne      cr6, 0x81751334
0x8175132C  stw      r24, 4(r3)
0x81751330  mr       r3, r21
0x81751334  cmplwi   cr6, r3, 0
0x81751338  beq      cr6, 0x81751364
0x8175133C  lwz      r11, 0x1554(r25)
0x81751340  cmplw    cr6, r11, r3
0x81751344  beq      cr6, 0x817513fc
0x81751348  mr       r10, r11
0x8175134C  lwz      r11, 0(r11)
0x81751350  cmplw    cr6, r11, r3
0x81751354  bne      cr6, 0x81751348
0x81751358  lwz      r11, 0(r3)
0x8175135C  stw      r11, 0(r10)
0x81751360  bl       0x81a72734
0x81751364  li       r5, 0xf4
0x81751368  mr       r4, r26
0x8175136C  mr       r3, r28
0x81751370  bl       0x8172d590
0x81751374  cmplw    cr6, r26, r24
0x81751378  bne      cr6, 0x81751380
0x8175137C  mr       r24, r28
0x81751380  lwz      r11, 0xf0(r26)
0x81751384  cmplwi   cr6, r11, 0
0x81751388  beq      cr6, 0x81751394
0x8175138C  stw      r28, 4(r11)
0x81751390  stw      r21, 0xf0(r26)
0x81751394  addi     r29, r25, 0x7f6
0x81751398  li       r27, 4
0x8175139C  lwz      r31, -0xa(r29)
0x817513A0  cmplwi   cr6, r31, 0
0x817513A4  beq      cr6, 0x8175142c
0x817513A8  lbz      r30, 0(r29)
0x817513AC  cmplwi   r30, 0
0x817513B0  beq      0x8175142c
0x817513B4  lbz      r11, 2(r31)
0x817513B8  cmplwi   r11, 0
0x817513BC  beq      0x81751420
0x817513C0  lhz      r11, 0(r31)
0x817513C4  andi.    r11, r11, 0x83
0x817513C8  cmplwi   r11, 0
0x817513CC  beq      0x81751420
0x817513D0  lwz      r11, 0xc8(r31)
0x817513D4  cmplw    cr6, r11, r28
0x817513D8  bne      cr6, 0x81751414
0x817513DC  cmpwi    cr6, r18, 0
0x817513E0  beq      cr6, 0x81751408
0x817513E4  lis      r6, 0x100
0x817513E8  mr       r5, r31
0x817513EC  mr       r4, r23
0x817513F0  mr       r3, r25
0x817513F4  bl       0x8174f658
0x817513F8  b        0x81751420
0x817513FC  lwz      r11, 0(r3)
0x81751400  stw      r11, 0x1554(r25)
0x81751404  b        0x81751360
0x81751408  stw      r24, 0xc8(r31)
0x8175140C  addi     r20, r20, 1
0x81751410  b        0x81751420
0x81751414  cmplw    cr6, r11, r26
0x81751418  bne      cr6, 0x81751420
0x8175141C  stw      r28, 0xc8(r31)
0x81751420  addic.   r30, r30, -1
0x81751424  addi     r31, r31, 0x138
0x81751428  bne      0x817513b4
0x8175142C  addic.   r27, r27, -1
0x81751430  addi     r29, r29, 0x80
0x81751434  bne      0x8175139c
0x81751438  lwz      r11, 0x1550(r25)
0x8175143C  cmplwi   cr6, r20, 0
0x81751440  addi     r11, r11, 1
0x81751444  stw      r11, 0x1550(r25)
0x81751448  beq      cr6, 0x81751458
0x8175144C  lwz      r11, 0x154c(r25)
0x81751450  addi     r11, r11, 1
0x81751454  stw      r11, 0x154c(r25)
0x81751458  mr       r31, r21
0x8175145C  b        0x81751184
~~~

### 0x81751460 (size 212)
- 0x81751474 computes 0x81AC7C00

~~~asm
0x81751460  mflr     r12
0x81751464  bl       0x8172d3c4
0x81751468  stwu     r1, -0x90(r1)
0x8175146C  lis      r11, -0x7e54
0x81751470  mr       r31, r3
0x81751474  addi     r29, r11, 0x7c00
0x81751478  mr       r30, r4
0x8175147C  mr       r3, r29
0x81751480  mr       r27, r5
0x81751484  bl       0x81763388
0x81751488  mr       r28, r3
0x8175148C  addi     r5, r1, 0x50
0x81751490  mr       r4, r27
0x81751494  mr       r3, r31
0x81751498  bl       0x8174a5a0
0x8175149C  or.      r5, r3, r3
0x817514A0  bne      0x817514bc
0x817514A4  mr       r3, r29
0x817514A8  mr       r4, r28
0x817514AC  bl       0x81763410
0x817514B0  li       r3, 0x2726
0x817514B4  addi     r1, r1, 0x90
0x817514B8  b        0x8172d414
0x817514BC  lwz      r11, 0x50(r1)
0x817514C0  cmpw     cr6, r30, r11
0x817514C4  bne      cr6, 0x817514a4
0x817514C8  lwz      r11, 0x1564(r31)
0x817514CC  cmplw    cr6, r5, r11
0x817514D0  beq      cr6, 0x817514a4
0x817514D4  lhz      r11, 0(r5)
0x817514D8  andi.    r11, r11, 0x83
0x817514DC  cmplwi   r11, 0
0x817514E0  bne      0x817514f8
0x817514E4  lis      r6, 0x100
0x817514E8  mr       r4, r30
0x817514EC  mr       r3, r31
0x817514F0  bl       0x8174f658
0x817514F4  b        0x8175152c
0x817514F8  lbz      r11, 2(r5)
0x817514FC  cmplwi   cr6, r11, 1
0x81751500  bne      cr6, 0x8175151c
0x81751504  li       r31, 0x2726
0x81751508  mr       r3, r29
0x8175150C  mr       r4, r28
0x81751510  bl       0x81763410
0x81751514  mr       r3, r31
0x81751518  b        0x817514b4
0x8175151C  lis      r6, 0x100
0x81751520  mr       r4, r30
0x81751524  mr       r3, r31
0x81751528  bl       0x8174f4d0
0x8175152C  li       r31, 0
0x81751530  b        0x81751508
~~~

### 0x81751538 (size 80)
- 0x8175154C computes 0x81AC7C00

~~~asm
0x81751538  mflr     r12
0x8175153C  bl       0x8172d3c8
0x81751540  stwu     r1, -0x80(r1)
0x81751544  lis      r11, -0x7e54
0x81751548  mr       r29, r3
0x8175154C  addi     r30, r11, 0x7c00
0x81751550  mr       r31, r4
0x81751554  mr       r3, r30
0x81751558  bl       0x81763388
0x8175155C  mr       r28, r3
0x81751560  cmplwi   cr6, r31, 0
0x81751564  bne      cr6, 0x81751570
0x81751568  mr       r3, r29
0x8175156C  bl       0x81750338
0x81751570  stw      r31, 0x155c(r29)
0x81751574  mr       r3, r30
0x81751578  mr       r4, r28
0x8175157C  bl       0x81763410
0x81751580  addi     r1, r1, 0x80
0x81751584  b        0x8172d418
~~~

### 0x81751588 (size 632)
- 0x81751758 computes 0x81AC7C00

~~~asm
0x81751588  mflr     r12
0x8175158C  bl       0x8172d3bc
0x81751590  stwu     r1, -0x90(r1)
0x81751594  mr       r31, r3
0x81751598  mr       r27, r4
0x8175159C  mr       r25, r5
0x817515A0  bl       0x817507c0
0x817515A4  slwi     r11, r27, 7
0x817515A8  li       r26, 0
0x817515AC  add      r11, r11, r31
0x817515B0  addi     r30, r11, 0x710
0x817515B4  lwz      r11, 0(r31)
0x817515B8  rlwinm.  r11, r11, 0, 0xa, 0xa
0x817515BC  beq      0x817517c4
0x817515C0  cmpwi    cr6, r25, 0
0x817515C4  beq      cr6, 0x817515e8
0x817515C8  mr       r3, r31
0x817515CC  bl       0x81762908
0x817515D0  mr       r3, r31
0x817515D4  bl       0x8175c1c8
0x817515D8  mr       r3, r31
0x817515DC  bl       0x8174f450
0x817515E0  mr       r3, r31
0x817515E4  bl       0x8174d190
0x817515E8  li       r5, 0
0x817515EC  li       r4, 0
0x817515F0  mr       r3, r31
0x817515F4  bl       0x81760580
0x817515F8  mr       r4, r27
0x817515FC  mr       r3, r31
0x81751600  bl       0x8175a1f8
0x81751604  mr       r4, r27
0x81751608  mr       r3, r31
0x8175160C  bl       0x817567a0
0x81751610  lwz      r11, 0x5c(r30)
0x81751614  cmplwi   cr6, r11, 0
0x81751618  beq      cr6, 0x817516dc
0x8175161C  lwz      r10, 0x1564(r31)
0x81751620  cmplw    cr6, r10, r11
0x81751624  blt      cr6, 0x81751644
0x81751628  lbz      r9, 0x66(r30)
0x8175162C  mulli    r9, r9, 0x138
0x81751630  add      r11, r9, r11
0x81751634  cmplw    cr6, r10, r11
0x81751638  bge      cr6, 0x81751644
0x8175163C  mr       r3, r31
0x81751640  bl       0x81750338
0x81751644  lwz      r11, 0x5c(r30)
0x81751648  lwz      r10, 0x1b28(r31)
0x8175164C  cmplw    cr6, r10, r11
0x81751650  blt      cr6, 0x81751670
0x81751654  lbz      r9, 0x66(r30)
0x81751658  mulli    r9, r9, 0x138
0x8175165C  add      r11, r9, r11
0x81751660  cmplw    cr6, r10, r11
0x81751664  bge      cr6, 0x81751670
0x81751668  stw      r26, 0x1b1c(r31)
0x8175166C  stw      r26, 0x1b28(r31)
0x81751670  lwz      r11, 0x5c(r30)
0x81751674  lwz      r10, 0x1534(r31)
0x81751678  cmplw    cr6, r10, r11
0x8175167C  blt      cr6, 0x81751698
0x81751680  lbz      r9, 0x66(r30)
0x81751684  mulli    r9, r9, 0x138
0x81751688  add      r11, r9, r11
0x8175168C  cmplw    cr6, r10, r11
0x81751690  bge      cr6, 0x81751698
0x81751694  stw      r26, 0x1534(r31)
0x81751698  lbz      r29, 0x66(r30)
0x8175169C  lwz      r28, 0x5c(r30)
0x817516A0  cmplwi   r29, 0
0x817516A4  beq      0x817516c8
0x817516A8  li       r6, 0
0x817516AC  mr       r5, r28
0x817516B0  mr       r4, r27
0x817516B4  mr       r3, r31
0x817516B8  bl       0x8174f658
0x817516BC  addic.   r29, r29, -1
0x817516C0  addi     r28, r28, 0x138
0x817516C4  bne      0x817516a8
0x817516C8  lwz      r3, 0x5c(r30)
0x817516CC  cmplwi   cr6, r3, 0
0x817516D0  beq      cr6, 0x817516d8
0x817516D4  bl       0x81a72734
0x817516D8  stw      r26, 0x5c(r30)
0x817516DC  lwz      r9, 0x58(r30)
0x817516E0  cmplwi   cr6, r9, 0
0x817516E4  beq      cr6, 0x81751748
0x817516E8  lhz      r11, 0x60(r30)
0x817516EC  mulli    r10, r11, 0xf4
0x817516F0  add      r10, r10, r9
0x817516F4  mr       r29, r11
0x817516F8  addi     r28, r10, -0xf4
0x817516FC  cmplwi   r11, 0
0x81751700  beq      0x81751730
0x81751704  li       r9, 1
0x81751708  li       r8, 0
0x8175170C  li       r7, 0
0x81751710  mr       r6, r28
0x81751714  mr       r5, r27
0x81751718  mr       r4, r27
0x8175171C  mr       r3, r31
0x81751720  bl       0x81751058
0x81751724  addic.   r29, r29, -1
0x81751728  addi     r28, r28, -0xf4
0x8175172C  bne      0x81751704
0x81751730  lwz      r3, 0x58(r30)
0x81751734  cmplwi   cr6, r3, 0
0x81751738  beq      cr6, 0x81751740
0x8175173C  bl       0x81a72734
0x81751740  stw      r26, 0x58(r30)
0x81751744  sth      r26, 0x60(r30)
0x81751748  lhz      r10, 0x62(r30)
0x8175174C  lis      r11, -0x7e54
0x81751750  lis      r28, -0x7e54
0x81751754  rlwinm.  r10, r10, 0, 0x1d, 0x1d
0x81751758  addi     r29, r11, 0x7c00
0x8175175C  beq      0x81751780
0x81751760  mr       r3, r29
0x81751764  lbz      r4, 0x7c18(r28)
0x81751768  bl       0x81763410
0x8175176C  li       r4, -1
0x81751770  mr       r3, r31
0x81751774  bl       0x81749210
0x81751778  mr       r3, r29
0x8175177C  bl       0x81763388
0x81751780  mr       r4, r27
0x81751784  mr       r3, r31
0x81751788  bl       0x8174b7c0
0x8175178C  sth      r26, 0x62(r30)
0x81751790  cmpwi    cr6, r25, 0
0x81751794  stb      r26, 0x64(r30)
0x81751798  bne      cr6, 0x817517c4
0x8175179C  li       r4, 1
0x817517A0  mr       r3, r31
0x817517A4  bl       0x81761988
0x817517A8  mr       r3, r29
0x817517AC  lbz      r4, 0x7c18(r28)
0x817517B0  bl       0x81763410
0x817517B4  mr       r3, r31
0x817517B8  bl       0x81748658
0x817517BC  mr       r3, r29
0x817517C0  bl       0x81763388
0x817517C4  addi     r3, r30, 0x18
0x817517C8  bl       0x81748aa0
0x817517CC  cmpwi    cr6, r25, 0
0x817517D0  beq      cr6, 0x817517f8
0x817517D4  lis      r4, 0x200
0x817517D8  mr       r3, r31
0x817517DC  bl       0x817424b0
0x817517E0  stw      r26, 0x77c(r31)
0x817517E4  stw      r26, 0x780(r31)
0x817517E8  mr       r3, r31
0x817517EC  stw      r26, 0x784(r31)
0x817517F0  stw      r26, 0x788(r31)
0x817517F4  bl       0x81760b58
0x817517F8  addi     r1, r1, 0x90
0x817517FC  b        0x8172d40c
~~~

### 0x81751C00 (size 232)
- 0x81751C14 computes 0x81AC7C00

~~~asm
0x81751C00  mflr     r12
0x81751C04  bl       0x8172d3c4
0x81751C08  stwu     r1, -0x90(r1)
0x81751C0C  lis      r11, -0x7e54
0x81751C10  mr       r31, r3
0x81751C14  addi     r30, r11, 0x7c00
0x81751C18  mr       r29, r4
0x81751C1C  mr       r3, r30
0x81751C20  mr       r27, r5
0x81751C24  bl       0x81763388
0x81751C28  mr       r28, r3
0x81751C2C  addi     r5, r1, 0x50
0x81751C30  mr       r4, r27
0x81751C34  mr       r3, r31
0x81751C38  bl       0x8174a5a0
0x81751C3C  or.      r5, r3, r3
0x81751C40  beq      0x81751c90
0x81751C44  lwz      r11, 0x50(r1)
0x81751C48  cmpw     cr6, r29, r11
0x81751C4C  beq      cr6, 0x81751c6c
0x81751C50  cmpwi    cr6, r11, 2
0x81751C54  bne      cr6, 0x81751c90
0x81751C58  mr       r4, r5
0x81751C5C  mr       r3, r31
0x81751C60  bl       0x8174aa28
0x81751C64  cmpwi    r3, 0
0x81751C68  beq      0x81751c90
0x81751C6C  lwz      r11, 0x1564(r31)
0x81751C70  cmplw    cr6, r5, r11
0x81751C74  beq      cr6, 0x81751cd0
0x81751C78  lbz      r11, 2(r5)
0x81751C7C  cmplwi   cr6, r11, 1
0x81751C80  bne      cr6, 0x81751cb8
0x81751C84  lhz      r11, 0(r5)
0x81751C88  rlwinm.  r11, r11, 0, 0x1d, 0x1d
0x81751C8C  bne      0x81751ca4
0x81751C90  mr       r3, r30
0x81751C94  mr       r4, r28
0x81751C98  bl       0x81763410
0x81751C9C  li       r3, 0x2726
0x81751CA0  b        0x81751ce0
0x81751CA4  li       r11, 0x10
0x81751CA8  li       r10, 2
0x81751CAC  sth      r11, 0xb8(r5)
0x81751CB0  stb      r10, 2(r5)
0x81751CB4  sth      r11, 0xba(r5)
0x81751CB8  lbz      r11, 2(r5)
0x81751CBC  cmplwi   cr6, r11, 2
0x81751CC0  bne      cr6, 0x81751cd0
0x81751CC4  mr       r4, r29
0x81751CC8  mr       r3, r31
0x81751CCC  bl       0x81751af0
0x81751CD0  mr       r4, r28
0x81751CD4  mr       r3, r30
0x81751CD8  bl       0x81763410
0x81751CDC  li       r3, 0
0x81751CE0  addi     r1, r1, 0x90
0x81751CE4  b        0x8172d414
~~~

### 0x81751E78 (size 252)
- 0x81751E8C computes 0x81AC7C00

~~~asm
0x81751E78  mflr     r12
0x81751E7C  bl       0x8172d3c0
0x81751E80  stwu     r1, -0x90(r1)
0x81751E84  lis      r11, -0x7e54
0x81751E88  mr       r30, r3
0x81751E8C  addi     r28, r11, 0x7c00
0x81751E90  mr       r27, r4
0x81751E94  mr       r3, r28
0x81751E98  mr       r31, r5
0x81751E9C  mr       r29, r6
0x81751EA0  bl       0x81763388
0x81751EA4  mr       r26, r3
0x81751EA8  cmplwi   cr6, r31, 0
0x81751EAC  beq      cr6, 0x81751f58
0x81751EB0  addi     r5, r1, 0x50
0x81751EB4  mr       r4, r31
0x81751EB8  mr       r3, r30
0x81751EBC  bl       0x8174a5a0
0x81751EC0  cmplwi   r3, 0
0x81751EC4  stw      r3, 0x1564(r30)
0x81751EC8  beq      0x81751f44
0x81751ECC  lhz      r11, 0(r3)
0x81751ED0  rlwinm.  r11, r11, 0, 0x1d, 0x1d
0x81751ED4  beq      0x81751f44
0x81751ED8  lwz      r11, 0x50(r1)
0x81751EDC  cmpw     cr6, r27, r11
0x81751EE0  bne      cr6, 0x81751f44
0x81751EE4  cmplwi   cr6, r29, 0
0x81751EE8  beq      cr6, 0x81751f28
0x81751EEC  addi     r11, r30, 0x1568
0x81751EF0  addi     r10, r11, 0x5a0
0x81751EF4  cmplw    cr6, r11, r10
0x81751EF8  bge      cr6, 0x81751f28
0x81751EFC  subf     r10, r11, r10
0x81751F00  li       r8, 0x168
0x81751F04  addi     r10, r10, -1
0x81751F08  addi     r9, r11, -0x168
0x81751F0C  divwu    r11, r10, r8
0x81751F10  addi     r10, r29, -8
0x81751F14  addi     r11, r11, 1
0x81751F18  mtctr    r11
0x81751F1C  ldu      r11, 8(r10)
0x81751F20  stdu     r11, 0x168(r9)
0x81751F24  bdnz     0x81751f1c
0x81751F28  li       r11, 2
0x81751F2C  lwz      r5, 0x1564(r30)
0x81751F30  mr       r4, r27
0x81751F34  stw      r11, 0x1560(r30)
0x81751F38  mr       r3, r30
0x81751F3C  bl       0x81751af0
0x81751F40  b        0x81751f60
0x81751F44  li       r11, 0
0x81751F48  li       r10, 1
0x81751F4C  stw      r11, 0x1564(r30)
0x81751F50  stw      r10, 0x1560(r30)
0x81751F54  b        0x81751f60
0x81751F58  li       r11, 6
0x81751F5C  stw      r11, 0x1560(r30)
0x81751F60  mr       r4, r26
0x81751F64  mr       r3, r28
0x81751F68  bl       0x81763410
0x81751F6C  addi     r1, r1, 0x90
0x81751F70  b        0x8172d410
~~~

### 0x81751F78 (size 488)
- 0x81751F8C computes 0x81AC7C00

~~~asm
0x81751F78  mflr     r12
0x81751F7C  bl       0x8172d3b0
0x81751F80  stwu     r1, -0x660(r1)
0x81751F84  lis      r11, -0x7e54
0x81751F88  mr       r26, r3
0x81751F8C  addi     r23, r11, 0x7c00
0x81751F90  mr       r31, r4
0x81751F94  mr       r3, r23
0x81751F98  bl       0x81763388
0x81751F9C  lwz      r11, 0x1560(r26)
0x81751FA0  mr       r22, r3
0x81751FA4  cmplwi   cr6, r11, 6
0x81751FA8  beq      cr6, 0x81751fc8
0x81751FAC  li       r31, 0
0x81751FB0  mr       r3, r23
0x81751FB4  mr       r4, r22
0x81751FB8  bl       0x81763410
0x81751FBC  mr       r3, r31
0x81751FC0  addi     r1, r1, 0x660
0x81751FC4  b        0x8172d400
0x81751FC8  li       r11, 7
0x81751FCC  li       r5, 0x5a0
0x81751FD0  li       r4, 0
0x81751FD4  stw      r11, 0x1560(r26)
0x81751FD8  addi     r3, r1, 0x60
0x81751FDC  addi     r30, r26, 0x1b08
0x81751FE0  bl       0x8172d4f0
0x81751FE4  addi     r11, r1, 0x50
0x81751FE8  li       r10, 0
0x81751FEC  cmplwi   cr6, r31, 0
0x81751FF0  stw      r10, 0(r11)
0x81751FF4  beq      cr6, 0x81752088
0x81751FF8  li       r29, 0
0x81751FFC  addi     r24, r26, 0x1568
0x81752000  addi     r28, r1, 0x60
0x81752004  addi     r25, r31, -8
0x81752008  mr       r31, r24
0x8175200C  li       r27, 0
0x81752010  cmplw    cr6, r24, r30
0x81752014  bge      cr6, 0x81752070
0x81752018  ld       r11, 0(r31)
0x8175201C  cmpldi   cr6, r11, 0
0x81752020  beq      cr6, 0x81752030
0x81752024  ld       r10, 8(r25)
0x81752028  cmpld    cr6, r11, r10
0x8175202C  beq      cr6, 0x81752044
0x81752030  addi     r31, r31, 0x168
0x81752034  addi     r27, r27, 1
0x81752038  cmplw    cr6, r31, r30
0x8175203C  blt      cr6, 0x81752018
0x81752040  b        0x81752070
0x81752044  li       r5, 0x168
0x81752048  mr       r4, r31
0x8175204C  mr       r3, r28
0x81752050  bl       0x8172d590
0x81752054  lbzx     r11, r30, r27
0x81752058  addi     r10, r1, 0x50
0x8175205C  li       r5, 0x168
0x81752060  li       r4, 0
0x81752064  mr       r3, r31
0x81752068  stbx     r11, r29, r10
0x8175206C  bl       0x8172d4f0
0x81752070  ldu      r11, 8(r25)
0x81752074  addi     r29, r29, 1
0x81752078  cmplwi   cr6, r29, 4
0x8175207C  std      r11, 0(r28)
0x81752080  addi     r28, r28, 0x168
0x81752084  blt      cr6, 0x81752008
0x81752088  addi     r3, r26, 0x1568
0x8175208C  addi     r4, r1, 0x60
0x81752090  li       r5, 0x5a0
0x81752094  bl       0x8172d590
0x81752098  lwz      r10, 0x50(r1)
0x8175209C  li       r11, 0
0x817520A0  addi     r29, r26, 0x7ec
0x817520A4  li       r27, 2
0x817520A8  stw      r10, 0(r30)
0x817520AC  lwz      r31, 0(r29)
0x817520B0  addi     r30, r11, 1
0x817520B4  cmplwi   cr6, r31, 0
0x817520B8  beq      cr6, 0x81752140
0x817520BC  lbz      r28, 0xa(r29)
0x817520C0  cmplwi   r28, 0
0x817520C4  beq      0x81752140
0x817520C8  lhz      r11, 0(r31)
0x817520CC  rlwinm.  r11, r11, 0, 0x1d, 0x1d
0x817520D0  beq      0x81752134
0x817520D4  lbz      r11, 2(r31)
0x817520D8  cmplwi   cr6, r11, 3
0x817520DC  bne      cr6, 0x8175210c
0x817520E0  lis      r6, 0xb00
0x817520E4  mr       r5, r31
0x817520E8  mr       r4, r30
0x817520EC  mr       r3, r26
0x817520F0  bl       0x8174f4d0
0x817520F4  stb      r27, 2(r31)
0x817520F8  mr       r5, r31
0x817520FC  mr       r4, r30
0x81752100  mr       r3, r26
0x81752104  bl       0x81751af0
0x81752108  b        0x81752134
0x8175210C  cmplwi   cr6, r11, 2
0x81752110  ble      cr6, 0x81752128
0x81752114  mr       r5, r31
0x81752118  mr       r4, r30
0x8175211C  mr       r3, r26
0x81752120  bl       0x8174f110
0x81752124  b        0x81752134
0x81752128  cmplwi   cr6, r11, 1
0x8175212C  bne      cr6, 0x81752134
0x81752130  stb      r27, 2(r31)
0x81752134  addic.   r28, r28, -1
0x81752138  addi     r31, r31, 0x138
0x8175213C  bne      0x817520c8
0x81752140  mr       r11, r30
0x81752144  addi     r29, r29, 0x80
0x81752148  cmplwi   cr6, r30, 4
0x8175214C  blt      cr6, 0x817520ac
0x81752150  mr       r3, r26
0x81752154  bl       0x8174af10
0x81752158  li       r31, 1
0x8175215C  b        0x81751fb0
~~~

### 0x81752160 (size 1676)
- 0x81752174 computes 0x81AC7C00

~~~asm
0x81752160  mflr     r12
0x81752164  bl       0x8172d3ac
0x81752168  stwu     r1, -0xc0(r1)
0x8175216C  lis      r11, -0x7e54
0x81752170  mr       r31, r3
0x81752174  addi     r22, r11, 0x7c00
0x81752178  mr       r27, r4
0x8175217C  mr       r3, r22
0x81752180  mr       r24, r5
0x81752184  bl       0x81763388
0x81752188  lwz      r11, 0x1b1c(r31)
0x8175218C  lis      r10, 0x4000
0x81752190  lis      r9, 0x4000
0x81752194  li       r30, 2
0x81752198  mr       r21, r3
0x8175219C  ori      r26, r10, 2
0x817521A0  ori      r25, r9, 1
0x817521A4  cmplwi   cr6, r11, 0
0x817521A8  beq      cr6, 0x81752378
0x817521AC  cmplw    cr6, r11, r26
0x817521B0  bne      cr6, 0x817522dc
0x817521B4  li       r23, 0
0x817521B8  lwz      r5, 0x1b28(r31)
0x817521BC  addi     r11, r31, 0x7ec
0x817521C0  mr       r8, r23
0x817521C4  lwz      r10, 0(r11)
0x817521C8  addi     r7, r11, -0x5c
0x817521CC  cmplw    cr6, r5, r10
0x817521D0  blt      cr6, 0x817521e8
0x817521D4  lbz      r9, 0xa(r11)
0x817521D8  mulli    r9, r9, 0x138
0x817521DC  add      r10, r9, r10
0x817521E0  cmplw    cr6, r5, r10
0x817521E4  ble      cr6, 0x81752234
0x817521E8  addi     r8, r8, 1
0x817521EC  addi     r11, r11, 0x80
0x817521F0  cmplwi   cr6, r8, 4
0x817521F4  blt      cr6, 0x817521c4
0x817521F8  mr       r11, r23
0x817521FC  subf     r11, r31, r11
0x81752200  lbz      r10, 2(r5)
0x81752204  addi     r11, r11, -0x790
0x81752208  cmplwi   cr6, r10, 6
0x8175220C  srawi    r11, r11, 7
0x81752210  addi     r4, r11, 1
0x81752214  blt      cr6, 0x8175229c
0x81752218  lhz      r10, 0(r5)
0x8175221C  slwi     r11, r4, 7
0x81752220  rlwinm.  r10, r10, 0, 0x1d, 0x1d
0x81752224  add      r11, r11, r31
0x81752228  beq      0x8175223c
0x8175222C  lbz      r11, 0x781(r11)
0x81752230  b        0x81752240
0x81752234  mr       r11, r7
0x81752238  b        0x817521fc
0x8175223C  lbz      r11, 0x77f(r11)
0x81752240  lwz      r10, 0x58(r31)
0x81752244  clrlwi   r11, r11, 0x18
0x81752248  lwz      r9, 0x1b20(r31)
0x8175224C  mulli    r11, r11, 5
0x81752250  subf     r9, r9, r10
0x81752254  cmplw    cr6, r9, r11
0x81752258  ble      cr6, 0x817522c0
0x8175225C  lwz      r11, 0x1b24(r31)
0x81752260  cmplwi   cr6, r11, 0
0x81752264  bne      cr6, 0x81752270
0x81752268  li       r11, 4
0x8175226C  b        0x817522a4
0x81752270  stw      r10, 0x1b20(r31)
0x81752274  addi     r11, r11, -1
0x81752278  li       r8, 0
0x8175227C  stw      r11, 0x1b24(r31)
0x81752280  li       r9, 0
0x81752284  li       r10, 0
0x81752288  li       r7, 0
0x8175228C  li       r6, 0xb53
0x81752290  mr       r3, r31
0x81752294  bl       0x8174ed98
0x81752298  b        0x817522c0
0x8175229C  lis      r11, -0x8000
0x817522A0  ori      r11, r11, 6
0x817522A4  stw      r11, 0x1b1c(r31)
0x817522A8  clrlwi.  r10, r24, 0x1f
0x817522AC  beq      0x817522bc
0x817522B0  lis      r6, 0x900
0x817522B4  mr       r3, r31
0x817522B8  bl       0x8174f4d0
0x817522BC  stw      r23, 0x1b28(r31)
0x817522C0  lwz      r30, 0x1b1c(r31)
0x817522C4  mr       r3, r22
0x817522C8  mr       r4, r21
0x817522CC  bl       0x81763410
0x817522D0  mr       r3, r30
0x817522D4  addi     r1, r1, 0xc0
0x817522D8  b        0x8172d3fc
0x817522DC  cmplw    cr6, r11, r25
0x817522E0  beq      cr6, 0x81752378
0x817522E4  rlwinm   r11, r11, 0, 0, 3
0x817522E8  lis      r10, -0x8000
0x817522EC  cmplw    cr6, r11, r10
0x817522F0  mr       r11, r30
0x817522F4  beq      cr6, 0x817522fc
0x817522F8  li       r11, 4
0x817522FC  and.     r11, r11, r24
0x81752300  bne      0x81752378
0x81752304  lwz      r5, 0x1b28(r31)
0x81752308  li       r23, 0
0x8175230C  cmplwi   cr6, r5, 0
0x81752310  beq      cr6, 0x817522bc
0x81752314  clrlwi.  r11, r24, 0x1f
0x81752318  beq      0x817522bc
0x8175231C  mr       r8, r23
0x81752320  addi     r11, r31, 0x7ec
0x81752324  lwz      r10, 0(r11)
0x81752328  addi     r7, r11, -0x5c
0x8175232C  cmplw    cr6, r5, r10
0x81752330  blt      cr6, 0x81752348
0x81752334  lbz      r9, 0xa(r11)
0x81752338  mulli    r9, r9, 0x138
0x8175233C  add      r10, r9, r10
0x81752340  cmplw    cr6, r5, r10
0x81752344  ble      cr6, 0x81752370
0x81752348  addi     r8, r8, 1
0x8175234C  addi     r11, r11, 0x80
0x81752350  cmplwi   cr6, r8, 4
0x81752354  blt      cr6, 0x81752324
0x81752358  mr       r11, r23
0x8175235C  subf     r11, r31, r11
0x81752360  addi     r11, r11, -0x790
0x81752364  srawi    r11, r11, 7
0x81752368  addi     r4, r11, 1
0x8175236C  b        0x817522b0
0x81752370  mr       r11, r7
0x81752374  b        0x8175235c
0x81752378  lwz      r28, 0x1564(r31)
0x8175237C  li       r23, 0
0x81752380  cmplwi   cr6, r28, 0
0x81752384  beq      cr6, 0x817523a8
0x81752388  lbz      r10, 2(r28)
0x8175238C  li       r11, 6
0x81752390  subfc    r10, r11, r10
0x81752394  addze    r9, r11
0x81752398  subf     r11, r9, r11
0x8175239C  and      r28, r11, r28
0x817523A0  cmplwi   cr6, r28, 0
0x817523A4  bne      cr6, 0x81752528
0x817523A8  li       r10, 4
0x817523AC  addi     r11, r31, 0x7ec
0x817523B0  mr       r4, r23
0x817523B4  mr       r5, r23
0x817523B8  mr       r7, r11
0x817523BC  mtctr    r10
0x817523C0  lwz      r10, 0(r7)
0x817523C4  lbz      r6, 0xa(r7)
0x817523C8  cmplwi   cr6, r10, 0
0x817523CC  beq      cr6, 0x81752454
0x817523D0  cmplwi   cr6, r6, 0
0x817523D4  beq      cr6, 0x81752454
0x817523D8  lbz      r8, 2(r10)
0x817523DC  cmplwi   r8, 0
0x817523E0  beq      0x81752440
0x817523E4  lhz      r9, 0(r10)
0x817523E8  rlwinm.  r9, r9, 0, 0x1d, 0x1d
0x817523EC  beq      0x81752440
0x817523F0  lwz      r9, 0xc8(r10)
0x817523F4  cmplwi   cr6, r9, 0x11
0x817523F8  beq      cr6, 0x81752440
0x817523FC  cmplwi   cr6, r9, 0x14
0x81752400  beq      cr6, 0x81752440
0x81752404  cmplwi   cr6, r8, 6
0x81752408  bge      cr6, 0x81752450
0x8175240C  cmplwi   cr6, r4, 0
0x81752410  bne      cr6, 0x8175242c
0x81752414  cmplwi   cr6, r8, 3
0x81752418  blt      cr6, 0x8175242c
0x8175241C  cmplwi   cr6, r8, 5
0x81752420  bgt      cr6, 0x8175242c
0x81752424  mr       r4, r10
0x81752428  b        0x81752440
0x8175242C  cmplwi   cr6, r5, 0
0x81752430  bne      cr6, 0x81752440
0x81752434  cmplwi   cr6, r8, 2
0x81752438  bne      cr6, 0x81752440
0x8175243C  mr       r5, r10
0x81752440  addic.   r6, r6, -1
0x81752444  addi     r10, r10, 0x138
0x81752448  bne      0x817523d8
0x8175244C  b        0x81752454
0x81752450  mr       r28, r10
0x81752454  addi     r7, r7, 0x80
0x81752458  bdnz     0x817523c0
0x8175245C  cmplwi   cr6, r28, 0
0x81752460  bne      cr6, 0x81752528
0x81752464  cmplwi   cr6, r4, 0
0x81752468  beq      cr6, 0x817524ac
0x8175246C  mr       r8, r23
0x81752470  lwz      r10, 0(r11)
0x81752474  cmplw    cr6, r4, r10
0x81752478  blt      cr6, 0x81752490
0x8175247C  lbz      r9, 0xa(r11)
0x81752480  mulli    r9, r9, 0x138
0x81752484  add      r10, r9, r10
0x81752488  cmplw    cr6, r4, r10
0x8175248C  ble      cr6, 0x817524a0
0x81752490  addi     r8, r8, 1
0x81752494  addi     r11, r11, 0x80
0x81752498  cmplwi   cr6, r8, 4
0x8175249C  blt      cr6, 0x81752470
0x817524A0  mr       r30, r25
0x817524A4  stw      r25, 0x1b1c(r31)
0x817524A8  b        0x817522c4
0x817524AC  cmplwi   cr6, r5, 0
0x817524B0  beq      cr6, 0x81752514
0x817524B4  mr       r8, r23
0x817524B8  lwz      r10, 0(r11)
0x817524BC  addi     r7, r11, -0x5c
0x817524C0  cmplw    cr6, r5, r10
0x817524C4  blt      cr6, 0x817524dc
0x817524C8  lbz      r9, 0xa(r11)
0x817524CC  mulli    r9, r9, 0x138
0x817524D0  add      r10, r9, r10
0x817524D4  cmplw    cr6, r5, r10
0x817524D8  ble      cr6, 0x8175250c
0x817524DC  addi     r8, r8, 1
0x817524E0  addi     r11, r11, 0x80
0x817524E4  cmplwi   cr6, r8, 4
0x817524E8  blt      cr6, 0x817524b8
0x817524EC  mr       r11, r23
0x817524F0  subf     r11, r31, r11
0x817524F4  mr       r3, r31
0x817524F8  addi     r11, r11, -0x790
0x817524FC  srawi    r11, r11, 7
0x81752500  addi     r4, r11, 1
0x81752504  bl       0x81751af0
0x81752508  b        0x817524a0
0x8175250C  mr       r11, r7
0x81752510  b        0x817524f0
0x81752514  lis      r11, -0x8000
0x81752518  ori      r30, r11, 3
0x8175251C  mr       r11, r30
0x81752520  stw      r30, 0x1b1c(r31)
0x81752524  b        0x817522c4
0x81752528  addi     r6, r31, 0x7ec
0x8175252C  mr       r8, r23
0x81752530  mr       r11, r6
0x81752534  lwz      r10, 0(r11)
0x81752538  cmplw    cr6, r28, r10
0x8175253C  blt      cr6, 0x81752554
0x81752540  lbz      r9, 0xa(r11)
0x81752544  mulli    r9, r9, 0x138
0x81752548  add      r10, r9, r10
0x8175254C  cmplw    cr6, r28, r10
0x81752550  ble      cr6, 0x81752564
0x81752554  addi     r8, r8, 1
0x81752558  addi     r11, r11, 0x80
0x8175255C  cmplwi   cr6, r8, 4
0x81752560  blt      cr6, 0x81752534
0x81752564  lwz      r11, 0xe0(r28)
0x81752568  lwz      r10, 0xc4(r31)
0x8175256C  cmplw    cr6, r11, r10
0x81752570  bne      cr6, 0x81752580
0x81752574  li       r30, 1
0x81752578  stw      r30, 0x1b1c(r31)
0x8175257C  b        0x817522c4
0x81752580  lhz      r11, 0x9f6(r31)
0x81752584  cmplwi   r11, 0
0x81752588  beq      0x81752598
0x8175258C  lhz      r11, 0x9a4(r31)
0x81752590  rlwinm.  r11, r11, 0, 0x17, 0x17
0x81752594  bne      0x81752578
0x81752598  lwz      r29, 0x1b28(r31)
0x8175259C  mr       r5, r29
0x817525A0  cmplwi   r29, 0
0x817525A4  bne      0x817525f4
0x817525A8  addi     r5, r1, 0x50
0x817525AC  mr       r4, r27
0x817525B0  mr       r3, r31
0x817525B4  bl       0x8174a5a0
0x817525B8  or.      r5, r3, r3
0x817525BC  beq      0x817525e8
0x817525C0  lhz      r11, 0(r5)
0x817525C4  rlwinm.  r11, r11, 0, 0x1d, 0x1d
0x817525C8  beq      0x817525e8
0x817525CC  lwz      r11, 0xbc(r5)
0x817525D0  lwz      r10, 0xbc(r28)
0x817525D4  cmplw    cr6, r11, r10
0x817525D8  bne      cr6, 0x817525f4
0x817525DC  lis      r11, -0x8000
0x817525E0  ori      r30, r11, 4
0x817525E4  b        0x8175251c
0x817525E8  lis      r11, -0x8000
0x817525EC  ori      r30, r11, 2
0x817525F0  b        0x8175251c
0x817525F4  lbz      r11, 2(r5)
0x817525F8  cmplwi   cr6, r11, 6
0x817525FC  blt      cr6, 0x81752708
0x81752600  lhz      r11, 0xe4(r5)
0x81752604  lhz      r10, 0xe4(r28)
0x81752608  cmplw    cr6, r11, r10
0x8175260C  beq      cr6, 0x81752678
0x81752610  li       r11, 5
0x81752614  cmplwi   cr6, r29, 0
0x81752618  stw      r11, 0x1b1c(r31)
0x8175261C  beq      cr6, 0x817522bc
0x81752620  clrlwi.  r11, r24, 0x1f
0x81752624  beq      0x817522bc
0x81752628  mr       r8, r23
0x8175262C  mr       r11, r6
0x81752630  lwz      r10, 0(r11)
0x81752634  addi     r7, r11, -0x5c
0x81752638  cmplw    cr6, r29, r10
0x8175263C  blt      cr6, 0x81752654
0x81752640  lbz      r9, 0xa(r11)
0x81752644  mulli    r9, r9, 0x138
0x81752648  add      r10, r9, r10
0x8175264C  cmplw    cr6, r29, r10
0x81752650  ble      cr6, 0x81752670
0x81752654  addi     r8, r8, 1
0x81752658  addi     r11, r11, 0x80
0x8175265C  cmplwi   cr6, r8, 4
0x81752660  blt      cr6, 0x81752630
0x81752664  mr       r11, r23
0x81752668  mr       r5, r29
0x8175266C  b        0x8175235c
0x81752670  mr       r11, r7
0x81752674  b        0x81752668
0x81752678  stw      r5, 0x1b28(r31)
0x8175267C  mr       r8, r23
0x81752680  stw      r26, 0x1b1c(r31)
0x81752684  mr       r11, r6
0x81752688  lwz      r10, 0(r11)
0x8175268C  addi     r7, r11, -0x5c
0x81752690  cmplw    cr6, r5, r10
0x81752694  blt      cr6, 0x817526ac
0x81752698  lbz      r9, 0xa(r11)
0x8175269C  mulli    r9, r9, 0x138
0x817526A0  add      r10, r9, r10
0x817526A4  cmplw    cr6, r5, r10
0x817526A8  ble      cr6, 0x817526ec
0x817526AC  addi     r8, r8, 1
0x817526B0  addi     r11, r11, 0x80
0x817526B4  cmplwi   cr6, r8, 4
0x817526B8  blt      cr6, 0x81752688
0x817526BC  mr       r11, r23
0x817526C0  subf     r11, r31, r11
0x817526C4  lhz      r10, 0(r5)
0x817526C8  addi     r11, r11, -0x790
0x817526CC  rlwinm.  r10, r10, 0, 0x1d, 0x1d
0x817526D0  srawi    r11, r11, 7
0x817526D4  addi     r4, r11, 1
0x817526D8  slwi     r11, r4, 7
0x817526DC  add      r11, r11, r31
0x817526E0  beq      0x817526f4
0x817526E4  lbz      r11, 0x780(r11)
0x817526E8  b        0x817526f8
0x817526EC  mr       r11, r7
0x817526F0  b        0x817526c0
0x817526F4  lbz      r11, 0x77e(r11)
0x817526F8  lwz      r7, 0x58(r31)
0x817526FC  clrlwi   r11, r11, 0x18
0x81752700  stw      r7, 0x1b20(r31)
0x81752704  b        0x81752274
0x81752708  cmplwi   cr6, r11, 3
0x8175270C  blt      cr6, 0x81752718
0x81752710  cmplwi   cr6, r11, 5
0x81752714  ble      cr6, 0x817524a0
0x81752718  cmplwi   cr6, r11, 2
0x8175271C  bne      cr6, 0x81752764
0x81752720  stw      r5, 0x1b28(r31)
0x81752724  mr       r8, r23
0x81752728  mr       r11, r6
0x8175272C  lwz      r10, 0(r11)
0x81752730  addi     r7, r11, -0x5c
0x81752734  cmplw    cr6, r5, r10
0x81752738  blt      cr6, 0x81752750
0x8175273C  lbz      r9, 0xa(r11)
0x81752740  mulli    r9, r9, 0x138
0x81752744  add      r10, r9, r10
0x81752748  cmplw    cr6, r5, r10
0x8175274C  ble      cr6, 0x8175250c
0x81752750  addi     r8, r8, 1
0x81752754  addi     r11, r11, 0x80
0x81752758  cmplwi   cr6, r8, 4
0x8175275C  blt      cr6, 0x8175272c
0x81752760  b        0x817524ec
0x81752764  cmplwi   cr6, r29, 0
0x81752768  beq      cr6, 0x817527d4
0x8175276C  clrlwi.  r11, r24, 0x1f
0x81752770  beq      0x817527d4
0x81752774  mr       r8, r23
0x81752778  mr       r11, r6
0x8175277C  lwz      r10, 0(r11)
0x81752780  addi     r7, r11, -0x5c
0x81752784  cmplw    cr6, r29, r10
0x81752788  blt      cr6, 0x817527a0
0x8175278C  lbz      r9, 0xa(r11)
0x81752790  mulli    r9, r9, 0x138
0x81752794  add      r10, r9, r10
0x81752798  cmplw    cr6, r29, r10
0x8175279C  ble      cr6, 0x817527e4
0x817527A0  addi     r8, r8, 1
0x817527A4  addi     r11, r11, 0x80
0x817527A8  cmplwi   cr6, r8, 4
0x817527AC  blt      cr6, 0x8175277c
0x817527B0  mr       r11, r23
0x817527B4  subf     r11, r31, r11
0x817527B8  lis      r6, 0x900
0x817527BC  addi     r11, r11, -0x790
0x817527C0  mr       r5, r29
0x817527C4  srawi    r11, r11, 7
0x817527C8  mr       r3, r31
0x817527CC  addi     r4, r11, 1
0x817527D0  bl       0x8174f4d0
0x817527D4  lis      r11, -0x8000
0x817527D8  stw      r23, 0x1b28(r31)
0x817527DC  ori      r30, r11, 5
0x817527E0  b        0x8175251c
0x817527E4  mr       r11, r7
0x817527E8  b        0x817527b4
~~~

### 0x81752960 (size 184)
- 0x817529E0 computes 0x81AC7C00

~~~asm
0x81752960  mflr     r12
0x81752964  bl       0x8172d3c0
0x81752968  stwu     r1, -0x90(r1)
0x8175296C  mr       r29, r5
0x81752970  mr       r5, r6
0x81752974  mr       r11, r8
0x81752978  mr       r28, r10
0x8175297C  rlwinm   r10, r5, 0, 0, 3
0x81752980  lis      r8, -0x2000
0x81752984  mr       r31, r3
0x81752988  mr       r30, r4
0x8175298C  mr       r6, r7
0x81752990  cmplw    cr6, r10, r8
0x81752994  bne      cr6, 0x817529b0
0x81752998  cmpwi    cr6, r5, -1
0x8175299C  beq      cr6, 0x817529b0
0x817529A0  slwi     r11, r4, 7
0x817529A4  add      r11, r11, r3
0x817529A8  lbz      r7, 0x77d(r11)
0x817529AC  b        0x817529c8
0x817529B0  clrlwi.  r10, r11, 0x18
0x817529B4  bne      0x817529c4
0x817529B8  slwi     r11, r30, 7
0x817529BC  add      r11, r11, r31
0x817529C0  lbz      r11, 0x77c(r11)
0x817529C4  mr       r7, r11
0x817529C8  mr       r8, r9
0x817529CC  lwz      r9, 0xe4(r1)
0x817529D0  mr       r4, r29
0x817529D4  mr       r3, r31
0x817529D8  bl       0x81749bd8
0x817529DC  lis      r11, -0x7e54
0x817529E0  addi     r27, r11, 0x7c00
0x817529E4  mr       r3, r27
0x817529E8  bl       0x81763388
0x817529EC  mr       r26, r3
0x817529F0  mr       r6, r28
0x817529F4  mr       r5, r29
0x817529F8  mr       r4, r30
0x817529FC  mr       r3, r31
0x81752A00  bl       0x817527f0
0x81752A04  mr       r3, r27
0x81752A08  mr       r4, r26
0x81752A0C  bl       0x81763410
0x81752A10  addi     r1, r1, 0x90
0x81752A14  b        0x8172d410
~~~

### 0x817543C8 (size 932)
- 0x81754494 computes 0x81AC7C00

~~~asm
0x817543C8  mflr     r12
0x817543CC  bl       0x8172d3a4
0x817543D0  stwu     r1, -0x100(r1)
0x817543D4  li       r21, 0
0x817543D8  mr       r30, r3
0x817543DC  stw      r21, 0(r7)
0x817543E0  mr       r26, r4
0x817543E4  lwz      r11, 0xa(r5)
0x817543E8  mr       r27, r5
0x817543EC  mr       r31, r6
0x817543F0  mr       r19, r7
0x817543F4  addi     r10, r5, 0xa
0x817543F8  cmplwi   cr6, r11, 0
0x817543FC  bne      cr6, 0x81754418
0x81754400  lhz      r11, 4(r10)
0x81754404  cmplwi   r11, 0
0x81754408  bne      0x81754418
0x8175440C  li       r3, 0x2726
0x81754410  addi     r1, r1, 0x100
0x81754414  b        0x8172d3f4
0x81754418  addi     r11, r30, 0xcc
0x8175441C  addi     r8, r11, 6
0x81754420  lbz      r9, 0(r11)
0x81754424  lbz      r7, 0(r10)
0x81754428  subf.    r9, r7, r9
0x8175442C  bne      0x81754440
0x81754430  addi     r11, r11, 1
0x81754434  addi     r10, r10, 1
0x81754438  cmpw     cr6, r11, r8
0x8175443C  bne      cr6, 0x81754420
0x81754440  cmpwi    r9, 0
0x81754444  bne      0x8175445c
0x81754448  lis      r11, 0x7f00
0x8175444C  li       r3, 0
0x81754450  ori      r11, r11, 1
0x81754454  stw      r11, 0(r19)
0x81754458  b        0x81754410
0x8175445C  lbz      r11, 0(r31)
0x81754460  rlwinm   r11, r11, 0, 0, 0x1a
0x81754464  cmplwi   cr6, r11, 0x40
0x81754468  bne      cr6, 0x81754478
0x8175446C  lwz      r10, 0(r27)
0x81754470  cmplwi   cr6, r10, 0
0x81754474  beq      cr6, 0x8175440c
0x81754478  cmplwi   cr6, r11, 0x80
0x8175447C  bne      cr6, 0x8175448c
0x81754480  lwz      r11, 4(r27)
0x81754484  cmplwi   cr6, r11, 0
0x81754488  beq      cr6, 0x8175440c
0x8175448C  lis      r11, -0x7e54
0x81754490  lbz      r25, 0x20(r27)
0x81754494  addi     r22, r11, 0x7c00
0x81754498  mr       r3, r22
0x8175449C  bl       0x81763388
0x817544A0  mr       r20, r3
0x817544A4  addi     r4, r1, 0x60
0x817544A8  mr       r3, r30
0x817544AC  bl       0x8174ac90
0x817544B0  mr       r23, r21
0x817544B4  lbz      r24, 0x80(r1)
0x817544B8  cmplw    cr6, r25, r24
0x817544BC  beq      cr6, 0x81754570
0x817544C0  lbz      r11, 0(r31)
0x817544C4  rlwinm.  r10, r11, 0, 0, 0x1a
0x817544C8  beq      0x817544d4
0x817544CC  cmplwi   cr6, r10, 0x40
0x817544D0  bne      cr6, 0x8175452c
0x817544D4  cmplwi   cr6, r10, 0
0x817544D8  bne      cr6, 0x8175450c
0x817544DC  cmplwi   cr6, r25, 0
0x817544E0  bne      cr6, 0x8175450c
0x817544E4  cmpwi    cr6, r26, 2
0x817544E8  beq      cr6, 0x8175450c
0x817544EC  slwi     r11, r26, 7
0x817544F0  add      r11, r11, r30
0x817544F4  lhz      r11, 0x772(r11)
0x817544F8  nor      r11, r11, r11
0x817544FC  rlwinm.  r11, r11, 0x1f, 0x1f, 0x1f
0x81754500  beq      0x8175450c
0x81754504  li       r23, 1
0x81754508  b        0x8175452c
0x8175450C  cmplwi   cr6, r10, 0x40
0x81754510  bne      cr6, 0x8175455c
0x81754514  cmplwi   cr6, r25, 0
0x81754518  beq      cr6, 0x8175455c
0x8175451C  li       r3, 0xe
0x81754520  bl       0x81a72254
0x81754524  cmpwi    r3, 0
0x81754528  beq      0x8175455c
0x8175452C  lwz      r11, 0x1564(r30)
0x81754530  cmplwi   cr6, r11, 0
0x81754534  beq      cr6, 0x81754570
0x81754538  cmpwi    cr6, r23, 0
0x8175453C  bne      cr6, 0x81754570
0x81754540  addi     r11, r26, -2
0x81754544  lwz      r10, 0x1558(r30)
0x81754548  cntlzw   r11, r11
0x8175454C  rlwinm   r11, r11, 0x1b, 0x1f, 0x1f
0x81754550  addi     r11, r11, 1
0x81754554  and.     r11, r10, r11
0x81754558  bne      0x81754570
0x8175455C  mr       r3, r22
0x81754560  mr       r4, r20
0x81754564  bl       0x81763410
0x81754568  li       r3, 0x2741
0x8175456C  b        0x81754410
0x81754570  lwz      r11, 0x1564(r30)
0x81754574  cmplwi   cr6, r11, 0
0x81754578  bne      cr6, 0x817545a4
0x8175457C  lbz      r11, 0(r31)
0x81754580  rlwinm   r11, r11, 0, 0, 0x1a
0x81754584  cmplwi   cr6, r11, 0x80
0x81754588  bne      cr6, 0x817545a4
0x8175458C  li       r31, 0x2741
0x81754590  mr       r3, r22
0x81754594  mr       r4, r20
0x81754598  bl       0x81763410
0x8175459C  mr       r3, r31
0x817545A0  b        0x81754410
0x817545A4  addi     r5, r1, 0x50
0x817545A8  mr       r4, r31
0x817545AC  mr       r3, r30
0x817545B0  bl       0x8174a098
0x817545B4  or.      r29, r3, r3
0x817545B8  bne      0x817545c4
0x817545BC  li       r31, 0x2726
0x817545C0  b        0x81754590
0x817545C4  lwz      r11, 0x1554(r30)
0x817545C8  b        0x817545dc
0x817545CC  lwz      r10, 4(r11)
0x817545D0  cmplw    cr6, r10, r29
0x817545D4  beq      cr6, 0x817545e8
0x817545D8  lwz      r11, 0(r11)
0x817545DC  cmplwi   cr6, r11, 0
0x817545E0  bne      cr6, 0x817545cc
0x817545E4  mr       r11, r21
0x817545E8  lwz      r10, 0x50(r1)
0x817545EC  cmpw     cr6, r26, r10
0x817545F0  beq      cr6, 0x81754610
0x817545F4  cmpwi    cr6, r10, 2
0x817545F8  bne      cr6, 0x817545bc
0x817545FC  cmplwi   cr6, r11, 0
0x81754600  beq      cr6, 0x81754610
0x81754604  lwz      r10, 8(r11)
0x81754608  clrlwi.  r10, r10, 0x1f
0x8175460C  bne      0x817545bc
0x81754610  cmplw    cr6, r25, r24
0x81754614  beq      cr6, 0x81754634
0x81754618  cmpwi    cr6, r23, 0
0x8175461C  bne      cr6, 0x81754634
0x81754620  cmplwi   cr6, r11, 0
0x81754624  beq      cr6, 0x81754634
0x81754628  lwz      r11, 8(r11)
0x8175462C  rlwinm.  r11, r11, 0, 0x1e, 0x1e
0x81754630  bne      0x817545bc
0x81754634  mr       r6, r29
0x81754638  mr       r5, r27
0x8175463C  mr       r4, r26
0x81754640  mr       r3, r30
0x81754644  bl       0x8174a340
0x81754648  addi     r11, r1, 0x54
0x8175464C  stw      r21, 0x50(r1)
0x81754650  or.      r31, r3, r3
0x81754654  stw      r21, 0(r11)
0x81754658  beq      0x81754714
0x8175465C  lhz      r11, 0(r31)
0x81754660  ld       r28, 0xf0(r31)
0x81754664  rlwinm.  r11, r11, 0, 0x1e, 0x1e
0x81754668  beq      0x817546b4
0x8175466C  addi     r11, r31, 0xcc
0x81754670  mr       r10, r27
0x81754674  addi     r8, r11, 0x24
0x81754678  lbz      r9, 0(r11)
0x8175467C  lbz      r7, 0(r10)
0x81754680  subf.    r9, r7, r9
0x81754684  bne      0x81754698
0x81754688  addi     r11, r11, 1
0x8175468C  addi     r10, r10, 1
0x81754690  cmpw     cr6, r11, r8
0x81754694  bne      cr6, 0x81754678
0x81754698  cmpwi    r9, 0
0x8175469C  beq      0x817546b4
0x817546A0  lis      r6, 0xb00
0x817546A4  mr       r5, r31
0x817546A8  mr       r4, r26
0x817546AC  mr       r3, r30
0x817546B0  bl       0x8174f4d0
0x817546B4  lhz      r11, 0(r31)
0x817546B8  rlwinm.  r11, r11, 0, 0x18, 0x18
0x817546BC  beq      0x817546e4
0x817546C0  lwz      r11, 0xcc(r31)
0x817546C4  lwz      r10, 0(r27)
0x817546C8  cmplw    cr6, r11, r10
0x817546CC  beq      cr6, 0x817546e4
0x817546D0  lis      r6, 0xb00
0x817546D4  mr       r5, r31
0x817546D8  mr       r4, r26
0x817546DC  mr       r3, r30
0x817546E0  bl       0x8174f4d0
0x817546E4  lbz      r11, 2(r31)
0x817546E8  cmplwi   cr6, r11, 1
0x817546EC  bne      cr6, 0x81754708
0x817546F0  lis      r6, 0xb00
0x817546F4  mr       r5, r31
0x817546F8  mr       r4, r26
0x817546FC  mr       r3, r30
0x81754700  bl       0x8174f658
0x81754704  mr       r31, r21
0x81754708  cmplwi   cr6, r31, 0
0x8175470C  bne      cr6, 0x8175475c
0x81754710  b        0x81754718
0x81754714  ld       r28, 0x50(r1)
0x81754718  mr       r6, r29
0x8175471C  mr       r5, r27
0x81754720  mr       r4, r26
0x81754724  mr       r3, r30
0x81754728  bl       0x817533b0
0x8175472C  or.      r31, r3, r3
0x81754730  bne      0x8175473c
0x81754734  li       r31, 0x2776
0x81754738  b        0x81754590
0x8175473C  cmplw    cr6, r25, r24
0x81754740  beq      cr6, 0x81754758
0x81754744  cmpwi    cr6, r23, 0
0x81754748  bne      cr6, 0x81754758
0x8175474C  lhz      r11, 0(r31)
0x81754750  ori      r11, r11, 0x100
0x81754754  sth      r11, 0(r31)
0x81754758  std      r28, 0xf0(r31)
0x8175475C  lwz      r11, 4(r31)
0x81754760  mr       r31, r21
0x81754764  stw      r11, 0(r19)
0x81754768  b        0x81754590
~~~

### 0x81754770 (size 312)
- 0x817547BC computes 0x81AC7C00

~~~asm
0x81754770  mflr     r12
0x81754774  bl       0x8172d3bc
0x81754778  stwu     r1, -0xa0(r1)
0x8175477C  stw      r5, 0xc4(r1)
0x81754780  mr       r30, r3
0x81754784  addi     r3, r1, 0xc4
0x81754788  mr       r27, r4
0x8175478C  mr       r29, r6
0x81754790  mr       r25, r7
0x81754794  bl       0x817498c8
0x81754798  cmpwi    r3, 0
0x8175479C  beq      0x8175489c
0x817547A0  lwz      r11, 0xc4(r30)
0x817547A4  lwz      r10, 0xc4(r1)
0x817547A8  cmplw    cr6, r10, r11
0x817547AC  beq      cr6, 0x8175489c
0x817547B0  cmplwi   cr6, r29, 0
0x817547B4  beq      cr6, 0x8175489c
0x817547B8  lis      r11, -0x7e54
0x817547BC  addi     r28, r11, 0x7c00
0x817547C0  mr       r3, r28
0x817547C4  bl       0x81763388
0x817547C8  lwz      r11, 0x155c(r30)
0x817547CC  mr       r26, r3
0x817547D0  cmplwi   cr6, r11, 0
0x817547D4  beq      cr6, 0x817547f8
0x817547D8  lwz      r10, 0(r11)
0x817547DC  mr       r3, r11
0x817547E0  mr       r4, r29
0x817547E4  lwz      r11, 8(r10)
0x817547E8  mtctr    r11
0x817547EC  bctrl    
0x817547F0  mr       r31, r3
0x817547F4  b        0x817547fc
0x817547F8  li       r31, 0
0x817547FC  cmplwi   cr6, r31, 0
0x81754800  beq      cr6, 0x81754884
0x81754804  addi     r7, r1, 0x50
0x81754808  lwz      r4, 0xc4(r1)
0x8175480C  mr       r6, r31
0x81754810  mr       r5, r29
0x81754814  mr       r3, r30
0x81754818  bl       0x8174a3c8
0x8175481C  or.      r11, r3, r3
0x81754820  bne      0x81754848
0x81754824  mr       r4, r27
0x81754828  lwz      r5, 0xc4(r1)
0x8175482C  mr       r3, r30
0x81754830  lwz      r6, 0xd4(r31)
0x81754834  bl       0x817534d0
0x81754838  or.      r11, r3, r3
0x8175483C  bne      0x8175485c
0x81754840  li       r31, 0x2776
0x81754844  b        0x81754888
0x81754848  lwz      r10, 0x50(r1)
0x8175484C  cmpw     cr6, r27, r10
0x81754850  beq      cr6, 0x8175485c
0x81754854  cmpwi    cr6, r10, 2
0x81754858  bne      cr6, 0x81754884
0x8175485C  lhz      r10, 0(r11)
0x81754860  mr       r3, r28
0x81754864  lwz      r9, 4(r11)
0x81754868  mr       r4, r26
0x8175486C  ori      r10, r10, 0x10
0x81754870  sth      r10, 0(r11)
0x81754874  stw      r9, 0(r25)
0x81754878  bl       0x81763410
0x8175487C  li       r3, 0
0x81754880  b        0x817548a0
0x81754884  li       r31, 0x2726
0x81754888  mr       r3, r28
0x8175488C  mr       r4, r26
0x81754890  bl       0x81763410
0x81754894  mr       r3, r31
0x81754898  b        0x817548a0
0x8175489C  li       r3, 0x2726
0x817548A0  addi     r1, r1, 0xa0
0x817548A4  b        0x8172d40c
~~~

### 0x817548A8 (size 472)
- 0x81754914 computes 0x81AC7C00

~~~asm
0x817548A8  mflr     r12
0x817548AC  bl       0x8172d3b8
0x817548B0  stwu     r1, -0xa0(r1)
0x817548B4  lwz      r11, 4(r5)
0x817548B8  mr       r31, r3
0x817548BC  addi     r3, r1, 0x54
0x817548C0  mr       r27, r4
0x817548C4  mr       r29, r5
0x817548C8  mr       r28, r6
0x817548CC  stw      r11, 0x54(r1)
0x817548D0  mr       r30, r7
0x817548D4  mr       r24, r8
0x817548D8  bl       0x817498c8
0x817548DC  cmpwi    r3, 0
0x817548E0  beq      0x81754948
0x817548E4  lwz      r11, 0xc4(r31)
0x817548E8  lwz      r10, 0x54(r1)
0x817548EC  cmplw    cr6, r10, r11
0x817548F0  beq      cr6, 0x81754948
0x817548F4  lbz      r11, 0(r30)
0x817548F8  rlwinm   r11, r11, 0, 0, 0x1a
0x817548FC  cmplwi   cr6, r11, 0xe0
0x81754900  bne      cr6, 0x81754948
0x81754904  lwz      r11, 0(r29)
0x81754908  cmplwi   cr6, r11, 0
0x8175490C  bne      cr6, 0x81754948
0x81754910  lis      r11, -0x7e54
0x81754914  addi     r26, r11, 0x7c00
0x81754918  mr       r3, r26
0x8175491C  bl       0x81763388
0x81754920  mr       r25, r3
0x81754924  addi     r5, r1, 0x50
0x81754928  mr       r4, r30
0x8175492C  mr       r3, r31
0x81754930  bl       0x8174a098
0x81754934  or.      r30, r3, r3
0x81754938  bne      0x81754954
0x8175493C  mr       r3, r26
0x81754940  mr       r4, r25
0x81754944  bl       0x81763410
0x81754948  li       r3, 0x2726
0x8175494C  addi     r1, r1, 0xa0
0x81754950  b        0x8172d408
0x81754954  lwz      r11, 0x50(r1)
0x81754958  cmpw     cr6, r27, r11
0x8175495C  beq      cr6, 0x8175499c
0x81754960  cmpwi    cr6, r11, 2
0x81754964  bne      cr6, 0x8175493c
0x81754968  lwz      r11, 0x1554(r31)
0x8175496C  b        0x81754980
0x81754970  lwz      r10, 4(r11)
0x81754974  cmplw    cr6, r10, r30
0x81754978  beq      cr6, 0x81754988
0x8175497C  lwz      r11, 0(r11)
0x81754980  cmplwi   cr6, r11, 0
0x81754984  bne      cr6, 0x81754970
0x81754988  cmplwi   cr6, r11, 0
0x8175498C  beq      cr6, 0x8175499c
0x81754990  lwz      r11, 8(r11)
0x81754994  clrlwi.  r11, r11, 0x1f
0x81754998  bne      0x8175493c
0x8175499C  lwz      r11, 0x155c(r31)
0x817549A0  cmplwi   cr6, r11, 0
0x817549A4  beq      cr6, 0x817549c8
0x817549A8  slwi     r3, r11, 0
0x817549AC  mr       r4, r28
0x817549B0  lwz      r11, 0(r3)
0x817549B4  lwz      r11, 8(r11)
0x817549B8  mtctr    r11
0x817549BC  bctrl    
0x817549C0  mr       r6, r3
0x817549C4  b        0x817549cc
0x817549C8  li       r6, 0
0x817549CC  cmplwi   cr6, r6, 0
0x817549D0  beq      cr6, 0x81754a68
0x817549D4  addi     r7, r1, 0x50
0x817549D8  mr       r5, r28
0x817549DC  mr       r4, r29
0x817549E0  mr       r3, r31
0x817549E4  bl       0x8174a4b0
0x817549E8  or.      r8, r3, r3
0x817549EC  bne      0x81754a18
0x817549F0  mr       r7, r30
0x817549F4  mr       r6, r28
0x817549F8  mr       r5, r29
0x817549FC  mr       r4, r27
0x81754A00  mr       r3, r31
0x81754A04  bl       0x81753538
0x81754A08  or.      r8, r3, r3
0x81754A0C  bne      0x81754a40
0x81754A10  li       r31, 0x2776
0x81754A14  b        0x81754a6c
0x81754A18  lwz      r11, 0x50(r1)
0x81754A1C  cmpw     cr6, r27, r11
0x81754A20  beq      cr6, 0x81754a40
0x81754A24  cmpwi    cr6, r11, 2
0x81754A28  bne      cr6, 0x81754a68
0x81754A2C  mr       r4, r8
0x81754A30  mr       r3, r31
0x81754A34  bl       0x8174aa28
0x81754A38  cmpwi    r3, 0
0x81754A3C  beq      0x81754a68
0x81754A40  lhz      r11, 0(r8)
0x81754A44  mr       r3, r26
0x81754A48  lwz      r10, 4(r8)
0x81754A4C  mr       r4, r25
0x81754A50  ori      r11, r11, 0x10
0x81754A54  sth      r11, 0(r8)
0x81754A58  stw      r10, 0(r24)
0x81754A5C  bl       0x81763410
0x81754A60  li       r3, 0
0x81754A64  b        0x8175494c
0x81754A68  li       r31, 0x2726
0x81754A6C  mr       r3, r26
0x81754A70  mr       r4, r25
0x81754A74  bl       0x81763410
0x81754A78  mr       r3, r31
0x81754A7C  b        0x8175494c
~~~

### 0x817561A8 (size 620)
- 0x81756268 computes 0x81AC7C00

~~~asm
0x817561A8  mflr     r12
0x817561AC  bl       0x8172d3a8
0x817561B0  stwu     r1, -0xe0(r1)
0x817561B4  lis      r11, -0x71fc
0x817561B8  mr       r21, r3
0x817561BC  mr       r20, r4
0x817561C0  mr       r25, r5
0x817561C4  mr       r30, r6
0x817561C8  ld       r11, -0x79d0(r11)
0x817561CC  mr       r31, r7
0x817561D0  li       r24, 0
0x817561D4  rlwinm   r11, r11, 0, 0x1e, 0x1e
0x817561D8  cmpldi   cr6, r11, 0
0x817561DC  li       r11, 1
0x817561E0  bne      cr6, 0x817561e8
0x817561E4  mr       r11, r24
0x817561E8  clrlwi.  r11, r11, 0x18
0x817561EC  beq      0x8175640c
0x817561F0  cmplwi   cr6, r25, 0
0x817561F4  beq      cr6, 0x8175640c
0x817561F8  cmplwi   cr6, r30, 1
0x817561FC  blt      cr6, 0x8175640c
0x81756200  lwz      r11, 0(r25)
0x81756204  cmplwi   cr6, r11, 0x14
0x81756208  blt      cr6, 0x8175640c
0x8175620C  mr       r7, r24
0x81756210  cmplwi   cr6, r30, 0
0x81756214  beq      cr6, 0x8175622c
0x81756218  addi     r11, r25, -8
0x8175621C  mtctr    r30
0x81756220  lwzu     r10, 8(r11)
0x81756224  add      r7, r10, r7
0x81756228  bdnz     0x81756220
0x8175622C  lis      r5, 0x4e45
0x81756230  stw      r24, 0x5c(r1)
0x81756234  li       r10, 0
0x81756238  stw      r24, 0x54(r1)
0x8175623C  li       r9, 0
0x81756240  li       r8, 0
0x81756244  li       r6, 0
0x81756248  ori      r5, r5, 0x5472
0x8175624C  li       r4, 2
0x81756250  addi     r3, r21, 0x64
0x81756254  bl       0x81749688
0x81756258  or.      r28, r3, r3
0x8175625C  beq      0x8175640c
0x81756260  lis      r11, -0x7e54
0x81756264  lwz      r27, 4(r25)
0x81756268  addi     r23, r11, 0x7c00
0x8175626C  mr       r3, r23
0x81756270  bl       0x81763388
0x81756274  lis      r9, -0x8000
0x81756278  clrlwi.  r26, r31, 0x1f
0x8175627C  mr       r22, r3
0x81756280  ori      r9, r9, 1
0x81756284  bne      0x817562e4
0x81756288  lwz      r10, 0xc4(r21)
0x8175628C  lwz      r11, 0x10(r27)
0x81756290  cmplw    cr6, r11, r10
0x81756294  beq      cr6, 0x817562e4
0x81756298  rlwinm   r8, r11, 0, 0, 7
0x8175629C  lis      r7, 0x7f00
0x817562A0  cmplw    cr6, r8, r7
0x817562A4  bne      cr6, 0x817562b0
0x817562A8  stw      r10, 0x10(r27)
0x817562AC  b        0x817562e4
0x817562B0  cmpwi    cr6, r11, -1
0x817562B4  bne      cr6, 0x817562c0
0x817562B8  lis      r9, -0x7e00
0x817562BC  b        0x817562e0
0x817562C0  lwz      r11, 0x10(r27)
0x817562C4  lis      r10, -0x2000
0x817562C8  rlwinm   r9, r11, 0, 0, 3
0x817562CC  cmplw    cr6, r9, r10
0x817562D0  bne      cr6, 0x817563ec
0x817562D4  cmpwi    cr6, r11, -1
0x817562D8  beq      cr6, 0x817563ec
0x817562DC  lis      r9, -0x7800
0x817562E0  ori      r9, r9, 1
0x817562E4  lwz      r11, 8(r28)
0x817562E8  mr       r3, r28
0x817562EC  or       r11, r11, r9
0x817562F0  stw      r11, 8(r28)
0x817562F4  bl       0x81748b00
0x817562F8  li       r4, 0
0x817562FC  li       r5, 0xe
0x81756300  bl       0x8172d4f0
0x81756304  cmplwi   cr6, r30, 0
0x81756308  lwz      r29, 0(r28)
0x8175630C  beq      cr6, 0x81756334
0x81756310  addi     r31, r25, -8
0x81756314  mr       r3, r29
0x81756318  lwz      r4, 0xc(r31)
0x8175631C  lwz      r5, 8(r31)
0x81756320  bl       0x8172d590
0x81756324  lwzu     r11, 8(r31)
0x81756328  addic.   r30, r30, -1
0x8175632C  add      r29, r11, r29
0x81756330  bne      0x81756314
0x81756334  cmplwi   cr6, r26, 0
0x81756338  beq      cr6, 0x81756354
0x8175633C  li       r6, 0
0x81756340  mr       r5, r28
0x81756344  mr       r4, r20
0x81756348  mr       r3, r21
0x8175634C  bl       0x8174cdf8
0x81756350  b        0x81756400
0x81756354  lwz      r31, 0(r28)
0x81756358  li       r3, 0
0x8175635C  lbz      r11, 0(r27)
0x81756360  mr       r4, r31
0x81756364  rlwinm   r29, r11, 2, 0x1a, 0x1d
0x81756368  sth      r24, 0xa(r31)
0x8175636C  mr       r5, r29
0x81756370  bl       0x81769850
0x81756374  lbz      r10, 9(r31)
0x81756378  nor      r11, r3, r3
0x8175637C  cmplwi   cr6, r10, 6
0x81756380  sth      r11, 0xa(r31)
0x81756384  bne      cr6, 0x817563e0
0x81756388  lwz      r11, 0xc(r31)
0x8175638C  li       r10, 6
0x81756390  add      r30, r31, r29
0x81756394  li       r5, 0xc
0x81756398  addi     r4, r1, 0x60
0x8175639C  li       r3, 0
0x817563A0  stw      r11, 0x60(r1)
0x817563A4  lwz      r11, 0x10(r31)
0x817563A8  stb      r24, 0x68(r1)
0x817563AC  stb      r10, 0x69(r1)
0x817563B0  stw      r11, 0x64(r1)
0x817563B4  lhz      r11, 2(r31)
0x817563B8  subf     r31, r29, r11
0x817563BC  sth      r31, 0x6a(r1)
0x817563C0  sth      r24, 0x12(r30)
0x817563C4  sth      r24, 0x10(r30)
0x817563C8  bl       0x81769850
0x817563CC  mr       r4, r30
0x817563D0  mr       r5, r31
0x817563D4  bl       0x81769850
0x817563D8  nor      r11, r3, r3
0x817563DC  sth      r11, 0x10(r30)
0x817563E0  mr       r4, r28
0x817563E4  mr       r3, r21
0x817563E8  bl       0x81755e50
0x817563EC  lwz      r11, 0x14(r28)
0x817563F0  mr       r4, r28
0x817563F4  lwz      r3, 0x10(r28)
0x817563F8  mtctr    r11
0x817563FC  bctrl    
0x81756400  mr       r4, r22
0x81756404  mr       r3, r23
0x81756408  bl       0x81763410
0x8175640C  addi     r1, r1, 0xe0
0x81756410  b        0x8172d3f8
~~~

### 0x81756930 (size 176)
- 0x81756944 computes 0x81AC7C00

~~~asm
0x81756930  mflr     r12
0x81756934  bl       0x8172d3c4
0x81756938  stwu     r1, -0x80(r1)
0x8175693C  lis      r11, -0x7e54
0x81756940  mr       r31, r3
0x81756944  addi     r29, r11, 0x7c00
0x81756948  mr       r30, r4
0x8175694C  mr       r3, r29
0x81756950  mr       r28, r5
0x81756954  bl       0x81763388
0x81756958  lwz      r11, 0x1248(r31)
0x8175695C  addi     r5, r31, 0x1248
0x81756960  mr       r27, r3
0x81756964  cmplwi   cr6, r11, 0
0x81756968  beq      cr6, 0x81756990
0x8175696C  addi     r10, r11, 0x28
0x81756970  cmplw    cr6, r28, r10
0x81756974  beq      cr6, 0x81756988
0x81756978  mr       r5, r11
0x8175697C  lwz      r11, 0(r11)
0x81756980  cmplwi   cr6, r11, 0
0x81756984  bne      cr6, 0x8175696c
0x81756988  cmplwi   cr6, r11, 0
0x8175698C  bne      cr6, 0x817569a8
0x81756990  mr       r3, r29
0x81756994  mr       r4, r27
0x81756998  bl       0x81763410
0x8175699C  li       r3, 0x2726
0x817569A0  addi     r1, r1, 0x80
0x817569A4  b        0x8172d414
0x817569A8  lwz      r11, 4(r11)
0x817569AC  cmpw     cr6, r30, r11
0x817569B0  beq      cr6, 0x817569cc
0x817569B4  li       r31, 0x2726
0x817569B8  mr       r3, r29
0x817569BC  mr       r4, r27
0x817569C0  bl       0x81763410
0x817569C4  mr       r3, r31
0x817569C8  b        0x817569a0
0x817569CC  mr       r4, r30
0x817569D0  mr       r3, r31
0x817569D4  bl       0x81756738
0x817569D8  mr       r31, r3
0x817569DC  b        0x817569b8
~~~

### 0x81756F00 (size 424)
- 0x8175704C computes 0x81AC7C00

~~~asm
0x81756F00  mflr     r12
0x81756F04  bl       0x8172d3bc
0x81756F08  stwu     r1, -0x1a0(r1)
0x81756F0C  li       r26, 0
0x81756F10  mr       r30, r3
0x81756F14  stb      r26, 0x60(r1)
0x81756F18  addi     r3, r1, 0x60
0x81756F1C  mr       r27, r4
0x81756F20  mr       r29, r6
0x81756F24  mr       r25, r7
0x81756F28  bl       0x81756418
0x81756F2C  cmpwi    r3, 0
0x81756F30  bne      0x81756f3c
0x81756F34  li       r3, 0x271e
0x81756F38  b        0x817570a0
0x81756F3C  lbz      r11, 0x60(r1)
0x81756F40  addi     r10, r1, 0x60
0x81756F44  li       r28, 1
0x81756F48  b        0x81756f60
0x81756F4C  add      r10, r11, r10
0x81756F50  add      r11, r11, r28
0x81756F54  addi     r10, r10, 1
0x81756F58  addi     r28, r11, 1
0x81756F5C  lbz      r11, 0(r10)
0x81756F60  cmplwi   r11, 0
0x81756F64  bne      0x81756f4c
0x81756F68  lis      r5, 0x4e45
0x81756F6C  addi     r4, r28, 0x50
0x81756F70  ori      r5, r5, 0x5474
0x81756F74  mr       r3, r27
0x81756F78  bl       0x81742bc8
0x81756F7C  or.      r31, r3, r3
0x81756F80  bne      0x81756f8c
0x81756F84  li       r3, 0x2747
0x81756F88  b        0x817570a0
0x81756F8C  cmplwi   cr6, r29, 0
0x81756F90  beq      cr6, 0x81756fd4
0x81756F94  lis      r11, -0x7ea1
0x81756F98  addi     r5, r1, 0x50
0x81756F9C  mr       r3, r29
0x81756FA0  lwz      r4, 0x67c(r11)
0x81756FA4  bl       0x81a72644
0x81756FA8  addic    r11, r3, -1
0x81756FAC  lwz      r10, 0x50(r1)
0x81756FB0  subfe    r11, r11, r11
0x81756FB4  and      r11, r11, r10
0x81756FB8  stw      r11, 0x24(r31)
0x81756FBC  cmplwi   cr6, r11, 0
0x81756FC0  bne      cr6, 0x81756fd4
0x81756FC4  mr       r3, r31
0x81756FC8  bl       0x81a72734
0x81756FCC  li       r3, 0x277b
0x81756FD0  b        0x817570a0
0x81756FD4  addi     r29, r31, 0x50
0x81756FD8  mr       r5, r28
0x81756FDC  addi     r4, r1, 0x60
0x81756FE0  mr       r3, r29
0x81756FE4  bl       0x8172d590
0x81756FE8  stw      r27, 4(r31)
0x81756FEC  addi     r9, r30, 0x990
0x81756FF0  mfmsr    r10
0x81756FF4  mtmsrd   r13, 1
0x81756FF8  lwarx    r11, 0, r9
0x81756FFC  addi     r11, r11, 1
0x81757000  stwcx.   r11, 0, r9
0x81757004  mtmsrd   r10, 1
0x81757008  bne      0x81756ff0
0x8175700C  lis      r10, -0x7e8b
0x81757010  sth      r11, 0x22(r31)
0x81757014  li       r9, -1
0x81757018  stw      r29, 0x1c(r31)
0x8175701C  addi     r10, r10, 0x6ed0
0x81757020  stw      r26, 8(r31)
0x81757024  li       r8, 0x2734
0x81757028  stw      r30, 0x18(r31)
0x8175702C  li       r7, 1
0x81757030  stw      r10, 0x14(r31)
0x81757034  addi     r11, r31, 0x28
0x81757038  stw      r9, 0x10(r31)
0x8175703C  stb      r7, 0x21(r31)
0x81757040  lis      r10, -0x7e54
0x81757044  stw      r8, 0x28(r31)
0x81757048  stw      r11, 0(r25)
0x8175704C  addi     r29, r10, 0x7c00
0x81757050  mr       r3, r29
0x81757054  bl       0x81763388
0x81757058  lwz      r11, 0x1248(r30)
0x8175705C  mr       r28, r3
0x81757060  cmplwi   cr6, r11, 0
0x81757064  bne      cr6, 0x81757070
0x81757068  stw      r26, 0x124c(r30)
0x8175706C  b        0x8175707c
0x81757070  lwz      r10, 0x124c(r30)
0x81757074  ori      r10, r10, 0x10
0x81757078  stw      r10, 0x124c(r30)
0x8175707C  stw      r11, 0(r31)
0x81757080  mr       r4, r31
0x81757084  stw      r31, 0x1248(r30)
0x81757088  mr       r3, r30
0x8175708C  bl       0x817569e0
0x81757090  mr       r3, r29
0x81757094  mr       r4, r28
0x81757098  bl       0x81763410
0x8175709C  li       r3, 0
0x817570A0  addi     r1, r1, 0x1a0
0x817570A4  b        0x8172d40c
~~~

### 0x817570A8 (size 484)
- 0x81757230 computes 0x81AC7C00

~~~asm
0x817570A8  mflr     r12
0x817570AC  bl       0x8172d3bc
0x817570B0  stwu     r1, -0x1c0(r1)
0x817570B4  stw      r5, 0x1e4(r1)
0x817570B8  mr       r30, r6
0x817570BC  mr       r25, r7
0x817570C0  lbz      r9, 0x1e4(r1)
0x817570C4  lbz      r7, 0x1e6(r1)
0x817570C8  li       r26, 0
0x817570CC  lbz      r6, 0x1e7(r1)
0x817570D0  lis      r8, -0x7ea0
0x817570D4  stb      r26, 0x80(r1)
0x817570D8  mr       r29, r3
0x817570DC  lbz      r10, 0x1e5(r1)
0x817570E0  mr       r27, r4
0x817570E4  addi     r5, r8, 0x17c
0x817570E8  mr       r8, r10
0x817570EC  li       r4, 0x1d
0x817570F0  addi     r3, r1, 0x60
0x817570F4  bl       0x81a722e4
0x817570F8  addi     r5, r1, 0x60
0x817570FC  mr       r4, r27
0x81757100  addi     r3, r1, 0x80
0x81757104  bl       0x81756418
0x81757108  cmpwi    r3, 0
0x8175710C  bne      0x81757118
0x81757110  li       r3, 0x271e
0x81757114  b        0x81757284
0x81757118  lbz      r11, 0x80(r1)
0x8175711C  addi     r10, r1, 0x80
0x81757120  li       r28, 1
0x81757124  b        0x8175713c
0x81757128  add      r10, r11, r10
0x8175712C  add      r11, r11, r28
0x81757130  addi     r10, r10, 1
0x81757134  addi     r28, r11, 1
0x81757138  lbz      r11, 0(r10)
0x8175713C  cmplwi   r11, 0
0x81757140  bne      0x81757128
0x81757144  lis      r5, 0x4e45
0x81757148  addi     r4, r28, 0x14f
0x8175714C  ori      r5, r5, 0x5474
0x81757150  mr       r3, r27
0x81757154  bl       0x81742bc8
0x81757158  or.      r31, r3, r3
0x8175715C  bne      0x81757168
0x81757160  li       r3, 0x2747
0x81757164  b        0x81757284
0x81757168  cmplwi   cr6, r30, 0
0x8175716C  beq      cr6, 0x817571b0
0x81757170  lis      r11, -0x7ea1
0x81757174  addi     r5, r1, 0x50
0x81757178  mr       r3, r30
0x8175717C  lwz      r4, 0x67c(r11)
0x81757180  bl       0x81a72644
0x81757184  addic    r11, r3, -1
0x81757188  lwz      r10, 0x50(r1)
0x8175718C  subfe    r11, r11, r11
0x81757190  and      r11, r11, r10
0x81757194  stw      r11, 0x24(r31)
0x81757198  cmplwi   cr6, r11, 0
0x8175719C  bne      cr6, 0x817571b0
0x817571A0  mr       r3, r31
0x817571A4  bl       0x81a72734
0x817571A8  li       r3, 0x277b
0x817571AC  b        0x81757284
0x817571B0  addi     r30, r31, 0x50
0x817571B4  mr       r5, r28
0x817571B8  addi     r4, r1, 0x80
0x817571BC  mr       r3, r30
0x817571C0  bl       0x8172d590
0x817571C4  stw      r27, 4(r31)
0x817571C8  addi     r9, r29, 0x990
0x817571CC  mfmsr    r10
0x817571D0  mtmsrd   r13, 1
0x817571D4  lwarx    r11, 0, r9
0x817571D8  addi     r11, r11, 1
0x817571DC  stwcx.   r11, 0, r9
0x817571E0  mtmsrd   r10, 1
0x817571E4  bne      0x817571cc
0x817571E8  lis      r10, -0x7e8b
0x817571EC  sth      r11, 0x22(r31)
0x817571F0  li       r9, -1
0x817571F4  stw      r30, 0x1c(r31)
0x817571F8  addi     r10, r10, 0x6ed0
0x817571FC  stw      r26, 8(r31)
0x81757200  add      r8, r28, r30
0x81757204  stw      r29, 0x18(r31)
0x81757208  li       r7, 3
0x8175720C  stw      r10, 0x14(r31)
0x81757210  li       r6, 0x2734
0x81757214  stw      r9, 0x10(r31)
0x81757218  addi     r11, r31, 0x28
0x8175721C  stb      r7, 0x21(r31)
0x81757220  stw      r6, 0x28(r31)
0x81757224  lis      r10, -0x7e54
0x81757228  stw      r8, 0x2c(r31)
0x8175722C  stw      r11, 0(r25)
0x81757230  addi     r30, r10, 0x7c00
0x81757234  mr       r3, r30
0x81757238  bl       0x81763388
0x8175723C  lwz      r11, 0x1248(r29)
0x81757240  mr       r28, r3
0x81757244  cmplwi   cr6, r11, 0
0x81757248  bne      cr6, 0x81757254
0x8175724C  stw      r26, 0x124c(r29)
0x81757250  b        0x81757260
0x81757254  lwz      r10, 0x124c(r29)
0x81757258  ori      r10, r10, 0x10
0x8175725C  stw      r10, 0x124c(r29)
0x81757260  stw      r11, 0(r31)
0x81757264  mr       r4, r31
0x81757268  stw      r31, 0x1248(r29)
0x8175726C  mr       r3, r29
0x81757270  bl       0x817569e0
0x81757274  mr       r3, r30
0x81757278  mr       r4, r28
0x8175727C  bl       0x81763410
0x81757280  li       r3, 0
0x81757284  addi     r1, r1, 0x1c0
0x81757288  b        0x8172d40c
~~~

### 0x81757CE0 (size 240)
- 0x81757CF4 computes 0x81AC7C00

~~~asm
0x81757CE0  mflr     r12
0x81757CE4  bl       0x8172d3c0
0x81757CE8  stwu     r1, -0x90(r1)
0x81757CEC  lis      r11, -0x7e54
0x81757CF0  mr       r29, r3
0x81757CF4  addi     r28, r11, 0x7c00
0x81757CF8  mr       r27, r4
0x81757CFC  mr       r3, r28
0x81757D00  mr       r30, r5
0x81757D04  mr       r31, r6
0x81757D08  bl       0x81763388
0x81757D0C  mr       r26, r3
0x81757D10  addi     r5, r1, 0x50
0x81757D14  mr       r4, r30
0x81757D18  mr       r3, r29
0x81757D1C  bl       0x8174a098
0x81757D20  or.      r30, r3, r3
0x81757D24  bne      0x81757d40
0x81757D28  mr       r3, r28
0x81757D2C  mr       r4, r26
0x81757D30  bl       0x81763410
0x81757D34  li       r3, 0x2726
0x81757D38  addi     r1, r1, 0x90
0x81757D3C  b        0x8172d410
0x81757D40  lwz      r11, 0x50(r1)
0x81757D44  cmpw     cr6, r27, r11
0x81757D48  beq      cr6, 0x81757d74
0x81757D4C  cmpwi    cr6, r11, 2
0x81757D50  bne      cr6, 0x81757d28
0x81757D54  mr       r4, r30
0x81757D58  mr       r3, r29
0x81757D5C  bl       0x8174a240
0x81757D60  cmplwi   r3, 0
0x81757D64  beq      0x81757d74
0x81757D68  lwz      r11, 8(r3)
0x81757D6C  clrlwi.  r11, r11, 0x1f
0x81757D70  bne      0x81757d28
0x81757D74  lwz      r11, 0xf0(r30)
0x81757D78  cmplwi   cr6, r11, 0
0x81757D7C  bne      cr6, 0x81757d98
0x81757D80  li       r30, 0x2726
0x81757D84  mr       r3, r28
0x81757D88  mr       r4, r26
0x81757D8C  bl       0x81763410
0x81757D90  mr       r3, r30
0x81757D94  b        0x81757d38
0x81757D98  lwz      r10, 0x40(r11)
0x81757D9C  li       r30, 0
0x81757DA0  stw      r10, 4(r31)
0x81757DA4  lwz      r10, 0x44(r11)
0x81757DA8  stw      r10, 8(r31)
0x81757DAC  lwz      r10, 0x48(r11)
0x81757DB0  stw      r10, 0xc(r31)
0x81757DB4  lwz      r10, 0x4c(r11)
0x81757DB8  stw      r10, 0x10(r31)
0x81757DBC  lwz      r10, 0x50(r11)
0x81757DC0  stw      r10, 0x14(r31)
0x81757DC4  lwz      r11, 0x54(r11)
0x81757DC8  stw      r11, 0x18(r31)
0x81757DCC  b        0x81757d84
~~~

### 0x81759E70 (size 708)
- 0x81759E84 computes 0x81AC7C00

~~~asm
0x81759E70  mflr     r12
0x81759E74  bl       0x8172d3a8
0x81759E78  stwu     r1, -0xc0(r1)
0x81759E7C  lis      r11, -0x7e54
0x81759E80  slwi     r10, r4, 7
0x81759E84  addi     r21, r11, 0x7c00
0x81759E88  add      r11, r10, r3
0x81759E8C  mr       r30, r3
0x81759E90  mr       r3, r21
0x81759E94  mr       r29, r4
0x81759E98  mr       r27, r5
0x81759E9C  mr       r22, r6
0x81759EA0  mr       r23, r7
0x81759EA4  mr       r25, r8
0x81759EA8  mr       r24, r9
0x81759EAC  addi     r28, r11, 0x710
0x81759EB0  bl       0x81763388
0x81759EB4  mr       r20, r3
0x81759EB8  addi     r5, r1, 0x50
0x81759EBC  mr       r4, r27
0x81759EC0  mr       r3, r30
0x81759EC4  bl       0x8174a098
0x81759EC8  or.      r26, r3, r3
0x81759ECC  bne      0x81759ee8
0x81759ED0  mr       r3, r21
0x81759ED4  mr       r4, r20
0x81759ED8  bl       0x81763410
0x81759EDC  li       r3, 0x2726
0x81759EE0  addi     r1, r1, 0xc0
0x81759EE4  b        0x8172d3f8
0x81759EE8  lwz      r11, 0x50(r1)
0x81759EEC  cmpw     cr6, r29, r11
0x81759EF0  beq      cr6, 0x81759f34
0x81759EF4  cmpwi    cr6, r11, 2
0x81759EF8  bne      cr6, 0x81759ed0
0x81759EFC  mr       r4, r26
0x81759F00  mr       r3, r30
0x81759F04  bl       0x8174a240
0x81759F08  cmplwi   r3, 0
0x81759F0C  beq      0x81759f34
0x81759F10  lwz      r11, 8(r3)
0x81759F14  clrlwi.  r11, r11, 0x1f
0x81759F18  beq      0x81759f34
0x81759F1C  li       r31, 0x2726
0x81759F20  mr       r3, r21
0x81759F24  mr       r4, r20
0x81759F28  bl       0x81763410
0x81759F2C  mr       r3, r31
0x81759F30  b        0x81759ee0
0x81759F34  lwz      r31, 0xf0(r26)
0x81759F38  rlwinm.  r11, r24, 0, 0x1b, 0x1b
0x81759F3C  beq      0x81759f68
0x81759F40  mr       r4, r31
0x81759F44  mr       r3, r30
0x81759F48  bl       0x81759ca0
0x81759F4C  li       r11, 0
0x81759F50  li       r31, 0
0x81759F54  stw      r11, 0xf0(r26)
0x81759F58  lwz      r11, 0x1550(r30)
0x81759F5C  addi     r11, r11, 1
0x81759F60  stw      r11, 0x1550(r30)
0x81759F64  b        0x81759f20
0x81759F68  cmplwi   cr6, r31, 0
0x81759F6C  bne      cr6, 0x8175a098
0x81759F70  lbz      r11, 0x6a(r28)
0x81759F74  lis      r5, 0x4e45
0x81759F78  lbz      r10, 0x67(r28)
0x81759F7C  mr       r3, r29
0x81759F80  rotlwi   r11, r11, 4
0x81759F84  ori      r5, r5, 0x5447
0x81759F88  add      r11, r11, r10
0x81759F8C  addi     r11, r11, 0x1c
0x81759F90  slwi     r4, r11, 2
0x81759F94  bl       0x81742bc8
0x81759F98  or.      r31, r3, r3
0x81759F9C  bne      0x81759fa8
0x81759FA0  li       r31, 0x2747
0x81759FA4  b        0x81759f20
0x81759FA8  lis      r10, -0x7e8a
0x81759FAC  stw      r29, 0(r31)
0x81759FB0  addi     r11, r31, 0x14
0x81759FB4  addi     r10, r10, -0x6368
0x81759FB8  li       r9, -1
0x81759FBC  stw      r11, 0x14(r31)
0x81759FC0  li       r8, 0
0x81759FC4  stw      r11, 0x18(r31)
0x81759FC8  stw      r10, 0x28(r31)
0x81759FCC  lis      r11, -0x7ea1
0x81759FD0  stw      r8, 0x1c(r31)
0x81759FD4  stw      r30, 0x2c(r31)
0x81759FD8  stw      r9, 0x24(r31)
0x81759FDC  lbz      r10, 0x74(r28)
0x81759FE0  mulli    r10, r10, 0x3e8
0x81759FE4  stw      r10, 0x30(r31)
0x81759FE8  lwz      r11, 0x46c(r11)
0x81759FEC  lwz      r11, 0x10(r11)
0x81759FF0  stw      r11, 0x34(r31)
0x81759FF4  lbz      r11, 0x6a(r28)
0x81759FF8  rotlwi   r11, r11, 6
0x81759FFC  add      r11, r11, r31
0x8175A000  addi     r11, r11, 0x60
0x8175A004  stw      r11, 0x3c(r31)
0x8175A008  lbz      r11, 0x6a(r28)
0x8175A00C  stw      r11, 0x58(r31)
0x8175A010  lbz      r11, 0(r27)
0x8175A014  rlwinm   r11, r11, 0, 0, 0x1a
0x8175A018  cmplwi   cr6, r11, 0x80
0x8175A01C  lbz      r11, 0x67(r28)
0x8175A020  rotlwi   r11, r11, 2
0x8175A024  bne      cr6, 0x8175a034
0x8175A028  addi     r11, r11, 0xf
0x8175A02C  rlwinm   r11, r11, 0, 0, 0x1b
0x8175A030  b        0x8175a03c
0x8175A034  addi     r11, r11, 7
0x8175A038  rlwinm   r11, r11, 0, 0, 0x1c
0x8175A03C  addi     r27, r11, 0x2b
0x8175A040  lis      r11, -0x7e8a
0x8175A044  addi     r8, r31, 0xc
0x8175A048  mr       r7, r31
0x8175A04C  addi     r6, r11, -0x66b8
0x8175A050  mr       r5, r27
0x8175A054  mr       r4, r29
0x8175A058  mr       r3, r30
0x8175A05C  bl       0x817586c8
0x8175A060  cmpwi    r3, 0
0x8175A064  beq      0x8175a124
0x8175A068  lis      r11, -0x7e8a
0x8175A06C  addi     r8, r31, 0x10
0x8175A070  mr       r7, r31
0x8175A074  addi     r6, r11, -0x66b8
0x8175A078  mr       r5, r27
0x8175A07C  mr       r4, r29
0x8175A080  mr       r3, r30
0x8175A084  bl       0x817586c8
0x8175A088  cmpwi    r3, 0
0x8175A08C  beq      0x8175a124
0x8175A090  stw      r31, 0xf0(r26)
0x8175A094  stw      r26, 4(r31)
0x8175A098  lwz      r11, 0x1550(r30)
0x8175A09C  rlwinm.  r10, r24, 0, 0x1c, 0x1c
0x8175A0A0  addi     r11, r11, 1
0x8175A0A4  stw      r11, 0x1550(r30)
0x8175A0A8  beq      0x8175a0e0
0x8175A0AC  cmplwi   cr6, r25, 0xfa0
0x8175A0B0  mr       r10, r25
0x8175A0B4  bgt      cr6, 0x8175a0bc
0x8175A0B8  li       r10, 0xfa0
0x8175A0BC  lis      r11, 0x5f5
0x8175A0C0  ori      r11, r11, 0xe100
0x8175A0C4  cmplw    cr6, r10, r11
0x8175A0C8  bge      cr6, 0x8175a0dc
0x8175A0CC  cmplwi   cr6, r25, 0xfa0
0x8175A0D0  mr       r11, r25
0x8175A0D4  bgt      cr6, 0x8175a0dc
0x8175A0D8  li       r11, 0xfa0
0x8175A0DC  stw      r11, 0x30(r31)
0x8175A0E0  rlwinm.  r11, r24, 0, 0x1d, 0x1d
0x8175A0E4  beq      0x8175a10c
0x8175A0E8  lbz      r11, 0x67(r28)
0x8175A0EC  rotlwi   r5, r11, 2
0x8175A0F0  cmplw    cr6, r23, r5
0x8175A0F4  bge      cr6, 0x8175a0fc
0x8175A0F8  mr       r5, r23
0x8175A0FC  stw      r5, 0x38(r31)
0x8175A100  mr       r4, r22
0x8175A104  lwz      r3, 0x3c(r31)
0x8175A108  bl       0x8172d590
0x8175A10C  clrlwi.  r11, r24, 0x1e
0x8175A110  beq      0x8175a11c
0x8175A114  clrlwi   r11, r24, 0x1f
0x8175A118  stw      r11, 8(r31)
0x8175A11C  li       r31, 0
0x8175A120  b        0x81759f20
0x8175A124  mr       r4, r31
0x8175A128  mr       r3, r30
0x8175A12C  bl       0x81759ca0
0x8175A130  b        0x81759fa0
~~~

### 0x8175A138 (size 192)
- 0x8175A14C computes 0x81AC7C00

~~~asm
0x8175A138  mflr     r12
0x8175A13C  bl       0x8172d3c4
0x8175A140  stwu     r1, -0x80(r1)
0x8175A144  lis      r11, -0x7e54
0x8175A148  mr       r31, r3
0x8175A14C  addi     r29, r11, 0x7c00
0x8175A150  mr       r28, r4
0x8175A154  mr       r3, r29
0x8175A158  mr       r30, r5
0x8175A15C  bl       0x81763388
0x8175A160  lwz      r4, 0x1250(r31)
0x8175A164  addi     r11, r31, 0x1250
0x8175A168  mr       r27, r3
0x8175A16C  cmplwi   cr6, r4, 0
0x8175A170  beq      cr6, 0x8175a198
0x8175A174  addi     r10, r4, 0x74
0x8175A178  cmplw    cr6, r30, r10
0x8175A17C  beq      cr6, 0x8175a190
0x8175A180  mr       r11, r4
0x8175A184  lwz      r4, 0(r4)
0x8175A188  cmplwi   cr6, r4, 0
0x8175A18C  bne      cr6, 0x8175a174
0x8175A190  cmplwi   cr6, r4, 0
0x8175A194  bne      cr6, 0x8175a1b0
0x8175A198  mr       r3, r29
0x8175A19C  mr       r4, r27
0x8175A1A0  bl       0x81763410
0x8175A1A4  li       r3, 0x2726
0x8175A1A8  addi     r1, r1, 0x80
0x8175A1AC  b        0x8172d414
0x8175A1B0  lwz      r10, 4(r4)
0x8175A1B4  cmpw     cr6, r10, r28
0x8175A1B8  beq      cr6, 0x8175a1d4
0x8175A1BC  li       r31, 0x2726
0x8175A1C0  mr       r3, r29
0x8175A1C4  mr       r4, r27
0x8175A1C8  bl       0x81763410
0x8175A1CC  mr       r3, r31
0x8175A1D0  b        0x8175a1a8
0x8175A1D4  lwz      r10, 0(r4)
0x8175A1D8  mr       r3, r31
0x8175A1DC  stw      r10, 0(r11)
0x8175A1E0  lwz      r11, 0x1254(r31)
0x8175A1E4  addi     r11, r11, 1
0x8175A1E8  stw      r11, 0x1254(r31)
0x8175A1EC  bl       0x81759d00
0x8175A1F0  li       r31, 0
0x8175A1F4  b        0x8175a1c0
~~~

### 0x8175B9C0 (size 2056)
- 0x8175BC48 computes 0x81AC7C00

~~~asm
0x8175B9C0  mflr     r12
0x8175B9C4  bl       0x8172d390
0x8175B9C8  stwu     r1, -0x130(r1)
0x8175B9CC  mr       r29, r3
0x8175B9D0  stw      r4, 0x14c(r1)
0x8175B9D4  mr       r18, r5
0x8175B9D8  mr       r28, r6
0x8175B9DC  mr       r27, r7
0x8175B9E0  mr       r30, r8
0x8175B9E4  mr       r14, r10
0x8175B9E8  li       r20, 0
0x8175B9EC  lis      r23, 1
0x8175B9F0  cmplwi   cr6, r5, 0
0x8175B9F4  beq      cr6, 0x8175ba40
0x8175B9F8  cmplw    cr6, r6, r23
0x8175B9FC  blt      cr6, 0x8175ba10
0x8175BA00  slwi     r11, r5, 2
0x8175BA04  add      r10, r11, r6
0x8175BA08  cmplw    cr6, r10, r23
0x8175BA0C  bge      cr6, 0x8175ba18
0x8175BA10  li       r31, 0x2726
0x8175BA14  b        0x8175bce0
0x8175BA18  cmplw    cr6, r27, r23
0x8175BA1C  blt      cr6, 0x8175ba10
0x8175BA20  add      r10, r11, r27
0x8175BA24  cmplw    cr6, r10, r23
0x8175BA28  blt      cr6, 0x8175ba10
0x8175BA2C  cmplw    cr6, r30, r23
0x8175BA30  blt      cr6, 0x8175ba10
0x8175BA34  add      r11, r11, r30
0x8175BA38  cmplw    cr6, r11, r23
0x8175BA3C  blt      cr6, 0x8175ba10
0x8175BA40  lwz      r16, 0x184(r1)
0x8175BA44  cmplwi   cr6, r9, 0
0x8175BA48  beq      cr6, 0x8175ba78
0x8175BA4C  cmplw    cr6, r14, r23
0x8175BA50  blt      cr6, 0x8175ba10
0x8175BA54  slwi     r11, r9, 2
0x8175BA58  add      r10, r11, r14
0x8175BA5C  cmplw    cr6, r10, r23
0x8175BA60  blt      cr6, 0x8175ba10
0x8175BA64  cmplw    cr6, r16, r23
0x8175BA68  blt      cr6, 0x8175ba10
0x8175BA6C  add      r11, r11, r16
0x8175BA70  cmplw    cr6, r11, r23
0x8175BA74  blt      cr6, 0x8175ba10
0x8175BA78  add      r5, r18, r9
0x8175BA7C  lwz      r9, 0x1a4(r1)
0x8175BA80  mr       r3, r29
0x8175BA84  lwz      r8, 0x19c(r1)
0x8175BA88  lwz      r7, 0x194(r1)
0x8175BA8C  lwz      r6, 0x18c(r1)
0x8175BA90  bl       0x8175b720
0x8175BA94  or.      r24, r3, r3
0x8175BA98  bne      0x8175baa4
0x8175BA9C  li       r31, 0x2747
0x8175BAA0  b        0x8175bce0
0x8175BAA4  lwz      r10, 0x64(r24)
0x8175BAA8  mr       r21, r20
0x8175BAAC  lwz      r11, 0x5c(r24)
0x8175BAB0  cmplwi   cr6, r18, 0
0x8175BAB4  cntlzw   r10, r10
0x8175BAB8  rlwinm   r10, r10, 0x1b, 0x1f, 0x1f
0x8175BABC  stw      r10, 0x6c(r1)
0x8175BAC0  beq      cr6, 0x8175bc44
0x8175BAC4  addi     r31, r11, 0x14
0x8175BAC8  subf     r22, r30, r27
0x8175BACC  subf     r25, r30, r28
0x8175BAD0  lwzx     r11, r25, r30
0x8175BAD4  cmplw    cr6, r11, r23
0x8175BAD8  blt      cr6, 0x8175bcd0
0x8175BADC  addi     r11, r11, 0x24
0x8175BAE0  cmplw    cr6, r11, r23
0x8175BAE4  blt      cr6, 0x8175bcd0
0x8175BAE8  lwzx     r4, r22, r30
0x8175BAEC  cmplw    cr6, r4, r23
0x8175BAF0  blt      cr6, 0x8175bcd0
0x8175BAF4  addi     r11, r4, 8
0x8175BAF8  cmplw    cr6, r11, r23
0x8175BAFC  blt      cr6, 0x8175bcd0
0x8175BB00  lwz      r11, 0(r30)
0x8175BB04  cmplw    cr6, r11, r23
0x8175BB08  blt      cr6, 0x8175bcd0
0x8175BB0C  addi     r11, r11, 0x10
0x8175BB10  cmplw    cr6, r11, r23
0x8175BB14  blt      cr6, 0x8175bcd0
0x8175BB18  addi     r28, r31, 4
0x8175BB1C  li       r5, 8
0x8175BB20  mr       r3, r28
0x8175BB24  bl       0x8172d590
0x8175BB28  addi     r27, r31, 0x50
0x8175BB2C  li       r5, 0x24
0x8175BB30  lwzx     r4, r25, r30
0x8175BB34  addi     r26, r27, -0x24
0x8175BB38  addi     r3, r26, -0x20
0x8175BB3C  bl       0x8172d590
0x8175BB40  lbz      r11, 4(r31)
0x8175BB44  rlwinm   r11, r11, 0, 0, 0x1a
0x8175BB48  cmplwi   cr6, r11, 0x80
0x8175BB4C  bne      cr6, 0x8175bbc0
0x8175BB50  lbz      r11, 0(r26)
0x8175BB54  cmplwi   cr6, r11, 2
0x8175BB58  bne      cr6, 0x8175bbc0
0x8175BB5C  lwz      r11, 0(r31)
0x8175BB60  li       r9, 0x10
0x8175BB64  addi     r26, r31, 0x40
0x8175BB68  ori      r11, r11, 4
0x8175BB6C  stw      r9, 0x54(r1)
0x8175BB70  mr       r10, r26
0x8175BB74  stw      r11, 0(r31)
0x8175BB78  li       r9, 0
0x8175BB7C  lwz      r5, 0(r30)
0x8175BB80  li       r8, 0
0x8175BB84  li       r7, 0x10
0x8175BB88  addi     r6, r31, 0x30
0x8175BB8C  mr       r4, r28
0x8175BB90  mr       r3, r29
0x8175BB94  bl       0x8174a128
0x8175BB98  li       r5, 0x24
0x8175BB9C  mr       r3, r27
0x8175BBA0  lwzx     r4, r25, r30
0x8175BBA4  bl       0x8172d590
0x8175BBA8  li       r9, 0x30
0x8175BBAC  mr       r8, r27
0x8175BBB0  li       r7, 0x10
0x8175BBB4  li       r5, 0x10
0x8175BBB8  mr       r4, r26
0x8175BBBC  b        0x8175bc20
0x8175BBC0  lwz      r11, 0(r31)
0x8175BBC4  addi     r27, r31, 0x40
0x8175BBC8  li       r10, 0
0x8175BBCC  stw      r20, 0x54(r1)
0x8175BBD0  ori      r11, r11, 2
0x8175BBD4  mr       r8, r27
0x8175BBD8  stw      r11, 0(r31)
0x8175BBDC  li       r9, 0x18
0x8175BBE0  lwz      r5, 0(r30)
0x8175BBE4  li       r7, 0x10
0x8175BBE8  addi     r6, r31, 0x30
0x8175BBEC  mr       r4, r28
0x8175BBF0  mr       r3, r29
0x8175BBF4  bl       0x8174a128
0x8175BBF8  addi     r28, r31, 0x58
0x8175BBFC  li       r5, 0x24
0x8175BC00  lwzx     r4, r25, r30
0x8175BC04  mr       r3, r28
0x8175BC08  bl       0x8172d590
0x8175BC0C  li       r9, 0x28
0x8175BC10  mr       r8, r28
0x8175BC14  li       r7, 8
0x8175BC18  li       r5, 0x18
0x8175BC1C  mr       r4, r27
0x8175BC20  li       r10, 1
0x8175BC24  addi     r6, r24, 8
0x8175BC28  mr       r3, r29
0x8175BC2C  bl       0x8174a268
0x8175BC30  addi     r21, r21, 1
0x8175BC34  addi     r30, r30, 4
0x8175BC38  addi     r31, r31, 0xac
0x8175BC3C  cmplw    cr6, r21, r18
0x8175BC40  blt      cr6, 0x8175bad0
0x8175BC44  lis      r11, -0x7e54
0x8175BC48  addi     r17, r11, 0x7c00
0x8175BC4C  mr       r3, r17
0x8175BC50  bl       0x81763388
0x8175BC54  mr       r15, r3
0x8175BC58  addi     r4, r1, 0x70
0x8175BC5C  mr       r3, r29
0x8175BC60  bl       0x8174ac90
0x8175BC64  lwz      r11, 0x1250(r29)
0x8175BC68  mr       r23, r20
0x8175BC6C  cmplwi   cr6, r18, 0
0x8175BC70  stw      r11, 0(r24)
0x8175BC74  stw      r24, 0x1250(r29)
0x8175BC78  lwz      r11, 0x1254(r29)
0x8175BC7C  addi     r11, r11, 1
0x8175BC80  stw      r11, 0x1254(r29)
0x8175BC84  lbz      r19, 0x90(r1)
0x8175BC88  lwz      r31, 0x5c(r24)
0x8175BC8C  beq      cr6, 0x8175bfcc
0x8175BC90  lis      r11, 0x5f5
0x8175BC94  addi     r25, r24, 0x7c
0x8175BC98  mr       r20, r18
0x8175BC9C  mr       r23, r18
0x8175BCA0  lis      r22, -0x7e58
0x8175BCA4  ori      r21, r11, 0xe100
0x8175BCA8  lbz      r11, 0x18(r31)
0x8175BCAC  addi     r26, r31, 0x18
0x8175BCB0  rlwinm.  r11, r11, 0, 0, 0x1a
0x8175BCB4  beq      0x8175bcec
0x8175BCB8  cmplwi   cr6, r11, 0x40
0x8175BCBC  beq      cr6, 0x8175bcec
0x8175BCC0  cmplwi   cr6, r11, 0x80
0x8175BCC4  beq      cr6, 0x8175bcec
0x8175BCC8  li       r6, 6
0x8175BCCC  b        0x8175bfac
0x8175BCD0  mr       r4, r24
0x8175BCD4  mr       r3, r29
0x8175BCD8  li       r31, 0x2726
0x8175BCDC  bl       0x81759d00
0x8175BCE0  lwz      r11, 0x1ac(r1)
0x8175BCE4  stw      r20, 0(r11)
0x8175BCE8  b        0x8175c130
0x8175BCEC  lwz      r10, 0x2a(r31)
0x8175BCF0  addi     r27, r31, 0x2a
0x8175BCF4  cmplwi   cr6, r10, 0
0x8175BCF8  bne      cr6, 0x8175bd08
0x8175BCFC  lhz      r10, 0x2e(r31)
0x8175BD00  cmplwi   r10, 0
0x8175BD04  beq      0x8175bcc8
0x8175BD08  lbz      r30, 0x40(r31)
0x8175BD0C  clrlwi   r9, r19, 0x18
0x8175BD10  li       r28, 0
0x8175BD14  cmplw    cr6, r30, r9
0x8175BD18  beq      cr6, 0x8175bda8
0x8175BD1C  cmplwi   cr6, r11, 0
0x8175BD20  beq      cr6, 0x8175bd34
0x8175BD24  cmplwi   cr6, r11, 0x40
0x8175BD28  bne      cr6, 0x8175bd80
0x8175BD2C  cmplwi   cr6, r11, 0
0x8175BD30  bne      cr6, 0x8175bd58
0x8175BD34  cmplwi   cr6, r30, 0
0x8175BD38  bne      cr6, 0x8175bd58
0x8175BD3C  mr       r3, r29
0x8175BD40  lwz      r4, 0x14c(r1)
0x8175BD44  bl       0x8174aa00
0x8175BD48  cmpwi    r3, 0
0x8175BD4C  beq      0x8175bd58
0x8175BD50  li       r28, 1
0x8175BD54  b        0x8175bd80
0x8175BD58  lbz      r11, 0(r26)
0x8175BD5C  rlwinm   r11, r11, 0, 0, 0x1a
0x8175BD60  cmplwi   cr6, r11, 0x40
0x8175BD64  bne      cr6, 0x8175bcc8
0x8175BD68  cmplwi   cr6, r30, 0
0x8175BD6C  beq      cr6, 0x8175bcc8
0x8175BD70  li       r3, 0xe
0x8175BD74  bl       0x81a72254
0x8175BD78  cmpwi    r3, 0
0x8175BD7C  beq      0x8175bcc8
0x8175BD80  lwz      r11, 0x1564(r29)
0x8175BD84  cmplwi   cr6, r11, 0
0x8175BD88  beq      cr6, 0x8175bda8
0x8175BD8C  cmpwi    cr6, r28, 0
0x8175BD90  bne      cr6, 0x8175bda8
0x8175BD94  mr       r3, r29
0x8175BD98  lwz      r4, 0x14c(r1)
0x8175BD9C  bl       0x8174a9d8
0x8175BDA0  cmpwi    r3, 0
0x8175BDA4  beq      0x8175bcc8
0x8175BDA8  addi     r11, r29, 0xcc
0x8175BDAC  mr       r10, r27
0x8175BDB0  addi     r8, r11, 6
0x8175BDB4  lbz      r9, 0(r11)
0x8175BDB8  lbz      r7, 0(r10)
0x8175BDBC  subf.    r9, r7, r9
0x8175BDC0  bne      0x8175bdd4
0x8175BDC4  addi     r11, r11, 1
0x8175BDC8  addi     r10, r10, 1
0x8175BDCC  cmpw     cr6, r11, r8
0x8175BDD0  bne      cr6, 0x8175bdb4
0x8175BDD4  cmpwi    r9, 0
0x8175BDD8  bne      0x8175be8c
0x8175BDDC  addi     r5, r1, 0x64
0x8175BDE0  mr       r4, r26
0x8175BDE4  mr       r3, r29
0x8175BDE8  bl       0x8174a098
0x8175BDEC  cmplwi   r3, 0
0x8175BDF0  beq      0x8175bcc8
0x8175BDF4  lwz      r30, 0xf0(r3)
0x8175BDF8  cmplwi   cr6, r30, 0
0x8175BDFC  beq      cr6, 0x8175bcc8
0x8175BE00  lwz      r11, 8(r30)
0x8175BE04  cmpwi    cr6, r11, 0
0x8175BE08  bne      cr6, 0x8175be18
0x8175BE0C  lbz      r11, 0(r25)
0x8175BE10  ori      r11, r11, 4
0x8175BE14  stb      r11, 0(r25)
0x8175BE18  lwz      r5, 0x38(r30)
0x8175BE1C  cmplwi   cr6, r5, 0
0x8175BE20  beq      cr6, 0x8175be4c
0x8175BE24  lwz      r4, 0x3c(r30)
0x8175BE28  lwz      r3, 0x9c(r31)
0x8175BE2C  bl       0x8172d590
0x8175BE30  lwz      r11, 0x9c(r31)
0x8175BE34  lbz      r10, 0(r25)
0x8175BE38  ori      r10, r10, 8
0x8175BE3C  stw      r11, 8(r25)
0x8175BE40  lwz      r11, 0x38(r30)
0x8175BE44  stb      r10, 0(r25)
0x8175BE48  sth      r11, 6(r25)
0x8175BE4C  lwz      r11, 0x60(r24)
0x8175BE50  lbz      r10, 0(r25)
0x8175BE54  ori      r10, r10, 3
0x8175BE58  sth      r11, 2(r25)
0x8175BE5C  lwz      r11, 0x60(r24)
0x8175BE60  stb      r10, 0(r25)
0x8175BE64  sth      r11, 4(r25)
0x8175BE68  stw      r21, 0x14(r25)
0x8175BE6C  stw      r21, 0x10(r25)
0x8175BE70  lwz      r3, 0x18(r24)
0x8175BE74  cmplwi   cr6, r3, 0
0x8175BE78  beq      cr6, 0x8175bcc8
0x8175BE7C  li       r5, 0
0x8175BE80  li       r4, 1
0x8175BE84  bl       0x81a72234
0x8175BE88  b        0x8175bcc8
0x8175BE8C  lbz      r11, 0(r26)
0x8175BE90  rlwinm   r11, r11, 0, 0, 0x1a
0x8175BE94  cmplwi   cr6, r11, 0x80
0x8175BE98  bne      cr6, 0x8175bf20
0x8175BE9C  lwz      r11, 0x1560(r29)
0x8175BEA0  cmplwi   cr6, r11, 6
0x8175BEA4  bne      cr6, 0x8175bcc8
0x8175BEA8  lwz      r10, 0x20(r31)
0x8175BEAC  cmplwi   cr6, r10, 0
0x8175BEB0  beq      cr6, 0x8175bcc8
0x8175BEB4  lwz      r11, 0x24(r31)
0x8175BEB8  cmplwi   cr6, r11, 0
0x8175BEBC  beq      cr6, 0x8175bcc8
0x8175BEC0  lhz      r9, 0x28(r31)
0x8175BEC4  cmplwi   r9, 0
0x8175BEC8  beq      0x8175bcc8
0x8175BECC  lwz      r9, 0x1564(r29)
0x8175BED0  lwz      r9, 0xe0(r9)
0x8175BED4  cmplw    cr6, r11, r9
0x8175BED8  bne      cr6, 0x8175bf0c
0x8175BEDC  stw      r10, 0x10(r31)
0x8175BEE0  lhz      r11, 0x6c28(r22)
0x8175BEE4  sth      r11, 0xe(r31)
0x8175BEE8  lwz      r11, 0x1564(r29)
0x8175BEEC  lwz      r10, 0x10(r31)
0x8175BEF0  lwz      r11, 0xe0(r11)
0x8175BEF4  cmplw    cr6, r11, r10
0x8175BEF8  beq      cr6, 0x8175bf18
0x8175BEFC  lwz      r11, 0x14(r31)
0x8175BF00  ori      r11, r11, 0x10
0x8175BF04  stw      r11, 0x14(r31)
0x8175BF08  b        0x8175bf18
0x8175BF0C  stw      r11, 0x10(r31)
0x8175BF10  lhz      r11, 0x28(r31)
0x8175BF14  sth      r11, 0xe(r31)
0x8175BF18  li       r6, 2
0x8175BF1C  b        0x8175bfac
0x8175BF20  cmplwi   cr6, r11, 0x40
0x8175BF24  li       r3, 0xe
0x8175BF28  bne      cr6, 0x8175bf8c
0x8175BF2C  bl       0x81a72254
0x8175BF30  cmpwi    r3, 0
0x8175BF34  beq      0x8175bcc8
0x8175BF38  lwz      r11, 0x20(r31)
0x8175BF3C  addi     r3, r1, 0x68
0x8175BF40  stw      r11, 0x68(r1)
0x8175BF44  bl       0x817498c8
0x8175BF48  cmpwi    r3, 0
0x8175BF4C  beq      0x8175bcc8
0x8175BF50  lwz      r9, 0xc4(r29)
0x8175BF54  cmplwi   cr6, r9, 0
0x8175BF58  beq      cr6, 0x8175bcc8
0x8175BF5C  lwz      r11, 0xc8(r29)
0x8175BF60  cmplwi   cr6, r11, 0
0x8175BF64  beq      cr6, 0x8175bcc8
0x8175BF68  lwz      r10, 0x68(r1)
0x8175BF6C  and      r9, r11, r9
0x8175BF70  and      r11, r11, r10
0x8175BF74  cmplw    cr6, r9, r11
0x8175BF78  bne      cr6, 0x8175bcc8
0x8175BF7C  stw      r10, 0x10(r31)
0x8175BF80  lhz      r11, 0x6c28(r22)
0x8175BF84  sth      r11, 0xe(r31)
0x8175BF88  b        0x8175bf98
0x8175BF8C  bl       0x81a72254
0x8175BF90  cmpwi    r3, 0
0x8175BF94  bne      0x8175bcc8
0x8175BF98  lwz      r11, 0x6c(r1)
0x8175BF9C  cntlzw   r11, r11
0x8175BFA0  rlwinm   r11, r11, 0x1b, 0x1f, 0x1f
0x8175BFA4  xori     r11, r11, 1
0x8175BFA8  addi     r6, r11, 4
0x8175BFAC  mr       r5, r31
0x8175BFB0  mr       r4, r24
0x8175BFB4  mr       r3, r29
0x8175BFB8  bl       0x81759dd8
0x8175BFBC  addic.   r20, r20, -1
0x8175BFC0  addi     r25, r25, 0x18
0x8175BFC4  addi     r31, r31, 0xac
0x8175BFC8  bne      0x8175bca8
0x8175BFCC  lwz      r10, 0x58(r24)
0x8175BFD0  cmplw    cr6, r23, r10
0x8175BFD4  bge      cr6, 0x8175c108
0x8175BFD8  subf     r11, r18, r23
0x8175BFDC  subf     r25, r16, r14
0x8175BFE0  slwi     r11, r11, 2
0x8175BFE4  subf     r26, r23, r10
0x8175BFE8  add      r27, r11, r16
0x8175BFEC  lwz      r11, 0x14(r31)
0x8175BFF0  ori      r11, r11, 1
0x8175BFF4  stw      r11, 0x14(r31)
0x8175BFF8  lwzx     r4, r25, r27
0x8175BFFC  cmplwi   cr6, r4, 0
0x8175C000  stw      r4, 0x60(r1)
0x8175C004  beq      cr6, 0x8175c050
0x8175C008  rlwinm.  r11, r4, 0, 0, 7
0x8175C00C  bne      0x8175c050
0x8175C010  addi     r5, r1, 0x64
0x8175C014  mr       r3, r29
0x8175C018  bl       0x8174a5a0
0x8175C01C  cmplwi   r3, 0
0x8175C020  beq      0x8175c050
0x8175C024  lhz      r11, 0(r3)
0x8175C028  rlwinm.  r11, r11, 0, 0x1d, 0x1d
0x8175C02C  beq      0x8175c050
0x8175C030  lwz      r11, 0x64(r1)
0x8175C034  lwz      r10, 0x14c(r1)
0x8175C038  cmpw     cr6, r10, r11
0x8175C03C  beq      cr6, 0x8175c048
0x8175C040  cmpwi    cr6, r11, 2
0x8175C044  bne      cr6, 0x8175c0e4
0x8175C048  lwz      r11, 0xbc(r3)
0x8175C04C  stw      r11, 0x60(r1)
0x8175C050  addi     r3, r1, 0x60
0x8175C054  bl       0x817498c8
0x8175C058  cmpwi    r3, 0
0x8175C05C  beq      0x8175c0e4
0x8175C060  lwz      r11, 0xc4(r29)
0x8175C064  lwz      r10, 0x60(r1)
0x8175C068  cmplw    cr6, r10, r11
0x8175C06C  beq      cr6, 0x8175c0e4
0x8175C070  lwz      r3, 0x155c(r29)
0x8175C074  lwz      r28, 0(r27)
0x8175C078  cmplwi   cr6, r3, 0
0x8175C07C  beq      cr6, 0x8175c09c
0x8175C080  lwz      r11, 0(r3)
0x8175C084  mr       r4, r28
0x8175C088  lwz      r11, 8(r11)
0x8175C08C  mtctr    r11
0x8175C090  bctrl    
0x8175C094  mr       r6, r3
0x8175C098  b        0x8175c0a0
0x8175C09C  li       r6, 0
0x8175C0A0  cmplwi   cr6, r6, 0
0x8175C0A4  mr       r3, r29
0x8175C0A8  beq      cr6, 0x8175c0e8
0x8175C0AC  addi     r7, r1, 0x64
0x8175C0B0  lwz      r4, 0x60(r1)
0x8175C0B4  mr       r5, r28
0x8175C0B8  bl       0x8174a3c8
0x8175C0BC  or.      r30, r3, r3
0x8175C0C0  bne      0x8175c13c
0x8175C0C4  mr       r6, r28
0x8175C0C8  lwz      r28, 0x14c(r1)
0x8175C0CC  mr       r3, r29
0x8175C0D0  lwz      r5, 0x60(r1)
0x8175C0D4  mr       r4, r28
0x8175C0D8  bl       0x817534d0
0x8175C0DC  or.      r30, r3, r3
0x8175C0E0  bne      0x8175c154
0x8175C0E4  mr       r3, r29
0x8175C0E8  li       r6, 6
0x8175C0EC  mr       r5, r31
0x8175C0F0  mr       r4, r24
0x8175C0F4  bl       0x81759dd8
0x8175C0F8  addic.   r26, r26, -1
0x8175C0FC  addi     r27, r27, 4
0x8175C100  addi     r31, r31, 0xac
0x8175C104  bne      0x8175bfec
0x8175C108  lwz      r11, 0x1ac(r1)
0x8175C10C  addi     r10, r24, 0x74
0x8175C110  mr       r4, r24
0x8175C114  mr       r3, r29
0x8175C118  stw      r10, 0(r11)
0x8175C11C  bl       0x8175a2b8
0x8175C120  mr       r3, r17
0x8175C124  mr       r4, r15
0x8175C128  li       r31, 0
0x8175C12C  bl       0x81763410
0x8175C130  mr       r3, r31
0x8175C134  addi     r1, r1, 0x130
0x8175C138  b        0x8172d3e0
0x8175C13C  lwz      r11, 0x64(r1)
0x8175C140  lwz      r28, 0x14c(r1)
0x8175C144  cmpw     cr6, r28, r11
0x8175C148  beq      cr6, 0x8175c154
0x8175C14C  cmpwi    cr6, r11, 2
0x8175C150  bne      cr6, 0x8175c0e4
0x8175C154  lbz      r11, 2(r30)
0x8175C158  cmplwi   cr6, r11, 1
0x8175C15C  beq      cr6, 0x8175c0e4
0x8175C160  lwz      r11, 0x130(r30)
0x8175C164  addi     r11, r11, 1
0x8175C168  stw      r11, 0x130(r30)
0x8175C16C  stw      r30, 0x94(r31)
0x8175C170  lbz      r11, 2(r30)
0x8175C174  cmplwi   cr6, r11, 2
0x8175C178  bne      cr6, 0x8175c18c
0x8175C17C  mr       r5, r30
0x8175C180  mr       r4, r28
0x8175C184  mr       r3, r29
0x8175C188  bl       0x81751af0
0x8175C18C  lbz      r11, 2(r30)
0x8175C190  cmplwi   cr6, r11, 3
0x8175C194  blt      cr6, 0x8175c1ac
0x8175C198  cmplwi   cr6, r11, 5
0x8175C19C  bgt      cr6, 0x8175c1ac
0x8175C1A0  li       r6, 3
0x8175C1A4  mr       r3, r29
0x8175C1A8  b        0x8175c0ec
0x8175C1AC  lwz      r11, 0x6c(r1)
0x8175C1B0  mr       r3, r29
0x8175C1B4  cntlzw   r11, r11
0x8175C1B8  rlwinm   r11, r11, 0x1b, 0x1f, 0x1f
0x8175C1BC  xori     r11, r11, 1
0x8175C1C0  addi     r6, r11, 4
0x8175C1C4  b        0x8175c0ec
~~~

### 0x8175C450 (size 324)
- 0x8175C478 computes 0x81AC7C00

~~~asm
0x8175C450  mflr     r12
0x8175C454  bl       0x8172d3c8
0x8175C458  stwu     r1, -0x80(r1)
0x8175C45C  mr       r30, r4
0x8175C460  mr       r31, r3
0x8175C464  li       r5, 0x3a
0x8175C468  li       r4, 0
0x8175C46C  mr       r3, r30
0x8175C470  bl       0x8172d4f0
0x8175C474  lis      r11, -0x7e54
0x8175C478  addi     r29, r11, 0x7c00
0x8175C47C  mr       r3, r29
0x8175C480  bl       0x81763388
0x8175C484  lwz      r10, 0x1230(r31)
0x8175C488  addi     r11, r30, 0xc
0x8175C48C  mr       r28, r3
0x8175C490  mr       r3, r11
0x8175C494  addi     r4, r31, 0x9a8
0x8175C498  stw      r10, 0(r30)
0x8175C49C  li       r5, 0x10
0x8175C4A0  lwz      r10, 0xc4(r31)
0x8175C4A4  stw      r10, 4(r30)
0x8175C4A8  lwz      r11, 0xc8(r31)
0x8175C4AC  stw      r11, 8(r30)
0x8175C4B0  bl       0x8172d590
0x8175C4B4  addi     r3, r30, 0x1c
0x8175C4B8  addi     r4, r31, 0x9b8
0x8175C4BC  li       r5, 0x10
0x8175C4C0  bl       0x8172d590
0x8175C4C4  lhz      r11, 0x9a4(r31)
0x8175C4C8  rlwinm.  r11, r11, 0, 0x1d, 0x1d
0x8175C4CC  beq      0x8175c4e0
0x8175C4D0  lwz      r11, 0xb0e(r31)
0x8175C4D4  addi     r10, r31, 0xb12
0x8175C4D8  stw      r10, 0x30(r30)
0x8175C4DC  stw      r11, 0x2c(r30)
0x8175C4E0  lbz      r11, 0x9a0(r31)
0x8175C4E4  cmplwi   cr6, r11, 0xc
0x8175C4E8  blt      cr6, 0x8175c57c
0x8175C4EC  cmplwi   cr6, r11, 0xe
0x8175C4F0  bgt      cr6, 0x8175c57c
0x8175C4F4  lwz      r10, 0xa10(r31)
0x8175C4F8  addi     r11, r31, 0xa10
0x8175C4FC  cmplwi   cr6, r10, 0
0x8175C500  bne      cr6, 0x8175c510
0x8175C504  lhz      r10, 4(r11)
0x8175C508  cmplwi   r10, 0
0x8175C50C  beq      0x8175c57c
0x8175C510  addi     r10, r31, 0x9f0
0x8175C514  addi     r8, r11, 6
0x8175C518  lbz      r9, 0(r11)
0x8175C51C  lbz      r7, 0(r10)
0x8175C520  subf.    r9, r7, r9
0x8175C524  bne      0x8175c538
0x8175C528  addi     r11, r11, 1
0x8175C52C  addi     r10, r10, 1
0x8175C530  cmpw     cr6, r11, r8
0x8175C534  bne      cr6, 0x8175c518
0x8175C538  cntlzw   r11, r9
0x8175C53C  rlwinm.  r11, r11, 0x1b, 0x1f, 0x1f
0x8175C540  beq      0x8175c55c
0x8175C544  lhz      r10, 0x9f6(r31)
0x8175C548  cmplwi   r10, 0
0x8175C54C  beq      0x8175c57c
0x8175C550  lhz      r10, 0x9a4(r31)
0x8175C554  rlwinm.  r10, r10, 0, 0x17, 0x17
0x8175C558  bne      0x8175c57c
0x8175C55C  li       r10, 1
0x8175C560  cmpwi    cr6, r11, 0
0x8175C564  stw      r10, 0x34(r30)
0x8175C568  beq      cr6, 0x8175c574
0x8175C56C  lhz      r11, 0x9f6(r31)
0x8175C570  b        0x8175c578
0x8175C574  li       r11, 0xc02
0x8175C578  sth      r11, 0x38(r30)
0x8175C57C  mr       r3, r29
0x8175C580  mr       r4, r28
0x8175C584  bl       0x81763410
0x8175C588  li       r3, 0
0x8175C58C  addi     r1, r1, 0x80
0x8175C590  b        0x8172d418
~~~

### 0x8175C6D0 (size 368)
- 0x8175C6E4 computes 0x81AC7C00

~~~asm
0x8175C6D0  mflr     r12
0x8175C6D4  bl       0x8172d3c8
0x8175C6D8  stwu     r1, -0x80(r1)
0x8175C6DC  lis      r11, -0x7e54
0x8175C6E0  mr       r31, r3
0x8175C6E4  addi     r29, r11, 0x7c00
0x8175C6E8  mr       r30, r4
0x8175C6EC  mr       r3, r29
0x8175C6F0  bl       0x81763388
0x8175C6F4  lhz      r11, 0x9a4(r31)
0x8175C6F8  mr       r28, r3
0x8175C6FC  cmplwi   cr6, r30, 0
0x8175C700  bne      cr6, 0x8175c720
0x8175C704  rlwinm   r31, r11, 0x1d, 0x1f, 0x1f
0x8175C708  mr       r3, r29
0x8175C70C  mr       r4, r28
0x8175C710  bl       0x81763410
0x8175C714  mr       r3, r31
0x8175C718  addi     r1, r1, 0x80
0x8175C71C  b        0x8172d418
0x8175C720  lhz      r10, 0x110a(r31)
0x8175C724  andi.    r11, r11, 0xfff7
0x8175C728  cmplwi   r10, 0
0x8175C72C  sth      r11, 0x9a4(r31)
0x8175C730  addi     r3, r30, 0x1a0
0x8175C734  li       r5, 6
0x8175C738  beq      0x8175c74c
0x8175C73C  addi     r4, r31, 0x1104
0x8175C740  bl       0x8172d590
0x8175C744  lhz      r11, 0x110a(r31)
0x8175C748  b        0x8175c758
0x8175C74C  addi     r4, r31, 0x10fc
0x8175C750  bl       0x8172d590
0x8175C754  lhz      r11, 0x1102(r31)
0x8175C758  sth      r11, 0x1a6(r30)
0x8175C75C  li       r11, 0
0x8175C760  std      r11, 0x160(r30)
0x8175C764  lbz      r11, 0x9a0(r31)
0x8175C768  cmplwi   cr6, r11, 0xc
0x8175C76C  beq      cr6, 0x8175c780
0x8175C770  cmplwi   cr6, r11, 0xd
0x8175C774  beq      cr6, 0x8175c780
0x8175C778  cmplwi   cr6, r11, 0xe
0x8175C77C  bne      cr6, 0x8175c838
0x8175C780  addi     r3, r1, 0x50
0x8175C784  bl       0x81a72414
0x8175C788  lis      r11, 0x1548
0x8175C78C  lis      r10, 0x1c6
0x8175C790  ld       r9, 0x50(r1)
0x8175C794  ori      r11, r11, 0x8000
0x8175C798  ori      r10, r10, 0x3cc3
0x8175C79C  rldimi   r11, r10, 0x20, 0
0x8175C7A0  cmpd     cr6, r9, r11
0x8175C7A4  blt      cr6, 0x8175c838
0x8175C7A8  lwz      r10, 0x58(r31)
0x8175C7AC  li       r8, 5
0x8175C7B0  lwz      r7, 0x9fc(r31)
0x8175C7B4  lwz      r11, 0xa08(r31)
0x8175C7B8  subf     r10, r7, r10
0x8175C7BC  divwu    r10, r10, r8
0x8175C7C0  cmplw    cr6, r10, r11
0x8175C7C4  bgt      cr6, 0x8175c838
0x8175C7C8  lis      r8, 1
0x8175C7CC  lbz      r7, 0x766(r31)
0x8175C7D0  subf     r11, r10, r11
0x8175C7D4  ori      r10, r8, 0x5180
0x8175C7D8  mullw    r10, r7, r10
0x8175C7DC  cmplw    cr6, r11, r10
0x8175C7E0  blt      cr6, 0x8175c7e8
0x8175C7E4  mr       r11, r10
0x8175C7E8  lbz      r10, 0x765(r31)
0x8175C7EC  mulli    r10, r10, 0xe10
0x8175C7F0  cmplw    cr6, r11, r10
0x8175C7F4  blt      cr6, 0x8175c838
0x8175C7F8  stw      r11, 0x168(r30)
0x8175C7FC  addi     r3, r30, 0x178
0x8175C800  std      r9, 0x160(r30)
0x8175C804  addi     r4, r31, 0x9e0
0x8175C808  lwz      r11, 0x9c8(r31)
0x8175C80C  li       r5, 0x10
0x8175C810  stw      r11, 0x16c(r30)
0x8175C814  lwz      r11, 0x9cc(r31)
0x8175C818  stw      r11, 0x170(r30)
0x8175C81C  lwz      r11, 0xa0c(r31)
0x8175C820  stw      r11, 0x174(r30)
0x8175C824  bl       0x8172d590
0x8175C828  addi     r3, r30, 0x188
0x8175C82C  addi     r4, r31, 0x9d0
0x8175C830  li       r5, 0x10
0x8175C834  bl       0x8172d590
0x8175C838  li       r31, 1
0x8175C83C  b        0x8175c708
~~~

### 0x8175C840 (size 260)
- 0x8175C858 computes 0x81AC7C00

~~~asm
0x8175C840  mflr     r12
0x8175C844  bl       0x8172d3bc
0x8175C848  stwu     r1, -0x90(r1)
0x8175C84C  stw      r6, 0xbc(r1)
0x8175C850  lis      r11, -0x7e54
0x8175C854  mr       r31, r3
0x8175C858  addi     r27, r11, 0x7c00
0x8175C85C  mr       r28, r4
0x8175C860  mr       r3, r27
0x8175C864  mr       r29, r5
0x8175C868  bl       0x81763388
0x8175C86C  clrlwi.  r11, r29, 0x10
0x8175C870  li       r26, 0
0x8175C874  mr       r25, r3
0x8175C878  bne      0x8175c88c
0x8175C87C  li       r11, 0xc02
0x8175C880  stw      r26, 0x9f8(r31)
0x8175C884  sth      r11, 0x9a6(r31)
0x8175C888  b        0x8175c8bc
0x8175C88C  lwz      r11, 0xbc(r1)
0x8175C890  sth      r29, 0x9a6(r31)
0x8175C894  cmplwi   cr6, r11, 0
0x8175C898  beq      cr6, 0x8175c8b4
0x8175C89C  addi     r3, r1, 0xbc
0x8175C8A0  bl       0x817498c8
0x8175C8A4  cmpwi    r3, 0
0x8175C8A8  bne      0x8175c8b4
0x8175C8AC  stw      r26, 0x9f8(r31)
0x8175C8B0  b        0x8175c8bc
0x8175C8B4  lwz      r11, 0xbc(r1)
0x8175C8B8  stw      r11, 0x9f8(r31)
0x8175C8BC  lbz      r11, 0x9a0(r31)
0x8175C8C0  cmplwi   cr6, r11, 0xc
0x8175C8C4  blt      cr6, 0x8175c93c
0x8175C8C8  cmplwi   cr6, r11, 0xe
0x8175C8CC  bgt      cr6, 0x8175c93c
0x8175C8D0  lwz      r11, 0xa10(r31)
0x8175C8D4  addi     r30, r31, 0xa10
0x8175C8D8  cmplwi   cr6, r11, 0
0x8175C8DC  bne      cr6, 0x8175c8ec
0x8175C8E0  lhz      r11, 4(r30)
0x8175C8E4  cmplwi   r11, 0
0x8175C8E8  beq      0x8175c93c
0x8175C8EC  addi     r3, r28, 0x198
0x8175C8F0  li       r5, 6
0x8175C8F4  mr       r4, r30
0x8175C8F8  bl       0x8172d590
0x8175C8FC  sth      r29, 0x19e(r28)
0x8175C900  addi     r3, r31, 0x9f0
0x8175C904  li       r5, 6
0x8175C908  mr       r4, r30
0x8175C90C  bl       0x8172d590
0x8175C910  lhz      r11, 0x9a4(r31)
0x8175C914  sth      r29, 0x9f6(r31)
0x8175C918  li       r30, 1
0x8175C91C  ori      r11, r11, 0x100
0x8175C920  sth      r11, 0x9a4(r31)
0x8175C924  mr       r3, r27
0x8175C928  mr       r4, r25
0x8175C92C  bl       0x81763410
0x8175C930  mr       r3, r30
0x8175C934  addi     r1, r1, 0x90
0x8175C938  b        0x8172d40c
0x8175C93C  mr       r30, r26
0x8175C940  b        0x8175c924
~~~

### 0x8175E098 (size 1556)
- 0x8175E0AC computes 0x81AC7C00

~~~asm
0x8175E098  mflr     r12
0x8175E09C  bl       0x8172d3ac
0x8175E0A0  stwu     r1, -0xc0(r1)
0x8175E0A4  lis      r11, -0x7e54
0x8175E0A8  mr       r31, r3
0x8175E0AC  addi     r22, r11, 0x7c00
0x8175E0B0  mr       r30, r4
0x8175E0B4  mr       r3, r22
0x8175E0B8  mr       r29, r5
0x8175E0BC  bl       0x81763388
0x8175E0C0  mr       r21, r3
0x8175E0C4  cmplwi   cr6, r30, 0
0x8175E0C8  bne      cr6, 0x8175e0dc
0x8175E0CC  lhz      r11, 0x9a4(r31)
0x8175E0D0  andi.    r11, r11, 0xfffd
0x8175E0D4  sth      r11, 0x9a4(r31)
0x8175E0D8  b        0x8175e4e4
0x8175E0DC  mr       r3, r31
0x8175E0E0  bl       0x8175df68
0x8175E0E4  li       r28, 0
0x8175E0E8  clrlwi.  r11, r29, 0x1f
0x8175E0EC  stw      r28, 0x1230(r31)
0x8175E0F0  beq      0x8175e134
0x8175E0F4  lhz      r11, 0x9a4(r31)
0x8175E0F8  rlwinm.  r10, r29, 0, 0x1e, 0x1e
0x8175E0FC  ori      r11, r11, 1
0x8175E100  sth      r11, 0x9a4(r31)
0x8175E104  beq      0x8175e110
0x8175E108  ori      r11, r11, 2
0x8175E10C  sth      r11, 0x9a4(r31)
0x8175E110  rlwinm.  r11, r29, 0, 0x1d, 0x1d
0x8175E114  beq      0x8175e134
0x8175E118  li       r5, 0x5dc
0x8175E11C  li       r4, 0
0x8175E120  addi     r3, r31, 0xb0e
0x8175E124  bl       0x8172d4f0
0x8175E128  lhz      r11, 0x9a4(r31)
0x8175E12C  ori      r11, r11, 4
0x8175E130  sth      r11, 0x9a4(r31)
0x8175E134  lhz      r11, 0x9a4(r31)
0x8175E138  clrlwi.  r11, r11, 0x1f
0x8175E13C  bne      0x8175e158
0x8175E140  addi     r4, r30, 0x198
0x8175E144  addi     r3, r31, 0x9f0
0x8175E148  li       r5, 6
0x8175E14C  bl       0x8172d590
0x8175E150  lhz      r11, 0x19e(r30)
0x8175E154  sth      r11, 0x9f6(r31)
0x8175E158  bl       0x81748568
0x8175E15C  bl       0x81a733c4
0x8175E160  stw      r3, 0x122c(r31)
0x8175E164  lhz      r11, 0x4c(r30)
0x8175E168  clrlwi.  r11, r11, 0x1f
0x8175E16C  beq      0x8175e1b8
0x8175E170  lwz      r11, 0x4e(r30)
0x8175E174  addi     r4, r30, 0x4e
0x8175E178  cmplwi   cr6, r11, 0
0x8175E17C  bne      cr6, 0x8175e18c
0x8175E180  lhz      r11, 4(r4)
0x8175E184  cmplwi   r11, 0
0x8175E188  beq      0x8175e1a8
0x8175E18C  lbz      r11, 0(r4)
0x8175E190  clrlwi.  r11, r11, 0x1f
0x8175E194  bne      0x8175e1a8
0x8175E198  lwz      r11, 0x1230(r31)
0x8175E19C  ori      r11, r11, 0x20
0x8175E1A0  stw      r11, 0x1230(r31)
0x8175E1A4  b        0x8175e1bc
0x8175E1A8  lwz      r11, 0x1230(r31)
0x8175E1AC  oris     r11, r11, 0x8000
0x8175E1B0  ori      r11, r11, 0x40
0x8175E1B4  stw      r11, 0x1230(r31)
0x8175E1B8  mr       r4, r28
0x8175E1BC  mr       r3, r31
0x8175E1C0  bl       0x817604c0
0x8175E1C4  lhz      r11, 0x4c(r30)
0x8175E1C8  rlwinm.  r11, r11, 0, 0x1c, 0x1c
0x8175E1CC  beq      0x8175e25c
0x8175E1D0  lwz      r11, 0x1230(r31)
0x8175E1D4  addi     r26, r31, 0x9d0
0x8175E1D8  lhz      r10, 0x9a4(r31)
0x8175E1DC  addi     r29, r30, 0x60
0x8175E1E0  ori      r11, r11, 8
0x8175E1E4  ori      r10, r10, 0x40
0x8175E1E8  stw      r11, 0x1230(r31)
0x8175E1EC  lis      r11, -0x8000
0x8175E1F0  mr       r25, r26
0x8175E1F4  sth      r10, 0x9a4(r31)
0x8175E1F8  li       r27, 2
0x8175E1FC  ori      r24, r11, 0x80
0x8175E200  lwz      r11, 0(r29)
0x8175E204  cmplwi   cr6, r11, 0
0x8175E208  stw      r11, 0x50(r1)
0x8175E20C  beq      cr6, 0x8175e23c
0x8175E210  addi     r3, r1, 0x50
0x8175E214  bl       0x817498c8
0x8175E218  cmpwi    r3, 0
0x8175E21C  bne      0x8175e230
0x8175E220  lwz      r11, 0x1230(r31)
0x8175E224  or       r11, r11, r24
0x8175E228  stw      r11, 0x1230(r31)
0x8175E22C  b        0x8175e23c
0x8175E230  lwz      r11, 0x50(r1)
0x8175E234  stw      r11, 0(r25)
0x8175E238  addi     r25, r25, 4
0x8175E23C  addic.   r27, r27, -1
0x8175E240  addi     r29, r29, 4
0x8175E244  bne      0x8175e200
0x8175E248  cmplw    cr6, r25, r26
0x8175E24C  bne      cr6, 0x8175e25c
0x8175E250  lwz      r11, 0x1230(r31)
0x8175E254  or       r11, r11, r24
0x8175E258  stw      r11, 0x1230(r31)
0x8175E25C  lhz      r11, 0x4c(r30)
0x8175E260  rlwinm.  r10, r11, 0, 0x1e, 0x1e
0x8175E264  beq      0x8175e370
0x8175E268  lwz      r11, 0x1230(r31)
0x8175E26C  lhz      r10, 0x9a4(r31)
0x8175E270  ori      r11, r11, 2
0x8175E274  rlwinm.  r10, r10, 0, 0x1d, 0x1d
0x8175E278  stw      r11, 0x1230(r31)
0x8175E27C  bne      0x8175e340
0x8175E280  li       r7, 0x40
0x8175E284  addi     r6, r30, 0x90
0x8175E288  li       r5, 0x40
0x8175E28C  addi     r4, r31, 0xa3e
0x8175E290  mr       r3, r31
0x8175E294  bl       0x8175c210
0x8175E298  cmpwi    r3, 0
0x8175E29C  bne      0x8175e2b0
0x8175E2A0  lwz      r11, 0x1230(r31)
0x8175E2A4  oris     r11, r11, 0x8000
0x8175E2A8  ori      r11, r11, 0x100
0x8175E2AC  stw      r11, 0x1230(r31)
0x8175E2B0  li       r7, 0x40
0x8175E2B4  addi     r6, r30, 0xd0
0x8175E2B8  li       r5, 0x40
0x8175E2BC  addi     r4, r31, 0xa7e
0x8175E2C0  mr       r3, r31
0x8175E2C4  bl       0x8175c210
0x8175E2C8  cmpwi    r3, 0
0x8175E2CC  bne      0x8175e2e0
0x8175E2D0  lwz      r11, 0x1230(r31)
0x8175E2D4  oris     r11, r11, 0x8000
0x8175E2D8  ori      r11, r11, 0x200
0x8175E2DC  stw      r11, 0x1230(r31)
0x8175E2E0  li       r7, 0x28
0x8175E2E4  addi     r6, r30, 0x110
0x8175E2E8  li       r5, 0x28
0x8175E2EC  addi     r4, r31, 0xabe
0x8175E2F0  mr       r3, r31
0x8175E2F4  bl       0x8175c210
0x8175E2F8  cmpwi    r3, 0
0x8175E2FC  bne      0x8175e310
0x8175E300  lwz      r11, 0x1230(r31)
0x8175E304  oris     r11, r11, 0x8000
0x8175E308  ori      r11, r11, 0x400
0x8175E30C  stw      r11, 0x1230(r31)
0x8175E310  li       r7, 0x28
0x8175E314  addi     r6, r30, 0x138
0x8175E318  li       r5, 0x28
0x8175E31C  addi     r4, r31, 0xae6
0x8175E320  mr       r3, r31
0x8175E324  bl       0x8175c210
0x8175E328  cmpwi    r3, 0
0x8175E32C  bne      0x8175e340
0x8175E330  lwz      r11, 0x1230(r31)
0x8175E334  oris     r11, r11, 0x8000
0x8175E338  ori      r11, r11, 0x800
0x8175E33C  stw      r11, 0x1230(r31)
0x8175E340  addi     r4, r30, 0x1a0
0x8175E344  addi     r3, r31, 0x10fc
0x8175E348  li       r5, 6
0x8175E34C  bl       0x8172d590
0x8175E350  lwz      r10, 0x1230(r31)
0x8175E354  lwz      r11, 0x58(r31)
0x8175E358  nor      r10, r10, r10
0x8175E35C  rlwinm   r4, r10, 5, 0x1b, 0x1b
0x8175E360  lhz      r10, 0x1a6(r30)
0x8175E364  stw      r11, 0x1110(r31)
0x8175E368  sth      r10, 0x1102(r31)
0x8175E36C  b        0x8175e4d8
0x8175E370  rlwinm.  r11, r11, 0, 0x1d, 0x1d
0x8175E374  beq      0x8175e460
0x8175E378  lwz      r11, 0x1230(r31)
0x8175E37C  addi     r29, r31, 0x9c8
0x8175E380  addi     r27, r31, 0x9e0
0x8175E384  ori      r11, r11, 4
0x8175E388  mr       r3, r29
0x8175E38C  stw      r11, 0x1230(r31)
0x8175E390  lwz      r11, 0x54(r30)
0x8175E394  stw      r11, 0x9c8(r31)
0x8175E398  lwz      r11, 0x58(r30)
0x8175E39C  stw      r11, 0x9cc(r31)
0x8175E3A0  lwz      r11, 0x5c(r30)
0x8175E3A4  stw      r11, 0x9e0(r31)
0x8175E3A8  bl       0x817498c8
0x8175E3AC  cmpwi    r3, 0
0x8175E3B0  bne      0x8175e3c8
0x8175E3B4  lwz      r11, 0x1230(r31)
0x8175E3B8  stw      r28, 0(r29)
0x8175E3BC  oris     r11, r11, 0x8000
0x8175E3C0  ori      r11, r11, 0x100
0x8175E3C4  stw      r11, 0x1230(r31)
0x8175E3C8  lwz      r11, 0x9cc(r31)
0x8175E3CC  cmplwi   cr6, r11, 0
0x8175E3D0  beq      cr6, 0x8175e3e4
0x8175E3D4  nor      r11, r11, r11
0x8175E3D8  addi     r10, r11, 1
0x8175E3DC  and.     r11, r10, r11
0x8175E3E0  beq      0x8175e408
0x8175E3E4  mr       r4, r29
0x8175E3E8  addi     r3, r1, 0x54
0x8175E3EC  bl       0x81748fd8
0x8175E3F0  lwz      r11, 0x1230(r31)
0x8175E3F4  lwz      r10, 0(r3)
0x8175E3F8  oris     r11, r11, 0x8000
0x8175E3FC  ori      r11, r11, 0x200
0x8175E400  stw      r11, 0x1230(r31)
0x8175E404  stw      r10, 0x9cc(r31)
0x8175E408  mr       r3, r27
0x8175E40C  bl       0x817498c8
0x8175E410  cmpwi    r3, 0
0x8175E414  beq      0x8175e43c
0x8175E418  lwz      r11, 0(r29)
0x8175E41C  cmplwi   cr6, r11, 0
0x8175E420  beq      cr6, 0x8175e450
0x8175E424  lwz      r10, 0x9cc(r31)
0x8175E428  lwz      r9, 0(r27)
0x8175E42C  and      r11, r11, r10
0x8175E430  and      r10, r9, r10
0x8175E434  cmplw    cr6, r11, r10
0x8175E438  beq      cr6, 0x8175e450
0x8175E43C  lwz      r11, 0x1230(r31)
0x8175E440  stw      r28, 0(r27)
0x8175E444  oris     r11, r11, 0x8000
0x8175E448  ori      r11, r11, 0x400
0x8175E44C  stw      r11, 0x1230(r31)
0x8175E450  lwz      r11, 0(r29)
0x8175E454  addic    r10, r11, -1
0x8175E458  subfe    r4, r10, r11
0x8175E45C  b        0x8175e4d8
0x8175E460  li       r7, 0x28
0x8175E464  addi     r6, r30, 0x68
0x8175E468  li       r5, 0x28
0x8175E46C  addi     r4, r31, 0xa16
0x8175E470  mr       r3, r31
0x8175E474  bl       0x8175c210
0x8175E478  cmpwi    r3, 0
0x8175E47C  bne      0x8175e490
0x8175E480  lwz      r11, 0x1230(r31)
0x8175E484  oris     r11, r11, 0x8000
0x8175E488  ori      r11, r11, 0x100
0x8175E48C  stw      r11, 0x1230(r31)
0x8175E490  lhz      r11, 0x9a4(r31)
0x8175E494  clrlwi.  r11, r11, 0x1f
0x8175E498  bne      0x8175e4d4
0x8175E49C  lwz      r11, 0x16c(r30)
0x8175E4A0  addi     r23, r30, 0x16c
0x8175E4A4  addi     r24, r31, 0x9c8
0x8175E4A8  cmplwi   cr6, r11, 0
0x8175E4AC  stw      r11, 0x9c8(r31)
0x8175E4B0  beq      cr6, 0x8175e4fc
0x8175E4B4  mr       r3, r24
0x8175E4B8  bl       0x817498c8
0x8175E4BC  cmpwi    r3, 0
0x8175E4C0  bne      0x8175e4fc
0x8175E4C4  stw      r28, 0(r24)
0x8175E4C8  lwz      r11, 0x1230(r31)
0x8175E4CC  ori      r11, r11, 0x400
0x8175E4D0  stw      r11, 0x1230(r31)
0x8175E4D4  li       r4, 6
0x8175E4D8  li       r5, 0
0x8175E4DC  mr       r3, r31
0x8175E4E0  bl       0x8175d8e8
0x8175E4E4  mr       r4, r21
0x8175E4E8  mr       r3, r22
0x8175E4EC  bl       0x81763410
0x8175E4F0  li       r3, 0
0x8175E4F4  addi     r1, r1, 0xc0
0x8175E4F8  b        0x8172d3fc
0x8175E4FC  ld       r11, 0x160(r30)
0x8175E500  cmpdi    cr6, r11, 0
0x8175E504  beq      cr6, 0x8175e4d4
0x8175E508  lis      r10, 0x1548
0x8175E50C  lis      r9, 0x1c6
0x8175E510  ori      r10, r10, 0x8000
0x8175E514  ori      r9, r9, 0x3cc3
0x8175E518  rldimi   r10, r9, 0x20, 0
0x8175E51C  cmpd     cr6, r11, r10
0x8175E520  blt      cr6, 0x8175e4c8
0x8175E524  lbz      r10, 0x765(r31)
0x8175E528  lwz      r11, 0x168(r30)
0x8175E52C  mulli    r10, r10, 0xe10
0x8175E530  cmplw    cr6, r11, r10
0x8175E534  blt      cr6, 0x8175e4c8
0x8175E538  lis      r10, 1
0x8175E53C  lbz      r9, 0x766(r31)
0x8175E540  ori      r10, r10, 0x5180
0x8175E544  mullw    r10, r9, r10
0x8175E548  cmplw    cr6, r11, r10
0x8175E54C  bgt      cr6, 0x8175e4c8
0x8175E550  mr       r3, r23
0x8175E554  bl       0x817498c8
0x8175E558  cmpwi    r3, 0
0x8175E55C  beq      0x8175e4c8
0x8175E560  lwz      r11, 0x170(r30)
0x8175E564  nor      r11, r11, r11
0x8175E568  addi     r10, r11, 1
0x8175E56C  and.     r11, r10, r11
0x8175E570  bne      0x8175e4c8
0x8175E574  addi     r25, r30, 0x174
0x8175E578  mr       r3, r25
0x8175E57C  bl       0x817498c8
0x8175E580  cmpwi    r3, 0
0x8175E584  beq      0x8175e4c8
0x8175E588  addi     r26, r30, 0x178
0x8175E58C  mr       r29, r26
0x8175E590  addi     r27, r26, 0x10
0x8175E594  b        0x8175e5b8
0x8175E598  lwz      r11, 0(r29)
0x8175E59C  cmplwi   cr6, r11, 0
0x8175E5A0  beq      cr6, 0x8175e5c0
0x8175E5A4  mr       r3, r29
0x8175E5A8  bl       0x817498c8
0x8175E5AC  cmpwi    r3, 0
0x8175E5B0  beq      0x8175e4c8
0x8175E5B4  addi     r29, r29, 4
0x8175E5B8  cmplw    cr6, r29, r27
0x8175E5BC  blt      cr6, 0x8175e598
0x8175E5C0  addi     r29, r30, 0x188
0x8175E5C4  addi     r28, r28, 1
0x8175E5C8  addi     r27, r29, 0x10
0x8175E5CC  cmplwi   cr6, r28, 2
0x8175E5D0  blt      cr6, 0x8175e5b8
0x8175E5D4  addi     r3, r1, 0x58
0x8175E5D8  bl       0x81a72414
0x8175E5DC  ld       r9, 0x160(r30)
0x8175E5E0  ld       r8, 0x58(r1)
0x8175E5E4  cmpd     cr6, r8, r9
0x8175E5E8  blt      cr6, 0x8175e6a0
0x8175E5EC  lwz      r10, 0x168(r30)
0x8175E5F0  lis      r11, 0x98
0x8175E5F4  ori      r11, r11, 0x9680
0x8175E5F8  mr       r7, r10
0x8175E5FC  mulld    r7, r7, r11
0x8175E600  add      r7, r7, r9
0x8175E604  cmpd     cr6, r8, r7
0x8175E608  bge      cr6, 0x8175e6a0
0x8175E60C  subf     r9, r9, r8
0x8175E610  lbz      r8, 0x765(r31)
0x8175E614  divd     r11, r9, r11
0x8175E618  mulli    r9, r8, 0xe10
0x8175E61C  slwi     r11, r11, 0
0x8175E620  subf     r11, r11, r10
0x8175E624  cmplw    cr6, r11, r9
0x8175E628  blt      cr6, 0x8175e6a0
0x8175E62C  mulli    r10, r11, 7
0x8175E630  stw      r11, 0xa08(r31)
0x8175E634  lwz      r9, 0x58(r31)
0x8175E638  stw      r9, 0x9fc(r31)
0x8175E63C  srwi     r11, r11, 1
0x8175E640  srwi     r10, r10, 3
0x8175E644  stw      r11, 0xa00(r31)
0x8175E648  addi     r3, r31, 0x9e0
0x8175E64C  stw      r10, 0xa04(r31)
0x8175E650  li       r5, 0x10
0x8175E654  mr       r4, r26
0x8175E658  lwz      r11, 0(r23)
0x8175E65C  stw      r11, 0(r24)
0x8175E660  lwz      r11, 0x170(r30)
0x8175E664  stw      r11, 0x9cc(r31)
0x8175E668  lwz      r11, 0(r25)
0x8175E66C  stw      r11, 0xa0c(r31)
0x8175E670  bl       0x8172d590
0x8175E674  lhz      r11, 0x9a4(r31)
0x8175E678  rlwinm.  r11, r11, 0, 0x19, 0x19
0x8175E67C  bne      0x8175e690
0x8175E680  addi     r3, r31, 0x9d0
0x8175E684  li       r5, 0x10
0x8175E688  mr       r4, r29
0x8175E68C  bl       0x8172d590
0x8175E690  lhz      r11, 0x9a4(r31)
0x8175E694  ori      r11, r11, 0x10
0x8175E698  sth      r11, 0x9a4(r31)
0x8175E69C  b        0x8175e4d4
0x8175E6A0  lwz      r11, 0x1230(r31)
0x8175E6A4  ori      r11, r11, 0x200
0x8175E6A8  b        0x8175e4d0
~~~

### 0x81760608 (size 188)
- 0x8176061C computes 0x81AC7C00

~~~asm
0x81760608  mflr     r12
0x8176060C  bl       0x8172d3b4
0x81760610  stwu     r1, -0xa0(r1)
0x81760614  lis      r11, -0x7e54
0x81760618  mr       r31, r3
0x8176061C  addi     r26, r11, 0x7c00
0x81760620  mr       r29, r4
0x81760624  mr       r3, r26
0x81760628  mr       r28, r5
0x8176062C  mr       r30, r6
0x81760630  mr       r27, r7
0x81760634  mr       r25, r8
0x81760638  bl       0x81763388
0x8176063C  lwz      r11, 0x108(r31)
0x81760640  mr       r23, r3
0x81760644  li       r24, 0
0x81760648  cmplwi   cr6, r30, 0
0x8176064C  beq      cr6, 0x81760688
0x81760650  cmpwi    cr6, r11, 0
0x81760654  beq      cr6, 0x81760674
0x81760658  li       r31, 0x2735
0x8176065C  mr       r3, r26
0x81760660  mr       r4, r23
0x81760664  bl       0x81763410
0x81760668  mr       r3, r31
0x8176066C  addi     r1, r1, 0xa0
0x81760670  b        0x8172d404
0x81760674  stw      r29, 0x108(r31)
0x81760678  stw      r28, 0xfc(r31)
0x8176067C  stw      r30, 0x100(r31)
0x81760680  stw      r27, 0x104(r31)
0x81760684  b        0x817606a8
0x81760688  cmpw     cr6, r11, r29
0x8176068C  beq      cr6, 0x81760698
0x81760690  li       r31, 0x276b
0x81760694  b        0x8176065c
0x81760698  stw      r24, 0x108(r31)
0x8176069C  stw      r24, 0xfc(r31)
0x817606A0  stw      r24, 0x100(r31)
0x817606A4  stw      r24, 0x104(r31)
0x817606A8  clrlwi.  r11, r25, 0x1f
0x817606AC  beq      0x817606bc
0x817606B0  li       r4, 1
0x817606B4  mr       r3, r31
0x817606B8  bl       0x8174cc40
0x817606BC  mr       r31, r24
0x817606C0  b        0x8176065c
~~~

### 0x817606C8 (size 276)
- 0x817606DC computes 0x81AC7C00

~~~asm
0x817606C8  mflr     r12
0x817606CC  bl       0x8172d3c0
0x817606D0  stwu     r1, -0x90(r1)
0x817606D4  lis      r11, -0x7e54
0x817606D8  mr       r31, r3
0x817606DC  addi     r26, r11, 0x7c00
0x817606E0  mr       r29, r4
0x817606E4  mr       r3, r26
0x817606E8  mr       r28, r5
0x817606EC  mr       r27, r6
0x817606F0  mr       r30, r7
0x817606F4  bl       0x81763388
0x817606F8  mr       r4, r3
0x817606FC  cmplwi   cr6, r30, 0
0x81760700  bne      cr6, 0x8176071c
0x81760704  li       r31, 0x2726
0x81760708  mr       r3, r26
0x8176070C  bl       0x81763410
0x81760710  mr       r3, r31
0x81760714  addi     r1, r1, 0x90
0x81760718  b        0x8172d410
0x8176071C  cmplwi   cr6, r28, 0
0x81760720  beq      cr6, 0x8176078c
0x81760724  li       r9, 0
0x81760728  addi     r10, r31, 0x114
0x8176072C  mr       r8, r9
0x81760730  mr       r11, r9
0x81760734  lwz      r7, 0(r10)
0x81760738  cmpwi    cr6, r7, 0
0x8176073C  beq      cr6, 0x81760754
0x81760740  addi     r11, r11, 1
0x81760744  addi     r10, r10, 0xc
0x81760748  cmplwi   cr6, r11, 3
0x8176074C  blt      cr6, 0x81760734
0x81760750  b        0x81760758
0x81760754  li       r8, 1
0x81760758  clrlwi.  r10, r8, 0x18
0x8176075C  bne      0x81760768
0x81760760  li       r31, 0x2735
0x81760764  b        0x81760708
0x81760768  addi     r8, r11, 0x17
0x8176076C  mulli    r10, r11, 0xc
0x81760770  add      r10, r10, r31
0x81760774  mulli    r8, r8, 0xc
0x81760778  stw      r28, 0x10c(r10)
0x8176077C  stwx     r29, r8, r31
0x81760780  stw      r27, 0x110(r10)
0x81760784  stw      r11, 0(r30)
0x81760788  b        0x817607d4
0x8176078C  lwz      r11, 0(r30)
0x81760790  addi     r11, r11, 0x17
0x81760794  mulli    r11, r11, 0xc
0x81760798  lwzx     r10, r11, r31
0x8176079C  cmpw     cr6, r10, r29
0x817607A0  beq      cr6, 0x817607ac
0x817607A4  li       r31, 0x276b
0x817607A8  b        0x81760708
0x817607AC  li       r9, 0
0x817607B0  stwx     r9, r11, r31
0x817607B4  lwz      r11, 0(r30)
0x817607B8  mulli    r11, r11, 0xc
0x817607BC  add      r11, r11, r31
0x817607C0  stw      r9, 0x10c(r11)
0x817607C4  lwz      r11, 0(r30)
0x817607C8  mulli    r11, r11, 0xc
0x817607CC  add      r11, r11, r31
0x817607D0  stw      r9, 0x110(r11)
0x817607D4  mr       r31, r9
0x817607D8  b        0x81760708
~~~

### 0x81760838 (size 84)
- 0x8176084C computes 0x81AC7C00

~~~asm
0x81760838  mflr     r12
0x8176083C  bl       0x8172d3cc
0x81760840  stwu     r1, -0x70(r1)
0x81760844  lis      r11, -0x7e54
0x81760848  mr       r31, r3
0x8176084C  addi     r30, r11, 0x7c00
0x81760850  mr       r3, r30
0x81760854  bl       0x81763388
0x81760858  lwz      r11, 0(r31)
0x8176085C  mr       r29, r3
0x81760860  rlwinm.  r11, r11, 0, 0xd, 0xd
0x81760864  beq      0x81760878
0x81760868  mr       r3, r31
0x8176086C  bl       0x8174f788
0x81760870  mr       r3, r31
0x81760874  bl       0x8175f620
0x81760878  mr       r4, r29
0x8176087C  mr       r3, r30
0x81760880  bl       0x81763410
0x81760884  addi     r1, r1, 0x70
0x81760888  b        0x8172d41c
~~~

### 0x81760890 (size 180)
- 0x817608A4 computes 0x81AC7C00

~~~asm
0x81760890  mflr     r12
0x81760894  bl       0x8172d3c0
0x81760898  stwu     r1, -0x90(r1)
0x8176089C  lis      r11, -0x7e54
0x817608A0  mr       r31, r3
0x817608A4  addi     r27, r11, 0x7c00
0x817608A8  mr       r3, r27
0x817608AC  bl       0x81763388
0x817608B0  mr       r26, r3
0x817608B4  addi     r30, r31, 0x114
0x817608B8  li       r28, 3
0x817608BC  li       r29, 0
0x817608C0  lwz      r11, 0(r30)
0x817608C4  cmpwi    cr6, r11, 0
0x817608C8  beq      cr6, 0x817608ec
0x817608CC  cmpwi    cr6, r11, 2
0x817608D0  beq      cr6, 0x817608ec
0x817608D4  stw      r29, 0(r30)
0x817608D8  li       r4, 1
0x817608DC  stw      r29, -8(r30)
0x817608E0  mr       r3, r31
0x817608E4  stw      r29, -4(r30)
0x817608E8  bl       0x8174cc40
0x817608EC  addic.   r28, r28, -1
0x817608F0  addi     r30, r30, 0xc
0x817608F4  bne      0x817608c0
0x817608F8  lwz      r11, 0x108(r31)
0x817608FC  cmpwi    cr6, r11, 0
0x81760900  beq      cr6, 0x81760928
0x81760904  cmpwi    cr6, r11, 2
0x81760908  beq      cr6, 0x81760928
0x8176090C  stw      r29, 0x108(r31)
0x81760910  li       r4, 1
0x81760914  stw      r29, 0xfc(r31)
0x81760918  mr       r3, r31
0x8176091C  stw      r29, 0x100(r31)
0x81760920  stw      r29, 0x104(r31)
0x81760924  bl       0x8174cc40
0x81760928  mr       r3, r27
0x8176092C  mr       r4, r26
0x81760930  bl       0x81763410
0x81760934  mr       r3, r31
0x81760938  bl       0x8174cba8
0x8176093C  addi     r1, r1, 0x90
0x81760940  b        0x8172d410
~~~

### 0x81760970 (size 116)
- 0x81760984 computes 0x81AC7C00

~~~asm
0x81760970  mflr     r12
0x81760974  bl       0x8172d3cc
0x81760978  stwu     r1, -0x70(r1)
0x8176097C  lis      r11, -0x7e54
0x81760980  mr       r29, r3
0x81760984  addi     r30, r11, 0x7c00
0x81760988  mr       r31, r4
0x8176098C  mr       r3, r30
0x81760990  bl       0x81763388
0x81760994  mr       r4, r3
0x81760998  cmplwi   cr6, r31, 0
0x8176099C  beq      cr6, 0x817609d8
0x817609A0  lwz      r10, 0(r31)
0x817609A4  cmplwi   cr6, r10, 0x110
0x817609A8  bge      cr6, 0x817609c4
0x817609AC  li       r31, 0x2747
0x817609B0  mr       r3, r30
0x817609B4  bl       0x81763410
0x817609B8  mr       r3, r31
0x817609BC  addi     r1, r1, 0x70
0x817609C0  b        0x8172d41c
0x817609C4  addi     r11, r31, 0x10
0x817609C8  addi     r10, r10, -0x10
0x817609CC  stw      r11, 4(r31)
0x817609D0  stw      r11, 8(r31)
0x817609D4  stw      r10, 0xc(r31)
0x817609D8  stw      r31, 0x750(r29)
0x817609DC  li       r31, 0
0x817609E0  b        0x817609b0
~~~

### 0x81760C50 (size 180)
- 0x81760C64 computes 0x81AC7C00

~~~asm
0x81760C50  mflr     r12
0x81760C54  bl       0x8172d3bc
0x81760C58  stwu     r1, -0xb0(r1)
0x81760C5C  lis      r11, -0x7e54
0x81760C60  mr       r30, r3
0x81760C64  addi     r26, r11, 0x7c00
0x81760C68  mr       r27, r5
0x81760C6C  mr       r3, r26
0x81760C70  mr       r29, r6
0x81760C74  bl       0x81763388
0x81760C78  lis      r5, 0x4e45
0x81760C7C  li       r28, 0
0x81760C80  mr       r25, r3
0x81760C84  li       r10, 0
0x81760C88  stw      r28, 0x5c(r1)
0x81760C8C  li       r9, 0
0x81760C90  stw      r28, 0x54(r1)
0x81760C94  li       r8, 0
0x81760C98  addi     r7, r29, -0xe
0x81760C9C  lis      r6, -0x7000
0x81760CA0  ori      r5, r5, 0x5472
0x81760CA4  li       r4, 2
0x81760CA8  addi     r3, r30, 0x64
0x81760CAC  bl       0x81749688
0x81760CB0  or.      r31, r3, r3
0x81760CB4  bne      0x81760cd4
0x81760CB8  li       r28, 0x2747
0x81760CBC  mr       r3, r26
0x81760CC0  mr       r4, r25
0x81760CC4  bl       0x81763410
0x81760CC8  mr       r3, r28
0x81760CCC  addi     r1, r1, 0xb0
0x81760CD0  b        0x8172d40c
0x81760CD4  mr       r3, r31
0x81760CD8  bl       0x81748b00
0x81760CDC  mr       r4, r27
0x81760CE0  mr       r5, r29
0x81760CE4  bl       0x8172d590
0x81760CE8  addi     r11, r1, 0x60
0x81760CEC  mr       r4, r31
0x81760CF0  stw      r28, 0x60(r1)
0x81760CF4  mr       r3, r30
0x81760CF8  lwz      r5, 0(r11)
0x81760CFC  bl       0x81760bd8
0x81760D00  b        0x81760cbc
~~~

### 0x81761440 (size 220)
- 0x81761490 computes 0x81AC7C00

~~~asm
0x81761440  mflr     r12
0x81761444  bl       0x8172d3c0
0x81761448  stwu     r1, -0x90(r1)
0x8176144C  lwz      r11, 4(r4)
0x81761450  li       r30, 0
0x81761454  mr       r28, r3
0x81761458  stw      r30, 0(r4)
0x8176145C  addi     r3, r1, 0x50
0x81761460  stw      r30, 8(r4)
0x81761464  sth      r30, 0xc(r4)
0x81761468  mr       r31, r4
0x8176146C  stw      r11, 0x50(r1)
0x81761470  addi     r29, r4, 8
0x81761474  bl       0x817498c8
0x81761478  cmpwi    r3, 0
0x8176147C  bne      0x8176148c
0x81761480  li       r3, 0x2726
0x81761484  addi     r1, r1, 0x90
0x81761488  b        0x8172d410
0x8176148C  lis      r11, -0x7e54
0x81761490  addi     r27, r11, 0x7c00
0x81761494  mr       r3, r27
0x81761498  bl       0x81763388
0x8176149C  mr       r26, r3
0x817614A0  li       r5, 2
0x817614A4  lwz      r4, 0x50(r1)
0x817614A8  mr       r3, r28
0x817614AC  bl       0x81760e30
0x817614B0  cmplwi   r3, 0
0x817614B4  bne      0x817614d0
0x817614B8  li       r30, 0x2747
0x817614BC  mr       r3, r27
0x817614C0  mr       r4, r26
0x817614C4  bl       0x81763410
0x817614C8  mr       r3, r30
0x817614CC  b        0x81761484
0x817614D0  lhz      r11, 0x16(r3)
0x817614D4  cmplwi   cr6, r11, 1
0x817614D8  bne      cr6, 0x817614fc
0x817614DC  lwz      r11, 0(r31)
0x817614E0  addi     r4, r3, 0x10
0x817614E4  li       r5, 6
0x817614E8  ori      r11, r11, 1
0x817614EC  mr       r3, r29
0x817614F0  stw      r11, 0(r31)
0x817614F4  bl       0x8172d590
0x817614F8  b        0x817614bc
0x817614FC  cmplwi   cr6, r11, 2
0x81761500  bne      cr6, 0x81761514
0x81761504  lwz      r11, 0(r31)
0x81761508  ori      r11, r11, 2
0x8176150C  stw      r11, 0(r31)
0x81761510  b        0x817614bc
0x81761514  li       r30, 0x2afa
0x81761518  b        0x817614bc
~~~

### 0x81761520 (size 460)
- 0x817615C4 computes 0x81AC7C00

~~~asm
0x81761520  mflr     r12
0x81761524  bl       0x8172d3c4
0x81761528  stwu     r1, -0x90(r1)
0x8176152C  mr       r29, r4
0x81761530  mr       r30, r3
0x81761534  addi     r4, r4, 8
0x81761538  addi     r3, r1, 0x54
0x8176153C  li       r5, 6
0x81761540  lwz      r31, 4(r29)
0x81761544  stw      r31, 0x50(r1)
0x81761548  bl       0x8172d590
0x8176154C  lwz      r11, 0(r29)
0x81761550  clrlwi.  r11, r11, 0x1e
0x81761554  bne      0x81761584
0x81761558  cmplwi   cr6, r31, 0
0x8176155C  bne      cr6, 0x81761578
0x81761560  lwz      r11, 0x54(r1)
0x81761564  cmplwi   cr6, r11, 0
0x81761568  bne      cr6, 0x81761578
0x8176156C  lhz      r11, 0x58(r1)
0x81761570  cmplwi   r11, 0
0x81761574  beq      0x817615c0
0x81761578  li       r3, 0x2726
0x8176157C  addi     r1, r1, 0x90
0x81761580  b        0x8172d414
0x81761584  cmplwi   cr6, r11, 3
0x81761588  beq      cr6, 0x81761578
0x8176158C  addi     r3, r1, 0x50
0x81761590  bl       0x817498c8
0x81761594  cmpwi    r3, 0
0x81761598  beq      0x81761578
0x8176159C  lbz      r11, 0x54(r1)
0x817615A0  clrlwi.  r11, r11, 0x1f
0x817615A4  bne      0x81761578
0x817615A8  lwz      r11, 0x54(r1)
0x817615AC  cmplwi   cr6, r11, 0
0x817615B0  bne      cr6, 0x817615c0
0x817615B4  lhz      r11, 0x58(r1)
0x817615B8  cmplwi   r11, 0
0x817615BC  beq      0x81761578
0x817615C0  lis      r11, -0x7e54
0x817615C4  addi     r28, r11, 0x7c00
0x817615C8  mr       r3, r28
0x817615CC  bl       0x81763388
0x817615D0  lwz      r11, 0(r29)
0x817615D4  mr       r27, r3
0x817615D8  clrlwi.  r11, r11, 0x1e
0x817615DC  li       r5, 1
0x817615E0  mr       r3, r30
0x817615E4  bne      0x81761608
0x817615E8  li       r4, 0
0x817615EC  bl       0x81760580
0x817615F0  li       r31, 0
0x817615F4  mr       r3, r28
0x817615F8  mr       r4, r27
0x817615FC  bl       0x81763410
0x81761600  mr       r3, r31
0x81761604  b        0x8176157c
0x81761608  lwz      r4, 0x50(r1)
0x8176160C  bl       0x81760e30
0x81761610  or.      r31, r3, r3
0x81761614  bne      0x81761620
0x81761618  li       r31, 0x2747
0x8176161C  b        0x817615f4
0x81761620  lwz      r11, 0(r29)
0x81761624  clrlwi.  r11, r11, 0x1f
0x81761628  beq      0x81761694
0x8176162C  lbz      r11, 0xc2(r30)
0x81761630  addi     r4, r30, 0x73c
0x81761634  mr       r3, r30
0x81761638  mulli    r5, r11, 0x12c
0x8176163C  bl       0x81748530
0x81761640  stw      r3, 4(r31)
0x81761644  addi     r3, r31, 0x10
0x81761648  addi     r4, r1, 0x54
0x8176164C  li       r5, 6
0x81761650  bl       0x8172d590
0x81761654  lwz      r11, 8(r31)
0x81761658  li       r10, 1
0x8176165C  addi     r4, r31, 8
0x81761660  sth      r10, 0x16(r31)
0x81761664  cmplwi   cr6, r11, 0
0x81761668  beq      cr6, 0x817616d8
0x8176166C  addi     r3, r30, 0xd8
0x81761670  bl       0x81748f20
0x81761674  lwz      r11, 0(r30)
0x81761678  rlwinm.  r11, r11, 0, 0xc, 0xc
0x8176167C  bne      0x817616d8
0x81761680  li       r5, 0
0x81761684  li       r4, 0
0x81761688  addi     r3, r30, 0xe0
0x8176168C  bl       0x81a72ec4
0x81761690  b        0x817616d8
0x81761694  addi     r29, r31, 8
0x81761698  mr       r3, r29
0x8176169C  bl       0x81748350
0x817616A0  cmplwi   r3, 0
0x817616A4  beq      0x817616b0
0x817616A8  mr       r3, r29
0x817616AC  bl       0x81748f58
0x817616B0  lbz      r11, 0xc3(r30)
0x817616B4  li       r8, 2
0x817616B8  lwz      r10, 0x58(r30)
0x817616BC  li       r9, 0
0x817616C0  mulli    r11, r11, 0x12c
0x817616C4  sth      r8, 0x16(r31)
0x817616C8  add      r11, r11, r10
0x817616CC  stw      r11, 4(r31)
0x817616D0  stw      r9, 0x10(r31)
0x817616D4  sth      r9, 0x14(r31)
0x817616D8  mr       r3, r28
0x817616DC  mr       r4, r27
0x817616E0  bl       0x81763410
0x817616E4  li       r3, 0
0x817616E8  b        0x8176157c
~~~

### 0x817617A8 (size 468)
- 0x817617BC computes 0x81AC7C00

~~~asm
0x817617A8  mflr     r12
0x817617AC  bl       0x8172d3b0
0x817617B0  stwu     r1, -0xb0(r1)
0x817617B4  lis      r11, -0x7e54
0x817617B8  mr       r27, r3
0x817617BC  addi     r25, r11, 0x7c00
0x817617C0  mr       r31, r4
0x817617C4  mr       r3, r25
0x817617C8  bl       0x81763388
0x817617CC  lwz      r11, 0(r27)
0x817617D0  mr       r24, r3
0x817617D4  rlwinm.  r11, r11, 0, 0xd, 0xd
0x817617D8  beq      0x81761968
0x817617DC  li       r5, 0
0x817617E0  mr       r4, r31
0x817617E4  mr       r3, r27
0x817617E8  bl       0x817609e8
0x817617EC  li       r26, 0
0x817617F0  addi     r30, r27, 0x10c
0x817617F4  lwz      r11, 0(r30)
0x817617F8  cmplwi   cr6, r11, 0
0x817617FC  beq      cr6, 0x81761844
0x81761800  lwz      r11, 8(r31)
0x81761804  rlwinm.  r10, r11, 0, 0, 0
0x81761808  bne      0x81761844
0x8176180C  rlwinm   r11, r11, 0xf, 0x1c, 0x1c
0x81761810  lhz      r28, 4(r31)
0x81761814  mr       r3, r31
0x81761818  lwz      r23, 0(r30)
0x8176181C  lwz      r22, 4(r30)
0x81761820  addi     r29, r11, 0xe
0x81761824  bl       0x81748b00
0x81761828  mr       r4, r3
0x8176182C  mr       r3, r22
0x81761830  mtctr    r23
0x81761834  add      r5, r28, r29
0x81761838  bctrl    
0x8176183C  cmpwi    r3, 0
0x81761840  bne      0x81761968
0x81761844  addi     r26, r26, 1
0x81761848  addi     r30, r30, 0xc
0x8176184C  cmplwi   cr6, r26, 3
0x81761850  blt      cr6, 0x817617f4
0x81761854  lwz      r11, 0x100(r27)
0x81761858  cmplwi   cr6, r11, 0
0x8176185C  beq      cr6, 0x817618a0
0x81761860  lwz      r11, 8(r31)
0x81761864  rlwinm.  r10, r11, 0, 0, 0
0x81761868  bne      0x817618a0
0x8176186C  rlwinm   r11, r11, 0xf, 0x1c, 0x1c
0x81761870  lhz      r29, 4(r31)
0x81761874  mr       r3, r31
0x81761878  addi     r30, r11, 0xe
0x8176187C  bl       0x81748b00
0x81761880  lwz      r11, 0x100(r27)
0x81761884  mr       r4, r3
0x81761888  lwz      r3, 0x104(r27)
0x8176188C  add      r5, r29, r30
0x81761890  mtctr    r11
0x81761894  bctrl    
0x81761898  cmpwi    r3, 0
0x8176189C  bne      0x81761968
0x817618A0  mr       r3, r31
0x817618A4  bl       0x81748b00
0x817618A8  lhz      r5, 0xc(r3)
0x817618AC  cmplwi   cr6, r5, 0x88d9
0x817618B0  bne      cr6, 0x817618c0
0x817618B4  mr       r3, r31
0x817618B8  bl       0x81940c08
0x817618BC  b        0x81761968
0x817618C0  lwz      r11, 8(r31)
0x817618C4  rlwinm.  r10, r11, 0, 3, 3
0x817618C8  bne      0x81761968
0x817618CC  cmplwi   cr6, r5, 0x800
0x817618D0  bne      cr6, 0x817618f0
0x817618D4  li       r10, 1
0x817618D8  mr       r4, r31
0x817618DC  rlwimi   r11, r10, 0, 0x1d, 0x1f
0x817618E0  mr       r3, r27
0x817618E4  stw      r11, 8(r31)
0x817618E8  bl       0x81755e50
0x817618EC  b        0x81761968
0x817618F0  cmplwi   cr6, r5, 0x8864
0x817618F4  beq      cr6, 0x81761928
0x817618F8  cmplwi   cr6, r5, 0x3c13
0x817618FC  beq      cr6, 0x81761928
0x81761900  cmplwi   cr6, r5, 0x8863
0x81761904  beq      cr6, 0x81761928
0x81761908  cmplwi   cr6, r5, 0x3c12
0x8176190C  beq      cr6, 0x81761928
0x81761910  cmplwi   cr6, r5, 0x806
0x81761914  bne      cr6, 0x81761968
0x81761918  mr       r4, r31
0x8176191C  mr       r3, r27
0x81761920  bl       0x81761078
0x81761924  b        0x81761968
0x81761928  lhz      r10, 4(r31)
0x8176192C  cmplwi   cr6, r10, 6
0x81761930  blt      cr6, 0x81761968
0x81761934  lwz      r9, 0(r31)
0x81761938  lhz      r11, 4(r9)
0x8176193C  lbz      r9, 0(r9)
0x81761940  addi     r11, r11, 6
0x81761944  cmplwi   cr6, r9, 0x11
0x81761948  bne      cr6, 0x81761968
0x8176194C  cmplw    cr6, r11, r10
0x81761950  bgt      cr6, 0x81761968
0x81761954  bge      cr6, 0x8176195c
0x81761958  sth      r11, 4(r31)
0x8176195C  mr       r4, r31
0x81761960  mr       r3, r27
0x81761964  bl       0x8175fb50
0x81761968  mr       r4, r24
0x8176196C  mr       r3, r25
0x81761970  bl       0x81763410
0x81761974  addi     r1, r1, 0xb0
0x81761978  b        0x8172d400
~~~

### 0x81761C10 (size 660)
- 0x81761C24 computes 0x81AC7C00

~~~asm
0x81761C10  mflr     r12
0x81761C14  bl       0x8172d3ac
0x81761C18  stwu     r1, -0xd0(r1)
0x81761C1C  lis      r11, -0x7e54
0x81761C20  mr       r30, r4
0x81761C24  addi     r23, r11, 0x7c00
0x81761C28  mr       r3, r23
0x81761C2C  bl       0x81763388
0x81761C30  lwz      r11, 0xd8(r30)
0x81761C34  addi     r24, r30, 0xd8
0x81761C38  mr       r21, r3
0x81761C3C  li       r27, 0
0x81761C40  cmplwi   cr6, r11, 0
0x81761C44  beq      cr6, 0x81761e90
0x81761C48  lis      r11, 0x7f00
0x81761C4C  lis      r10, 0
0x81761C50  ori      r22, r11, 1
0x81761C54  li       r25, -1
0x81761C58  ori      r26, r10, 0xffff
0x81761C5C  cmplwi   cr6, r27, 3
0x81761C60  bge      cr6, 0x81761e90
0x81761C64  lwz      r11, 0xa4(r30)
0x81761C68  cmplwi   cr6, r11, 0x1e
0x81761C6C  bge      cr6, 0x81761e90
0x81761C70  mr       r3, r24
0x81761C74  bl       0x817482b0
0x81761C78  lwz      r11, 0(r30)
0x81761C7C  mr       r31, r3
0x81761C80  rlwinm.  r11, r11, 0, 0xc, 0xc
0x81761C84  bne      0x81761e1c
0x81761C88  lwz      r11, 8(r3)
0x81761C8C  andis.   r11, r11, 0x1010
0x81761C90  cmplwi   r11, 0
0x81761C94  beq      0x81761d08
0x81761C98  mr       r4, r3
0x81761C9C  li       r5, 1
0x81761CA0  mr       r3, r30
0x81761CA4  bl       0x817609e8
0x81761CA8  lwz      r11, 0xfc(r30)
0x81761CAC  cmplwi   cr6, r11, 0
0x81761CB0  beq      cr6, 0x81761cf4
0x81761CB4  lwz      r11, 8(r31)
0x81761CB8  rlwinm.  r10, r11, 0, 0, 0
0x81761CBC  bne      0x81761cf4
0x81761CC0  rlwinm   r11, r11, 0xf, 0x1c, 0x1c
0x81761CC4  lhz      r28, 4(r31)
0x81761CC8  mr       r3, r31
0x81761CCC  addi     r29, r11, 0xe
0x81761CD0  bl       0x81748b00
0x81761CD4  lwz      r11, 0xfc(r30)
0x81761CD8  mr       r4, r3
0x81761CDC  lwz      r3, 0x104(r30)
0x81761CE0  add      r5, r28, r29
0x81761CE4  mtctr    r11
0x81761CE8  bctrl    
0x81761CEC  cmpwi    r3, 0
0x81761CF0  bne      0x81761e1c
0x81761CF4  mr       r4, r31
0x81761CF8  mr       r3, r30
0x81761CFC  bl       0x81749390
0x81761D00  addi     r27, r27, 1
0x81761D04  b        0x81761e84
0x81761D08  lwz      r11, 0(r31)
0x81761D0C  lwz      r11, -4(r11)
0x81761D10  cmplwi   cr6, r11, 0
0x81761D14  stw      r11, 0x50(r1)
0x81761D18  beq      cr6, 0x81761e1c
0x81761D1C  rlwinm   r10, r11, 0, 0, 7
0x81761D20  lis      r9, 0x7f00
0x81761D24  cmplw    cr6, r10, r9
0x81761D28  bne      cr6, 0x81761d34
0x81761D2C  cmplw    cr6, r11, r22
0x81761D30  bne      cr6, 0x81761e1c
0x81761D34  cmplw    cr6, r11, r22
0x81761D38  beq      cr6, 0x81761e38
0x81761D3C  lwz      r10, 0xc4(r30)
0x81761D40  cmplw    cr6, r11, r10
0x81761D44  beq      cr6, 0x81761e38
0x81761D48  cmpwi    cr6, r11, -1
0x81761D4C  bne      cr6, 0x81761d60
0x81761D50  stw      r25, 0x5c(r1)
0x81761D54  addi     r5, r1, 0x5c
0x81761D58  sth      r26, 0x60(r1)
0x81761D5C  b        0x81761e04
0x81761D60  addi     r3, r1, 0x50
0x81761D64  lwz      r5, 0xc8(r30)
0x81761D68  lwz      r4, 0xc4(r30)
0x81761D6C  bl       0x81749910
0x81761D70  cmpwi    r3, 0
0x81761D74  beq      0x81761d88
0x81761D78  stw      r25, 0x64(r1)
0x81761D7C  addi     r5, r1, 0x64
0x81761D80  sth      r26, 0x68(r1)
0x81761D84  b        0x81761e04
0x81761D88  lwz      r4, 0x50(r1)
0x81761D8C  lis      r11, -0x2000
0x81761D90  rlwinm   r10, r4, 0, 0, 3
0x81761D94  cmplw    cr6, r10, r11
0x81761D98  bne      cr6, 0x81761de0
0x81761D9C  cmpwi    cr6, r4, -1
0x81761DA0  beq      cr6, 0x81761de0
0x81761DA4  lbz      r11, 0x51(r1)
0x81761DA8  li       r10, 1
0x81761DAC  lbz      r9, 0x52(r1)
0x81761DB0  li       r8, 0x5e
0x81761DB4  lbz      r7, 0x53(r1)
0x81761DB8  clrlwi   r11, r11, 0x19
0x81761DBC  li       r6, 0
0x81761DC0  stb      r10, 0x54(r1)
0x81761DC4  stb      r8, 0x56(r1)
0x81761DC8  addi     r5, r1, 0x54
0x81761DCC  stb      r6, 0x55(r1)
0x81761DD0  stb      r11, 0x57(r1)
0x81761DD4  stb      r9, 0x58(r1)
0x81761DD8  stb      r7, 0x59(r1)
0x81761DDC  b        0x81761e04
0x81761DE0  li       r5, 2
0x81761DE4  mr       r3, r30
0x81761DE8  bl       0x81760e30
0x81761DEC  cmplwi   r3, 0
0x81761DF0  beq      0x81761e1c
0x81761DF4  lhz      r11, 0x16(r3)
0x81761DF8  cmplwi   cr6, r11, 1
0x81761DFC  bne      cr6, 0x81761e14
0x81761E00  addi     r5, r3, 0x10
0x81761E04  mr       r3, r30
0x81761E08  mr       r4, r31
0x81761E0C  bl       0x817612c8
0x81761E10  b        0x81761d00
0x81761E14  cmplwi   cr6, r11, 2
0x81761E18  bne      cr6, 0x81761e28
0x81761E1C  lwz      r11, 0x14(r31)
0x81761E20  mtctr    r11
0x81761E24  b        0x81761e78
0x81761E28  mr       r4, r31
0x81761E2C  addi     r3, r3, 8
0x81761E30  bl       0x81748288
0x81761E34  b        0x81761e84
0x81761E38  lwz      r29, 8(r31)
0x81761E3C  mr       r4, r31
0x81761E40  mr       r3, r30
0x81761E44  rlwinm   r11, r29, 0, 0x1f, 0x1c
0x81761E48  rlwinm   r11, r11, 0, 0x1c, 0xc
0x81761E4C  oris     r11, r11, 0x400
0x81761E50  ori      r11, r11, 1
0x81761E54  stw      r11, 8(r31)
0x81761E58  bl       0x81755e50
0x81761E5C  lwz      r11, 8(r31)
0x81761E60  lwz      r10, 0x14(r31)
0x81761E64  rlwimi   r11, r29, 0, 0x1d, 0x1f
0x81761E68  rlwimi   r11, r29, 0, 0xd, 0x1b
0x81761E6C  rlwinm   r11, r11, 0, 6, 4
0x81761E70  mtctr    r10
0x81761E74  stw      r11, 8(r31)
0x81761E78  mr       r4, r31
0x81761E7C  lwz      r3, 0x10(r31)
0x81761E80  bctrl    
0x81761E84  lwz      r11, 0(r24)
0x81761E88  cmplwi   cr6, r11, 0
0x81761E8C  bne      cr6, 0x81761c5c
0x81761E90  mr       r3, r23
0x81761E94  mr       r4, r21
0x81761E98  bl       0x81763410
0x81761E9C  addi     r1, r1, 0xd0
0x81761EA0  b        0x8172d3fc
~~~

### 0x817622D0 (size 628)
- 0x817622E4 computes 0x81AC7C00

~~~asm
0x817622D0  mflr     r12
0x817622D4  bl       0x8172d3a8
0x817622D8  stwu     r1, -0xc0(r1)
0x817622DC  lis      r11, -0x7e54
0x817622E0  mr       r29, r3
0x817622E4  addi     r21, r11, 0x7c00
0x817622E8  mr       r26, r4
0x817622EC  mr       r3, r21
0x817622F0  mr       r27, r5
0x817622F4  mr       r30, r6
0x817622F8  mr       r22, r7
0x817622FC  bl       0x81763388
0x81762300  mr       r20, r3
0x81762304  lwz      r3, 0x1258(r29)
0x81762308  cmplwi   cr6, r30, 0
0x8176230C  bne      cr6, 0x81762374
0x81762310  cmplwi   cr6, r26, 0
0x81762314  bne      cr6, 0x81762350
0x81762318  li       r23, 0
0x8176231C  cmplwi   cr6, r3, 0
0x81762320  beq      cr6, 0x81762334
0x81762324  bl       0x81a72734
0x81762328  stw      r23, 0x1258(r29)
0x8176232C  stw      r23, 0x125c(r29)
0x81762330  stw      r23, 0x1260(r29)
0x81762334  mr       r31, r23
0x81762338  mr       r3, r21
0x8176233C  mr       r4, r20
0x81762340  bl       0x81763410
0x81762344  mr       r3, r31
0x81762348  addi     r1, r1, 0xc0
0x8176234C  b        0x8172d3f8
0x81762350  cmplwi   cr6, r3, 0
0x81762354  bne      cr6, 0x81762360
0x81762358  li       r31, 0x2afc
0x8176235C  b        0x81762338
0x81762360  li       r5, 0x120
0x81762364  mr       r4, r26
0x81762368  bl       0x8172d590
0x8176236C  li       r31, 0
0x81762370  b        0x81762338
0x81762374  cmplwi   cr6, r3, 0
0x81762378  beq      cr6, 0x81762394
0x8176237C  clrlwi.  r11, r22, 0x1f
0x81762380  bne      0x81762394
0x81762384  cmplwi   cr6, r26, 0
0x81762388  bne      cr6, 0x81762428
0x8176238C  mr       r26, r3
0x81762390  b        0x81762428
0x81762394  lis      r11, 3
0x81762398  ori      r11, r11, 0xd40
0x8176239C  cmplw    cr6, r30, r11
0x817623A0  ble      cr6, 0x817623ac
0x817623A4  li       r31, 0x2726
0x817623A8  b        0x81762338
0x817623AC  cmplwi   cr6, r3, 0
0x817623B0  beq      cr6, 0x817623b8
0x817623B4  bl       0x81a72734
0x817623B8  mulli    r31, r30, 0x64
0x817623BC  lis      r5, 0x4e45
0x817623C0  addi     r4, r31, 0x180
0x817623C4  ori      r5, r5, 0x5451
0x817623C8  li       r3, 2
0x817623CC  bl       0x81742bc8
0x817623D0  stw      r3, 0x1258(r29)
0x817623D4  cmplwi   r3, 0
0x817623D8  bne      0x817623f0
0x817623DC  li       r23, 0
0x817623E0  li       r31, 0x2747
0x817623E4  stw      r23, 0x125c(r29)
0x817623E8  stw      r23, 0x1260(r29)
0x817623EC  b        0x81762338
0x817623F0  addi     r11, r3, 0x180
0x817623F4  cmplwi   cr6, r26, 0
0x817623F8  add      r10, r11, r31
0x817623FC  stw      r11, 0x1260(r29)
0x81762400  stw      r10, 0x125c(r29)
0x81762404  bne      cr6, 0x8176241c
0x81762408  bl       0x816e0250
0x8176240C  lwz      r11, 0x1258(r29)
0x81762410  li       r31, 0
0x81762414  stw      r3, 0(r11)
0x81762418  b        0x81762338
0x8176241C  li       r5, 0x120
0x81762420  mr       r4, r26
0x81762424  bl       0x8172d590
0x81762428  li       r11, 8
0x8176242C  li       r23, 0
0x81762430  addi     r9, r26, 0x70
0x81762434  mr       r28, r23
0x81762438  mr       r10, r23
0x8176243C  mtctr    r11
0x81762440  li       r24, 1
0x81762444  lwz      r11, 0(r9)
0x81762448  cmplwi   cr6, r11, 0
0x8176244C  bne      cr6, 0x81762458
0x81762450  slw      r11, r24, r10
0x81762454  or       r28, r11, r28
0x81762458  addi     r10, r10, 1
0x8176245C  addi     r9, r9, 0x24
0x81762460  bdnz     0x81762444
0x81762464  mulli    r11, r30, 0x64
0x81762468  add      r25, r11, r27
0x8176246C  mr       r31, r27
0x81762470  cmplw    cr6, r27, r25
0x81762474  bge      cr6, 0x81762334
0x81762478  lwz      r11, 0(r31)
0x8176247C  cmplwi   cr6, r11, 0
0x81762480  beq      cr6, 0x81762534
0x81762484  rlwinm   r11, r11, 0x18, 0x1c, 0x1f
0x81762488  slw      r10, r24, r11
0x8176248C  and.     r10, r10, r28
0x81762490  bne      0x81762534
0x81762494  lwz      r10, 0x18(r31)
0x81762498  mulli    r11, r11, 0x24
0x8176249C  stw      r10, 0x50(r1)
0x817624A0  add      r11, r11, r26
0x817624A4  addi     r3, r1, 0x50
0x817624A8  addi     r30, r11, 0x60
0x817624AC  bl       0x817498c8
0x817624B0  cmpwi    r3, 0
0x817624B4  bne      0x817624c0
0x817624B8  rlwinm.  r11, r22, 0, 0x1e, 0x1e
0x817624BC  beq      0x81762534
0x817624C0  lwz      r11, 0(r31)
0x817624C4  rlwinm.  r11, r11, 0, 0x11, 0x11
0x817624C8  bne      0x817624f4
0x817624CC  lwz      r11, 0x14(r30)
0x817624D0  cmplwi   cr6, r11, 0
0x817624D4  beq      cr6, 0x817624fc
0x817624D8  lwz      r10, 0x10(r30)
0x817624DC  slwi     r11, r11, 0
0x817624E0  lwz      r9, 0x50(r1)
0x817624E4  and      r10, r10, r11
0x817624E8  and      r11, r11, r9
0x817624EC  cmplw    cr6, r11, r10
0x817624F0  bne      cr6, 0x817624fc
0x817624F4  rlwinm.  r11, r22, 0, 0x1d, 0x1d
0x817624F8  beq      0x81762534
0x817624FC  li       r5, 0
0x81762500  mr       r4, r30
0x81762504  mr       r3, r29
0x81762508  bl       0x81761ff0
0x8176250C  mr       r5, r3
0x81762510  cmplwi   cr6, r3, 8
0x81762514  blt      cr6, 0x81762524
0x81762518  slw      r11, r24, r3
0x8176251C  or       r28, r11, r28
0x81762520  b        0x81762534
0x81762524  li       r6, 0
0x81762528  mr       r4, r31
0x8176252C  mr       r3, r29
0x81762530  bl       0x81762168
0x81762534  addi     r31, r31, 0x64
0x81762538  cmplw    cr6, r31, r25
0x8176253C  blt      cr6, 0x81762478
0x81762540  b        0x81762334
~~~

### 0x81762950 (size 572)
- 0x817629F4 computes 0x81AC7C00

~~~asm
0x81762950  mflr     r12
0x81762954  bl       0x8172d3c0
0x81762958  stwu     r1, -0x130(r1)
0x8176295C  stw      r5, 0x154(r1)
0x81762960  mr       r31, r3
0x81762964  addi     r3, r1, 0x70
0x81762968  mr       r29, r4
0x8176296C  mr       r30, r6
0x81762970  mr       r28, r7
0x81762974  bl       0x81a72414
0x81762978  lwz      r11, 0x154(r1)
0x8176297C  lis      r10, 0x7f00
0x81762980  clrlwi   r9, r28, 0x18
0x81762984  li       r8, 0
0x81762988  rlwinm   r7, r11, 0, 0, 7
0x8176298C  stw      r9, 0x60(r1)
0x81762990  stw      r8, 0x6c(r1)
0x81762994  cmplw    cr6, r7, r10
0x81762998  bne      cr6, 0x817629b0
0x8176299C  rlwinm.  r11, r28, 0, 0x17, 0x17
0x817629A0  bne      0x817629e0
0x817629A4  li       r3, 0
0x817629A8  addi     r1, r1, 0x130
0x817629AC  b        0x8172d410
0x817629B0  cmplwi   cr6, r11, 0
0x817629B4  beq      cr6, 0x817629d0
0x817629B8  cmpwi    cr6, r11, -1
0x817629BC  beq      cr6, 0x817629d0
0x817629C0  rlwinm   r11, r11, 0, 0, 3
0x817629C4  lis      r10, -0x2000
0x817629C8  cmplw    cr6, r11, r10
0x817629CC  bne      cr6, 0x817629e0
0x817629D0  rlwinm.  r11, r28, 0, 0x17, 0x17
0x817629D4  bne      0x817629e0
0x817629D8  li       r3, 0x2726
0x817629DC  b        0x817629a8
0x817629E0  addi     r3, r1, 0x7c
0x817629E4  li       r5, 0x48
0x817629E8  mr       r4, r30
0x817629EC  bl       0x8172d590
0x817629F0  lis      r11, -0x7e54
0x817629F4  addi     r27, r11, 0x7c00
0x817629F8  mr       r3, r27
0x817629FC  bl       0x81763388
0x81762A00  lwz      r11, 0x1258(r31)
0x81762A04  mr       r26, r3
0x81762A08  cmplwi   cr6, r11, 0
0x81762A0C  bne      cr6, 0x81762a28
0x81762A10  li       r31, 0
0x81762A14  mr       r3, r27
0x81762A18  mr       r4, r26
0x81762A1C  bl       0x81763410
0x81762A20  mr       r3, r31
0x81762A24  b        0x817629a8
0x81762A28  lwz      r4, 0x154(r1)
0x81762A2C  cmplwi   cr6, r4, 0
0x81762A30  beq      cr6, 0x81762b0c
0x81762A34  rlwinm.  r11, r4, 0, 0, 7
0x81762A38  bne      0x81762b0c
0x81762A3C  addi     r5, r1, 0x50
0x81762A40  mr       r3, r31
0x81762A44  bl       0x8174a5a0
0x81762A48  or.      r30, r3, r3
0x81762A4C  bne      0x81762a60
0x81762A50  rlwinm.  r11, r28, 0, 0x1a, 0x1a
0x81762A54  bne      0x81762b08
0x81762A58  li       r31, 0x2726
0x81762A5C  b        0x81762a14
0x81762A60  lbz      r11, 2(r30)
0x81762A64  cmplwi   cr6, r11, 1
0x81762A68  bne      cr6, 0x81762a7c
0x81762A6C  rlwinm.  r11, r28, 0, 0x1a, 0x1a
0x81762A70  bne      0x81762b08
0x81762A74  li       r31, 0x2741
0x81762A78  b        0x81762a14
0x81762A7C  lwz      r11, 0x50(r1)
0x81762A80  cmpw     cr6, r29, r11
0x81762A84  beq      cr6, 0x81762aa4
0x81762A88  cmpwi    cr6, r11, 2
0x81762A8C  bne      cr6, 0x81762a74
0x81762A90  mr       r4, r30
0x81762A94  mr       r3, r31
0x81762A98  bl       0x8174aa28
0x81762A9C  cmpwi    r3, 0
0x81762AA0  beq      0x81762a74
0x81762AA4  lhz      r11, 0(r30)
0x81762AA8  rlwinm.  r10, r11, 0, 0x1d, 0x1d
0x81762AAC  beq      0x81762ac8
0x81762AB0  lwz      r11, 0x60(r1)
0x81762AB4  ori      r11, r11, 0x2000
0x81762AB8  stw      r11, 0x60(r1)
0x81762ABC  lwz      r10, 0xc8(r30)
0x81762AC0  stw      r10, 0x6c(r1)
0x81762AC4  b        0x81762aec
0x81762AC8  andi.    r11, r11, 0x81
0x81762ACC  cmplwi   r11, 0
0x81762AD0  beq      0x81762ae8
0x81762AD4  rlwinm.  r11, r28, 0, 0x16, 0x16
0x81762AD8  beq      0x81762a10
0x81762ADC  lwz      r11, 0x60(r1)
0x81762AE0  ori      r11, r11, 0x4000
0x81762AE4  b        0x81762aec
0x81762AE8  lwz      r11, 0x60(r1)
0x81762AEC  ori      r11, r11, 0x1000
0x81762AF0  li       r6, 0
0x81762AF4  stw      r11, 0x60(r1)
0x81762AF8  addi     r5, r1, 0x154
0x81762AFC  mr       r4, r30
0x81762B00  mr       r3, r31
0x81762B04  bl       0x8174aaa0
0x81762B08  lwz      r4, 0x154(r1)
0x81762B0C  lwz      r11, 0x60(r1)
0x81762B10  rlwinm.  r11, r11, 0, 0x11, 0x11
0x81762B14  bne      0x81762b40
0x81762B18  lwz      r11, 0xc8(r31)
0x81762B1C  cmplwi   cr6, r11, 0
0x81762B20  beq      cr6, 0x81762b40
0x81762B24  lwz      r10, 0xc4(r31)
0x81762B28  and      r9, r11, r4
0x81762B2C  and      r11, r10, r11
0x81762B30  cmplw    cr6, r11, r9
0x81762B34  bne      cr6, 0x81762b40
0x81762B38  rlwinm.  r11, r28, 0, 0x16, 0x16
0x81762B3C  beq      0x81762a10
0x81762B40  stw      r4, 0x78(r1)
0x81762B44  bl       0x817425a8
0x81762B48  stw      r3, 0x64(r1)
0x81762B4C  bl       0x817425e8
0x81762B50  stw      r3, 0x68(r1)
0x81762B54  addi     r5, r1, 0xd0
0x81762B58  ld       r4, 0x70(r1)
0x81762B5C  mr       r3, r31
0x81762B60  bl       0x81762548
0x81762B64  li       r5, 1
0x81762B68  addi     r4, r1, 0xd0
0x81762B6C  mr       r3, r31
0x81762B70  bl       0x81761ff0
0x81762B74  mr       r5, r3
0x81762B78  li       r6, 1
0x81762B7C  addi     r4, r1, 0x60
0x81762B80  mr       r3, r31
0x81762B84  bl       0x81762168
0x81762B88  b        0x81762a10
~~~

### 0x81762B90 (size 812)
- 0x81762C6C computes 0x81AC7C00

~~~asm
0x81762B90  mflr     r12
0x81762B94  bl       0x8172d394
0x81762B98  stwu     r1, -0xf0(r1)
0x81762B9C  mr       r24, r3
0x81762BA0  stw      r5, 0x114(r1)
0x81762BA4  mr       r29, r4
0x81762BA8  mr       r30, r5
0x81762BAC  mr       r18, r9
0x81762BB0  mr       r31, r6
0x81762BB4  mr       r28, r7
0x81762BB8  mr       r17, r8
0x81762BBC  mr       r27, r10
0x81762BC0  li       r19, 0
0x81762BC4  li       r21, 0
0x81762BC8  cmplwi   cr6, r9, 0
0x81762BCC  beq      cr6, 0x81762be0
0x81762BD0  li       r11, 0
0x81762BD4  lwz      r15, 0(r9)
0x81762BD8  stw      r11, 0(r9)
0x81762BDC  b        0x81762be4
0x81762BE0  li       r15, 0
0x81762BE4  cmplwi   cr6, r28, 0
0x81762BE8  beq      cr6, 0x81762bfc
0x81762BEC  li       r5, 0x180
0x81762BF0  li       r4, 0
0x81762BF4  mr       r3, r28
0x81762BF8  bl       0x8172d4f0
0x81762BFC  rlwinm   r11, r30, 0, 0, 7
0x81762C00  lis      r10, 0x7f00
0x81762C04  cmplw    cr6, r11, r10
0x81762C08  bne      cr6, 0x81762c20
0x81762C0C  rlwinm.  r11, r27, 0, 0x1a, 0x1a
0x81762C10  bne      0x81762c48
0x81762C14  li       r3, 0x2afc
0x81762C18  addi     r1, r1, 0xf0
0x81762C1C  b        0x8172d3e4
0x81762C20  cmpwi    cr6, r30, -1
0x81762C24  beq      cr6, 0x81762c38
0x81762C28  rlwinm   r11, r30, 0, 0, 3
0x81762C2C  lis      r10, -0x2000
0x81762C30  cmplw    cr6, r11, r10
0x81762C34  bne      cr6, 0x81762c48
0x81762C38  rlwinm.  r11, r27, 0, 0x1a, 0x1a
0x81762C3C  bne      0x81762c48
0x81762C40  li       r3, 0x2726
0x81762C44  b        0x81762c18
0x81762C48  clrlwi.  r11, r31, 0x18
0x81762C4C  rlwinm   r23, r27, 0, 0xe, 0x13
0x81762C50  beq      0x81762c58
0x81762C54  ori      r23, r23, 0xff
0x81762C58  rlwinm.  r11, r27, 0, 0x14, 0x14
0x81762C5C  beq      0x81762c64
0x81762C60  ori      r23, r23, 0xf00
0x81762C64  lis      r11, -0x7e54
0x81762C68  rlwinm   r10, r27, 0xd, 0xe, 0xf
0x81762C6C  addi     r20, r11, 0x7c00
0x81762C70  and      r22, r23, r31
0x81762C74  mr       r3, r20
0x81762C78  rlwinm   r26, r27, 0xf, 0xe, 0xf
0x81762C7C  nor      r25, r10, r10
0x81762C80  bl       0x81763388
0x81762C84  lwz      r4, 0x114(r1)
0x81762C88  mr       r16, r3
0x81762C8C  cmplwi   cr6, r4, 0
0x81762C90  beq      cr6, 0x81762d28
0x81762C94  rlwinm.  r11, r4, 0, 0, 7
0x81762C98  bne      0x81762d28
0x81762C9C  addi     r5, r1, 0x54
0x81762CA0  mr       r3, r24
0x81762CA4  bl       0x8174a5a0
0x81762CA8  or.      r31, r3, r3
0x81762CAC  bne      0x81762cd0
0x81762CB0  rlwinm.  r11, r27, 0, 0x1a, 0x1a
0x81762CB4  bne      0x81762d28
0x81762CB8  li       r31, 0x2726
0x81762CBC  mr       r3, r20
0x81762CC0  mr       r4, r16
0x81762CC4  bl       0x81763410
0x81762CC8  mr       r3, r31
0x81762CCC  b        0x81762c18
0x81762CD0  lbz      r11, 2(r31)
0x81762CD4  cmplwi   cr6, r11, 1
0x81762CD8  bne      cr6, 0x81762cec
0x81762CDC  rlwinm.  r11, r27, 0, 0x1a, 0x1a
0x81762CE0  bne      0x81762d28
0x81762CE4  li       r31, 0x2741
0x81762CE8  b        0x81762cbc
0x81762CEC  lwz      r11, 0x54(r1)
0x81762CF0  cmpw     cr6, r29, r11
0x81762CF4  beq      cr6, 0x81762d14
0x81762CF8  cmpwi    cr6, r11, 2
0x81762CFC  bne      cr6, 0x81762ce4
0x81762D00  mr       r4, r31
0x81762D04  mr       r3, r24
0x81762D08  bl       0x8174aa28
0x81762D0C  cmpwi    r3, 0
0x81762D10  beq      0x81762ce4
0x81762D14  li       r6, 0
0x81762D18  addi     r5, r1, 0x114
0x81762D1C  mr       r4, r31
0x81762D20  mr       r3, r24
0x81762D24  bl       0x8174aaa0
0x81762D28  lwz      r4, 0x1258(r24)
0x81762D2C  li       r29, 0x2afc
0x81762D30  cmplwi   cr6, r4, 0
0x81762D34  beq      cr6, 0x81762ea8
0x81762D38  cmplwi   cr6, r28, 0
0x81762D3C  beq      cr6, 0x81762d4c
0x81762D40  li       r5, 0x180
0x81762D44  mr       r3, r28
0x81762D48  bl       0x8172d590
0x81762D4C  cmplwi   cr6, r18, 0
0x81762D50  beq      cr6, 0x81762ea4
0x81762D54  lwz      r11, 0x1258(r24)
0x81762D58  lwz      r10, 0x125c(r24)
0x81762D5C  addi     r31, r11, 0x180
0x81762D60  cmplw    cr6, r31, r10
0x81762D64  bge      cr6, 0x81762ea8
0x81762D68  mr       r30, r17
0x81762D6C  lwz      r11, 0(r31)
0x81762D70  cmplwi   cr6, r11, 0
0x81762D74  beq      cr6, 0x81762e68
0x81762D78  and      r11, r11, r23
0x81762D7C  cmplw    cr6, r11, r22
0x81762D80  bne      cr6, 0x81762e68
0x81762D84  lwz      r11, 0x18(r31)
0x81762D88  lwz      r10, 0x114(r1)
0x81762D8C  cmplwi   cr6, r10, 0
0x81762D90  stw      r11, 0x50(r1)
0x81762D94  beq      cr6, 0x81762da0
0x81762D98  cmplw    cr6, r11, r10
0x81762D9C  bne      cr6, 0x81762e68
0x81762DA0  addi     r3, r1, 0x50
0x81762DA4  bl       0x817498c8
0x81762DA8  cmpwi    r3, 0
0x81762DAC  bne      0x81762db8
0x81762DB0  rlwinm.  r11, r27, 0, 0x1a, 0x1a
0x81762DB4  beq      0x81762e68
0x81762DB8  lwz      r9, 0(r31)
0x81762DBC  rlwinm.  r11, r9, 0, 0x11, 0x11
0x81762DC0  bne      0x81762e00
0x81762DC4  rlwinm   r11, r9, 0x18, 0x1c, 0x1f
0x81762DC8  lwz      r10, 0x1258(r24)
0x81762DCC  mulli    r11, r11, 0x24
0x81762DD0  add      r11, r11, r10
0x81762DD4  addi     r11, r11, 0x60
0x81762DD8  lwz      r10, 0x14(r11)
0x81762DDC  cmplwi   cr6, r10, 0
0x81762DE0  beq      cr6, 0x81762e08
0x81762DE4  lwz      r11, 0x10(r11)
0x81762DE8  slwi     r10, r10, 0
0x81762DEC  lwz      r8, 0x50(r1)
0x81762DF0  and      r11, r11, r10
0x81762DF4  and      r10, r10, r8
0x81762DF8  cmplw    cr6, r10, r11
0x81762DFC  bne      cr6, 0x81762e08
0x81762E00  rlwinm.  r11, r27, 0, 0x19, 0x19
0x81762E04  beq      0x81762e68
0x81762E08  clrlwi.  r11, r27, 0x1f
0x81762E0C  beq      0x81762e30
0x81762E10  cmplwi   cr6, r21, 0
0x81762E14  beq      cr6, 0x81762e28
0x81762E18  ld       r11, 0x10(r31)
0x81762E1C  ld       r10, 0x10(r21)
0x81762E20  cmpd     cr6, r11, r10
0x81762E24  blt      cr6, 0x81762e68
0x81762E28  mr       r21, r31
0x81762E2C  b        0x81762e68
0x81762E30  cmplw    cr6, r19, r15
0x81762E34  bge      cr6, 0x81762e5c
0x81762E38  or       r11, r9, r26
0x81762E3C  li       r5, 0x64
0x81762E40  and      r11, r11, r25
0x81762E44  mr       r4, r31
0x81762E48  stw      r11, 0(r31)
0x81762E4C  mr       r3, r30
0x81762E50  bl       0x8172d590
0x81762E54  li       r29, 0
0x81762E58  b        0x81762e60
0x81762E5C  li       r29, 0x2747
0x81762E60  addi     r19, r19, 1
0x81762E64  addi     r30, r30, 0x64
0x81762E68  lwz      r11, 0x125c(r24)
0x81762E6C  addi     r31, r31, 0x64
0x81762E70  cmplw    cr6, r31, r11
0x81762E74  blt      cr6, 0x81762d6c
0x81762E78  cmplwi   cr6, r21, 0
0x81762E7C  beq      cr6, 0x81762ea8
0x81762E80  lwz      r11, 0(r31)
0x81762E84  li       r5, 0x64
0x81762E88  mr       r4, r21
0x81762E8C  or       r11, r26, r11
0x81762E90  mr       r3, r17
0x81762E94  and      r11, r11, r25
0x81762E98  stw      r11, 0(r31)
0x81762E9C  bl       0x8172d590
0x81762EA0  li       r19, 1
0x81762EA4  li       r29, 0
0x81762EA8  cmplwi   cr6, r18, 0
0x81762EAC  beq      cr6, 0x81762eb4
0x81762EB0  stw      r19, 0(r18)
0x81762EB4  mr       r31, r29
0x81762EB8  b        0x81762cbc
~~~

### 0x81762EC0 (size 1220)
- 0x81762F78 computes 0x81AC7C00

~~~asm
0x81762EC0  mflr     r12
0x81762EC4  bl       0x8172d390
0x81762EC8  stwu     r1, -0x110(r1)
0x81762ECC  stw      r8, 0x14c(r1)
0x81762ED0  li       r28, 0
0x81762ED4  li       r11, -1
0x81762ED8  stw      r5, 0x134(r1)
0x81762EDC  lis      r10, 0x7f00
0x81762EE0  stw      r6, 0x13c(r1)
0x81762EE4  rlwinm   r8, r6, 0, 0, 7
0x81762EE8  stw      r28, 0x54(r1)
0x81762EEC  mr       r29, r3
0x81762EF0  stw      r28, 0x58(r1)
0x81762EF4  mr       r31, r4
0x81762EF8  stw      r28, 0x5c(r1)
0x81762EFC  mr       r27, r28
0x81762F00  mr       r21, r28
0x81762F04  mr       r14, r28
0x81762F08  mr       r22, r28
0x81762F0C  mr       r15, r28
0x81762F10  mr       r23, r28
0x81762F14  mr       r16, r28
0x81762F18  mr       r25, r28
0x81762F1C  mr       r18, r11
0x81762F20  mr       r19, r11
0x81762F24  mr       r26, r9
0x81762F28  mr       r20, r11
0x81762F2C  mr       r17, r28
0x81762F30  cmplw    cr6, r8, r10
0x81762F34  bne      cr6, 0x81762f4c
0x81762F38  rlwinm.  r11, r9, 0, 0x17, 0x17
0x81762F3C  bne      0x81762f74
0x81762F40  li       r3, 0x2afc
0x81762F44  addi     r1, r1, 0x110
0x81762F48  b        0x8172d3e0
0x81762F4C  cmpwi    cr6, r6, -1
0x81762F50  beq      cr6, 0x81762f64
0x81762F54  rlwinm   r11, r6, 0, 0, 3
0x81762F58  lis      r10, -0x2000
0x81762F5C  cmplw    cr6, r11, r10
0x81762F60  bne      cr6, 0x81762f74
0x81762F64  rlwinm.  r11, r26, 0, 0x17, 0x17
0x81762F68  bne      0x81762f74
0x81762F6C  li       r3, 0x2726
0x81762F70  b        0x81762f44
0x81762F74  lis      r11, -0x7e54
0x81762F78  addi     r24, r11, 0x7c00
0x81762F7C  mr       r3, r24
0x81762F80  stw      r24, 0x68(r1)
0x81762F84  bl       0x81763388
0x81762F88  lwz      r4, 0x13c(r1)
0x81762F8C  stb      r3, 0x50(r1)
0x81762F90  cmplwi   cr6, r4, 0
0x81762F94  beq      cr6, 0x8176302c
0x81762F98  rlwinm.  r11, r4, 0, 0, 7
0x81762F9C  bne      0x8176302c
0x81762FA0  addi     r5, r1, 0x64
0x81762FA4  mr       r3, r29
0x81762FA8  bl       0x8174a5a0
0x81762FAC  or.      r30, r3, r3
0x81762FB0  bne      0x81762fd4
0x81762FB4  rlwinm.  r11, r26, 0, 0x17, 0x17
0x81762FB8  bne      0x8176302c
0x81762FBC  li       r31, 0x2726
0x81762FC0  mr       r3, r24
0x81762FC4  lbz      r4, 0x50(r1)
0x81762FC8  bl       0x81763410
0x81762FCC  mr       r3, r31
0x81762FD0  b        0x81762f44
0x81762FD4  lbz      r11, 2(r30)
0x81762FD8  cmplwi   cr6, r11, 1
0x81762FDC  bne      cr6, 0x81762ff0
0x81762FE0  rlwinm.  r11, r26, 0, 0x17, 0x17
0x81762FE4  bne      0x8176302c
0x81762FE8  li       r31, 0x2741
0x81762FEC  b        0x81762fc0
0x81762FF0  lwz      r11, 0x64(r1)
0x81762FF4  cmpw     cr6, r31, r11
0x81762FF8  beq      cr6, 0x81763018
0x81762FFC  cmpwi    cr6, r11, 2
0x81763000  bne      cr6, 0x81762fe8
0x81763004  mr       r4, r30
0x81763008  mr       r3, r29
0x8176300C  bl       0x8174aa28
0x81763010  cmpwi    r3, 0
0x81763014  beq      0x81762fe8
0x81763018  li       r6, 0
0x8176301C  addi     r5, r1, 0x13c
0x81763020  mr       r4, r30
0x81763024  mr       r3, r29
0x81763028  bl       0x8174aaa0
0x8176302C  lwz      r11, 0x1258(r29)
0x81763030  cmplwi   cr6, r11, 0
0x81763034  beq      cr6, 0x81763250
0x81763038  bl       0x817425a8
0x8176303C  mr       r30, r3
0x81763040  bl       0x817425e8
0x81763044  lwz      r11, 0x1258(r29)
0x81763048  lwz      r10, 0x125c(r29)
0x8176304C  mr       r24, r3
0x81763050  addi     r31, r11, 0x180
0x81763054  cmplw    cr6, r31, r10
0x81763058  bge      cr6, 0x81763250
0x8176305C  lwz      r11, 0(r31)
0x81763060  cmplwi   cr6, r11, 0
0x81763064  beq      cr6, 0x81763240
0x81763068  lwz      r11, 0x18(r31)
0x8176306C  lwz      r10, 0x13c(r1)
0x81763070  cmplwi   cr6, r10, 0
0x81763074  stw      r11, 0x60(r1)
0x81763078  beq      cr6, 0x81763084
0x8176307C  cmplw    cr6, r11, r10
0x81763080  bne      cr6, 0x81763240
0x81763084  addi     r3, r1, 0x60
0x81763088  bl       0x817498c8
0x8176308C  cmpwi    r3, 0
0x81763090  bne      0x8176309c
0x81763094  rlwinm.  r11, r26, 0, 0x17, 0x17
0x81763098  beq      0x81763240
0x8176309C  lwz      r9, 0(r31)
0x817630A0  rlwinm.  r11, r9, 0, 0x11, 0x11
0x817630A4  bne      0x817630e4
0x817630A8  rlwinm   r10, r9, 0x18, 0x1c, 0x1f
0x817630AC  lwz      r11, 0x1258(r29)
0x817630B0  mulli    r10, r10, 0x24
0x817630B4  add      r11, r10, r11
0x817630B8  addi     r11, r11, 0x60
0x817630BC  lwz      r10, 0x14(r11)
0x817630C0  cmplwi   cr6, r10, 0
0x817630C4  beq      cr6, 0x817630ec
0x817630C8  lwz      r11, 0x10(r11)
0x817630CC  slwi     r10, r10, 0
0x817630D0  lwz      r8, 0x60(r1)
0x817630D4  and      r11, r11, r10
0x817630D8  and      r10, r10, r8
0x817630DC  cmplw    cr6, r10, r11
0x817630E0  bne      cr6, 0x817630ec
0x817630E4  rlwinm.  r11, r26, 0, 0x16, 0x16
0x817630E8  beq      0x81763240
0x817630EC  lwz      r11, 4(r31)
0x817630F0  li       r8, 1
0x817630F4  cmplw    cr6, r11, r30
0x817630F8  bne      cr6, 0x81763110
0x817630FC  lwz      r11, 8(r31)
0x81763100  li       r8, 2
0x81763104  cmplw    cr6, r11, r24
0x81763108  bne      cr6, 0x81763110
0x8176310C  li       r8, 3
0x81763110  clrlwi   r10, r9, 0x18
0x81763114  clrlwi   r11, r26, 0x18
0x81763118  cmplw    cr6, r10, r11
0x8176311C  bne      cr6, 0x81763124
0x81763120  addi     r8, r8, 1
0x81763124  lwz      r7, 0x1c(r31)
0x81763128  rlwinm.  r11, r7, 0, 0x1a, 0x1a
0x8176312C  beq      0x81763168
0x81763130  lwz      r11, 0x24(r31)
0x81763134  clrldi   r10, r8, 0x20
0x81763138  mr       r9, r11
0x8176313C  cmplw    cr6, r11, r18
0x81763140  mulld    r11, r11, r10
0x81763144  add      r21, r11, r21
0x81763148  bge      cr6, 0x81763150
0x8176314C  slwi     r18, r9, 0
0x81763150  lwz      r11, 0x24(r31)
0x81763154  lwz      r10, 0x54(r1)
0x81763158  cmplw    cr6, r11, r10
0x8176315C  ble      cr6, 0x81763164
0x81763160  stw      r11, 0x54(r1)
0x81763164  add      r14, r8, r14
0x81763168  rlwinm.  r11, r7, 0, 0x19, 0x19
0x8176316C  beq      0x817631a8
0x81763170  lwz      r11, 0x28(r31)
0x81763174  clrldi   r10, r8, 0x20
0x81763178  mr       r9, r11
0x8176317C  cmplw    cr6, r11, r19
0x81763180  mulld    r11, r11, r10
0x81763184  add      r22, r11, r22
0x81763188  bge      cr6, 0x81763190
0x8176318C  slwi     r19, r9, 0
0x81763190  lwz      r11, 0x28(r31)
0x81763194  lwz      r10, 0x58(r1)
0x81763198  cmplw    cr6, r11, r10
0x8176319C  ble      cr6, 0x817631a4
0x817631A0  stw      r11, 0x58(r1)
0x817631A4  add      r15, r8, r15
0x817631A8  rlwinm.  r11, r7, 0, 0x18, 0x18
0x817631AC  beq      0x817631e8
0x817631B0  lwz      r11, 0x2c(r31)
0x817631B4  clrldi   r10, r8, 0x20
0x817631B8  mr       r9, r11
0x817631BC  cmplw    cr6, r11, r20
0x817631C0  mulld    r11, r11, r10
0x817631C4  add      r23, r11, r23
0x817631C8  bge      cr6, 0x817631d0
0x817631CC  slwi     r20, r9, 0
0x817631D0  lwz      r11, 0x2c(r31)
0x817631D4  lwz      r10, 0x5c(r1)
0x817631D8  cmplw    cr6, r11, r10
0x817631DC  ble      cr6, 0x817631e4
0x817631E0  stw      r11, 0x5c(r1)
0x817631E4  add      r16, r8, r16
0x817631E8  rlwinm   r11, r7, 0, 0x16, 0x17
0x817631EC  cmplwi   cr6, r11, 0x300
0x817631F0  bne      cr6, 0x81763224
0x817631F4  lwz      r9, 0x30(r31)
0x817631F8  clrldi   r11, r8, 0x20
0x817631FC  lwz      r10, 0x34(r31)
0x81763200  mr       r6, r9
0x81763204  cmplw    cr6, r10, r9
0x81763208  mulld    r9, r9, r11
0x8176320C  add      r25, r9, r25
0x81763210  clrldi   r10, r10, 0x20
0x81763214  ble      cr6, 0x8176321c
0x81763218  slwi     r10, r6, 0
0x8176321C  mulld    r11, r10, r11
0x81763220  add      r28, r11, r28
0x81763224  rlwinm   r11, r7, 0, 0x14, 0x15
0x81763228  cmplwi   cr6, r11, 0xc00
0x8176322C  bne      cr6, 0x81763240
0x81763230  lwz      r11, 0x38(r31)
0x81763234  clrldi   r10, r8, 0x20
0x81763238  mulld    r11, r11, r10
0x8176323C  add      r17, r11, r17
0x81763240  lwz      r11, 0x125c(r29)
0x81763244  addi     r31, r31, 0x64
0x81763248  cmplw    cr6, r31, r11
0x8176324C  blt      cr6, 0x8176305c
0x81763250  lwz      r11, 0x134(r1)
0x81763254  addi     r11, r11, -1
0x81763258  cmplwi   cr6, r11, 0xa
0x8176325C  bgt      cr6, 0x8176336c
0x81763260  lis      r12, -0x7ea0
0x81763264  addi     r12, r12, 0x250
0x81763268  lbzx     r0, r12, r11
0x8176326C  lis      r12, -0x7e8a
0x81763270  nop      
0x81763274  addi     r12, r12, 0x3288
0x81763278  nop      
0x8176327C  add      r12, r12, r0
0x81763280  mtctr    r12
0x81763284  bctr     
0x81763288  cmplwi   cr6, r14, 0
0x8176328C  beq      cr6, 0x817632a8
0x81763290  clrldi   r10, r14, 0x20
0x81763294  tdi      6, r10, 0
0x81763298  divdu    r10, r21, r10
0x8176329C  li       r11, 0
0x817632A0  slwi     r27, r10, 0
0x817632A4  b        0x81763370
0x817632A8  li       r11, 0x2afc
0x817632AC  b        0x81763370
0x817632B0  cmplwi   cr6, r14, 0
0x817632B4  beq      cr6, 0x817632a8
0x817632B8  mr       r27, r18
0x817632BC  li       r11, 0
0x817632C0  b        0x81763370
0x817632C4  cmplwi   cr6, r14, 0
0x817632C8  beq      cr6, 0x817632a8
0x817632CC  lwz      r27, 0x54(r1)
0x817632D0  b        0x817632bc
0x817632D4  cmplwi   cr6, r15, 0
0x817632D8  beq      cr6, 0x817632a8
0x817632DC  clrldi   r10, r15, 0x20
0x817632E0  tdi      6, r10, 0
0x817632E4  divdu    r10, r22, r10
0x817632E8  b        0x8176329c
0x817632EC  cmplwi   cr6, r15, 0
0x817632F0  beq      cr6, 0x817632a8
0x817632F4  mr       r27, r19
0x817632F8  b        0x817632bc
0x817632FC  cmplwi   cr6, r15, 0
0x81763300  beq      cr6, 0x817632a8
0x81763304  lwz      r27, 0x58(r1)
0x81763308  b        0x817632bc
0x8176330C  cmplwi   cr6, r16, 0
0x81763310  beq      cr6, 0x817632a8
0x81763314  clrldi   r10, r16, 0x20
0x81763318  tdi      6, r10, 0
0x8176331C  divdu    r10, r23, r10
0x81763320  b        0x8176329c
0x81763324  cmplwi   cr6, r16, 0
0x81763328  beq      cr6, 0x817632a8
0x8176332C  mr       r27, r20
0x81763330  b        0x817632bc
0x81763334  cmplwi   cr6, r16, 0
0x81763338  beq      cr6, 0x817632a8
0x8176333C  lwz      r27, 0x5c(r1)
0x81763340  b        0x817632bc
0x81763344  cmpldi   cr6, r25, 0
0x81763348  ble      cr6, 0x817632a8
0x8176334C  mulli    r11, r28, 0x2710
0x81763350  divdu    r10, r11, r25
0x81763354  tdi      6, r25, 0
0x81763358  b        0x8176329c
0x8176335C  cmpldi   cr6, r17, 0
0x81763360  ble      cr6, 0x817632a8
0x81763364  slwi     r27, r28, 0
0x81763368  b        0x817632bc
0x8176336C  li       r11, 0x2726
0x81763370  lwz      r10, 0x14c(r1)
0x81763374  mr       r31, r11
0x81763378  lwz      r24, 0x68(r1)
0x8176337C  stw      r27, 0(r10)
0x81763380  b        0x81762fc0
~~~

### 0x81763388 (size 136)
- 0x817633CC computes 0x81AC7C00

~~~asm
0x81763388  mflr     r12
0x8176338C  bl       0x8172d3c4
0x81763390  stwu     r1, -0x80(r1)
0x81763394  mr       r27, r3
0x81763398  lwz      r31, 0x100(r13)
0x8176339C  li       r3, 2
0x817633A0  bl       0x81a735a4
0x817633A4  lis      r28, -0x7e54
0x817633A8  lis      r30, -0x7e54
0x817633AC  mr       r29, r3
0x817633B0  lwz      r11, 0x7c1c(r28)
0x817633B4  cmplwi   cr6, r11, 0
0x817633B8  beq      cr6, 0x817633e4
0x817633BC  lwz      r11, 0x7c20(r30)
0x817633C0  cmplw    cr6, r31, r11
0x817633C4  bne      cr6, 0x817633e4
0x817633C8  lis      r11, -0x7e54
0x817633CC  addi     r11, r11, 0x7c00
0x817633D0  cmplw    cr6, r11, r27
0x817633D4  beq      cr6, 0x817633f8
0x817633D8  li       r3, 0
0x817633DC  bl       0x81a72804
0x817633E0  b        0x817633f8
0x817633E4  mr       r3, r27
0x817633E8  bl       0x81a72b34
0x817633EC  lis      r11, -0x7e54
0x817633F0  stw      r31, 0x7c20(r30)
0x817633F4  stb      r29, 0x7c18(r11)
0x817633F8  lwz      r11, 0x7c1c(r28)
0x817633FC  mr       r3, r29
0x81763400  addi     r11, r11, 1
0x81763404  stw      r11, 0x7c1c(r28)
0x81763408  addi     r1, r1, 0x80
0x8176340C  b        0x8172d414
~~~

### 0x81763410 (size 120)
- 0x81763424 computes 0x81AC7C00

~~~asm
0x81763410  mflr     r12
0x81763414  bl       0x8172d3cc
0x81763418  stwu     r1, -0x70(r1)
0x8176341C  lis      r11, -0x7e54
0x81763420  mr       r30, r3
0x81763424  addi     r11, r11, 0x7c00
0x81763428  mr       r29, r4
0x8176342C  cmplw    cr6, r11, r3
0x81763430  beq      cr6, 0x8176343c
0x81763434  li       r3, 0
0x81763438  bl       0x81a72804
0x8176343C  lis      r31, -0x7e54
0x81763440  lwz      r11, 0x7c1c(r31)
0x81763444  cmplwi   cr6, r11, 0
0x81763448  bne      cr6, 0x81763454
0x8176344C  li       r3, 0
0x81763450  bl       0x81a72804
0x81763454  lwz      r11, 0x7c1c(r31)
0x81763458  addi     r11, r11, -1
0x8176345C  stw      r11, 0x7c1c(r31)
0x81763460  lwz      r11, 0x7c1c(r31)
0x81763464  cmplwi   cr6, r11, 0
0x81763468  bne      cr6, 0x81763480
0x8176346C  lis      r10, -0x7e54
0x81763470  mr       r4, r29
0x81763474  mr       r3, r30
0x81763478  stw      r11, 0x7c20(r10)
0x8176347C  bl       0x81a72b44
0x81763480  addi     r1, r1, 0x70
0x81763484  b        0x8172d41c
~~~

### 0x81763990 (size 156)
- 0x817639A4 computes 0x81AC7C00

~~~asm
0x81763990  mflr     r12
0x81763994  bl       0x8172d3c0
0x81763998  stwu     r1, -0x90(r1)
0x8176399C  lis      r11, -0x7e54
0x817639A0  mr       r29, r3
0x817639A4  addi     r27, r11, 0x7c00
0x817639A8  mr       r30, r5
0x817639AC  mr       r3, r27
0x817639B0  mr       r28, r6
0x817639B4  li       r31, 0
0x817639B8  bl       0x81763388
0x817639BC  rlwinm.  r11, r28, 0, 0x1d, 0x1d
0x817639C0  mr       r26, r3
0x817639C4  beq      0x817639dc
0x817639C8  mr       r4, r30
0x817639CC  mr       r3, r29
0x817639D0  bl       0x81744a18
0x817639D4  li       r30, 0
0x817639D8  b        0x817639f0
0x817639DC  rlwinm.  r11, r28, 0, 0x1e, 0x1e
0x817639E0  beq      0x817639fc
0x817639E4  mr       r4, r30
0x817639E8  mr       r3, r29
0x817639EC  bl       0x81744ab8
0x817639F0  mr       r31, r3
0x817639F4  cmpwi    cr6, r3, 0
0x817639F8  bne      cr6, 0x81763a14
0x817639FC  clrlwi.  r11, r28, 0x1f
0x81763A00  beq      0x81763a14
0x81763A04  mr       r4, r30
0x81763A08  mr       r3, r29
0x81763A0C  bl       0x81746c80
0x81763A10  mr       r31, r3
0x81763A14  mr       r3, r27
0x81763A18  mr       r4, r26
0x81763A1C  bl       0x81763410
0x81763A20  mr       r3, r31
0x81763A24  addi     r1, r1, 0x90
0x81763A28  b        0x8172d410
~~~

### 0x81764648 (size 300)
- 0x81764680 computes 0x81AC7C00

~~~asm
0x81764648  mflr     r12
0x8176464C  bl       0x8172d3bc
0x81764650  stwu     r1, -0x90(r1)
0x81764654  lbz      r11, 0xa8(r4)
0x81764658  mr       r27, r3
0x8176465C  mr       r29, r4
0x81764660  mr       r31, r5
0x81764664  cmplwi   cr6, r11, 1
0x81764668  ble      cr6, 0x8176467c
0x8176466C  lis      r3, -0x7ff9
0x81764670  ori      r3, r3, 0x2748
0x81764674  addi     r1, r1, 0x90
0x81764678  b        0x8172d40c
0x8176467C  lis      r11, -0x7e54
0x81764680  addi     r26, r11, 0x7c00
0x81764684  mr       r3, r26
0x81764688  bl       0x81763388
0x8176468C  lwz      r11, 0x58(r29)
0x81764690  mr       r25, r3
0x81764694  cmpwi    cr6, r11, 0
0x81764698  bge      cr6, 0x817646b4
0x8176469C  mr       r31, r11
0x817646A0  mr       r3, r26
0x817646A4  mr       r4, r25
0x817646A8  bl       0x81763410
0x817646AC  mr       r3, r31
0x817646B0  b        0x81764674
0x817646B4  lwz      r4, 8(r29)
0x817646B8  cmpwi    cr6, r31, 1
0x817646BC  addi     r11, r4, 0x6d
0x817646C0  slwi     r11, r11, 6
0x817646C4  add      r30, r11, r27
0x817646C8  bge      cr6, 0x817646d4
0x817646CC  li       r31, 1
0x817646D0  b        0x817646e4
0x817646D4  lbz      r11, 0x34(r30)
0x817646D8  cmpw     cr6, r31, r11
0x817646DC  ble      cr6, 0x817646e4
0x817646E0  mr       r31, r11
0x817646E4  lbz      r11, 0xaa(r29)
0x817646E8  cmplw    cr6, r31, r11
0x817646EC  bgt      cr6, 0x81764714
0x817646F0  lwz      r10, 0x10(r30)
0x817646F4  mr       r5, r31
0x817646F8  mr       r4, r29
0x817646FC  subf     r11, r11, r10
0x81764700  mr       r3, r27
0x81764704  add      r11, r11, r31
0x81764708  stw      r11, 0x10(r30)
0x8176470C  bl       0x81764598
0x81764710  b        0x81764754
0x81764714  lwz      r9, 0x10(r30)
0x81764718  lwz      r10, 0x14(r30)
0x8176471C  subf     r11, r11, r9
0x81764720  add      r28, r11, r31
0x81764724  cmplw    cr6, r28, r10
0x81764728  ble      cr6, 0x81764750
0x8176472C  subf     r6, r10, r28
0x81764730  li       r5, 1
0x81764734  mr       r3, r27
0x81764738  bl       0x81742ce8
0x8176473C  cmpwi    r3, 0
0x81764740  bne      0x81764750
0x81764744  lis      r31, -0x7ff9
0x81764748  ori      r31, r31, 0x2747
0x8176474C  b        0x817646a0
0x81764750  stw      r28, 0x10(r30)
0x81764754  li       r10, 1
0x81764758  stb      r31, 0xaa(r29)
0x8176475C  li       r31, 0
0x81764760  stb      r10, 0xa8(r29)
0x81764764  lwz      r11, 0x1c94(r27)
0x81764768  addi     r11, r11, 1
0x8176476C  stw      r11, 0x1c94(r27)
0x81764770  b        0x817646a0
~~~

### 0x81765760 (size 264)
- 0x81765774 computes 0x81AC7C00

~~~asm
0x81765760  mflr     r12
0x81765764  bl       0x8172d3bc
0x81765768  stwu     r1, -0x90(r1)
0x8176576C  lis      r11, -0x7e54
0x81765770  mr       r29, r3
0x81765774  addi     r26, r11, 0x7c00
0x81765778  mr       r31, r4
0x8176577C  mr       r3, r26
0x81765780  mr       r30, r5
0x81765784  mr       r27, r6
0x81765788  bl       0x81763388
0x8176578C  lwz      r9, 0x18(r30)
0x81765790  mr       r25, r3
0x81765794  lhz      r11, 0x70(r31)
0x81765798  lwz      r10, 0x6c(r31)
0x8176579C  cmplwi   cr6, r9, 0
0x817657A0  beq      cr6, 0x817657b4
0x817657A4  slwi     r9, r9, 0
0x817657A8  stw      r10, 4(r9)
0x817657AC  lwz      r10, 0x18(r30)
0x817657B0  sth      r11, 2(r10)
0x817657B4  lwz      r11, 0xc(r30)
0x817657B8  li       r28, 0
0x817657BC  stw      r28, 0(r11)
0x817657C0  lwz      r11, 0x44(r31)
0x817657C4  cmplwi   cr6, r11, 0
0x817657C8  beq      cr6, 0x81765820
0x817657CC  mr       r5, r30
0x817657D0  lwz      r30, 0xc(r30)
0x817657D4  mr       r4, r31
0x817657D8  mr       r3, r29
0x817657DC  bl       0x81764778
0x817657E0  lwz      r11, 0(r30)
0x817657E4  li       r5, 0
0x817657E8  add      r11, r3, r11
0x817657EC  mr       r4, r31
0x817657F0  stw      r11, 0(r30)
0x817657F4  mr       r3, r29
0x817657F8  lwz      r6, 0xf8(r31)
0x817657FC  bl       0x81763e88
0x81765800  lwz      r11, 0x100(r31)
0x81765804  cmplw    cr6, r6, r11
0x81765808  bge      cr6, 0x81765850
0x8176580C  lwz      r10, 0xf8(r31)
0x81765810  cmplw    cr6, r10, r11
0x81765814  blt      cr6, 0x81765850
0x81765818  bl       0x81765600
0x8176581C  b        0x81765850
0x81765820  lbz      r11, 0xa8(r31)
0x81765824  cmplwi   cr6, r11, 7
0x81765828  bge      cr6, 0x81765850
0x8176582C  lwz      r28, 0x58(r31)
0x81765830  cmpwi    cr6, r28, 0
0x81765834  blt      cr6, 0x81765850
0x81765838  mr       r6, r27
0x8176583C  mr       r5, r30
0x81765840  mr       r4, r31
0x81765844  mr       r3, r29
0x81765848  bl       0x81743eb0
0x8176584C  mr       r28, r3
0x81765850  mr       r3, r26
0x81765854  mr       r4, r25
0x81765858  bl       0x81763410
0x8176585C  mr       r3, r28
0x81765860  addi     r1, r1, 0x90
0x81765864  b        0x8172d40c
~~~

### 0x81765DE0 (size 464)
- 0x81765DF4 computes 0x81AC7C00

~~~asm
0x81765DE0  mflr     r12
0x81765DE4  bl       0x8172d3b8
0x81765DE8  stwu     r1, -0xa0(r1)
0x81765DEC  lis      r11, -0x7e54
0x81765DF0  mr       r29, r3
0x81765DF4  addi     r26, r11, 0x7c00
0x81765DF8  mr       r31, r4
0x81765DFC  mr       r3, r26
0x81765E00  mr       r27, r5
0x81765E04  mr       r28, r6
0x81765E08  li       r30, 0
0x81765E0C  bl       0x81763388
0x81765E10  rlwinm.  r11, r27, 0, 0x11, 0x11
0x81765E14  li       r24, -1
0x81765E18  mr       r25, r3
0x81765E1C  beq      0x81765edc
0x81765E20  lwz      r11, 0x2c(r31)
0x81765E24  rlwinm.  r11, r11, 0, 0x11, 0x11
0x81765E28  bne      0x81765edc
0x81765E2C  li       r5, 0x4000
0x81765E30  mr       r4, r24
0x81765E34  mr       r3, r31
0x81765E38  bl       0x81742c30
0x81765E3C  lwz      r11, 0x44(r31)
0x81765E40  cmplwi   cr6, r11, 0
0x81765E44  beq      cr6, 0x81765eb8
0x81765E48  lwz      r11, 0xe0(r31)
0x81765E4C  lwz      r10, 0xdc(r31)
0x81765E50  lbz      r9, 0xa8(r31)
0x81765E54  add      r8, r11, r10
0x81765E58  cmplwi   cr6, r9, 4
0x81765E5C  blt      cr6, 0x81765e6c
0x81765E60  lwz      r11, 0xd0(r31)
0x81765E64  subf.    r11, r8, r11
0x81765E68  bgt      0x81765e70
0x81765E6C  lwz      r8, 0xd0(r31)
0x81765E70  li       r10, 0x10
0x81765E74  lwz      r9, 0xf4(r31)
0x81765E78  mr       r4, r31
0x81765E7C  lhz      r7, 0x70(r31)
0x81765E80  mr       r3, r29
0x81765E84  lhz      r6, 0x72(r31)
0x81765E88  lwz      r5, 0x6c(r31)
0x81765E8C  bl       0x81764ff0
0x81765E90  lis      r11, -0x7ff9
0x81765E94  addic    r10, r28, -1
0x81765E98  ori      r5, r11, 0x2746
0x81765E9C  subfe    r11, r10, r10
0x81765EA0  mr       r4, r31
0x81765EA4  mr       r3, r29
0x81765EA8  and      r30, r11, r5
0x81765EAC  bl       0x81764db8
0x81765EB0  mr       r31, r3
0x81765EB4  b        0x81765edc
0x81765EB8  lwz      r5, 0x38(r31)
0x81765EBC  cmplwi   cr6, r5, 0
0x81765EC0  beq      cr6, 0x81765edc
0x81765EC4  lis      r6, -0x7ff9
0x81765EC8  li       r7, 0
0x81765ECC  ori      r6, r6, 0x274a
0x81765ED0  mr       r4, r31
0x81765ED4  mr       r3, r29
0x81765ED8  bl       0x81744318
0x81765EDC  rlwinm.  r11, r27, 0, 0x12, 0x12
0x81765EE0  beq      0x81765f84
0x81765EE4  lwz      r11, 0x2c(r31)
0x81765EE8  rlwinm.  r11, r11, 0, 0x12, 0x12
0x81765EEC  bne      0x81765f84
0x81765EF0  lwz      r5, 0x48(r31)
0x81765EF4  cmplwi   cr6, r5, 0
0x81765EF8  beq      cr6, 0x81765f14
0x81765EFC  lis      r6, -0x7ff9
0x81765F00  li       r7, 0
0x81765F04  ori      r6, r6, 0x274a
0x81765F08  mr       r4, r31
0x81765F0C  mr       r3, r29
0x81765F10  bl       0x81744318
0x81765F14  lbz      r11, 0xa8(r31)
0x81765F18  cmplwi   cr6, r11, 3
0x81765F1C  blt      cr6, 0x81765f7c
0x81765F20  cmplwi   cr6, r11, 4
0x81765F24  ble      cr6, 0x81765f4c
0x81765F28  cmplwi   cr6, r11, 9
0x81765F2C  bne      cr6, 0x81765f7c
0x81765F30  mr       r4, r31
0x81765F34  mr       r3, r29
0x81765F38  bl       0x81765c20
0x81765F3C  or.      r30, r3, r3
0x81765F40  blt      0x81765f84
0x81765F44  li       r11, 0xa
0x81765F48  b        0x81765f64
0x81765F4C  mr       r4, r31
0x81765F50  mr       r3, r29
0x81765F54  bl       0x81765c20
0x81765F58  or.      r30, r3, r3
0x81765F5C  blt      0x81765f84
0x81765F60  li       r11, 5
0x81765F64  stb      r11, 0xa8(r31)
0x81765F68  li       r5, 0x2000
0x81765F6C  mr       r4, r24
0x81765F70  mr       r3, r31
0x81765F74  bl       0x81742c30
0x81765F78  b        0x81765f84
0x81765F7C  lis      r30, -0x7ff9
0x81765F80  ori      r30, r30, 0x2749
0x81765F84  lis      r4, -3
0x81765F88  li       r5, 0
0x81765F8C  ori      r4, r4, 0xffff
0x81765F90  mr       r3, r31
0x81765F94  bl       0x81742c30
0x81765F98  mr       r3, r26
0x81765F9C  mr       r4, r25
0x81765FA0  bl       0x81763410
0x81765FA4  mr       r3, r30
0x81765FA8  addi     r1, r1, 0xa0
0x81765FAC  b        0x8172d408
~~~

### 0x81765FB0 (size 940)
- 0x81765FCC computes 0x81AC7C00

~~~asm
0x81765FB0  mflr     r12
0x81765FB4  bl       0x8172d390
0x81765FB8  stwu     r1, -0x100(r1)
0x81765FBC  lis      r11, -0x7e54
0x81765FC0  lwz      r15, 8(r5)
0x81765FC4  mr       r20, r3
0x81765FC8  lwz      r18, 0xec(r4)
0x81765FCC  addi     r19, r11, 0x7c00
0x81765FD0  lwz      r21, 0x10(r5)
0x81765FD4  mr       r31, r4
0x81765FD8  mr       r3, r19
0x81765FDC  mr       r17, r5
0x81765FE0  mr       r14, r6
0x81765FE4  li       r29, 0
0x81765FE8  li       r16, 0
0x81765FEC  li       r24, 0
0x81765FF0  li       r23, 0
0x81765FF4  bl       0x81763388
0x81765FF8  lwz      r11, 0x80(r31)
0x81765FFC  lwz      r10, 0x54(r31)
0x81766000  clrlwi   r11, r11, 8
0x81766004  stb      r3, 0x60(r1)
0x81766008  subf     r11, r10, r11
0x8176600C  cmplw    cr6, r11, r18
0x81766010  bgt      cr6, 0x81766018
0x81766014  mr       r11, r18
0x81766018  cmplw    cr6, r21, r11
0x8176601C  ble      cr6, 0x8176602c
0x81766020  mr       r21, r18
0x81766024  stw      r18, 0x10(r17)
0x81766028  b        0x817660f8
0x8176602C  lwz      r11, 8(r31)
0x81766030  slwi     r11, r11, 7
0x81766034  add      r11, r11, r20
0x81766038  lhz      r11, 0x772(r11)
0x8176603C  rlwinm.  r11, r11, 0, 0x1b, 0x1b
0x81766040  beq      0x817660f8
0x81766044  lwz      r11, 0x50(r31)
0x81766048  addi     r10, r31, 0x4c
0x8176604C  subf     r10, r11, r10
0x81766050  addi     r11, r11, -0x18
0x81766054  subfic   r10, r10, 0
0x81766058  subfe    r10, r10, r10
0x8176605C  and.     r23, r10, r11
0x81766060  beq      0x817660f8
0x81766064  lwz      r24, 0x24(r23)
0x81766068  cmplwi   cr6, r24, 0
0x8176606C  beq      cr6, 0x817660f8
0x81766070  subf     r11, r21, r18
0x81766074  cmplw    cr6, r24, r11
0x81766078  bgt      cr6, 0x817660f4
0x8176607C  lhz      r11, 0x34(r23)
0x81766080  cmplwi   r11, 0
0x81766084  beq      0x817660e4
0x81766088  cmplwi   cr6, r11, 1
0x8176608C  bne      cr6, 0x817660e0
0x81766090  mr       r4, r23
0x81766094  addi     r3, r20, 0xd8
0x81766098  bl       0x817482e0
0x8176609C  cmpwi    r3, 0
0x817660A0  beq      0x817660e0
0x817660A4  lwz      r11, 0x28(r23)
0x817660A8  lwz      r10, 8(r23)
0x817660AC  addi     r11, r11, -1
0x817660B0  clrlwi   r10, r10, 0x1d
0x817660B4  stw      r11, 0x28(r23)
0x817660B8  cmplwi   cr6, r10, 4
0x817660BC  blt      cr6, 0x817660d4
0x817660C0  mr       r5, r23
0x817660C4  lwz      r6, 0x6c(r31)
0x817660C8  mr       r3, r20
0x817660CC  lwz      r4, 8(r31)
0x817660D0  bl       0x8174dff8
0x817660D4  lwz      r11, 0x2c(r23)
0x817660D8  stw      r11, 0xd0(r31)
0x817660DC  b        0x817660e4
0x817660E0  li       r24, 0
0x817660E4  mr       r3, r23
0x817660E8  bl       0x81748d80
0x817660EC  mr       r16, r3
0x817660F0  b        0x817660f8
0x817660F4  li       r24, 0
0x817660F8  lwz      r22, 4(r15)
0x817660FC  lwz      r25, 0(r15)
0x81766100  b        0x817662d8
0x81766104  cmplw    cr6, r18, r21
0x81766108  mr       r10, r18
0x8176610C  blt      cr6, 0x81766114
0x81766110  mr       r10, r21
0x81766114  lwz      r11, 8(r31)
0x81766118  add      r27, r10, r24
0x8176611C  cmpwi    cr6, r11, 2
0x81766120  beq      cr6, 0x81766158
0x81766124  cmpwi    cr6, r11, 3
0x81766128  beq      cr6, 0x8176614c
0x8176612C  cmpwi    cr6, r11, 4
0x81766130  beq      cr6, 0x81766140
0x81766134  lis      r11, -0x7e8a
0x81766138  addi     r11, r11, 0x4d38
0x8176613C  b        0x81766160
0x81766140  lis      r11, -0x7e8a
0x81766144  addi     r11, r11, 0x4d98
0x81766148  b        0x81766160
0x8176614C  lis      r11, -0x7e8a
0x81766150  addi     r11, r11, 0x4d78
0x81766154  b        0x81766160
0x81766158  lis      r11, -0x7e8a
0x8176615C  addi     r11, r11, 0x4d58
0x81766160  li       r10, 0x3c
0x81766164  lhz      r7, 0x70(r31)
0x81766168  mr       r9, r27
0x8176616C  lhz      r6, 0x72(r31)
0x81766170  mr       r8, r14
0x81766174  lwz      r5, 0x6c(r31)
0x81766178  mr       r4, r31
0x8176617C  stw      r11, 0x5c(r1)
0x81766180  mr       r3, r20
0x81766184  stw      r20, 0x54(r1)
0x81766188  bl       0x817648b0
0x8176618C  or.      r26, r3, r3
0x81766190  beq      0x817662e4
0x81766194  mr       r3, r26
0x81766198  mr       r30, r27
0x8176619C  bl       0x81748d80
0x817661A0  mr       r29, r3
0x817661A4  cmplwi   cr6, r24, 0
0x817661A8  beq      cr6, 0x81766210
0x817661AC  mr       r5, r24
0x817661B0  mr       r4, r16
0x817661B4  bl       0x8172d590
0x817661B8  lwz      r11, 0xb0(r31)
0x817661BC  add      r29, r29, r24
0x817661C0  subf     r30, r24, r27
0x817661C4  li       r24, 0
0x817661C8  cmplw    cr6, r11, r23
0x817661CC  bne      cr6, 0x817661d4
0x817661D0  stw      r24, 0xb0(r31)
0x817661D4  lwz      r11, 0x24(r23)
0x817661D8  mr       r4, r23
0x817661DC  lwz      r10, 0x54(r31)
0x817661E0  subf     r11, r11, r10
0x817661E4  stw      r11, 0x54(r31)
0x817661E8  lwz      r11, 0x18(r23)
0x817661EC  lwz      r10, 0x1c(r23)
0x817661F0  stw      r11, 0(r10)
0x817661F4  stw      r10, 4(r11)
0x817661F8  lwz      r11, 0x2c(r23)
0x817661FC  stw      r11, 0xd4(r31)
0x81766200  lwz      r3, 0x10(r23)
0x81766204  lwz      r11, 0x14(r23)
0x81766208  mtctr    r11
0x8176620C  bctrl    
0x81766210  subf     r21, r30, r21
0x81766214  cmplw    cr6, r27, r25
0x81766218  bgt      cr6, 0x81766238
0x8176621C  mr       r5, r30
0x81766220  mr       r4, r22
0x81766224  mr       r3, r29
0x81766228  bl       0x8172d590
0x8176622C  add      r22, r30, r22
0x81766230  subf     r25, r30, r25
0x81766234  b        0x8176628c
0x81766238  cmplwi   cr6, r30, 0
0x8176623C  beq      cr6, 0x8176628c
0x81766240  b        0x81766250
0x81766244  addi     r15, r15, 8
0x81766248  lwz      r25, 0(r15)
0x8176624C  lwz      r22, 4(r15)
0x81766250  cmplwi   cr6, r25, 0
0x81766254  beq      cr6, 0x81766244
0x81766258  cmplw    cr6, r30, r25
0x8176625C  mr       r28, r30
0x81766260  blt      cr6, 0x81766268
0x81766264  mr       r28, r25
0x81766268  mr       r5, r28
0x8176626C  mr       r4, r22
0x81766270  mr       r3, r29
0x81766274  bl       0x8172d590
0x81766278  subf.    r30, r28, r30
0x8176627C  add      r29, r29, r28
0x81766280  add      r22, r22, r28
0x81766284  subf     r25, r28, r25
0x81766288  bne      0x81766250
0x8176628C  mr       r3, r19
0x81766290  bl       0x81763388
0x81766294  lwz      r29, 0x58(r31)
0x81766298  mr       r30, r3
0x8176629C  cmpwi    cr6, r29, 0
0x817662A0  blt      cr6, 0x81766310
0x817662A4  subfic   r11, r21, 0
0x817662A8  li       r8, 0
0x817662AC  subfe    r11, r11, r11
0x817662B0  mr       r7, r27
0x817662B4  rlwinm   r11, r11, 0, 0, 0x1c
0x817662B8  mr       r5, r26
0x817662BC  addi     r6, r11, 0x18
0x817662C0  mr       r4, r31
0x817662C4  mr       r3, r20
0x817662C8  bl       0x81765868
0x817662CC  mr       r3, r19
0x817662D0  mr       r4, r30
0x817662D4  bl       0x81763410
0x817662D8  cmplwi   cr6, r21, 0
0x817662DC  bne      cr6, 0x81766104
0x817662E0  b        0x81766334
0x817662E4  lwz      r11, 0x10(r17)
0x817662E8  subf.    r11, r21, r11
0x817662EC  stw      r11, 0x10(r17)
0x817662F0  bne      0x817662fc
0x817662F4  lis      r29, -0x7ff9
0x817662F8  ori      r29, r29, 0x2747
0x817662FC  cmplwi   cr6, r24, 0
0x81766300  beq      cr6, 0x81766334
0x81766304  li       r11, 0
0x81766308  sth      r11, 0x34(r23)
0x8176630C  b        0x81766334
0x81766310  lwz      r11, 8(r31)
0x81766314  mr       r4, r26
0x81766318  slwi     r11, r11, 7
0x8176631C  add      r11, r11, r20
0x81766320  addi     r3, r11, 0x728
0x81766324  bl       0x81748a00
0x81766328  mr       r3, r19
0x8176632C  mr       r4, r30
0x81766330  bl       0x81763410
0x81766334  lis      r5, 4
0x81766338  li       r4, -1
0x8176633C  mr       r3, r31
0x81766340  bl       0x81742c30
0x81766344  mr       r3, r19
0x81766348  lbz      r4, 0x60(r1)
0x8176634C  bl       0x81763410
0x81766350  mr       r3, r29
0x81766354  addi     r1, r1, 0x100
0x81766358  b        0x8172d3e0
~~~

### 0x81766D38 (size 1012)
- 0x81766DEC computes 0x81AC7C00

~~~asm
0x81766D38  mflr     r12
0x81766D3C  bl       0x8172d3b0
0x81766D40  stwu     r1, -0xc0(r1)
0x81766D44  mr       r30, r3
0x81766D48  stw      r5, 0xe4(r1)
0x81766D4C  mr       r31, r4
0x81766D50  mr       r26, r6
0x81766D54  mr       r22, r7
0x81766D58  clrlwi.  r27, r6, 0x10
0x81766D5C  beq      0x8176711c
0x81766D60  cmplwi   cr6, r5, 0
0x81766D64  beq      cr6, 0x8176711c
0x81766D68  cmpwi    cr6, r5, -1
0x81766D6C  beq      cr6, 0x8176711c
0x81766D70  rlwinm   r11, r5, 0, 0, 3
0x81766D74  lis      r10, -0x2000
0x81766D78  cmplw    cr6, r11, r10
0x81766D7C  beq      cr6, 0x8176711c
0x81766D80  rlwinm   r11, r5, 0, 0, 7
0x81766D84  lis      r10, 0x7f00
0x81766D88  cmplw    cr6, r11, r10
0x81766D8C  bne      cr6, 0x81766da0
0x81766D90  lis      r11, 0x7f00
0x81766D94  ori      r11, r11, 1
0x81766D98  cmplw    cr6, r5, r11
0x81766D9C  bne      cr6, 0x8176711c
0x81766DA0  lbz      r11, 0xa8(r31)
0x81766DA4  cmplwi   cr6, r11, 1
0x81766DA8  bne      cr6, 0x81766db8
0x81766DAC  lis      r3, -0x7ff9
0x81766DB0  ori      r3, r3, 0x2726
0x81766DB4  b        0x81767124
0x81766DB8  lwz      r11, 0x2c(r31)
0x81766DBC  li       r25, 0
0x81766DC0  rlwinm.  r11, r11, 0, 0x10, 0x10
0x81766DC4  bne      0x81766de8
0x81766DC8  addi     r11, r1, 0x50
0x81766DCC  sth      r25, 0x50(r1)
0x81766DD0  mr       r4, r31
0x81766DD4  mr       r3, r30
0x81766DD8  lhz      r5, 0(r11)
0x81766DDC  bl       0x817437b0
0x81766DE0  cmpwi    r3, 0
0x81766DE4  blt      0x81767124
0x81766DE8  lis      r11, -0x7e54
0x81766DEC  addi     r24, r11, 0x7c00
0x81766DF0  mr       r3, r24
0x81766DF4  bl       0x81763388
0x81766DF8  mr       r23, r3
0x81766DFC  addi     r3, r1, 0xe4
0x81766E00  lwz      r5, 0xc8(r30)
0x81766E04  lwz      r4, 0xc4(r30)
0x81766E08  bl       0x81749910
0x81766E0C  cmpwi    r3, 0
0x81766E10  beq      0x81766e30
0x81766E14  lis      r31, -0x7ff9
0x81766E18  ori      r31, r31, 0x2741
0x81766E1C  mr       r4, r23
0x81766E20  mr       r3, r24
0x81766E24  bl       0x81763410
0x81766E28  mr       r3, r31
0x81766E2C  b        0x81767124
0x81766E30  lwz      r11, 0x2c(r31)
0x81766E34  rlwinm.  r11, r11, 0, 0xe, 0xe
0x81766E38  beq      0x81766ebc
0x81766E3C  lwz      r11, 0(r31)
0x81766E40  mr       r4, r30
0x81766E44  lwz      r10, 4(r31)
0x81766E48  mr       r3, r31
0x81766E4C  stw      r11, 0(r10)
0x81766E50  stw      r10, 4(r11)
0x81766E54  bl       0x81766c80
0x81766E58  lis      r4, -7
0x81766E5C  li       r5, 0
0x81766E60  ori      r4, r4, 0x9fff
0x81766E64  mr       r3, r31
0x81766E68  bl       0x81742c30
0x81766E6C  stw      r25, 0x58(r31)
0x81766E70  stw      r25, 0x6c(r31)
0x81766E74  addi     r11, r30, 0x1c84
0x81766E78  sth      r25, 0x70(r31)
0x81766E7C  lwz      r10, 0x1c88(r30)
0x81766E80  stw      r11, 0(r31)
0x81766E84  stw      r10, 4(r31)
0x81766E88  stw      r31, 0(r10)
0x81766E8C  stw      r31, 0x1c88(r30)
0x81766E90  lwz      r11, 0x1c94(r30)
0x81766E94  addi     r11, r11, 1
0x81766E98  stw      r11, 0x1c94(r30)
0x81766E9C  lbz      r11, 0xa8(r31)
0x81766EA0  cmplwi   cr6, r11, 1
0x81766EA4  ble      cr6, 0x81766ed0
0x81766EA8  cmpwi    cr6, r22, 0
0x81766EAC  bne      cr6, 0x81766ed0
0x81766EB0  lis      r31, -0x7ff9
0x81766EB4  ori      r31, r31, 0x2735
0x81766EB8  b        0x81766e1c
0x81766EBC  lwz      r11, 0x58(r31)
0x81766EC0  cmpwi    cr6, r11, 0
0x81766EC4  bge      cr6, 0x81766e9c
0x81766EC8  mr       r31, r11
0x81766ECC  b        0x81766e1c
0x81766ED0  lwz      r4, 0x1c84(r30)
0x81766ED4  addi     r28, r30, 0x1c84
0x81766ED8  cmplw    cr6, r4, r28
0x81766EDC  beq      cr6, 0x81766f7c
0x81766EE0  cmplwi   cr6, r4, 0
0x81766EE4  beq      cr6, 0x81766f7c
0x81766EE8  lwz      r9, 0xe4(r1)
0x81766EEC  cmplwi   cr6, r4, 0
0x81766EF0  beq      cr6, 0x81766efc
0x81766EF4  lwz      r11, 0(r4)
0x81766EF8  b        0x81766f00
0x81766EFC  lwz      r11, 0(r28)
0x81766F00  subf     r8, r11, r28
0x81766F04  lwz      r10, 0x2c(r4)
0x81766F08  subfic   r8, r8, 0
0x81766F0C  rlwinm.  r7, r10, 0, 0x14, 0x14
0x81766F10  subfe    r8, r8, r8
0x81766F14  and      r29, r8, r11
0x81766F18  beq      0x81766f60
0x81766F1C  lhz      r11, 0x72(r4)
0x81766F20  lhz      r8, 0x72(r31)
0x81766F24  cmplw    cr6, r11, r8
0x81766F28  bne      cr6, 0x81766f60
0x81766F2C  lwz      r11, 0x6c(r4)
0x81766F30  cmplw    cr6, r11, r9
0x81766F34  bne      cr6, 0x81766f60
0x81766F38  lhz      r11, 0x70(r4)
0x81766F3C  cmplw    cr6, r11, r27
0x81766F40  bne      cr6, 0x81766f60
0x81766F44  rlwinm.  r11, r10, 0, 3, 3
0x81766F48  beq      0x81766f70
0x81766F4C  li       r6, 0
0x81766F50  li       r5, 1
0x81766F54  mr       r3, r30
0x81766F58  bl       0x81746ac0
0x81766F5C  lwz      r9, 0xe4(r1)
0x81766F60  mr       r4, r29
0x81766F64  cmplwi   cr6, r29, 0
0x81766F68  bne      cr6, 0x81766eec
0x81766F6C  b        0x81766f80
0x81766F70  lis      r31, -0x7ff9
0x81766F74  ori      r31, r31, 0x2740
0x81766F78  b        0x81766e1c
0x81766F7C  lwz      r9, 0xe4(r1)
0x81766F80  stw      r9, 0x6c(r31)
0x81766F84  cmpwi    cr6, r22, 0
0x81766F88  sth      r26, 0x70(r31)
0x81766F8C  bne      cr6, 0x81766f98
0x81766F90  li       r11, 2
0x81766F94  stb      r11, 0xa8(r31)
0x81766F98  lwz      r11, 0xfc(r31)
0x81766F9C  cmplwi   cr6, r11, 0
0x81766FA0  bne      cr6, 0x81766fe8
0x81766FA4  cmplwi   cr6, r9, 0
0x81766FA8  beq      cr6, 0x81766fbc
0x81766FAC  rlwinm.  r11, r9, 0, 0, 7
0x81766FB0  bne      0x81766fbc
0x81766FB4  li       r11, 0x4f0
0x81766FB8  b        0x81766fe4
0x81766FBC  lwz      r11, 0xc8(r30)
0x81766FC0  cmplwi   cr6, r11, 0
0x81766FC4  beq      cr6, 0x81766fe0
0x81766FC8  lwz      r10, 0xc4(r30)
0x81766FCC  and      r9, r11, r9
0x81766FD0  and      r11, r11, r10
0x81766FD4  cmplw    cr6, r11, r9
0x81766FD8  li       r11, 0x5b4
0x81766FDC  beq      cr6, 0x81766fe4
0x81766FE0  li       r11, 0x52c
0x81766FE4  stw      r11, 0xfc(r31)
0x81766FE8  lwz      r11, 0x780(r30)
0x81766FEC  cmplwi   cr6, r11, 0
0x81766FF0  beq      cr6, 0x81767004
0x81766FF4  lwz      r10, 0xfc(r31)
0x81766FF8  cmplw    cr6, r10, r11
0x81766FFC  ble      cr6, 0x81767004
0x81767000  stw      r11, 0xfc(r31)
0x81767004  lwz      r10, 8(r31)
0x81767008  lwz      r7, 0x84(r31)
0x8176700C  addi     r10, r10, 0x6d
0x81767010  lwz      r8, 0x2c(r31)
0x81767014  lwz      r11, 0xfc(r31)
0x81767018  clrlwi   r9, r7, 8
0x8176701C  slwi     r10, r10, 6
0x81767020  rlwinm.  r6, r8, 0, 2, 2
0x81767024  add      r8, r10, r30
0x81767028  add      r10, r9, r11
0x8176702C  twi      6, r11, 0
0x81767030  addi     r10, r10, -1
0x81767034  divwu    r10, r10, r11
0x81767038  mullw    r11, r10, r11
0x8176703C  rlwimi   r11, r7, 0, 0, 7
0x81767040  stw      r11, 0x84(r31)
0x81767044  beq      0x8176705c
0x81767048  cmpwi    cr6, r22, 0
0x8176704C  bne      cr6, 0x8176705c
0x81767050  lbz      r10, 0xb4(r31)
0x81767054  ori      r10, r10, 0xa0
0x81767058  stb      r10, 0xb4(r31)
0x8176705C  lbz      r10, 0xb4(r31)
0x81767060  rlwinm.  r10, r10, 0, 0x1a, 0x1a
0x81767064  beq      0x817670b4
0x81767068  lbz      r10, 0x36(r8)
0x8176706C  clrlwi   r9, r11, 8
0x81767070  rotlwi   r11, r10, 0xa
0x81767074  cmplw    cr6, r9, r11
0x81767078  ble      cr6, 0x81767088
0x8176707C  lwz      r10, 0x84(r31)
0x81767080  rlwimi   r11, r10, 0, 0, 7
0x81767084  stw      r11, 0x84(r31)
0x81767088  lbz      r11, 0x85(r31)
0x8176708C  mr       r10, r25
0x81767090  cmplwi   r11, 0
0x81767094  beq      0x817670ac
0x81767098  clrlwi   r10, r10, 0x18
0x8176709C  rlwinm.  r11, r11, 0x1f, 1, 0x1f
0x817670A0  addi     r10, r10, 1
0x817670A4  clrlwi   r10, r10, 0x18
0x817670A8  bne      0x81767098
0x817670AC  stb      r10, 0xb5(r31)
0x817670B0  b        0x817670d0
0x817670B4  clrlwi   r11, r11, 8
0x817670B8  cmplwi   cr6, r11, 0xfc00
0x817670BC  ble      cr6, 0x817670d0
0x817670C0  lwz      r11, 0x84(r31)
0x817670C4  li       r10, 0x3f
0x817670C8  rlwimi   r11, r10, 0xa, 8, 0x1f
0x817670CC  stw      r11, 0x84(r31)
0x817670D0  mftb     r11, 0x10c
0x817670D4  std      r11, 0x58(r1)
0x817670D8  lwz      r10, 0x5c(r1)
0x817670DC  cmplwi   cr6, r10, 0
0x817670E0  bne      cr6, 0x817670e8
0x817670E4  mftb     r11, 0x10c
0x817670E8  lwz      r10, 0x84(r31)
0x817670EC  mr       r5, r22
0x817670F0  stw      r11, 0xc8(r31)
0x817670F4  mr       r4, r31
0x817670F8  clrlwi   r10, r10, 8
0x817670FC  mr       r3, r30
0x81767100  stw      r10, 0xf8(r31)
0x81767104  lwz      r11, 0x1c94(r30)
0x81767108  addi     r11, r11, 1
0x8176710C  stw      r11, 0x1c94(r30)
0x81767110  bl       0x81765a30
0x81767114  mr       r31, r3
0x81767118  b        0x81766e1c
0x8176711C  lis      r3, -0x7ff9
0x81767120  ori      r3, r3, 0x2741
0x81767124  addi     r1, r1, 0xc0
0x81767128  b        0x8172d400
~~~

### 0x81767948 (size 168)
- 0x8176795C computes 0x81AC7C00

~~~asm
0x81767948  mflr     r12
0x8176794C  bl       0x8172d3c4
0x81767950  stwu     r1, -0x80(r1)
0x81767954  lis      r11, -0x7e54
0x81767958  mr       r30, r3
0x8176795C  addi     r28, r11, 0x7c00
0x81767960  mr       r31, r4
0x81767964  mr       r3, r28
0x81767968  mr       r29, r5
0x8176796C  bl       0x81763388
0x81767970  rlwinm.  r11, r29, 0, 0x11, 0x11
0x81767974  mr       r27, r3
0x81767978  beq      0x817679a4
0x8176797C  lis      r6, -0x7ff9
0x81767980  lwz      r5, 0x38(r31)
0x81767984  li       r7, 0
0x81767988  ori      r6, r6, 0x274a
0x8176798C  mr       r4, r31
0x81767990  mr       r3, r30
0x81767994  bl       0x81744318
0x81767998  mr       r4, r31
0x8176799C  mr       r3, r30
0x817679A0  bl       0x81743020
0x817679A4  rlwinm.  r11, r29, 0, 0x12, 0x12
0x817679A8  beq      0x817679c8
0x817679AC  lis      r6, -0x7ff9
0x817679B0  lwz      r5, 0x48(r31)
0x817679B4  li       r7, 0
0x817679B8  ori      r6, r6, 0x274a
0x817679BC  mr       r4, r31
0x817679C0  mr       r3, r30
0x817679C4  bl       0x81744318
0x817679C8  mr       r5, r29
0x817679CC  li       r4, -1
0x817679D0  mr       r3, r31
0x817679D4  bl       0x81742c30
0x817679D8  mr       r3, r28
0x817679DC  mr       r4, r27
0x817679E0  bl       0x81763410
0x817679E4  li       r3, 0
0x817679E8  addi     r1, r1, 0x80
0x817679EC  b        0x8172d414
~~~

### 0x817679F0 (size 312)
- 0x81767A04 computes 0x81AC7C00

~~~asm
0x817679F0  mflr     r12
0x817679F4  bl       0x8172d3bc
0x817679F8  stwu     r1, -0x90(r1)
0x817679FC  lis      r11, -0x7e54
0x81767A00  mr       r25, r3
0x81767A04  addi     r29, r11, 0x7c00
0x81767A08  mr       r28, r4
0x81767A0C  mr       r3, r29
0x81767A10  mr       r31, r5
0x81767A14  mr       r26, r6
0x81767A18  bl       0x81763388
0x81767A1C  lwz      r30, 0x3c(r28)
0x81767A20  addi     r11, r28, 0x3c
0x81767A24  mr       r27, r3
0x81767A28  cmplw    cr6, r30, r11
0x81767A2C  bne      cr6, 0x81767a5c
0x81767A30  mr       r6, r26
0x81767A34  mr       r5, r31
0x81767A38  mr       r4, r28
0x81767A3C  mr       r3, r25
0x81767A40  bl       0x81743eb0
0x81767A44  mr       r31, r3
0x81767A48  mr       r4, r27
0x81767A4C  mr       r3, r29
0x81767A50  bl       0x81763410
0x81767A54  mr       r3, r31
0x81767A58  b        0x81767b20
0x81767A5C  lwz      r11, 0(r30)
0x81767A60  lwz      r10, 4(r30)
0x81767A64  stw      r11, 0(r10)
0x81767A68  stw      r10, 4(r11)
0x81767A6C  lwz      r11, 0x44(r28)
0x81767A70  lwz      r10, 8(r30)
0x81767A74  subf.    r11, r10, r11
0x81767A78  stw      r11, 0x44(r28)
0x81767A7C  beq      0x81767a90
0x81767A80  li       r5, 1
0x81767A84  li       r4, 1
0x81767A88  mr       r3, r28
0x81767A8C  bl       0x817441b0
0x81767A90  mr       r3, r29
0x81767A94  mr       r4, r27
0x81767A98  bl       0x81763410
0x81767A9C  lwz      r11, 0x18(r31)
0x81767AA0  lhz      r10, 0x10(r30)
0x81767AA4  lwz      r9, 0xc(r30)
0x81767AA8  cmplwi   cr6, r11, 0
0x81767AAC  beq      cr6, 0x81767abc
0x81767AB0  stw      r9, 4(r11)
0x81767AB4  lwz      r11, 0x18(r31)
0x81767AB8  sth      r10, 2(r11)
0x81767ABC  lwz      r11, 8(r30)
0x81767AC0  lwz      r5, 0x14(r31)
0x81767AC4  cmplw    cr6, r11, r5
0x81767AC8  bgt      cr6, 0x81767adc
0x81767ACC  li       r29, 0
0x81767AD0  mr       r5, r11
0x81767AD4  stw      r29, 8(r31)
0x81767AD8  b        0x81767af0
0x81767ADC  lis      r11, 0
0x81767AE0  lis      r29, -0x7ff9
0x81767AE4  ori      r11, r11, 0x8000
0x81767AE8  ori      r29, r29, 0x2738
0x81767AEC  stw      r11, 8(r31)
0x81767AF0  lwz      r11, 0xc(r31)
0x81767AF4  addi     r4, r30, 0x14
0x81767AF8  stw      r5, 0(r11)
0x81767AFC  lwz      r3, 0x10(r31)
0x81767B00  bl       0x8172d590
0x81767B04  lwz      r11, 8(r28)
0x81767B08  slwi     r11, r11, 7
0x81767B0C  mr       r4, r30
0x81767B10  add      r11, r11, r25
0x81767B14  addi     r3, r11, 0x728
0x81767B18  bl       0x817488f0
0x81767B1C  mr       r3, r29
0x81767B20  addi     r1, r1, 0x90
0x81767B24  b        0x8172d40c
~~~

### 0x81767DF8 (size 408)
- 0x81767EB4 computes 0x81AC7C00

~~~asm
0x81767DF8  mflr     r12
0x81767DFC  bl       0x8172d3bc
0x81767E00  stwu     r1, -0xa0(r1)
0x81767E04  mr       r28, r3
0x81767E08  mr       r31, r4
0x81767E0C  mr       r27, r5
0x81767E10  mr       r25, r6
0x81767E14  cmplwi   cr6, r5, 0
0x81767E18  clrlwi.  r11, r6, 0x10
0x81767E1C  bne      cr6, 0x81767e34
0x81767E20  beq      0x81767e38
0x81767E24  lis      r3, -0x7ff9
0x81767E28  ori      r3, r3, 0x2741
0x81767E2C  addi     r1, r1, 0xa0
0x81767E30  b        0x8172d40c
0x81767E34  beq      0x81767e24
0x81767E38  rlwinm   r10, r27, 0, 0, 3
0x81767E3C  lis      r9, -0x2000
0x81767E40  cmplw    cr6, r10, r9
0x81767E44  bne      cr6, 0x81767e50
0x81767E48  cmpwi    cr6, r27, -1
0x81767E4C  bne      cr6, 0x81767e24
0x81767E50  rlwinm   r10, r27, 0, 0, 7
0x81767E54  lis      r9, 0x7f00
0x81767E58  cmplw    cr6, r10, r9
0x81767E5C  bne      cr6, 0x81767e70
0x81767E60  lis      r10, 0x7f00
0x81767E64  ori      r10, r10, 1
0x81767E68  cmplw    cr6, r27, r10
0x81767E6C  bne      cr6, 0x81767e24
0x81767E70  lwz      r10, 0x6c(r31)
0x81767E74  cmplw    cr6, r27, r10
0x81767E78  bne      cr6, 0x81767e90
0x81767E7C  lhz      r10, 0x70(r31)
0x81767E80  cmplw    cr6, r11, r10
0x81767E84  bne      cr6, 0x81767e90
0x81767E88  li       r3, 0
0x81767E8C  b        0x81767e2c
0x81767E90  cmpwi    cr6, r27, -1
0x81767E94  bne      cr6, 0x81767eb0
0x81767E98  lwz      r11, 0x2c(r31)
0x81767E9C  rlwinm.  r11, r11, 0, 0xa, 0xa
0x81767EA0  bne      0x81767eb0
0x81767EA4  lis      r3, -0x7ff9
0x81767EA8  ori      r3, r3, 0x271d
0x81767EAC  b        0x81767e2c
0x81767EB0  lis      r11, -0x7e54
0x81767EB4  addi     r29, r11, 0x7c00
0x81767EB8  mr       r3, r29
0x81767EBC  bl       0x81763388
0x81767EC0  lhz      r11, 0x2c(r31)
0x81767EC4  li       r30, 0
0x81767EC8  clrlwi.  r11, r11, 0x1f
0x81767ECC  mr       r26, r3
0x81767ED0  beq      0x81767f08
0x81767ED4  lwz      r4, 0x74(r31)
0x81767ED8  stw      r30, 0x6c(r31)
0x81767EDC  sth      r30, 0x70(r31)
0x81767EE0  cmplwi   cr6, r4, 0
0x81767EE4  beq      cr6, 0x81767ef4
0x81767EE8  mr       r3, r28
0x81767EEC  bl       0x81749eb8
0x81767EF0  stw      r30, 0x74(r31)
0x81767EF4  lis      r4, -2
0x81767EF8  li       r5, 0
0x81767EFC  ori      r4, r4, 0xffff
0x81767F00  mr       r3, r31
0x81767F04  bl       0x81742c30
0x81767F08  mr       r4, r31
0x81767F0C  mr       r3, r28
0x81767F10  bl       0x81743020
0x81767F14  cmplwi   cr6, r27, 0
0x81767F18  beq      cr6, 0x81767f74
0x81767F1C  lwz      r11, 0x2c(r31)
0x81767F20  rlwinm.  r11, r11, 0, 0x10, 0x10
0x81767F24  bne      0x81767f5c
0x81767F28  addi     r11, r1, 0x50
0x81767F2C  sth      r30, 0x50(r1)
0x81767F30  mr       r4, r31
0x81767F34  mr       r3, r28
0x81767F38  lhz      r5, 0(r11)
0x81767F3C  bl       0x817437b0
0x81767F40  or.      r30, r3, r3
0x81767F44  bge      0x81767f5c
0x81767F48  mr       r3, r29
0x81767F4C  mr       r4, r26
0x81767F50  bl       0x81763410
0x81767F54  mr       r3, r30
0x81767F58  b        0x81767e2c
0x81767F5C  stw      r27, 0x6c(r31)
0x81767F60  lis      r5, 1
0x81767F64  sth      r25, 0x70(r31)
0x81767F68  li       r4, -1
0x81767F6C  mr       r3, r31
0x81767F70  bl       0x81742c30
0x81767F74  lwz      r11, 0x1c94(r28)
0x81767F78  mr       r3, r29
0x81767F7C  mr       r4, r26
0x81767F80  addi     r11, r11, 1
0x81767F84  stw      r11, 0x1c94(r28)
0x81767F88  bl       0x81763410
0x81767F8C  b        0x81767e88
~~~

### 0x81768430 (size 780)
- 0x81768648 computes 0x81AC7C00

~~~asm
0x81768430  mflr     r12
0x81768434  bl       0x8172d390
0x81768438  stwu     r1, -0x170(r1)
0x8176843C  lwz      r11, 0x10(r5)
0x81768440  li       r22, 0
0x81768444  mr       r20, r8
0x81768448  mr       r23, r3
0x8176844C  mr       r30, r4
0x81768450  mr       r28, r5
0x81768454  mr       r16, r6
0x81768458  mr       r19, r7
0x8176845C  mr       r15, r9
0x81768460  addi     r8, r3, 0x990
0x81768464  mr       r27, r22
0x81768468  mr       r24, r22
0x8176846C  clrlwi   r11, r11, 0x10
0x81768470  mfmsr    r9
0x81768474  mtmsrd   r13, 1
0x81768478  lwarx    r10, 0, r8
0x8176847C  addi     r10, r10, 1
0x81768480  stwcx.   r10, 0, r8
0x81768484  mtmsrd   r9, 1
0x81768488  bne      0x81768470
0x8176848C  clrlwi   r18, r10, 0x10
0x81768490  mr       r21, r11
0x81768494  cmplwi   r11, 0
0x81768498  beq      0x81768644
0x8176849C  addi     r17, r1, 0x70
0x817684A0  cmplwi   cr6, r21, 0x5c0
0x817684A4  bgt      cr6, 0x817684b4
0x817684A8  mr       r29, r11
0x817684AC  andi.    r26, r24, 0xdfff
0x817684B0  b        0x817684c0
0x817684B4  clrlwi   r11, r24, 0x10
0x817684B8  li       r29, 0x5c0
0x817684BC  ori      r26, r11, 0x2000
0x817684C0  lwz      r11, 0x10(r28)
0x817684C4  clrlwi   r11, r11, 0x10
0x817684C8  cmplw    cr6, r21, r11
0x817684CC  beq      cr6, 0x817684d8
0x817684D0  li       r11, 1
0x817684D4  rlwimi   r16, r11, 0, 0x1d, 0x1f
0x817684D8  lwz      r4, 8(r30)
0x817684DC  lis      r10, -0x7e89
0x817684E0  clrlwi   r25, r29, 0x10
0x817684E4  stw      r22, 0x5c(r1)
0x817684E8  slwi     r11, r4, 7
0x817684EC  addi     r8, r10, -0x74e8
0x817684F0  add      r11, r11, r23
0x817684F4  lis      r5, 0x4e45
0x817684F8  stw      r8, 0x54(r1)
0x817684FC  mr       r10, r23
0x81768500  li       r9, 0x2c
0x81768504  li       r8, 0
0x81768508  mr       r7, r25
0x8176850C  mr       r6, r16
0x81768510  ori      r5, r5, 0x546e
0x81768514  addi     r3, r11, 0x728
0x81768518  bl       0x81749688
0x8176851C  or.      r31, r3, r3
0x81768520  stw      r31, 0(r17)
0x81768524  beq      0x81768708
0x81768528  li       r11, 2
0x8176852C  stw      r30, 0x20(r31)
0x81768530  stw      r25, 0x24(r31)
0x81768534  rlwinm   r10, r29, 0x1d, 0x13, 0x1f
0x81768538  stw      r11, 0x28(r31)
0x8176853C  lwz      r11, 0(r31)
0x81768540  add      r24, r10, r26
0x81768544  sth      r26, 6(r11)
0x81768548  sth      r18, 4(r11)
0x8176854C  lwz      r10, 0x10(r28)
0x81768550  clrlwi   r9, r10, 0x10
0x81768554  cmplw    cr6, r21, r9
0x81768558  bne      cr6, 0x8176862c
0x8176855C  lwz      r9, 0xc4(r23)
0x81768560  addi     r6, r10, 8
0x81768564  lwz      r8, 0(r19)
0x81768568  li       r7, 0x11
0x8176856C  lwz      r10, 8(r31)
0x81768570  li       r5, 0xc
0x81768574  stb      r22, 0x68(r1)
0x81768578  addi     r4, r1, 0x60
0x8176857C  stb      r7, 0x69(r1)
0x81768580  rlwinm   r10, r10, 0xd, 0x1a, 0x1d
0x81768584  stw      r9, 0x60(r1)
0x81768588  li       r3, 0
0x8176858C  stw      r8, 0x64(r1)
0x81768590  add      r29, r10, r11
0x81768594  sth      r6, 0x6a(r1)
0x81768598  addi     r26, r29, 0x14
0x8176859C  bl       0x81769850
0x817685A0  mr       r14, r3
0x817685A4  mr       r3, r31
0x817685A8  lhz      r5, 0(r20)
0x817685AC  lhz      r4, 0x72(r30)
0x817685B0  bl       0x81748c60
0x817685B4  lhz      r11, 0x6a(r1)
0x817685B8  sth      r22, 0x1a(r29)
0x817685BC  li       r5, 8
0x817685C0  mr       r3, r14
0x817685C4  mr       r4, r26
0x817685C8  sth      r11, 0x18(r29)
0x817685CC  bl       0x81769850
0x817685D0  lwz      r11, 0xc(r28)
0x817685D4  mr       r31, r22
0x817685D8  cmplwi   cr6, r11, 0
0x817685DC  ble      cr6, 0x8176860c
0x817685E0  mr       r29, r22
0x817685E4  lwz      r11, 8(r28)
0x817685E8  add      r11, r29, r11
0x817685EC  lwz      r5, 0(r11)
0x817685F0  lwz      r4, 4(r11)
0x817685F4  bl       0x81769850
0x817685F8  lwz      r11, 0xc(r28)
0x817685FC  addi     r31, r31, 1
0x81768600  addi     r29, r29, 8
0x81768604  cmplw    cr6, r31, r11
0x81768608  blt      cr6, 0x817685e4
0x8176860C  nor      r11, r3, r3
0x81768610  clrlwi.  r10, r11, 0x10
0x81768614  bne      0x8176861c
0x81768618  li       r11, -1
0x8176861C  sth      r11, 6(r26)
0x81768620  clrlwi   r11, r24, 0x10
0x81768624  addi     r11, r11, 1
0x81768628  clrlwi   r24, r11, 0x10
0x8176862C  subf     r11, r25, r21
0x81768630  addi     r27, r27, 1
0x81768634  clrlwi.  r11, r11, 0x10
0x81768638  addi     r17, r17, 4
0x8176863C  mr       r21, r11
0x81768640  bne      0x817684a0
0x81768644  lis      r11, -0x7e54
0x81768648  addi     r21, r11, 0x7c00
0x8176864C  mr       r3, r21
0x81768650  bl       0x81763388
0x81768654  mr       r20, r3
0x81768658  mr       r25, r22
0x8176865C  cmplwi   cr6, r27, 0
0x81768660  beq      cr6, 0x817686f0
0x81768664  addi     r11, r1, 0x70
0x81768668  addi     r26, r30, 0x4c
0x8176866C  addi     r24, r11, -4
0x81768670  lwzu     r31, 4(r24)
0x81768674  mr       r3, r31
0x81768678  lwz      r29, 0x24(r31)
0x8176867C  bl       0x81748d80
0x81768680  mr       r6, r3
0x81768684  lwz      r4, 0xc(r28)
0x81768688  mr       r5, r25
0x8176868C  lwz      r3, 8(r28)
0x81768690  mr       r7, r29
0x81768694  bl       0x81742660
0x81768698  lwz      r8, 0x54(r30)
0x8176869C  addi     r11, r31, 0x18
0x817686A0  stw      r22, 0x54(r1)
0x817686A4  add      r9, r8, r29
0x817686A8  mr       r10, r15
0x817686AC  stw      r9, 0x54(r30)
0x817686B0  li       r9, 0x11
0x817686B4  mr       r3, r23
0x817686B8  mr       r5, r31
0x817686BC  lwz      r8, 4(r26)
0x817686C0  stw      r26, 0x18(r31)
0x817686C4  stw      r8, 0x1c(r31)
0x817686C8  stw      r11, 0(r8)
0x817686CC  stw      r11, 4(r26)
0x817686D0  lbz      r8, 0x84(r30)
0x817686D4  lbz      r7, 0x80(r30)
0x817686D8  lwz      r6, 0(r19)
0x817686DC  lwz      r4, 8(r30)
0x817686E0  bl       0x81752960
0x817686E4  addic.   r27, r27, -1
0x817686E8  add      r25, r29, r25
0x817686EC  bne      0x81768670
0x817686F0  mr       r3, r21
0x817686F4  mr       r4, r20
0x817686F8  bl       0x81763410
0x817686FC  li       r3, 0
0x81768700  addi     r1, r1, 0x170
0x81768704  b        0x8172d3e0
0x81768708  cmplwi   cr6, r27, 0
0x8176870C  beq      cr6, 0x81768730
0x81768710  addi     r11, r1, 0x70
0x81768714  mr       r31, r27
0x81768718  addi     r30, r11, -4
0x8176871C  mr       r3, r23
0x81768720  lwzu     r4, 4(r30)
0x81768724  bl       0x81768b18
0x81768728  addic.   r31, r31, -1
0x8176872C  bne      0x8176871c
0x81768730  lis      r3, -0x7ff9
0x81768734  ori      r3, r3, 0x2747
0x81768738  b        0x81768700
~~~

### 0x81768740 (size 984)
- 0x81768A98 computes 0x81AC7C00

~~~asm
0x81768740  mflr     r12
0x81768744  bl       0x8172d3a8
0x81768748  stwu     r1, -0xe0(r1)
0x8176874C  lwz      r11, 0x14(r5)
0x81768750  mr       r22, r3
0x81768754  mr       r30, r4
0x81768758  mr       r27, r5
0x8176875C  mr       r31, r6
0x81768760  li       r23, 0
0x81768764  cmplwi   cr6, r11, 0
0x81768768  beq      cr6, 0x81768784
0x8176876C  slwi     r11, r11, 0
0x81768770  mr       r20, r23
0x81768774  lwz      r5, 4(r11)
0x81768778  stw      r5, 0x64(r1)
0x8176877C  lhz      r21, 2(r11)
0x81768780  b        0x81768794
0x81768784  lwz      r5, 0x6c(r30)
0x81768788  addi     r20, r30, 0x74
0x8176878C  lhz      r21, 0x70(r30)
0x81768790  stw      r5, 0x64(r1)
0x81768794  lwz      r11, 0x2c(r30)
0x81768798  mr       r3, r22
0x8176879C  lwz      r4, 8(r30)
0x817687A0  rlwinm   r6, r11, 0x18, 0x1f, 0x1f
0x817687A4  sth      r21, 0x62(r1)
0x817687A8  bl       0x8174fab8
0x817687AC  cmpwi    r3, 0
0x817687B0  beq      0x817687c0
0x817687B4  lis      r3, -0x7ff9
0x817687B8  ori      r3, r3, 0x2751
0x817687BC  b        0x81768b10
0x817687C0  lwz      r11, 0x2c(r30)
0x817687C4  mr       r24, r23
0x817687C8  lwz      r29, 0x10(r27)
0x817687CC  mr       r28, r23
0x817687D0  rlwinm.  r25, r11, 0x14, 0x1f, 0x1f
0x817687D4  sth      r23, 0x60(r1)
0x817687D8  beq      0x81768828
0x817687DC  cmplwi   cr6, r29, 2
0x817687E0  bge      cr6, 0x817687f0
0x817687E4  lis      r3, -0x7ff9
0x817687E8  ori      r3, r3, 0x2738
0x817687EC  b        0x81768b10
0x817687F0  li       r7, 2
0x817687F4  lwz      r4, 0xc(r27)
0x817687F8  addi     r6, r1, 0x60
0x817687FC  lwz      r3, 8(r27)
0x81768800  li       r5, 0
0x81768804  bl       0x81742660
0x81768808  lhz      r11, 0x60(r1)
0x8176880C  addi     r10, r11, 2
0x81768810  cmplw    cr6, r10, r29
0x81768814  bgt      cr6, 0x817687e4
0x81768818  subf     r10, r11, r29
0x8176881C  li       r24, 2
0x81768820  addi     r28, r10, -2
0x81768824  mr       r29, r11
0x81768828  li       r6, 1
0x8176882C  lwz      r4, 8(r30)
0x81768830  mr       r3, r22
0x81768834  lwz      r5, 0x64(r1)
0x81768838  bl       0x8174df18
0x8176883C  cmpwi    r3, 0
0x81768840  beq      0x81768848
0x81768844  oris     r31, r31, 1
0x81768848  lwz      r11, 0x64(r1)
0x8176884C  cmplwi   cr6, r11, 0
0x81768850  beq      cr6, 0x81768874
0x81768854  rlwinm.  r10, r11, 0, 0, 7
0x81768858  bne      0x81768874
0x8176885C  cntlzw   r11, r25
0x81768860  rlwinm   r11, r11, 0x1b, 0x1f, 0x1f
0x81768864  xori     r11, r11, 1
0x81768868  addi     r11, r11, 6
0x8176886C  or       r31, r11, r31
0x81768870  b        0x817688f8
0x81768874  cmpwi    cr6, r11, -1
0x81768878  lwz      r11, 0x2c(r30)
0x8176887C  rlwinm.  r11, r11, 0, 2, 2
0x81768880  bne      cr6, 0x817688d8
0x81768884  bne      0x817688cc
0x81768888  addi     r4, r1, 0x64
0x8176888C  mr       r3, r22
0x81768890  bl       0x8174c228
0x81768894  cmpwi    r3, 0
0x81768898  bne      0x817688cc
0x8176889C  ori      r31, r31, 7
0x817688A0  bl       0x817425a8
0x817688A4  addi     r11, r1, 0x68
0x817688A8  stwbrx   r3, 0, r11
0x817688AC  bl       0x817425e8
0x817688B0  addi     r11, r1, 0x6c
0x817688B4  stwbrx   r3, 0, r11
0x817688B8  bl       0x816e0250
0x817688BC  addi     r11, r1, 0x70
0x817688C0  li       r28, 0xc
0x817688C4  stwbrx   r3, 0, r11
0x817688C8  b        0x817688f8
0x817688CC  oris     r31, r31, 0x2000
0x817688D0  ori      r31, r31, 3
0x817688D4  b        0x817688f8
0x817688D8  ori      r31, r31, 3
0x817688DC  bne      0x817688f4
0x817688E0  addi     r4, r1, 0x64
0x817688E4  mr       r3, r22
0x817688E8  bl       0x8174c228
0x817688EC  cmpwi    r3, 0
0x817688F0  beq      0x817688f8
0x817688F4  oris     r31, r31, 0x2000
0x817688F8  lwz      r11, 0x64(r1)
0x817688FC  cmplwi   cr6, r11, 0
0x81768900  beq      cr6, 0x81768948
0x81768904  rlwinm.  r11, r11, 0, 0, 7
0x81768908  bne      0x81768948
0x8176890C  add      r11, r28, r29
0x81768910  cmplwi   cr6, r11, 0x4f0
0x81768914  bgt      cr6, 0x817687e4
0x81768918  lwz      r11, 0x10(r27)
0x8176891C  cmplwi   cr6, r11, 0x5c0
0x81768920  ble      cr6, 0x81768954
0x81768924  mr       r9, r20
0x81768928  addi     r8, r1, 0x62
0x8176892C  addi     r7, r1, 0x64
0x81768930  mr       r6, r31
0x81768934  mr       r5, r27
0x81768938  mr       r4, r30
0x8176893C  mr       r3, r22
0x81768940  bl       0x81768430
0x81768944  b        0x81768b10
0x81768948  add      r11, r28, r29
0x8176894C  cmplwi   cr6, r11, 0x8000
0x81768950  b        0x81768914
0x81768954  clrlwi   r10, r31, 0x1d
0x81768958  mr       r26, r23
0x8176895C  cmplwi   cr6, r10, 6
0x81768960  blt      cr6, 0x8176897c
0x81768964  mr       r4, r21
0x81768968  lhz      r3, 0x72(r30)
0x8176896C  bl       0x81748d30
0x81768970  slwi     r11, r3, 0x11
0x81768974  or       r31, r11, r31
0x81768978  b        0x81768994
0x8176897C  cmpwi    cr6, r25, 0
0x81768980  beq      cr6, 0x81768994
0x81768984  mr       r24, r23
0x81768988  mr       r29, r11
0x8176898C  mr       r28, r23
0x81768990  li       r26, 1
0x81768994  lwz      r4, 8(r30)
0x81768998  lis      r10, -0x7e89
0x8176899C  lis      r5, 0x4e45
0x817689A0  stw      r23, 0x5c(r1)
0x817689A4  slwi     r11, r4, 7
0x817689A8  addi     r9, r10, -0x74e8
0x817689AC  add      r11, r11, r22
0x817689B0  stw      r9, 0x54(r1)
0x817689B4  mr       r10, r22
0x817689B8  li       r9, 0x2c
0x817689BC  mr       r8, r28
0x817689C0  mr       r7, r29
0x817689C4  mr       r6, r31
0x817689C8  ori      r5, r5, 0x546e
0x817689CC  addi     r3, r11, 0x728
0x817689D0  bl       0x81749688
0x817689D4  or.      r31, r3, r3
0x817689D8  bne      0x817689e8
0x817689DC  lis      r3, -0x7ff9
0x817689E0  ori      r3, r3, 0x2747
0x817689E4  b        0x81768b10
0x817689E8  lwz      r11, 0x10(r27)
0x817689EC  li       r10, 2
0x817689F0  stw      r30, 0x20(r31)
0x817689F4  mr       r5, r21
0x817689F8  stw      r10, 0x28(r31)
0x817689FC  mr       r3, r31
0x81768A00  stw      r11, 0x24(r31)
0x81768A04  lhz      r4, 0x72(r30)
0x81768A08  bl       0x81748c60
0x81768A0C  cmplwi   cr6, r29, 0
0x81768A10  beq      cr6, 0x81768a4c
0x81768A14  mr       r3, r31
0x81768A18  bl       0x81748d80
0x81768A1C  mr       r6, r3
0x81768A20  mr       r5, r24
0x81768A24  lwz      r4, 0xc(r27)
0x81768A28  mr       r7, r29
0x81768A2C  lwz      r3, 8(r27)
0x81768A30  bl       0x81742660
0x81768A34  cmpwi    cr6, r26, 0
0x81768A38  beq      cr6, 0x81768a4c
0x81768A3C  mr       r3, r31
0x81768A40  bl       0x81748d80
0x81768A44  lhz      r11, 0x60(r1)
0x81768A48  sthbrx   r11, 0, r3
0x81768A4C  cmplwi   cr6, r28, 0
0x81768A50  beq      cr6, 0x81768a94
0x81768A54  lwz      r11, 0x64(r1)
0x81768A58  mr       r3, r31
0x81768A5C  cmpwi    cr6, r11, -1
0x81768A60  bne      cr6, 0x81768a78
0x81768A64  bl       0x81748de8
0x81768A68  addi     r4, r1, 0x68
0x81768A6C  mr       r5, r28
0x81768A70  bl       0x8172d590
0x81768A74  b        0x81768a94
0x81768A78  bl       0x81748de8
0x81768A7C  mr       r6, r3
0x81768A80  add      r5, r29, r24
0x81768A84  lwz      r4, 0xc(r27)
0x81768A88  mr       r7, r28
0x81768A8C  lwz      r3, 8(r27)
0x81768A90  bl       0x81742660
0x81768A94  lis      r11, -0x7e54
0x81768A98  addi     r29, r11, 0x7c00
0x81768A9C  mr       r3, r29
0x81768AA0  bl       0x81763388
0x81768AA4  lwz      r9, 0x10(r27)
0x81768AA8  lwz      r10, 0x54(r30)
0x81768AAC  addi     r8, r30, 0x4c
0x81768AB0  addi     r11, r31, 0x18
0x81768AB4  add      r10, r9, r10
0x81768AB8  mr       r28, r3
0x81768ABC  stw      r10, 0x54(r30)
0x81768AC0  li       r27, 1
0x81768AC4  lwz      r7, 0x50(r30)
0x81768AC8  mr       r10, r20
0x81768ACC  stw      r8, 0x18(r31)
0x81768AD0  li       r9, 0x11
0x81768AD4  stw      r7, 0x1c(r31)
0x81768AD8  mr       r5, r31
0x81768ADC  stw      r11, 0(r7)
0x81768AE0  mr       r3, r22
0x81768AE4  stw      r11, 0x50(r30)
0x81768AE8  lbz      r8, 0x84(r30)
0x81768AEC  lbz      r7, 0x80(r30)
0x81768AF0  lwz      r4, 8(r30)
0x81768AF4  lwz      r6, 0x64(r1)
0x81768AF8  stw      r27, 0x54(r1)
0x81768AFC  bl       0x81752960
0x81768B00  mr       r3, r29
0x81768B04  mr       r4, r28
0x81768B08  bl       0x81763410
0x81768B0C  li       r3, 0
0x81768B10  addi     r1, r1, 0xe0
0x81768B14  b        0x8172d3f8
~~~

### 0x81769BB8 (size 108)
- 0x81769BD0 computes 0x81AC7C34

~~~asm
0x81769BB8  mflr     r12
0x81769BBC  stw      r12, -8(r1)
0x81769BC0  stwu     r1, -0x60(r1)
0x81769BC4  bl       0x81a722d4
0x81769BC8  lis      r11, -0x7e54
0x81769BCC  lwz      r9, 0x100(r13)
0x81769BD0  addi     r10, r11, 0x7c34
0x81769BD4  li       r8, 0
0x81769BD8  mr       r6, r10
0x81769BDC  mfmsr    r7
0x81769BE0  mtmsrd   r13, 1
0x81769BE4  lwarx    r11, 0, r6
0x81769BE8  cmpw     cr6, r11, r8
0x81769BEC  bne      cr6, 0x81769c00
0x81769BF0  stwcx.   r9, 0, r6
0x81769BF4  mtmsrd   r7, 1
0x81769BF8  bne      0x81769bdc
0x81769BFC  b        0x81769c08
0x81769C00  stwcx.   r11, 0, r6
0x81769C04  mtmsrd   r7, 1
0x81769C08  mr       r11, r11
0x81769C0C  cmpwi    cr6, r11, 0
0x81769C10  bne      cr6, 0x81769bd4
0x81769C14  addi     r1, r1, 0x60
0x81769C18  lwz      r12, -8(r1)
0x81769C1C  mtlr     r12
0x81769C20  blr      
~~~

### 0x81769E00 (size 132)
- 0x81769E1C computes 0x81AC7C2C

~~~asm
0x81769E00  mflr     r12
0x81769E04  stw      r12, -8(r1)
0x81769E08  std      r30, -0x18(r1)
0x81769E0C  std      r31, -0x10(r1)
0x81769E10  stwu     r1, -0x70(r1)
0x81769E14  lis      r11, -0x7e54
0x81769E18  mr       r30, r3
0x81769E1C  addi     r31, r11, 0x7c2c
0x81769E20  bl       0x81a721c4
0x81769E24  cmpwi    cr6, r3, 1
0x81769E28  beq      cr6, 0x81769e34
0x81769E2C  li       r4, 2
0x81769E30  b        0x81769e44
0x81769E34  lis      r11, -0x7e54
0x81769E38  li       r4, 1
0x81769E3C  lwz      r11, 0x7c38(r11)
0x81769E40  addi     r31, r11, 8
0x81769E44  mr       r5, r30
0x81769E48  mr       r3, r31
0x81769E4C  bl       0x8176db88
0x81769E50  or.      r31, r3, r3
0x81769E54  beq      0x81769e68
0x81769E58  mr       r5, r30
0x81769E5C  li       r4, 0
0x81769E60  mr       r3, r31
0x81769E64  bl       0x8172d4f0
0x81769E68  mr       r3, r31
0x81769E6C  addi     r1, r1, 0x70
0x81769E70  lwz      r12, -8(r1)
0x81769E74  mtlr     r12
0x81769E78  ld       r30, -0x18(r1)
0x81769E7C  ld       r31, -0x10(r1)
0x81769E80  blr      
~~~

### 0x81769E88 (size 104)
- 0x81769EA4 computes 0x81AC7C2C

~~~asm
0x81769E88  mflr     r12
0x81769E8C  stw      r12, -8(r1)
0x81769E90  std      r30, -0x18(r1)
0x81769E94  std      r31, -0x10(r1)
0x81769E98  stwu     r1, -0x70(r1)
0x81769E9C  lis      r11, -0x7e54
0x81769EA0  mr       r30, r3
0x81769EA4  addi     r31, r11, 0x7c2c
0x81769EA8  bl       0x81a721c4
0x81769EAC  cmpwi    cr6, r3, 1
0x81769EB0  beq      cr6, 0x81769ebc
0x81769EB4  li       r4, 2
0x81769EB8  b        0x81769ecc
0x81769EBC  lis      r11, -0x7e54
0x81769EC0  li       r4, 1
0x81769EC4  lwz      r11, 0x7c38(r11)
0x81769EC8  addi     r31, r11, 8
0x81769ECC  mr       r5, r30
0x81769ED0  mr       r3, r31
0x81769ED4  bl       0x8176d930
0x81769ED8  addi     r1, r1, 0x70
0x81769EDC  lwz      r12, -8(r1)
0x81769EE0  mtlr     r12
0x81769EE4  ld       r30, -0x18(r1)
0x81769EE8  ld       r31, -0x10(r1)
0x81769EEC  blr      
~~~

### 0x81769EF0 (size 84)
- 0x81769F08 computes 0x81AC7C38

~~~asm
0x81769EF0  mflr     r12
0x81769EF4  stw      r12, -8(r1)
0x81769EF8  std      r31, -0x10(r1)
0x81769EFC  stwu     r1, -0x60(r1)
0x81769F00  lis      r11, -0x7e54
0x81769F04  slwi     r10, r3, 2
0x81769F08  addi     r11, r11, 0x7c38
0x81769F0C  add      r11, r10, r11
0x81769F10  lwz      r31, -4(r11)
0x81769F14  mr       r3, r31
0x81769F18  bl       0x81769c28
0x81769F1C  li       r11, 0
0x81769F20  std      r11, 0x1c(r31)
0x81769F24  std      r11, 0x24(r31)
0x81769F28  stw      r11, 0xc(r31)
0x81769F2C  bl       0x81a722c4
0x81769F30  addi     r1, r1, 0x60
0x81769F34  lwz      r12, -8(r1)
0x81769F38  mtlr     r12
0x81769F3C  ld       r31, -0x10(r1)
0x81769F40  blr      
~~~

### 0x8176AF08 (size 1416)
- 0x8176B030 computes 0x81AC7C38

~~~asm
0x8176AF08  mflr     r12
0x8176AF0C  bl       0x8172d3b4
0x8176AF10  stwu     r1, -0xf0(r1)
0x8176AF14  mr       r23, r3
0x8176AF18  mr       r25, r4
0x8176AF1C  mr       r30, r5
0x8176AF20  li       r26, 0
0x8176AF24  li       r5, 0x38
0x8176AF28  li       r4, 0
0x8176AF2C  stw      r26, 0x60(r1)
0x8176AF30  addi     r3, r1, 0x64
0x8176AF34  mr       r27, r6
0x8176AF38  mr       r31, r7
0x8176AF3C  bl       0x8172d4f0
0x8176AF40  cmplwi   cr6, r30, 0
0x8176AF44  bne      cr6, 0x8176af58
0x8176AF48  mr       r3, r25
0x8176AF4C  bl       0x8172daf0
0x8176AF50  mr       r28, r3
0x8176AF54  b        0x8176af84
0x8176AF58  mr       r28, r26
0x8176AF5C  cmplwi   cr6, r30, 0
0x8176AF60  beq      cr6, 0x8176af84
0x8176AF64  mr       r11, r25
0x8176AF68  lhz      r10, 0(r11)
0x8176AF6C  cmplwi   r10, 0
0x8176AF70  beq      0x8176af84
0x8176AF74  addi     r28, r28, 1
0x8176AF78  addi     r11, r11, 2
0x8176AF7C  cmplw    cr6, r28, r30
0x8176AF80  blt      cr6, 0x8176af68
0x8176AF84  lwz      r11, 0x14(r31)
0x8176AF88  addi     r29, r28, 1
0x8176AF8C  cmplwi   cr6, r11, 0
0x8176AF90  ble      cr6, 0x8176afa4
0x8176AF94  lwz      r11, 0x10(r31)
0x8176AF98  cmplwi   cr6, r11, 0
0x8176AF9C  beq      cr6, 0x8176afa4
0x8176AFA0  sth      r26, 0(r11)
0x8176AFA4  lwz      r11, 0x20(r31)
0x8176AFA8  cmplwi   cr6, r11, 0
0x8176AFAC  ble      cr6, 0x8176afc0
0x8176AFB0  lwz      r11, 0x1c(r31)
0x8176AFB4  cmplwi   cr6, r11, 0
0x8176AFB8  beq      cr6, 0x8176afc0
0x8176AFBC  sth      r26, 0(r11)
0x8176AFC0  lwz      r11, 0x28(r31)
0x8176AFC4  cmplwi   cr6, r11, 0
0x8176AFC8  ble      cr6, 0x8176afdc
0x8176AFCC  lwz      r11, 0x24(r31)
0x8176AFD0  cmplwi   cr6, r11, 0
0x8176AFD4  beq      cr6, 0x8176afdc
0x8176AFD8  sth      r26, 0(r11)
0x8176AFDC  lwz      r11, 0x30(r31)
0x8176AFE0  cmplwi   cr6, r11, 0
0x8176AFE4  ble      cr6, 0x8176aff8
0x8176AFE8  lwz      r11, 0x2c(r31)
0x8176AFEC  cmplwi   cr6, r11, 0
0x8176AFF0  beq      cr6, 0x8176aff8
0x8176AFF4  sth      r26, 0(r11)
0x8176AFF8  lwz      r11, 0x38(r31)
0x8176AFFC  cmplwi   cr6, r11, 0
0x8176B000  ble      cr6, 0x8176b014
0x8176B004  lwz      r11, 0x34(r31)
0x8176B008  cmplwi   cr6, r11, 0
0x8176B00C  beq      cr6, 0x8176b014
0x8176B010  sth      r26, 0(r11)
0x8176B014  addi     r3, r1, 0x60
0x8176B018  li       r5, 0x3c
0x8176B01C  mr       r4, r31
0x8176B020  bl       0x8172d590
0x8176B024  lwz      r4, 0(r23)
0x8176B028  lis      r11, -0x7e54
0x8176B02C  slwi     r10, r4, 2
0x8176B030  addi     r11, r11, 0x7c38
0x8176B034  mr       r5, r29
0x8176B038  add      r11, r10, r11
0x8176B03C  lwz      r11, -4(r11)
0x8176B040  addi     r24, r11, 8
0x8176B044  mr       r3, r24
0x8176B048  bl       0x8176db88
0x8176B04C  mr       r5, r29
0x8176B050  li       r4, 0
0x8176B054  mr       r30, r3
0x8176B058  bl       0x8172d4f0
0x8176B05C  li       r10, 0
0x8176B060  li       r9, 0
0x8176B064  mr       r8, r29
0x8176B068  mr       r7, r30
0x8176B06C  mr       r6, r28
0x8176B070  mr       r5, r25
0x8176B074  li       r4, 0
0x8176B078  li       r3, 0
0x8176B07C  bl       0x817221a8
0x8176B080  cmpwi    r3, 0
0x8176B084  beq      0x8176b424
0x8176B088  lwz      r11, 0(r23)
0x8176B08C  addi     r7, r1, 0x60
0x8176B090  mr       r6, r27
0x8176B094  mr       r5, r28
0x8176B098  mr       r4, r30
0x8176B09C  addi     r3, r1, 0x50
0x8176B0A0  stw      r11, 0x50(r1)
0x8176B0A4  bl       0x81775950
0x8176B0A8  or.      r28, r3, r3
0x8176B0AC  bne      0x8176b0c4
0x8176B0B0  addi     r4, r1, 0x60
0x8176B0B4  li       r5, 0x3c
0x8176B0B8  mr       r3, r31
0x8176B0BC  bl       0x8172d590
0x8176B0C0  b        0x8176b424
0x8176B0C4  mr       r5, r29
0x8176B0C8  li       r4, 0
0x8176B0CC  mr       r3, r30
0x8176B0D0  bl       0x8172d4f0
0x8176B0D4  lwz      r11, 0x6c(r1)
0x8176B0D8  lhz      r10, 0x78(r1)
0x8176B0DC  lwz      r9, 8(r31)
0x8176B0E0  cmplwi   cr6, r9, 0
0x8176B0E4  stw      r11, 0xc(r31)
0x8176B0E8  sth      r10, 0x18(r31)
0x8176B0EC  ble      cr6, 0x8176b178
0x8176B0F0  lwz      r11, 4(r31)
0x8176B0F4  lwz      r5, 0x68(r1)
0x8176B0F8  cmplwi   cr6, r11, 0
0x8176B0FC  beq      cr6, 0x8176b158
0x8176B100  cmplwi   cr6, r5, 0
0x8176B104  beq      cr6, 0x8176b158
0x8176B108  mr       r3, r30
0x8176B10C  lwz      r4, 0x64(r1)
0x8176B110  bl       0x8172df20
0x8176B114  lwz      r11, 0x68(r1)
0x8176B118  mr       r5, r30
0x8176B11C  li       r4, 0
0x8176B120  li       r3, 0
0x8176B124  stbx     r26, r11, r30
0x8176B128  lwz      r8, 8(r31)
0x8176B12C  lwz      r7, 4(r31)
0x8176B130  lwz      r6, 0x68(r1)
0x8176B134  bl       0x8171ce28
0x8176B138  cmpwi    r3, 0
0x8176B13C  beq      0x8176b424
0x8176B140  lwz      r11, 0x68(r1)
0x8176B144  lwz      r10, 4(r31)
0x8176B148  slwi     r11, r11, 1
0x8176B14C  sthx     r26, r11, r10
0x8176B150  lwz      r5, 0x68(r1)
0x8176B154  b        0x8176b174
0x8176B158  lwz      r11, 0x64(r1)
0x8176B15C  cmplwi   cr6, r11, 0
0x8176B160  beq      cr6, 0x8176b174
0x8176B164  subf     r11, r30, r11
0x8176B168  slwi     r11, r11, 1
0x8176B16C  add      r11, r11, r25
0x8176B170  stw      r11, 4(r31)
0x8176B174  stw      r5, 8(r31)
0x8176B178  lwz      r11, 0x14(r31)
0x8176B17C  cmplwi   cr6, r11, 0
0x8176B180  ble      cr6, 0x8176b20c
0x8176B184  lwz      r11, 0x10(r31)
0x8176B188  lwz      r5, 0x74(r1)
0x8176B18C  cmplwi   cr6, r11, 0
0x8176B190  beq      cr6, 0x8176b1ec
0x8176B194  cmplwi   cr6, r5, 0
0x8176B198  beq      cr6, 0x8176b1ec
0x8176B19C  mr       r3, r30
0x8176B1A0  lwz      r4, 0x70(r1)
0x8176B1A4  bl       0x8172df20
0x8176B1A8  lwz      r11, 0x74(r1)
0x8176B1AC  mr       r5, r30
0x8176B1B0  li       r4, 0
0x8176B1B4  li       r3, 0
0x8176B1B8  stbx     r26, r11, r30
0x8176B1BC  lwz      r8, 0x14(r31)
0x8176B1C0  lwz      r7, 0x10(r31)
0x8176B1C4  lwz      r6, 0x74(r1)
0x8176B1C8  bl       0x8171ce28
0x8176B1CC  cmpwi    r3, 0
0x8176B1D0  beq      0x8176b424
0x8176B1D4  lwz      r11, 0x74(r1)
0x8176B1D8  lwz      r10, 0x10(r31)
0x8176B1DC  slwi     r11, r11, 1
0x8176B1E0  sthx     r26, r11, r10
0x8176B1E4  lwz      r5, 0x74(r1)
0x8176B1E8  b        0x8176b208
0x8176B1EC  lwz      r11, 0x70(r1)
0x8176B1F0  cmplwi   cr6, r11, 0
0x8176B1F4  beq      cr6, 0x8176b208
0x8176B1F8  subf     r11, r30, r11
0x8176B1FC  slwi     r11, r11, 1
0x8176B200  add      r11, r11, r25
0x8176B204  stw      r11, 0x10(r31)
0x8176B208  stw      r5, 0x14(r31)
0x8176B20C  lwz      r11, 0x20(r31)
0x8176B210  cmplwi   cr6, r11, 0
0x8176B214  ble      cr6, 0x8176b2a0
0x8176B218  lwz      r11, 0x1c(r31)
0x8176B21C  cmplwi   cr6, r11, 0
0x8176B220  beq      cr6, 0x8176b27c
0x8176B224  lwz      r5, 0x80(r1)
0x8176B228  cmplwi   cr6, r5, 0
0x8176B22C  beq      cr6, 0x8176b298
0x8176B230  mr       r3, r30
0x8176B234  lwz      r4, 0x7c(r1)
0x8176B238  bl       0x8172df20
0x8176B23C  lwz      r11, 0x80(r1)
0x8176B240  mr       r5, r30
0x8176B244  li       r4, 0
0x8176B248  li       r3, 0
0x8176B24C  stbx     r26, r11, r30
0x8176B250  lwz      r6, 0x80(r1)
0x8176B254  lwz      r8, 0x20(r31)
0x8176B258  lwz      r7, 0x1c(r31)
0x8176B25C  bl       0x8171ce28
0x8176B260  cmpwi    r3, 0
0x8176B264  beq      0x8176b424
0x8176B268  lwz      r11, 0x80(r1)
0x8176B26C  lwz      r10, 0x1c(r31)
0x8176B270  slwi     r11, r11, 1
0x8176B274  sthx     r26, r11, r10
0x8176B278  b        0x8176b298
0x8176B27C  lwz      r11, 0x7c(r1)
0x8176B280  cmplwi   cr6, r11, 0
0x8176B284  beq      cr6, 0x8176b298
0x8176B288  subf     r11, r30, r11
0x8176B28C  slwi     r11, r11, 1
0x8176B290  add      r11, r11, r25
0x8176B294  stw      r11, 0x1c(r31)
0x8176B298  lwz      r11, 0x80(r1)
0x8176B29C  stw      r11, 0x20(r31)
0x8176B2A0  lwz      r11, 0x28(r31)
0x8176B2A4  cmplwi   cr6, r11, 0
0x8176B2A8  ble      cr6, 0x8176b334
0x8176B2AC  lwz      r11, 0x24(r31)
0x8176B2B0  cmplwi   cr6, r11, 0
0x8176B2B4  beq      cr6, 0x8176b310
0x8176B2B8  lwz      r5, 0x88(r1)
0x8176B2BC  cmplwi   cr6, r5, 0
0x8176B2C0  beq      cr6, 0x8176b32c
0x8176B2C4  mr       r3, r30
0x8176B2C8  lwz      r4, 0x84(r1)
0x8176B2CC  bl       0x8172df20
0x8176B2D0  lwz      r11, 0x88(r1)
0x8176B2D4  mr       r5, r30
0x8176B2D8  li       r4, 0
0x8176B2DC  li       r3, 0
0x8176B2E0  stbx     r26, r11, r30
0x8176B2E4  lwz      r6, 0x88(r1)
0x8176B2E8  lwz      r8, 0x28(r31)
0x8176B2EC  lwz      r7, 0x24(r31)
0x8176B2F0  bl       0x8171ce28
0x8176B2F4  cmpwi    r3, 0
0x8176B2F8  beq      0x8176b424
0x8176B2FC  lwz      r11, 0x88(r1)
0x8176B300  lwz      r10, 0x24(r31)
0x8176B304  slwi     r11, r11, 1
0x8176B308  sthx     r26, r11, r10
0x8176B30C  b        0x8176b32c
0x8176B310  lwz      r11, 0x84(r1)
0x8176B314  cmplwi   cr6, r11, 0
0x8176B318  beq      cr6, 0x8176b32c
0x8176B31C  subf     r11, r30, r11
0x8176B320  slwi     r11, r11, 1
0x8176B324  add      r11, r11, r25
0x8176B328  stw      r11, 0x24(r31)
0x8176B32C  lwz      r11, 0x88(r1)
0x8176B330  stw      r11, 0x28(r31)
0x8176B334  lwz      r11, 0x30(r31)
0x8176B338  cmplwi   cr6, r11, 0
0x8176B33C  ble      cr6, 0x8176b3c8
0x8176B340  lwz      r11, 0x2c(r31)
0x8176B344  cmplwi   cr6, r11, 0
0x8176B348  beq      cr6, 0x8176b3a4
0x8176B34C  lwz      r5, 0x90(r1)
0x8176B350  cmplwi   cr6, r5, 0
0x8176B354  beq      cr6, 0x8176b3c0
0x8176B358  mr       r3, r30
0x8176B35C  lwz      r4, 0x8c(r1)
0x8176B360  bl       0x8172df20
0x8176B364  lwz      r11, 0x90(r1)
0x8176B368  mr       r5, r30
0x8176B36C  li       r4, 0
0x8176B370  li       r3, 0
0x8176B374  stbx     r26, r11, r30
0x8176B378  lwz      r6, 0x90(r1)
0x8176B37C  lwz      r8, 0x30(r31)
0x8176B380  lwz      r7, 0x2c(r31)
0x8176B384  bl       0x8171ce28
0x8176B388  cmpwi    r3, 0
0x8176B38C  beq      0x8176b424
0x8176B390  lwz      r11, 0x90(r1)
0x8176B394  lwz      r10, 0x2c(r31)
0x8176B398  slwi     r11, r11, 1
0x8176B39C  sthx     r26, r11, r10
0x8176B3A0  b        0x8176b3c0
0x8176B3A4  lwz      r11, 0x8c(r1)
0x8176B3A8  cmplwi   cr6, r11, 0
0x8176B3AC  beq      cr6, 0x8176b3c0
0x8176B3B0  subf     r11, r30, r11
0x8176B3B4  slwi     r11, r11, 1
0x8176B3B8  add      r11, r11, r25
0x8176B3BC  stw      r11, 0x2c(r31)
0x8176B3C0  lwz      r11, 0x90(r1)
0x8176B3C4  stw      r11, 0x30(r31)
0x8176B3C8  lwz      r11, 0x38(r31)
0x8176B3CC  cmplwi   cr6, r11, 0
0x8176B3D0  ble      cr6, 0x8176b464
0x8176B3D4  lwz      r11, 0x34(r31)
0x8176B3D8  cmplwi   cr6, r11, 0
0x8176B3DC  beq      cr6, 0x8176b448
0x8176B3E0  lwz      r5, 0x98(r1)
0x8176B3E4  cmplwi   cr6, r5, 0
0x8176B3E8  beq      cr6, 0x8176b45c
0x8176B3EC  mr       r3, r30
0x8176B3F0  lwz      r4, 0x94(r1)
0x8176B3F4  bl       0x8172df20
0x8176B3F8  lwz      r11, 0x98(r1)
0x8176B3FC  mr       r5, r30
0x8176B400  li       r4, 0
0x8176B404  li       r3, 0
0x8176B408  stbx     r26, r11, r30
0x8176B40C  lwz      r6, 0x98(r1)
0x8176B410  lwz      r8, 0x38(r31)
0x8176B414  lwz      r7, 0x34(r31)
0x8176B418  bl       0x8171ce28
0x8176B41C  cmpwi    r3, 0
0x8176B420  bne      0x8176b434
0x8176B424  bl       0x8171c888
0x8176B428  bl       0x81722020
0x8176B42C  mr       r28, r26
0x8176B430  b        0x8176b464
0x8176B434  lwz      r11, 0x98(r1)
0x8176B438  lwz      r10, 0x34(r31)
0x8176B43C  slwi     r11, r11, 1
0x8176B440  sthx     r26, r11, r10
0x8176B444  b        0x8176b45c
0x8176B448  lwz      r11, 0x94(r1)
0x8176B44C  subf     r11, r30, r11
0x8176B450  slwi     r11, r11, 1
0x8176B454  add      r11, r11, r25
0x8176B458  stw      r11, 0x34(r31)
0x8176B45C  lwz      r11, 0x98(r1)
0x8176B460  stw      r11, 0x38(r31)
0x8176B464  cmplwi   cr6, r24, 0
0x8176B468  beq      cr6, 0x8176b484
0x8176B46C  cmplwi   cr6, r30, 0
0x8176B470  beq      cr6, 0x8176b484
0x8176B474  mr       r5, r30
0x8176B478  lwz      r4, 0(r23)
0x8176B47C  mr       r3, r24
0x8176B480  bl       0x8176d930
0x8176B484  mr       r3, r28
0x8176B488  addi     r1, r1, 0xf0
0x8176B48C  b        0x8172d404
~~~

### 0x8176B6D8 (size 1288)
- 0x8176B720 computes 0x81AC7C38

~~~asm
0x8176B6D8  mflr     r12
0x8176B6DC  bl       0x8172d3ac
0x8176B6E0  stwu     r1, -0x100(r1)
0x8176B6E4  mr       r22, r3
0x8176B6E8  mr       r23, r5
0x8176B6EC  li       r26, 0
0x8176B6F0  addi     r3, r1, 0x60
0x8176B6F4  li       r5, 0x3c
0x8176B6F8  mr       r30, r4
0x8176B6FC  mr       r25, r6
0x8176B700  mr       r24, r7
0x8176B704  mr       r27, r26
0x8176B708  mr       r29, r26
0x8176B70C  li       r28, 1
0x8176B710  li       r31, 1
0x8176B714  bl       0x8172d590
0x8176B718  lwz      r10, 0(r22)
0x8176B71C  lis      r11, -0x7e54
0x8176B720  addi     r11, r11, 0x7c38
0x8176B724  slwi     r10, r10, 2
0x8176B728  add      r11, r10, r11
0x8176B72C  lwz      r11, -4(r11)
0x8176B730  addi     r21, r11, 8
0x8176B734  cmpwi    cr6, r28, 0
0x8176B738  bne      cr6, 0x8176b9dc
0x8176B73C  cmpwi    cr6, r31, 0
0x8176B740  beq      cr6, 0x8176baf0
0x8176B744  mr       r5, r29
0x8176B748  lwz      r4, 0(r22)
0x8176B74C  mr       r3, r21
0x8176B750  bl       0x8176db88
0x8176B754  or.      r27, r3, r3
0x8176B758  beq      0x8176bba0
0x8176B75C  mr       r5, r29
0x8176B760  li       r4, 0
0x8176B764  mr       r3, r27
0x8176B768  bl       0x8172d4f0
0x8176B76C  lwz      r11, 0x64(r1)
0x8176B770  mr       r31, r27
0x8176B774  cmplwi   cr6, r11, 0
0x8176B778  beq      cr6, 0x8176b7d8
0x8176B77C  lwz      r6, 0x68(r1)
0x8176B780  cmplwi   cr6, r6, 0
0x8176B784  bne      cr6, 0x8176b79c
0x8176B788  lwz      r3, 4(r30)
0x8176B78C  bl       0x8172daf0
0x8176B790  mr       r6, r3
0x8176B794  cmplwi   cr6, r3, 0
0x8176B798  beq      cr6, 0x8176b7d8
0x8176B79C  addi     r8, r6, 1
0x8176B7A0  lwz      r5, 4(r30)
0x8176B7A4  li       r10, 0
0x8176B7A8  li       r9, 0
0x8176B7AC  mr       r7, r27
0x8176B7B0  li       r4, 0
0x8176B7B4  li       r3, 0
0x8176B7B8  bl       0x817221a8
0x8176B7BC  cmplwi   r3, 0
0x8176B7C0  beq      0x8176bba8
0x8176B7C4  stw      r27, 0x64(r1)
0x8176B7C8  stbx     r26, r3, r27
0x8176B7CC  lwz      r11, 0x64(r1)
0x8176B7D0  add      r11, r11, r3
0x8176B7D4  addi     r31, r11, 1
0x8176B7D8  lwz      r11, 0x70(r1)
0x8176B7DC  cmplwi   cr6, r11, 0
0x8176B7E0  beq      cr6, 0x8176b840
0x8176B7E4  lwz      r6, 0x74(r1)
0x8176B7E8  cmplwi   cr6, r6, 0
0x8176B7EC  bne      cr6, 0x8176b804
0x8176B7F0  lwz      r3, 0x10(r30)
0x8176B7F4  bl       0x8172daf0
0x8176B7F8  mr       r6, r3
0x8176B7FC  cmplwi   cr6, r3, 0
0x8176B800  beq      cr6, 0x8176b840
0x8176B804  addi     r8, r6, 1
0x8176B808  lwz      r5, 0x10(r30)
0x8176B80C  li       r10, 0
0x8176B810  li       r9, 0
0x8176B814  mr       r7, r31
0x8176B818  li       r4, 0
0x8176B81C  li       r3, 0
0x8176B820  bl       0x817221a8
0x8176B824  cmplwi   r3, 0
0x8176B828  beq      0x8176bba8
0x8176B82C  stw      r31, 0x70(r1)
0x8176B830  stbx     r26, r3, r31
0x8176B834  lwz      r11, 0x70(r1)
0x8176B838  add      r11, r11, r3
0x8176B83C  addi     r31, r11, 1
0x8176B840  lwz      r11, 0x7c(r1)
0x8176B844  cmplwi   cr6, r11, 0
0x8176B848  beq      cr6, 0x8176b8a8
0x8176B84C  lwz      r6, 0x80(r1)
0x8176B850  cmplwi   cr6, r6, 0
0x8176B854  bne      cr6, 0x8176b86c
0x8176B858  lwz      r3, 0x1c(r30)
0x8176B85C  bl       0x8172daf0
0x8176B860  mr       r6, r3
0x8176B864  cmplwi   cr6, r3, 0
0x8176B868  beq      cr6, 0x8176b8a8
0x8176B86C  addi     r8, r6, 1
0x8176B870  lwz      r5, 0x1c(r30)
0x8176B874  li       r10, 0
0x8176B878  li       r9, 0
0x8176B87C  mr       r7, r31
0x8176B880  li       r4, 0
0x8176B884  li       r3, 0
0x8176B888  bl       0x817221a8
0x8176B88C  cmplwi   r3, 0
0x8176B890  beq      0x8176bba8
0x8176B894  stw      r31, 0x7c(r1)
0x8176B898  stbx     r26, r3, r31
0x8176B89C  lwz      r11, 0x7c(r1)
0x8176B8A0  add      r11, r11, r3
0x8176B8A4  addi     r31, r11, 1
0x8176B8A8  lwz      r11, 0x84(r1)
0x8176B8AC  cmplwi   cr6, r11, 0
0x8176B8B0  beq      cr6, 0x8176b910
0x8176B8B4  lwz      r6, 0x88(r1)
0x8176B8B8  cmplwi   cr6, r6, 0
0x8176B8BC  bne      cr6, 0x8176b8d4
0x8176B8C0  lwz      r3, 0x24(r30)
0x8176B8C4  bl       0x8172daf0
0x8176B8C8  mr       r6, r3
0x8176B8CC  cmplwi   cr6, r3, 0
0x8176B8D0  beq      cr6, 0x8176b910
0x8176B8D4  addi     r8, r6, 1
0x8176B8D8  lwz      r5, 0x24(r30)
0x8176B8DC  li       r10, 0
0x8176B8E0  li       r9, 0
0x8176B8E4  mr       r7, r31
0x8176B8E8  li       r4, 0
0x8176B8EC  li       r3, 0
0x8176B8F0  bl       0x817221a8
0x8176B8F4  cmplwi   r3, 0
0x8176B8F8  beq      0x8176bba8
0x8176B8FC  stw      r31, 0x84(r1)
0x8176B900  stbx     r26, r3, r31
0x8176B904  lwz      r11, 0x84(r1)
0x8176B908  add      r11, r11, r3
0x8176B90C  addi     r31, r11, 1
0x8176B910  lwz      r11, 0x8c(r1)
0x8176B914  cmplwi   cr6, r11, 0
0x8176B918  beq      cr6, 0x8176b978
0x8176B91C  lwz      r6, 0x90(r1)
0x8176B920  cmplwi   cr6, r6, 0
0x8176B924  bne      cr6, 0x8176b93c
0x8176B928  lwz      r3, 0x2c(r30)
0x8176B92C  bl       0x8172daf0
0x8176B930  mr       r6, r3
0x8176B934  cmplwi   cr6, r3, 0
0x8176B938  beq      cr6, 0x8176b978
0x8176B93C  addi     r8, r6, 1
0x8176B940  lwz      r5, 0x2c(r30)
0x8176B944  li       r10, 0
0x8176B948  li       r9, 0
0x8176B94C  mr       r7, r31
0x8176B950  li       r4, 0
0x8176B954  li       r3, 0
0x8176B958  bl       0x817221a8
0x8176B95C  cmplwi   r3, 0
0x8176B960  beq      0x8176bba8
0x8176B964  stw      r31, 0x8c(r1)
0x8176B968  stbx     r26, r3, r31
0x8176B96C  lwz      r11, 0x8c(r1)
0x8176B970  add      r11, r11, r3
0x8176B974  addi     r31, r11, 1
0x8176B978  lwz      r11, 0x94(r1)
0x8176B97C  cmplwi   cr6, r11, 0
0x8176B980  beq      cr6, 0x8176b9d4
0x8176B984  lwz      r6, 0x98(r1)
0x8176B988  cmplwi   cr6, r6, 0
0x8176B98C  bne      cr6, 0x8176b9a4
0x8176B990  lwz      r3, 0x34(r30)
0x8176B994  bl       0x8172daf0
0x8176B998  mr       r6, r3
0x8176B99C  cmplwi   cr6, r3, 0
0x8176B9A0  beq      cr6, 0x8176b9d4
0x8176B9A4  addi     r8, r6, 1
0x8176B9A8  lwz      r5, 0x34(r30)
0x8176B9AC  li       r10, 0
0x8176B9B0  li       r9, 0
0x8176B9B4  mr       r7, r31
0x8176B9B8  li       r4, 0
0x8176B9BC  li       r3, 0
0x8176B9C0  bl       0x817221a8
0x8176B9C4  cmplwi   r3, 0
0x8176B9C8  beq      0x8176bba8
0x8176B9CC  stw      r31, 0x94(r1)
0x8176B9D0  stbx     r26, r3, r31
0x8176B9D4  mr       r31, r26
0x8176B9D8  b        0x8176b734
0x8176B9DC  lwz      r3, 4(r30)
0x8176B9E0  cmplwi   cr6, r3, 0
0x8176B9E4  beq      cr6, 0x8176ba08
0x8176B9E8  lwz      r11, 8(r30)
0x8176B9EC  cmplwi   cr6, r11, 0
0x8176B9F0  bne      cr6, 0x8176b9fc
0x8176B9F4  bl       0x8172daf0
0x8176B9F8  b        0x8176ba00
0x8176B9FC  mr       r3, r11
0x8176BA00  add      r11, r3, r29
0x8176BA04  addi     r29, r11, 1
0x8176BA08  lwz      r3, 0x10(r30)
0x8176BA0C  cmplwi   cr6, r3, 0
0x8176BA10  beq      cr6, 0x8176ba34
0x8176BA14  lwz      r11, 0x14(r30)
0x8176BA18  cmplwi   cr6, r11, 0
0x8176BA1C  bne      cr6, 0x8176ba28
0x8176BA20  bl       0x8172daf0
0x8176BA24  b        0x8176ba2c
0x8176BA28  mr       r3, r11
0x8176BA2C  add      r11, r3, r29
0x8176BA30  addi     r29, r11, 1
0x8176BA34  lwz      r3, 0x1c(r30)
0x8176BA38  cmplwi   cr6, r3, 0
0x8176BA3C  beq      cr6, 0x8176ba60
0x8176BA40  lwz      r11, 0x20(r30)
0x8176BA44  cmplwi   cr6, r11, 0
0x8176BA48  bne      cr6, 0x8176ba54
0x8176BA4C  bl       0x8172daf0
0x8176BA50  b        0x8176ba58
0x8176BA54  mr       r3, r11
0x8176BA58  add      r11, r3, r29
0x8176BA5C  addi     r29, r11, 1
0x8176BA60  lwz      r3, 0x24(r30)
0x8176BA64  cmplwi   cr6, r3, 0
0x8176BA68  beq      cr6, 0x8176ba8c
0x8176BA6C  lwz      r11, 0x28(r30)
0x8176BA70  cmplwi   cr6, r11, 0
0x8176BA74  bne      cr6, 0x8176ba80
0x8176BA78  bl       0x8172daf0
0x8176BA7C  b        0x8176ba84
0x8176BA80  mr       r3, r11
0x8176BA84  add      r11, r3, r29
0x8176BA88  addi     r29, r11, 1
0x8176BA8C  lwz      r3, 0x2c(r30)
0x8176BA90  cmplwi   cr6, r3, 0
0x8176BA94  beq      cr6, 0x8176bab8
0x8176BA98  lwz      r11, 0x30(r30)
0x8176BA9C  cmplwi   cr6, r11, 0
0x8176BAA0  bne      cr6, 0x8176baac
0x8176BAA4  bl       0x8172daf0
0x8176BAA8  b        0x8176bab0
0x8176BAAC  mr       r3, r11
0x8176BAB0  add      r11, r3, r29
0x8176BAB4  addi     r29, r11, 1
0x8176BAB8  lwz      r3, 0x34(r30)
0x8176BABC  cmplwi   cr6, r3, 0
0x8176BAC0  beq      cr6, 0x8176bae4
0x8176BAC4  lwz      r11, 0x38(r30)
0x8176BAC8  cmplwi   cr6, r11, 0
0x8176BACC  bne      cr6, 0x8176bad8
0x8176BAD0  bl       0x8172daf0
0x8176BAD4  b        0x8176badc
0x8176BAD8  mr       r3, r11
0x8176BADC  add      r11, r3, r29
0x8176BAE0  addi     r29, r11, 1
0x8176BAE4  mulli    r29, r29, 3
0x8176BAE8  mr       r28, r26
0x8176BAEC  b        0x8176b734
0x8176BAF0  lwz      r11, 0(r24)
0x8176BAF4  addi     r7, r1, 0x50
0x8176BAF8  mr       r6, r25
0x8176BAFC  mr       r5, r23
0x8176BB00  addi     r4, r1, 0x60
0x8176BB04  mr       r3, r22
0x8176BB08  stw      r11, 0x50(r1)
0x8176BB0C  bl       0x8176b490
0x8176BB10  or.      r30, r3, r3
0x8176BB14  bne      0x8176bb30
0x8176BB18  bl       0x8171c888
0x8176BB1C  cmplwi   cr6, r3, 0x7a
0x8176BB20  bne      cr6, 0x8176bbac
0x8176BB24  lwz      r11, 0x50(r1)
0x8176BB28  stw      r11, 0(r24)
0x8176BB2C  b        0x8176bbac
0x8176BB30  lwz      r11, 0(r24)
0x8176BB34  lwz      r31, 0x50(r1)
0x8176BB38  cmplwi   cr6, r11, 0
0x8176BB3C  ble      cr6, 0x8176bb98
0x8176BB40  cmplwi   cr6, r31, 0
0x8176BB44  beq      cr6, 0x8176bb98
0x8176BB48  mr       r5, r31
0x8176BB4C  mr       r4, r25
0x8176BB50  mr       r3, r27
0x8176BB54  bl       0x8172df20
0x8176BB58  lwz      r11, 0(r24)
0x8176BB5C  li       r4, 0
0x8176BB60  mr       r3, r25
0x8176BB64  slwi     r5, r11, 1
0x8176BB68  bl       0x8172d4f0
0x8176BB6C  mr       r7, r25
0x8176BB70  mr       r6, r31
0x8176BB74  lwz      r8, 0(r24)
0x8176BB78  mr       r5, r27
0x8176BB7C  li       r4, 0
0x8176BB80  li       r3, 0
0x8176BB84  bl       0x8171ce28
0x8176BB88  cmpwi    r3, 0
0x8176BB8C  beq      0x8176bba8
0x8176BB90  slwi     r11, r31, 1
0x8176BB94  sthx     r26, r11, r25
0x8176BB98  stw      r31, 0(r24)
0x8176BB9C  b        0x8176bbb4
0x8176BBA0  li       r3, 8
0x8176BBA4  b        0x8176bbac
0x8176BBA8  bl       0x8171c888
0x8176BBAC  mr       r30, r26
0x8176BBB0  bl       0x81722020
0x8176BBB4  cmplwi   cr6, r21, 0
0x8176BBB8  beq      cr6, 0x8176bbd4
0x8176BBBC  cmplwi   cr6, r27, 0
0x8176BBC0  beq      cr6, 0x8176bbd4
0x8176BBC4  mr       r5, r27
0x8176BBC8  lwz      r4, 0(r22)
0x8176BBCC  mr       r3, r21
0x8176BBD0  bl       0x8176d930
0x8176BBD4  mr       r3, r30
0x8176BBD8  addi     r1, r1, 0x100
0x8176BBDC  b        0x8172d3fc
~~~

### 0x8176BD28 (size 84)
- 0x8176BD4C computes 0x81AC7C38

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

### 0x8176BE88 (size 64)
- 0x8176BE9C computes 0x81AC7C38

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

### 0x8176BEF8 (size 292)
- 0x8176BF20 computes 0x81AC7C38

~~~asm
0x8176BEF8  mflr     r12
0x8176BEFC  bl       0x8172d3c0
0x8176BF00  stwu     r1, -0x90(r1)
0x8176BF04  mr       r31, r3
0x8176BF08  mr       r27, r5
0x8176BF0C  li       r26, 0
0x8176BF10  addi     r28, r3, -1
0x8176BF14  bl       0x81769bb8
0x8176BF18  lis      r11, -0x7e54
0x8176BF1C  slwi     r10, r31, 2
0x8176BF20  addi     r11, r11, 0x7c38
0x8176BF24  add      r30, r10, r11
0x8176BF28  lwz      r29, -4(r30)
0x8176BF2C  cmplwi   cr6, r29, 0
0x8176BF30  bne      cr6, 0x8176bfd0
0x8176BF34  mr       r3, r31
0x8176BF38  bl       0x81769d10
0x8176BF3C  or.      r31, r3, r3
0x8176BF40  bne      0x8176bf4c
0x8176BF44  li       r29, 0xe
0x8176BF48  b        0x8176bf98
0x8176BF4C  mr       r3, r31
0x8176BF50  bl       0x8176bc40
0x8176BF54  or.      r29, r3, r3
0x8176BF58  bne      0x8176bf98
0x8176BF5C  stw      r31, -4(r30)
0x8176BF60  mr       r4, r28
0x8176BF64  mr       r3, r27
0x8176BF68  li       r26, 1
0x8176BF6C  bl       0x819638c0
0x8176BF70  cmpwi    r3, 0
0x8176BF74  bne      0x8176bff0
0x8176BF78  mr       r4, r28
0x8176BF7C  li       r3, 3
0x8176BF80  bl       0x81963920
0x8176BF84  li       r11, 0
0x8176BF88  stw      r11, -4(r30)
0x8176BF8C  lwz      r11, 4(r31)
0x8176BF90  addi     r11, r11, -1
0x8176BF94  stw      r11, 4(r31)
0x8176BF98  lis      r10, -0x7e54
0x8176BF9C  li       r11, 0
0x8176BFA0  stw      r11, 0x7c34(r10)
0x8176BFA4  bl       0x81a722c4
0x8176BFA8  cmplwi   cr6, r31, 0
0x8176BFAC  beq      cr6, 0x8176bfc8
0x8176BFB0  cmpwi    cr6, r26, 0
0x8176BFB4  beq      cr6, 0x8176bfc0
0x8176BFB8  lwz      r3, 0(r31)
0x8176BFBC  bl       0x81742440
0x8176BFC0  mr       r3, r31
0x8176BFC4  bl       0x81769db0
0x8176BFC8  li       r31, 0
0x8176BFCC  b        0x8176c008
0x8176BFD0  cmplwi   cr6, r27, 0
0x8176BFD4  beq      cr6, 0x8176bfe4
0x8176BFD8  mr       r4, r28
0x8176BFDC  mr       r3, r27
0x8176BFE0  bl       0x81963840
0x8176BFE4  lwz      r11, 4(r29)
0x8176BFE8  addi     r11, r11, 1
0x8176BFEC  stw      r11, 4(r29)
0x8176BFF0  lis      r10, -0x7e54
0x8176BFF4  li       r11, 0
0x8176BFF8  stw      r11, 0x7c34(r10)
0x8176BFFC  bl       0x81a722c4
0x8176C000  li       r31, 1
0x8176C004  li       r29, 0
0x8176C008  mr       r3, r29
0x8176C00C  bl       0x81722020
0x8176C010  mr       r3, r31
0x8176C014  addi     r1, r1, 0x90
0x8176C018  b        0x8172d410
~~~

### 0x8176C020 (size 148)
- 0x8176C040 computes 0x81AC7C38

~~~asm
0x8176C020  mflr     r12
0x8176C024  bl       0x8172d3cc
0x8176C028  stwu     r1, -0x70(r1)
0x8176C02C  mr       r31, r3
0x8176C030  addi     r29, r3, -1
0x8176C034  bl       0x81769bb8
0x8176C038  lis      r11, -0x7e54
0x8176C03C  slwi     r10, r31, 2
0x8176C040  addi     r11, r11, 0x7c38
0x8176C044  add      r30, r10, r11
0x8176C048  lwz      r31, -4(r30)
0x8176C04C  cmplwi   cr6, r31, 0
0x8176C050  beq      cr6, 0x8176c090
0x8176C054  lwz      r11, 4(r31)
0x8176C058  addic.   r11, r11, -1
0x8176C05C  stw      r11, 4(r31)
0x8176C060  bne      0x8176c088
0x8176C064  mr       r4, r29
0x8176C068  li       r3, 3
0x8176C06C  bl       0x81963920
0x8176C070  li       r11, 0
0x8176C074  stw      r11, -4(r30)
0x8176C078  lwz      r3, 0(r31)
0x8176C07C  bl       0x81742440
0x8176C080  mr       r3, r31
0x8176C084  bl       0x81769db0
0x8176C088  li       r31, 0
0x8176C08C  b        0x8176c094
0x8176C090  li       r31, 0x2f8c
0x8176C094  lis      r10, -0x7e54
0x8176C098  li       r11, 0
0x8176C09C  stw      r11, 0x7c34(r10)
0x8176C0A0  bl       0x81a722c4
0x8176C0A4  mr       r3, r31
0x8176C0A8  bl       0x81722020
0x8176C0AC  addi     r1, r1, 0x70
0x8176C0B0  b        0x8172d41c
~~~

### 0x8176C0B8 (size 124)
- 0x8176C0D0 computes 0x81AC7C38

~~~asm
0x8176C0B8  mflr     r12
0x8176C0BC  bl       0x8172d3c8
0x8176C0C0  stwu     r1, -0x80(r1)
0x8176C0C4  bl       0x81769bb8
0x8176C0C8  lis      r11, -0x7e54
0x8176C0CC  li       r4, 0
0x8176C0D0  addi     r31, r11, 0x7c38
0x8176C0D4  li       r30, 4
0x8176C0D8  addi     r28, r4, 1
0x8176C0DC  cmpwi    cr6, r28, 2
0x8176C0E0  beq      cr6, 0x8176c108
0x8176C0E4  lwz      r29, 0(r31)
0x8176C0E8  cmplwi   cr6, r29, 0
0x8176C0EC  beq      cr6, 0x8176c108
0x8176C0F0  li       r3, 0
0x8176C0F4  bl       0x81963920
0x8176C0F8  lwz      r3, 0(r29)
0x8176C0FC  bl       0x81742440
0x8176C100  li       r11, 0
0x8176C104  stw      r11, 0(r31)
0x8176C108  addic.   r30, r30, -1
0x8176C10C  mr       r4, r28
0x8176C110  addi     r31, r31, 4
0x8176C114  bne      0x8176c0d8
0x8176C118  lis      r10, -0x7e54
0x8176C11C  li       r11, 0
0x8176C120  stw      r11, 0x7c34(r10)
0x8176C124  bl       0x81a722c4
0x8176C128  bl       0x816d6298
0x8176C12C  addi     r1, r1, 0x80
0x8176C130  b        0x8172d418
~~~

### 0x8176C138 (size 92)
- 0x8176C154 computes 0x81AC7C38

~~~asm
0x8176C138  mflr     r12
0x8176C13C  stw      r12, -8(r1)
0x8176C140  std      r31, -0x10(r1)
0x8176C144  stwu     r1, -0x70(r1)
0x8176C148  lis      r11, -0x7e54
0x8176C14C  stw      r10, 0x5c(r1)
0x8176C150  slwi     r10, r3, 2
0x8176C154  addi     r11, r11, 0x7c38
0x8176C158  li       r3, 0
0x8176C15C  add      r11, r10, r11
0x8176C160  li       r10, 0
0x8176C164  stw      r3, 0x54(r1)
0x8176C168  lwz      r3, -4(r11)
0x8176C16C  bl       0x8176a398
0x8176C170  mr       r31, r3
0x8176C174  bl       0x8171c888
0x8176C178  bl       0x81722020
0x8176C17C  mr       r3, r31
0x8176C180  addi     r1, r1, 0x70
0x8176C184  lwz      r12, -8(r1)
0x8176C188  mtlr     r12
0x8176C18C  ld       r31, -0x10(r1)
0x8176C190  blr      
~~~

### 0x8176E1F0 (size 356)
- 0x8176E20C computes 0x81AC7C38

~~~asm
0x8176E1F0  mflr     r12
0x8176E1F4  bl       0x8172d3bc
0x8176E1F8  stwu     r1, -0x90(r1)
0x8176E1FC  mr       r27, r4
0x8176E200  lwz      r4, 0x10(r3)
0x8176E204  lis      r11, -0x7e54
0x8176E208  mr       r31, r3
0x8176E20C  addi     r30, r11, 0x7c38
0x8176E210  slwi     r11, r4, 2
0x8176E214  mr       r26, r5
0x8176E218  add      r11, r11, r30
0x8176E21C  li       r5, 0x40
0x8176E220  mr       r28, r6
0x8176E224  li       r25, 0
0x8176E228  lwz      r11, -4(r11)
0x8176E22C  addi     r3, r11, 8
0x8176E230  bl       0x8176db88
0x8176E234  stw      r3, 0(r28)
0x8176E238  cmplwi   r3, 0
0x8176E23C  bne      0x8176e248
0x8176E240  li       r25, 8
0x8176E244  b        0x8176e2dc
0x8176E248  li       r5, 0x40
0x8176E24C  li       r4, 0
0x8176E250  bl       0x8172d4f0
0x8176E254  lwz      r9, 0(r28)
0x8176E258  li       r11, 4
0x8176E25C  li       r10, 1
0x8176E260  cmplwi   cr6, r27, 0
0x8176E264  stw      r11, 0(r9)
0x8176E268  lwz      r11, 0(r28)
0x8176E26C  stw      r10, 4(r11)
0x8176E270  beq      cr6, 0x8176e31c
0x8176E274  cmplwi   cr6, r26, 0
0x8176E278  beq      cr6, 0x8176e31c
0x8176E27C  lwz      r4, 0x10(r31)
0x8176E280  li       r5, 4
0x8176E284  slwi     r11, r4, 2
0x8176E288  add      r11, r11, r30
0x8176E28C  lwz      r11, -4(r11)
0x8176E290  addi     r3, r11, 8
0x8176E294  bl       0x8176db88
0x8176E298  or.      r29, r3, r3
0x8176E29C  beq      0x8176e240
0x8176E2A0  mr       r6, r29
0x8176E2A4  mr       r5, r26
0x8176E2A8  mr       r4, r27
0x8176E2AC  li       r3, 1
0x8176E2B0  bl       0x81953a08
0x8176E2B4  cmpwi    r3, 0
0x8176E2B8  bne      0x8176e30c
0x8176E2BC  lwz      r4, 0x10(r31)
0x8176E2C0  mr       r5, r29
0x8176E2C4  li       r25, 0x2f8f
0x8176E2C8  slwi     r11, r4, 2
0x8176E2CC  add      r11, r11, r30
0x8176E2D0  lwz      r11, -4(r11)
0x8176E2D4  addi     r3, r11, 8
0x8176E2D8  bl       0x8176d930
0x8176E2DC  lwz      r5, 0(r28)
0x8176E2E0  cmplwi   cr6, r5, 0
0x8176E2E4  beq      cr6, 0x8176e348
0x8176E2E8  lwz      r4, 0x10(r31)
0x8176E2EC  slwi     r11, r4, 2
0x8176E2F0  add      r11, r11, r30
0x8176E2F4  lwz      r11, -4(r11)
0x8176E2F8  addi     r3, r11, 8
0x8176E2FC  bl       0x8176d930
0x8176E300  li       r11, 0
0x8176E304  stw      r11, 0(r28)
0x8176E308  b        0x8176e348
0x8176E30C  lwz      r11, 0(r28)
0x8176E310  stw      r29, 8(r11)
0x8176E314  lwz      r3, 0(r29)
0x8176E318  bl       0x81953b88
0x8176E31C  lwz      r11, 0x48(r31)
0x8176E320  cmplwi   cr6, r11, 0
0x8176E324  beq      cr6, 0x8176e330
0x8176E328  lwz      r10, 0(r28)
0x8176E32C  stw      r11, 0x30(r10)
0x8176E330  lwz      r11, 0(r28)
0x8176E334  lwz      r10, 0x54(r31)
0x8176E338  stw      r10, 0x34(r11)
0x8176E33C  lwz      r11, 0x58(r31)
0x8176E340  lwz      r10, 0(r28)
0x8176E344  stw      r11, 0x38(r10)
0x8176E348  mr       r3, r25
0x8176E34C  addi     r1, r1, 0x90
0x8176E350  b        0x8172d40c
~~~

### 0x8176E358 (size 184)
- 0x8176E374 computes 0x81AC7C38

~~~asm
0x8176E358  mflr     r12
0x8176E35C  bl       0x8172d3cc
0x8176E360  stwu     r1, -0x70(r1)
0x8176E364  lwz      r5, 0x40(r3)
0x8176E368  lis      r11, -0x7e54
0x8176E36C  mr       r31, r3
0x8176E370  mr       r29, r4
0x8176E374  addi     r30, r11, 0x7c38
0x8176E378  cmplwi   cr6, r5, 0
0x8176E37C  beq      cr6, 0x8176e3a0
0x8176E380  lwz      r4, 0x10(r3)
0x8176E384  slwi     r11, r4, 2
0x8176E388  add      r11, r11, r30
0x8176E38C  lwz      r11, -4(r11)
0x8176E390  addi     r3, r11, 8
0x8176E394  bl       0x8176d930
0x8176E398  li       r11, 0
0x8176E39C  stw      r11, 0x40(r31)
0x8176E3A0  cmplwi   cr6, r29, 0
0x8176E3A4  beq      cr6, 0x8176e408
0x8176E3A8  mr       r11, r29
0x8176E3AC  lbz      r10, 0(r11)
0x8176E3B0  addi     r11, r11, 1
0x8176E3B4  cmplwi   cr6, r10, 0
0x8176E3B8  bne      cr6, 0x8176e3ac
0x8176E3BC  lwz      r4, 0x10(r31)
0x8176E3C0  subf     r11, r29, r11
0x8176E3C4  slwi     r10, r4, 2
0x8176E3C8  addi     r11, r11, -1
0x8176E3CC  add      r10, r10, r30
0x8176E3D0  slwi     r11, r11, 0
0x8176E3D4  addi     r5, r11, 1
0x8176E3D8  lwz      r11, -4(r10)
0x8176E3DC  addi     r3, r11, 8
0x8176E3E0  bl       0x8176db88
0x8176E3E4  stw      r3, 0x40(r31)
0x8176E3E8  cmplwi   r3, 0
0x8176E3EC  beq      0x8176e408
0x8176E3F0  addi     r11, r29, -1
0x8176E3F4  addi     r10, r3, -1
0x8176E3F8  lbzu     r9, 1(r11)
0x8176E3FC  extsb.   r8, r9
0x8176E400  stbu     r9, 1(r10)
0x8176E404  bne      0x8176e3f8
0x8176E408  addi     r1, r1, 0x70
0x8176E40C  b        0x8172d41c
~~~

### 0x8176E410 (size 92)
- 0x8176E42C computes 0x81AC7C38

~~~asm
0x8176E410  mflr     r12
0x8176E414  bl       0x8172d3cc
0x8176E418  stwu     r1, -0x70(r1)
0x8176E41C  mr       r29, r4
0x8176E420  lwz      r4, 0x10(r3)
0x8176E424  lis      r11, -0x7e54
0x8176E428  slwi     r10, r4, 2
0x8176E42C  addi     r11, r11, 0x7c38
0x8176E430  mr       r31, r3
0x8176E434  add      r11, r10, r11
0x8176E438  mr       r30, r5
0x8176E43C  lwz      r11, -4(r11)
0x8176E440  addi     r3, r11, 8
0x8176E444  bl       0x8176db88
0x8176E448  stw      r3, 0x4c(r31)
0x8176E44C  cmplwi   r3, 0
0x8176E450  beq      0x8176e464
0x8176E454  mr       r5, r30
0x8176E458  mr       r4, r29
0x8176E45C  bl       0x8172d590
0x8176E460  stw      r30, 0x50(r31)
0x8176E464  addi     r1, r1, 0x70
0x8176E468  b        0x8172d41c
~~~

### 0x8176E470 (size 176)
- 0x8176E494 computes 0x81AC7C38

~~~asm
0x8176E470  mflr     r12
0x8176E474  bl       0x8172d3c4
0x8176E478  stwu     r1, -0x80(r1)
0x8176E47C  mr       r30, r5
0x8176E480  lwz      r5, 0x28(r3)
0x8176E484  lis      r11, -0x7e54
0x8176E488  mr       r31, r3
0x8176E48C  mr       r28, r4
0x8176E490  mr       r27, r6
0x8176E494  addi     r29, r11, 0x7c38
0x8176E498  cmplwi   cr6, r5, 0
0x8176E49C  beq      cr6, 0x8176e4b8
0x8176E4A0  lwz      r4, 0x10(r3)
0x8176E4A4  slwi     r11, r4, 2
0x8176E4A8  add      r11, r11, r29
0x8176E4AC  lwz      r11, -4(r11)
0x8176E4B0  addi     r3, r11, 8
0x8176E4B4  bl       0x8176d930
0x8176E4B8  cmplwi   cr6, r28, 0
0x8176E4BC  beq      cr6, 0x8176e50c
0x8176E4C0  lwz      r4, 0x10(r31)
0x8176E4C4  addi     r5, r30, 1
0x8176E4C8  slwi     r11, r4, 2
0x8176E4CC  add      r11, r11, r29
0x8176E4D0  lwz      r11, -4(r11)
0x8176E4D4  addi     r3, r11, 8
0x8176E4D8  bl       0x8176db88
0x8176E4DC  stw      r3, 0x28(r31)
0x8176E4E0  cmplwi   r3, 0
0x8176E4E4  bne      0x8176e4f0
0x8176E4E8  li       r3, 8
0x8176E4EC  b        0x8176e514
0x8176E4F0  mr       r5, r30
0x8176E4F4  mr       r4, r28
0x8176E4F8  bl       0x8172d590
0x8176E4FC  lwz      r11, 0x28(r31)
0x8176E500  li       r3, 0
0x8176E504  stbx     r3, r30, r11
0x8176E508  b        0x8176e514
0x8176E50C  li       r3, 0
0x8176E510  stw      r3, 0x28(r31)
0x8176E514  stw      r27, 0x2c(r31)
0x8176E518  addi     r1, r1, 0x80
0x8176E51C  b        0x8172d414
~~~

### 0x8176E520 (size 192)
- 0x8176E534 computes 0x81AC7C38

~~~asm
0x8176E520  mflr     r12
0x8176E524  bl       0x8172d3c4
0x8176E528  stwu     r1, -0x80(r1)
0x8176E52C  lis      r11, -0x7e54
0x8176E530  slwi     r9, r3, 2
0x8176E534  addi     r10, r11, 0x7c38
0x8176E538  mr       r30, r3
0x8176E53C  add      r10, r9, r10
0x8176E540  mr       r29, r4
0x8176E544  mr       r11, r4
0x8176E548  lwz      r10, -4(r10)
0x8176E54C  addi     r27, r10, 8
0x8176E550  lbz      r10, 0(r11)
0x8176E554  addi     r11, r11, 1
0x8176E558  cmplwi   cr6, r10, 0
0x8176E55C  bne      cr6, 0x8176e550
0x8176E560  subf     r11, r29, r11
0x8176E564  mr       r4, r30
0x8176E568  addi     r11, r11, -1
0x8176E56C  mr       r3, r27
0x8176E570  slwi     r11, r11, 0
0x8176E574  addi     r28, r11, 1
0x8176E578  addi     r5, r28, 0xa4
0x8176E57C  bl       0x8176db88
0x8176E580  or.      r31, r3, r3
0x8176E584  beq      0x8176e5d4
0x8176E588  mr       r4, r30
0x8176E58C  mr       r3, r31
0x8176E590  bl       0x8176e168
0x8176E594  li       r5, 0
0x8176E598  li       r4, 0
0x8176E59C  addi     r3, r31, 0x14
0x8176E5A0  bl       0x8185f880
0x8176E5A4  cmpwi    r3, 0
0x8176E5A8  beq      0x8176e5c4
0x8176E5AC  mr       r5, r31
0x8176E5B0  mr       r4, r30
0x8176E5B4  mr       r3, r27
0x8176E5B8  bl       0x8176d930
0x8176E5BC  li       r31, 0
0x8176E5C0  b        0x8176e5d4
0x8176E5C4  mr       r5, r28
0x8176E5C8  mr       r4, r29
0x8176E5CC  addi     r3, r31, 0xa4
0x8176E5D0  bl       0x8172d590
0x8176E5D4  mr       r3, r31
0x8176E5D8  addi     r1, r1, 0x80
0x8176E5DC  b        0x8172d414
~~~

### 0x8176E5E0 (size 236)
- 0x8176E644 computes 0x81AC7C38

~~~asm
0x8176E5E0  mflr     r12
0x8176E5E4  bl       0x8172d3c8
0x8176E5E8  stwu     r1, -0x80(r1)
0x8176E5EC  addi     r28, r3, 0x14
0x8176E5F0  mr       r31, r3
0x8176E5F4  mr       r3, r28
0x8176E5F8  bl       0x8185f9e0
0x8176E5FC  li       r6, 0
0x8176E600  li       r5, 0
0x8176E604  li       r4, 0
0x8176E608  mr       r3, r31
0x8176E60C  bl       0x8176e470
0x8176E610  lwz      r11, 0x34(r31)
0x8176E614  lwz      r10, 0x30(r31)
0x8176E618  addi     r30, r31, 0x30
0x8176E61C  li       r29, 0
0x8176E620  or.      r11, r11, r10
0x8176E624  beq      0x8176e638
0x8176E628  mr       r3, r30
0x8176E62C  bl       0x81961da8
0x8176E630  stw      r29, 0(r30)
0x8176E634  stw      r29, 4(r30)
0x8176E638  lwz      r5, 0x40(r31)
0x8176E63C  lis      r11, -0x7e54
0x8176E640  cmplwi   cr6, r5, 0
0x8176E644  addi     r30, r11, 0x7c38
0x8176E648  beq      cr6, 0x8176e664
0x8176E64C  lwz      r4, 0x10(r31)
0x8176E650  slwi     r11, r4, 2
0x8176E654  add      r11, r11, r30
0x8176E658  lwz      r11, -4(r11)
0x8176E65C  addi     r3, r11, 8
0x8176E660  bl       0x8176d930
0x8176E664  lwz      r5, 0x4c(r31)
0x8176E668  addi     r11, r31, 0x60
0x8176E66C  stw      r11, 0x44(r31)
0x8176E670  cmplwi   cr6, r5, 0
0x8176E674  beq      cr6, 0x8176e698
0x8176E678  lwz      r4, 0x10(r31)
0x8176E67C  slwi     r11, r4, 2
0x8176E680  add      r11, r11, r30
0x8176E684  lwz      r11, -4(r11)
0x8176E688  addi     r3, r11, 8
0x8176E68C  bl       0x8176d930
0x8176E690  stw      r29, 0x4c(r31)
0x8176E694  stw      r29, 0x50(r31)
0x8176E698  mr       r3, r28
0x8176E69C  bl       0x8185fb10
0x8176E6A0  mr       r3, r31
0x8176E6A4  bl       0x81909780
0x8176E6A8  lwz      r4, 0x10(r31)
0x8176E6AC  mr       r5, r31
0x8176E6B0  slwi     r11, r4, 2
0x8176E6B4  add      r11, r11, r30
0x8176E6B8  lwz      r11, -4(r11)
0x8176E6BC  addi     r3, r11, 8
0x8176E6C0  bl       0x8176d930
0x8176E6C4  addi     r1, r1, 0x80
0x8176E6C8  b        0x8172d418
~~~

### 0x8176E748 (size 872)
- 0x8176E7F4 computes 0x81AC7C38

~~~asm
0x8176E748  mflr     r12
0x8176E74C  bl       0x8172d3b8
0x8176E750  stwu     r1, -0x110(r1)
0x8176E754  li       r24, 0
0x8176E758  lwz      r11, 0x30(r3)
0x8176E75C  mr       r31, r3
0x8176E760  addi     r28, r3, 0x30
0x8176E764  stw      r24, 0x60(r1)
0x8176E768  mr       r26, r24
0x8176E76C  stw      r24, 0x64(r1)
0x8176E770  mr       r30, r24
0x8176E774  mr       r25, r24
0x8176E778  mr       r27, r24
0x8176E77C  cmplwi   cr6, r11, 0
0x8176E780  bne      cr6, 0x8176e790
0x8176E784  lwz      r11, 0x34(r3)
0x8176E788  cmplwi   cr6, r11, 0
0x8176E78C  beq      cr6, 0x8176e7ec
0x8176E790  addi     r3, r1, 0x68
0x8176E794  bl       0x8171ca90
0x8176E798  li       r11, 0x5e00
0x8176E79C  ld       r10, 0x68(r1)
0x8176E7A0  addi     r4, r31, 0x38
0x8176E7A4  oris     r11, r11, 0xb2d0
0x8176E7A8  addi     r3, r1, 0x68
0x8176E7AC  add      r11, r10, r11
0x8176E7B0  std      r11, 0x68(r1)
0x8176E7B4  bl       0x8171b9e0
0x8176E7B8  cmpwi    r3, 0
0x8176E7BC  bge      0x8176e7c8
0x8176E7C0  mr       r28, r24
0x8176E7C4  b        0x8176eaa4
0x8176E7C8  lwz      r3, 0x40(r31)
0x8176E7CC  cmplwi   r3, 0
0x8176E7D0  beq      0x8176e7dc
0x8176E7D4  li       r4, 0
0x8176E7D8  bl       0x8176e0d8
0x8176E7DC  mr       r3, r28
0x8176E7E0  bl       0x81961da8
0x8176E7E4  stw      r24, 0(r28)
0x8176E7E8  stw      r24, 4(r28)
0x8176E7EC  lwz      r3, 0x40(r31)
0x8176E7F0  lis      r11, -0x7e54
0x8176E7F4  addi     r29, r11, 0x7c38
0x8176E7F8  cmplwi   r3, 0
0x8176E7FC  beq      0x8176e978
0x8176E800  li       r6, 0
0x8176E804  addi     r5, r1, 0x60
0x8176E808  li       r4, 0
0x8176E80C  bl       0x8176e078
0x8176E810  lwz      r5, 0x60(r1)
0x8176E814  addic    r11, r5, -1
0x8176E818  subfe.   r11, r11, r5
0x8176E81C  beq      0x8176e8e4
0x8176E820  lwz      r4, 0x10(r31)
0x8176E824  slwi     r11, r4, 2
0x8176E828  add      r11, r11, r29
0x8176E82C  lwz      r11, -4(r11)
0x8176E830  addi     r3, r11, 8
0x8176E834  bl       0x8176db88
0x8176E838  or.      r30, r3, r3
0x8176E83C  bne      0x8176e848
0x8176E840  li       r28, 8
0x8176E844  b        0x8176eaa4
0x8176E848  li       r6, 0
0x8176E84C  lwz      r3, 0x40(r31)
0x8176E850  addi     r5, r1, 0x60
0x8176E854  mr       r4, r30
0x8176E858  li       r25, 1
0x8176E85C  bl       0x8176e078
0x8176E860  cntlzw   r11, r3
0x8176E864  rlwinm.  r11, r11, 0x1b, 0x1f, 0x1f
0x8176E868  beq      0x8176e8bc
0x8176E86C  addi     r5, r1, 0x70
0x8176E870  lwz      r4, 0x60(r1)
0x8176E874  mr       r3, r30
0x8176E878  bl       0x81952b40
0x8176E87C  cmpwi    r3, 0
0x8176E880  beq      0x8176e898
0x8176E884  li       r4, 5
0x8176E888  addi     r3, r1, 0x70
0x8176E88C  bl       0x81954038
0x8176E890  cmpwi    r3, 0
0x8176E894  beq      0x8176e8a8
0x8176E898  li       r4, 0
0x8176E89C  lwz      r3, 0x40(r31)
0x8176E8A0  bl       0x8176e0d8
0x8176E8A4  b        0x8176e8bc
0x8176E8A8  addi     r4, r31, 0x38
0x8176E8AC  addi     r3, r1, 0x70
0x8176E8B0  bl       0x8176df20
0x8176E8B4  cmpwi    r3, 0
0x8176E8B8  bne      0x8176e990
0x8176E8BC  lwz      r4, 0x10(r31)
0x8176E8C0  mr       r5, r30
0x8176E8C4  slwi     r11, r4, 2
0x8176E8C8  add      r11, r11, r29
0x8176E8CC  lwz      r11, -4(r11)
0x8176E8D0  addi     r3, r11, 8
0x8176E8D4  bl       0x8176d930
0x8176E8D8  mr       r30, r24
0x8176E8DC  stw      r24, 0x60(r1)
0x8176E8E0  mr       r25, r24
0x8176E8E4  lwz      r4, 0x10(r31)
0x8176E8E8  li       r5, 0xbc4
0x8176E8EC  slwi     r11, r4, 2
0x8176E8F0  add      r11, r11, r29
0x8176E8F4  lwz      r11, -4(r11)
0x8176E8F8  addi     r3, r11, 8
0x8176E8FC  bl       0x8176db88
0x8176E900  or.      r27, r3, r3
0x8176E904  beq      0x8176e840
0x8176E908  li       r6, 0xbc4
0x8176E90C  lwz      r3, 0x40(r31)
0x8176E910  mr       r5, r27
0x8176E914  li       r4, 0
0x8176E918  bl       0x8176dd60
0x8176E91C  cmpwi    r3, 0
0x8176E920  bne      0x8176e9b0
0x8176E924  lhz      r4, 0(r27)
0x8176E928  addi     r5, r1, 0x70
0x8176E92C  lwz      r30, 2(r27)
0x8176E930  mr       r3, r30
0x8176E934  stw      r4, 0x60(r1)
0x8176E938  bl       0x81952b40
0x8176E93C  cmpwi    r3, 0
0x8176E940  beq      0x8176e958
0x8176E944  addi     r4, r31, 0x38
0x8176E948  addi     r3, r1, 0x70
0x8176E94C  bl       0x8176df20
0x8176E950  cmpwi    r3, 0
0x8176E954  bne      0x8176e960
0x8176E958  li       r28, 0x65b
0x8176E95C  b        0x8176ea20
0x8176E960  li       r6, 0
0x8176E964  lwz      r3, 0x40(r31)
0x8176E968  mr       r4, r30
0x8176E96C  lwz      r5, 0x60(r1)
0x8176E970  bl       0x8176e018
0x8176E974  b        0x8176e990
0x8176E978  lwz      r11, 0x4c(r31)
0x8176E97C  cmplwi   cr6, r11, 0
0x8176E980  beq      cr6, 0x8176e990
0x8176E984  lwz      r10, 0x50(r31)
0x8176E988  mr       r30, r11
0x8176E98C  stw      r10, 0x60(r1)
0x8176E990  addi     r6, r1, 0x64
0x8176E994  lwz      r5, 0x60(r1)
0x8176E998  mr       r4, r30
0x8176E99C  mr       r3, r31
0x8176E9A0  bl       0x8176e1f0
0x8176E9A4  cmpwi    r3, 0
0x8176E9A8  beq      0x8176e9b8
0x8176E9AC  lwz      r26, 0x64(r1)
0x8176E9B0  mr       r28, r3
0x8176E9B4  b        0x8176ea20
0x8176E9B8  lwz      r11, 0x5c(r31)
0x8176E9BC  addi     r4, r31, 0x60
0x8176E9C0  cmpwi    cr6, r11, 0
0x8176E9C4  bne      cr6, 0x8176e9cc
0x8176E9C8  lwz      r4, 0x44(r31)
0x8176E9CC  lwz      r26, 0x64(r1)
0x8176E9D0  mr       r10, r28
0x8176E9D4  li       r9, 0
0x8176E9D8  stw      r24, 0x54(r1)
0x8176E9DC  li       r8, 0
0x8176E9E0  mr       r7, r26
0x8176E9E4  li       r6, 0
0x8176E9E8  li       r5, 2
0x8176E9EC  li       r3, 0
0x8176E9F0  bl       0x81961c18
0x8176E9F4  cmpwi    r3, 0
0x8176E9F8  beq      0x8176ea1c
0x8176E9FC  lis      r11, -0x7ff7
0x8176EA00  ori      r11, r11, 0x300
0x8176EA04  cmpw     cr6, r3, r11
0x8176EA08  bne      cr6, 0x8176ea14
0x8176EA0C  li       r28, 8
0x8176EA10  b        0x8176ea20
0x8176EA14  li       r28, 0x2f8f
0x8176EA18  b        0x8176ea20
0x8176EA1C  mr       r28, r24
0x8176EA20  cmplwi   cr6, r27, 0
0x8176EA24  beq      cr6, 0x8176ea30
0x8176EA28  mr       r5, r27
0x8176EA2C  b        0x8176ea3c
0x8176EA30  cmpwi    cr6, r25, 0
0x8176EA34  beq      cr6, 0x8176ea54
0x8176EA38  mr       r5, r30
0x8176EA3C  lwz      r4, 0x10(r31)
0x8176EA40  slwi     r11, r4, 2
0x8176EA44  add      r11, r11, r29
0x8176EA48  lwz      r11, -4(r11)
0x8176EA4C  addi     r3, r11, 8
0x8176EA50  bl       0x8176d930
0x8176EA54  cmplwi   cr6, r26, 0
0x8176EA58  beq      cr6, 0x8176eaa4
0x8176EA5C  lwz      r11, 8(r26)
0x8176EA60  cmplwi   cr6, r11, 0
0x8176EA64  beq      cr6, 0x8176ea88
0x8176EA68  lwz      r4, 0x10(r31)
0x8176EA6C  slwi     r5, r11, 0
0x8176EA70  slwi     r11, r4, 2
0x8176EA74  add      r11, r11, r29
0x8176EA78  lwz      r11, -4(r11)
0x8176EA7C  addi     r3, r11, 8
0x8176EA80  bl       0x8176d930
0x8176EA84  stw      r24, 8(r26)
0x8176EA88  lwz      r4, 0x10(r31)
0x8176EA8C  mr       r5, r26
0x8176EA90  slwi     r11, r4, 2
0x8176EA94  add      r11, r11, r29
0x8176EA98  lwz      r11, -4(r11)
0x8176EA9C  addi     r3, r11, 8
0x8176EAA0  bl       0x8176d930
0x8176EAA4  mr       r3, r28
0x8176EAA8  addi     r1, r1, 0x110
0x8176EAAC  b        0x8172d408
~~~

### 0x81770860 (size 1028)
- 0x8177089C computes 0x81AC7C38

~~~asm
0x81770860  mflr     r12
0x81770864  bl       0x8172d3a8
0x81770868  stwu     r1, -0x180(r1)
0x8177086C  li       r11, 0x21
0x81770870  lwz      r9, 0xc0(r3)
0x81770874  mr       r23, r4
0x81770878  lwz      r4, 0x18(r3)
0x8177087C  stw      r11, 0x8c(r1)
0x81770880  li       r30, 0
0x81770884  stw      r11, 0x70(r1)
0x81770888  slwi     r10, r4, 2
0x8177088C  stw      r11, 0x84(r1)
0x81770890  lis      r11, -0x7e54
0x81770894  mr       r31, r3
0x81770898  stw      r30, 0x80(r1)
0x8177089C  addi     r20, r11, 0x7c38
0x817708A0  lwz      r11, 0x4b8(r3)
0x817708A4  mr       r24, r5
0x817708A8  stw      r30, 0x7c(r1)
0x817708AC  add      r8, r10, r20
0x817708B0  stw      r30, 0x78(r1)
0x817708B4  add      r10, r9, r11
0x817708B8  lwz      r11, 0xb8(r3)
0x817708BC  stw      r30, 0x88(r1)
0x817708C0  add      r11, r10, r11
0x817708C4  stw      r30, 0x74(r1)
0x817708C8  lwz      r9, -4(r8)
0x817708CC  addi     r5, r11, 3
0x817708D0  addi     r3, r9, 8
0x817708D4  bl       0x8176db88
0x817708D8  addic    r11, r3, -1
0x817708DC  mr       r29, r3
0x817708E0  subfe.   r28, r11, r3
0x817708E4  beq      0x81770c34
0x817708E8  lwz      r5, 0x4b8(r31)
0x817708EC  lwz      r4, 0x4b4(r31)
0x817708F0  bl       0x8172d590
0x817708F4  lwz      r11, 0x4b8(r31)
0x817708F8  addi     r28, r11, 1
0x817708FC  add      r27, r28, r29
0x81770900  stbx     r30, r11, r29
0x81770904  mr       r3, r27
0x81770908  lwz      r5, 0xc0(r31)
0x8177090C  lwz      r4, 0xbc(r31)
0x81770910  bl       0x8172d590
0x81770914  lwz      r11, 0xc0(r31)
0x81770918  add      r11, r11, r28
0x8177091C  addi     r28, r11, 1
0x81770920  add      r26, r28, r29
0x81770924  stbx     r30, r11, r29
0x81770928  mr       r3, r26
0x8177092C  lwz      r5, 0xb8(r31)
0x81770930  lwz      r4, 0xb4(r31)
0x81770934  bl       0x8172d590
0x81770938  lwz      r11, 0xb8(r31)
0x8177093C  add      r11, r28, r11
0x81770940  addi     r8, r1, 0x74
0x81770944  addi     r7, r1, 0x88
0x81770948  addi     r6, r1, 0x78
0x8177094C  addi     r5, r1, 0x7c
0x81770950  stbx     r30, r11, r29
0x81770954  addi     r4, r1, 0x80
0x81770958  mr       r3, r29
0x8177095C  bl       0x8176f768
0x81770960  or.      r28, r3, r3
0x81770964  beq      0x81770c34
0x81770968  addi     r4, r1, 0x84
0x8177096C  addi     r3, r1, 0x90
0x81770970  bl       0x8176eab0
0x81770974  or.      r28, r3, r3
0x81770978  beq      0x81770c34
0x8177097C  lwz      r25, 0x78(r1)
0x81770980  addi     r10, r1, 0x8c
0x81770984  lwz      r22, 0x7c(r1)
0x81770988  addi     r9, r1, 0xc0
0x8177098C  lwz      r21, 0x80(r1)
0x81770990  addi     r8, r1, 0x90
0x81770994  mr       r7, r25
0x81770998  mr       r6, r24
0x8177099C  mr       r5, r22
0x817709A0  mr       r4, r23
0x817709A4  mr       r3, r21
0x817709A8  bl       0x8176eb18
0x817709AC  or.      r28, r3, r3
0x817709B0  beq      0x81770c34
0x817709B4  lis      r11, -0x7ea0
0x817709B8  lwz      r24, 0x88(r1)
0x817709BC  addi     r9, r1, 0xf0
0x817709C0  addi     r30, r11, 0x93c
0x817709C4  lis      r10, -0x7ea1
0x817709C8  stw      r9, 0x54(r1)
0x817709CC  addi     r11, r1, 0x70
0x817709D0  addi     r10, r10, 0x33f3
0x817709D4  mr       r5, r30
0x817709D8  stw      r11, 0x5c(r1)
0x817709DC  mr       r9, r27
0x817709E0  mr       r8, r26
0x817709E4  mr       r7, r24
0x817709E8  addi     r6, r1, 0x90
0x817709EC  mr       r4, r25
0x817709F0  addi     r3, r1, 0xc0
0x817709F4  bl       0x8176ed10
0x817709F8  or.      r28, r3, r3
0x817709FC  beq      0x81770c34
0x81770A00  lwz      r4, 0xac(r31)
0x81770A04  lis      r11, 0
0x81770A08  lwz      r10, 0x4a8(r31)
0x81770A0C  addi     r3, r1, 0x60
0x81770A10  ori      r11, r11, 0x8100
0x81770A14  subf     r10, r10, r4
0x81770A18  subf     r5, r10, r11
0x81770A1C  bl       0x8176dbe8
0x81770A20  lis      r11, -0x7ea0
0x81770A24  addi     r3, r1, 0x60
0x81770A28  addi     r4, r11, 0x924
0x81770A2C  bl       0x8176dc18
0x81770A30  lis      r11, -0x7ea0
0x81770A34  addi     r3, r1, 0x60
0x81770A38  addi     r4, r11, 0x918
0x81770A3C  bl       0x8176dc18
0x81770A40  mr       r4, r23
0x81770A44  addi     r3, r1, 0x60
0x81770A48  bl       0x8176dc18
0x81770A4C  lis      r11, -0x7ea0
0x81770A50  addi     r3, r1, 0x60
0x81770A54  addi     r28, r11, 0x914
0x81770A58  mr       r4, r28
0x81770A5C  bl       0x8176dc18
0x81770A60  lis      r11, -0x7ea0
0x81770A64  addi     r3, r1, 0x60
0x81770A68  addi     r4, r11, 0x90c
0x81770A6C  bl       0x8176dc18
0x81770A70  mr       r4, r22
0x81770A74  addi     r3, r1, 0x60
0x81770A78  bl       0x8176dc18
0x81770A7C  mr       r4, r28
0x81770A80  addi     r3, r1, 0x60
0x81770A84  bl       0x8176dc18
0x81770A88  lis      r11, -0x7ea0
0x81770A8C  addi     r3, r1, 0x60
0x81770A90  addi     r4, r11, 0x904
0x81770A94  bl       0x8176dc18
0x81770A98  mr       r4, r24
0x81770A9C  addi     r3, r1, 0x60
0x81770AA0  bl       0x8176dc18
0x81770AA4  mr       r4, r28
0x81770AA8  addi     r3, r1, 0x60
0x81770AAC  bl       0x8176dc18
0x81770AB0  lis      r11, -0x7ea0
0x81770AB4  addi     r3, r1, 0x60
0x81770AB8  addi     r4, r11, 0x8f8
0x81770ABC  bl       0x8176dc18
0x81770AC0  mr       r4, r21
0x81770AC4  addi     r3, r1, 0x60
0x81770AC8  bl       0x8176dc18
0x81770ACC  mr       r4, r28
0x81770AD0  addi     r3, r1, 0x60
0x81770AD4  bl       0x8176dc18
0x81770AD8  lis      r11, -0x7ea0
0x81770ADC  addi     r3, r1, 0x60
0x81770AE0  addi     r4, r11, 0x8f0
0x81770AE4  bl       0x8176dc18
0x81770AE8  addi     r3, r1, 0x60
0x81770AEC  lwz      r5, 0xc0(r31)
0x81770AF0  lwz      r4, 0xbc(r31)
0x81770AF4  bl       0x8176dcc8
0x81770AF8  mr       r4, r28
0x81770AFC  addi     r3, r1, 0x60
0x81770B00  bl       0x8176dc18
0x81770B04  lis      r11, -0x7ea0
0x81770B08  addi     r3, r1, 0x60
0x81770B0C  addi     r4, r11, 0x8e8
0x81770B10  bl       0x8176dc18
0x81770B14  mr       r4, r25
0x81770B18  addi     r3, r1, 0x60
0x81770B1C  bl       0x8176dc18
0x81770B20  mr       r4, r28
0x81770B24  addi     r3, r1, 0x60
0x81770B28  bl       0x8176dc18
0x81770B2C  lis      r11, -0x7ea0
0x81770B30  addi     r3, r1, 0x60
0x81770B34  addi     r4, r11, 0x8e4
0x81770B38  bl       0x8176dc18
0x81770B3C  mr       r4, r30
0x81770B40  addi     r3, r1, 0x60
0x81770B44  bl       0x8176dc18
0x81770B48  lis      r11, -0x7ea0
0x81770B4C  addi     r3, r1, 0x60
0x81770B50  addi     r30, r11, 0x8e0
0x81770B54  mr       r4, r30
0x81770B58  bl       0x8176dc18
0x81770B5C  lis      r11, -0x7ea0
0x81770B60  addi     r3, r1, 0x60
0x81770B64  addi     r4, r11, 0x8d4
0x81770B68  bl       0x8176dc18
0x81770B6C  addi     r4, r1, 0x90
0x81770B70  addi     r3, r1, 0x60
0x81770B74  lwz      r5, 0x84(r1)
0x81770B78  bl       0x8176dcc8
0x81770B7C  mr       r4, r28
0x81770B80  addi     r3, r1, 0x60
0x81770B84  bl       0x8176dc18
0x81770B88  lis      r11, -0x7ea0
0x81770B8C  addi     r3, r1, 0x60
0x81770B90  addi     r4, r11, 0x8c8
0x81770B94  bl       0x8176dc18
0x81770B98  addi     r4, r1, 0xf0
0x81770B9C  addi     r3, r1, 0x60
0x81770BA0  lwz      r5, 0x70(r1)
0x81770BA4  bl       0x8176dcc8
0x81770BA8  lis      r11, -0x7ea0
0x81770BAC  addi     r3, r1, 0x60
0x81770BB0  addi     r28, r11, 0x8c4
0x81770BB4  mr       r4, r28
0x81770BB8  bl       0x8176dc18
0x81770BBC  lwz      r27, 0x74(r1)
0x81770BC0  cmplwi   cr6, r27, 0
0x81770BC4  beq      cr6, 0x81770bfc
0x81770BC8  mr       r4, r30
0x81770BCC  addi     r3, r1, 0x60
0x81770BD0  bl       0x8176dc18
0x81770BD4  lis      r11, -0x7ea0
0x81770BD8  addi     r3, r1, 0x60
0x81770BDC  addi     r4, r11, 0x8b8
0x81770BE0  bl       0x8176dc18
0x81770BE4  mr       r4, r27
0x81770BE8  addi     r3, r1, 0x60
0x81770BEC  bl       0x8176dc18
0x81770BF0  mr       r4, r28
0x81770BF4  addi     r3, r1, 0x60
0x81770BF8  bl       0x8176dc18
0x81770BFC  lis      r11, -0x7ea0
0x81770C00  addi     r3, r1, 0x60
0x81770C04  addi     r4, r11, 0x708
0x81770C08  bl       0x8176dc18
0x81770C0C  addi     r3, r1, 0x60
0x81770C10  bl       0x817f2eb0
0x81770C14  cntlzw   r11, r3
0x81770C18  rlwinm.  r28, r11, 0x1b, 0x1f, 0x1f
0x81770C1C  beq      0x81770c34
0x81770C20  addi     r3, r1, 0x60
0x81770C24  bl       0x817f37c8
0x81770C28  lwz      r11, 0xac(r31)
0x81770C2C  add      r11, r3, r11
0x81770C30  stw      r11, 0xac(r31)
0x81770C34  cmplwi   cr6, r29, 0
0x81770C38  beq      cr6, 0x81770c58
0x81770C3C  lwz      r4, 0x18(r31)
0x81770C40  mr       r5, r29
0x81770C44  slwi     r11, r4, 2
0x81770C48  add      r11, r11, r20
0x81770C4C  lwz      r11, -4(r11)
0x81770C50  addi     r3, r11, 8
0x81770C54  bl       0x8176d930
0x81770C58  mr       r3, r28
0x81770C5C  addi     r1, r1, 0x180
0x81770C60  b        0x8172d3f8
~~~

### 0x81770C68 (size 96)
- 0x81770C90 computes 0x81AC7C38

~~~asm
0x81770C68  mflr     r12
0x81770C6C  stw      r12, -8(r1)
0x81770C70  std      r31, -0x10(r1)
0x81770C74  stwu     r1, -0x60(r1)
0x81770C78  lwz      r5, 0x4ac(r3)
0x81770C7C  mr       r31, r3
0x81770C80  cmplwi   cr6, r5, 0
0x81770C84  beq      cr6, 0x81770ca8
0x81770C88  lwz      r4, 0x18(r3)
0x81770C8C  lis      r11, -0x7e54
0x81770C90  addi     r11, r11, 0x7c38
0x81770C94  slwi     r10, r4, 2
0x81770C98  add      r11, r10, r11
0x81770C9C  lwz      r11, -4(r11)
0x81770CA0  addi     r3, r11, 8
0x81770CA4  bl       0x8176d930
0x81770CA8  li       r11, 0
0x81770CAC  stw      r11, 0x4ac(r31)
0x81770CB0  stw      r11, 0x4b0(r31)
0x81770CB4  addi     r1, r1, 0x60
0x81770CB8  lwz      r12, -8(r1)
0x81770CBC  mtlr     r12
0x81770CC0  ld       r31, -0x10(r1)
0x81770CC4  blr      
~~~

### 0x81770CC8 (size 420)
- 0x81770CF4 computes 0x81AC7C38

~~~asm
0x81770CC8  mflr     r12
0x81770CCC  bl       0x8172d3c0
0x81770CD0  stwu     r1, -0xb0(r1)
0x81770CD4  li       r26, 0
0x81770CD8  mr       r31, r3
0x81770CDC  stw      r26, 0x60(r1)
0x81770CE0  mr       r27, r26
0x81770CE4  bl       0x81770c68
0x81770CE8  lwz      r4, 0x18(r31)
0x81770CEC  lis      r11, -0x7e54
0x81770CF0  slwi     r10, r4, 2
0x81770CF4  addi     r11, r11, 0x7c38
0x81770CF8  add      r11, r10, r11
0x81770CFC  lwz      r29, 0x4c8(r31)
0x81770D00  lwz      r11, -4(r11)
0x81770D04  mr       r5, r29
0x81770D08  addi     r3, r11, 8
0x81770D0C  bl       0x8176db88
0x81770D10  or.      r30, r3, r3
0x81770D14  bne      0x81770d20
0x81770D18  li       r30, 8
0x81770D1C  b        0x81770e50
0x81770D20  stw      r30, 0x4ac(r31)
0x81770D24  mr       r4, r30
0x81770D28  stw      r29, 0x4b0(r31)
0x81770D2C  lwz      r3, 0x4bc(r31)
0x81770D30  bl       0x816d5ea8
0x81770D34  cmplwi   r3, 0
0x81770D38  bne      0x81770db8
0x81770D3C  addi     r28, r31, 0xf0
0x81770D40  mr       r3, r28
0x81770D44  bl       0x8176c1a8
0x81770D48  lwz      r11, 0xec(r31)
0x81770D4C  li       r10, 0
0x81770D50  rlwinm   r11, r11, 0x1a, 0x1f, 0x1f
0x81770D54  addi     r9, r1, 0x64
0x81770D58  addi     r8, r1, 0x6c
0x81770D5C  stw      r11, 0x54(r1)
0x81770D60  addi     r7, r1, 0x60
0x81770D64  li       r6, 2
0x81770D68  mr       r5, r29
0x81770D6C  mr       r4, r30
0x81770D70  mr       r3, r28
0x81770D74  bl       0x8176d700
0x81770D78  cmplwi   r3, 0
0x81770D7C  bne      0x81770e48
0x81770D80  lwz      r11, 0x60(r1)
0x81770D84  cmpwi    cr6, r11, 0
0x81770D88  beq      cr6, 0x81770e48
0x81770D8C  lwz      r11, 0x64(r1)
0x81770D90  cmplwi   cr6, r11, 0
0x81770D94  bne      cr6, 0x81770e48
0x81770D98  lwz      r11, 0(r28)
0x81770D9C  cmplwi   cr6, r11, 0xc8
0x81770DA0  bne      cr6, 0x81770e48
0x81770DA4  mr       r4, r30
0x81770DA8  lwz      r3, 0x4bc(r31)
0x81770DAC  bl       0x816d5ea8
0x81770DB0  cmplwi   r3, 0
0x81770DB4  beq      0x81770dc0
0x81770DB8  li       r30, 2
0x81770DBC  b        0x81770e50
0x81770DC0  li       r11, 8
0x81770DC4  addi     r30, r31, 0x498
0x81770DC8  stw      r11, 0x68(r1)
0x81770DCC  addi     r7, r1, 0x68
0x81770DD0  mr       r6, r30
0x81770DD4  lis      r5, 0x2000
0x81770DD8  li       r4, 9
0x81770DDC  mr       r3, r28
0x81770DE0  bl       0x8176c368
0x81770DE4  cmplwi   r3, 0
0x81770DE8  bne      0x81770e44
0x81770DEC  ld       r11, 0(r30)
0x81770DF0  ld       r10, 0x4c0(r31)
0x81770DF4  cmpld    cr6, r11, r10
0x81770DF8  bne      cr6, 0x81770e44
0x81770DFC  lwz      r11, 0xec(r31)
0x81770E00  addi     r3, r31, 8
0x81770E04  oris     r11, r11, 0x2000
0x81770E08  stw      r11, 0xec(r31)
0x81770E0C  lwz      r11, 0xc(r31)
0x81770E10  cmplwi   cr6, r11, 0
0x81770E14  beq      cr6, 0x81770e3c
0x81770E18  lwz      r10, 8(r3)
0x81770E1C  rlwinm.  r10, r10, 0, 0xe, 0xe
0x81770E20  beq      0x81770e3c
0x81770E24  li       r7, 0
0x81770E28  lwz      r4, 0xdc(r31)
0x81770E2C  li       r6, 0
0x81770E30  mtctr    r11
0x81770E34  lis      r5, 2
0x81770E38  bctrl    
0x81770E3C  mr       r30, r26
0x81770E40  b        0x81770e60
0x81770E44  std      r26, 0(r30)
0x81770E48  li       r27, 1
0x81770E4C  li       r30, 0x1f
0x81770E50  clrlwi   r4, r27, 0x18
0x81770E54  lwz      r3, 0x4bc(r31)
0x81770E58  bl       0x816d61a0
0x81770E5C  stw      r26, 0x4bc(r31)
0x81770E60  mr       r3, r30
0x81770E64  addi     r1, r1, 0xb0
0x81770E68  b        0x8172d410
~~~

### 0x81771A00 (size 1596)
- 0x81771A30 computes 0x81AC7C38

~~~asm
0x81771A00  mflr     r12
0x81771A04  bl       0x8172d3bc
0x81771A08  stwu     r1, -0xe0(r1)
0x81771A0C  lwz      r10, 0xac(r3)
0x81771A10  li       r26, 0
0x81771A14  mr       r27, r4
0x81771A18  lwz      r4, 0x18(r3)
0x81771A1C  add      r10, r5, r10
0x81771A20  stw      r26, 0x6c(r1)
0x81771A24  lis      r11, -0x7e54
0x81771A28  stw      r10, 0xac(r3)
0x81771A2C  mr       r30, r5
0x81771A30  addi     r28, r11, 0x7c38
0x81771A34  slwi     r11, r4, 2
0x81771A38  mr       r31, r3
0x81771A3C  add      r10, r11, r28
0x81771A40  lwz      r11, 0x4b0(r3)
0x81771A44  add      r5, r5, r11
0x81771A48  lwz      r11, -4(r10)
0x81771A4C  addi     r3, r11, 8
0x81771A50  bl       0x8176db88
0x81771A54  or.      r29, r3, r3
0x81771A58  beq      0x81771ac0
0x81771A5C  lwz      r4, 0x4ac(r31)
0x81771A60  cmplwi   cr6, r4, 0
0x81771A64  beq      cr6, 0x81771a98
0x81771A68  mr       r3, r29
0x81771A6C  lwz      r5, 0x4b0(r31)
0x81771A70  bl       0x8172d590
0x81771A74  lwz      r5, 0x4ac(r31)
0x81771A78  cmplwi   cr6, r5, 0
0x81771A7C  beq      cr6, 0x81771a98
0x81771A80  lwz      r4, 0x18(r31)
0x81771A84  slwi     r11, r4, 2
0x81771A88  add      r11, r11, r28
0x81771A8C  lwz      r11, -4(r11)
0x81771A90  addi     r3, r11, 8
0x81771A94  bl       0x8176d930
0x81771A98  lwz      r11, 0x4b0(r31)
0x81771A9C  mr       r5, r30
0x81771AA0  mr       r4, r27
0x81771AA4  add      r3, r29, r11
0x81771AA8  bl       0x8172d590
0x81771AAC  lwz      r11, 0x4b0(r31)
0x81771AB0  stw      r29, 0x4ac(r31)
0x81771AB4  add      r11, r30, r11
0x81771AB8  stw      r11, 0x4b0(r31)
0x81771ABC  b        0x81771ac8
0x81771AC0  mr       r3, r31
0x81771AC4  bl       0x81770c68
0x81771AC8  lwz      r11, 0xac(r31)
0x81771ACC  addi     r28, r31, 0xf0
0x81771AD0  lwz      r4, 0xd4(r31)
0x81771AD4  li       r10, 0
0x81771AD8  lwz      r8, 0xec(r31)
0x81771ADC  addi     r9, r1, 0x64
0x81771AE0  subf     r5, r4, r11
0x81771AE4  rlwinm   r11, r8, 0x1a, 0x1f, 0x1f
0x81771AE8  addi     r8, r1, 0x68
0x81771AEC  addi     r7, r1, 0x6c
0x81771AF0  stw      r11, 0x54(r1)
0x81771AF4  li       r6, 2
0x81771AF8  mr       r3, r28
0x81771AFC  mr       r29, r26
0x81771B00  bl       0x8176d700
0x81771B04  or.      r30, r3, r3
0x81771B08  bne      0x81771ff4
0x81771B0C  lis      r11, -0x7ea0
0x81771B10  lis      r10, -0x7ea0
0x81771B14  addi     r27, r11, 0xa14
0x81771B18  addi     r25, r10, 0xa0c
0x81771B1C  lwz      r11, 0x6c(r1)
0x81771B20  cmpwi    cr6, r11, 0
0x81771B24  beq      cr6, 0x81771f48
0x81771B28  cmpwi    cr6, r29, 0
0x81771B2C  bne      cr6, 0x81771b4c
0x81771B30  lwz      r11, 0x4ac(r31)
0x81771B34  cmplwi   cr6, r11, 0
0x81771B38  beq      cr6, 0x81771b4c
0x81771B3C  lwz      r11, 0x4b0(r31)
0x81771B40  lwz      r10, 0x64(r1)
0x81771B44  subf     r11, r10, r11
0x81771B48  stw      r11, 0x4b0(r31)
0x81771B4C  li       r11, 8
0x81771B50  addi     r29, r31, 0x498
0x81771B54  stw      r11, 0x60(r1)
0x81771B58  addi     r7, r1, 0x60
0x81771B5C  mr       r6, r29
0x81771B60  lis      r5, 0x2000
0x81771B64  li       r4, 9
0x81771B68  mr       r3, r28
0x81771B6C  bl       0x8176c368
0x81771B70  cmplwi   r3, 0
0x81771B74  beq      0x81771c04
0x81771B78  lwz      r11, 0(r28)
0x81771B7C  cmplwi   cr6, r11, 0x64
0x81771B80  blt      cr6, 0x81771b8c
0x81771B84  cmplwi   cr6, r11, 0xc8
0x81771B88  blt      cr6, 0x81771ba4
0x81771B8C  cmplwi   cr6, r11, 0xcc
0x81771B90  beq      cr6, 0x81771ba4
0x81771B94  cmplwi   cr6, r11, 0xcd
0x81771B98  beq      cr6, 0x81771ba4
0x81771B9C  cmplwi   cr6, r11, 0x130
0x81771BA0  bne      cr6, 0x81771bac
0x81771BA4  std      r26, 0(r29)
0x81771BA8  b        0x81771c04
0x81771BAC  li       r11, -1
0x81771BB0  stw      r26, 0x60(r1)
0x81771BB4  addi     r7, r1, 0x60
0x81771BB8  std      r11, 0(r29)
0x81771BBC  addi     r6, r1, 0x7c
0x81771BC0  lis      r5, 0x800
0x81771BC4  li       r4, 0x23
0x81771BC8  mr       r3, r28
0x81771BCC  bl       0x8176c368
0x81771BD0  cmplwi   r3, 0
0x81771BD4  bne      0x81771c04
0x81771BD8  mr       r4, r25
0x81771BDC  lwz      r3, 0x7c(r1)
0x81771BE0  bl       0x8172e040
0x81771BE4  cmpwi    r3, 0
0x81771BE8  bne      0x81771c04
0x81771BEC  lwz      r11, 0xec(r31)
0x81771BF0  li       r10, 3
0x81771BF4  std      r26, 0x4a0(r31)
0x81771BF8  rlwimi   r11, r10, 0x14, 0xe, 0xe
0x81771BFC  rlwimi   r11, r10, 0x14, 0xa, 0xb
0x81771C00  stw      r11, 0xec(r31)
0x81771C04  lwz      r11, 0xec(r31)
0x81771C08  rlwinm.  r11, r11, 0, 3, 3
0x81771C0C  bne      0x81771c54
0x81771C10  stw      r26, 0x60(r1)
0x81771C14  addi     r7, r1, 0x60
0x81771C18  addi     r6, r1, 0x80
0x81771C1C  lis      r5, 0x800
0x81771C20  li       r4, 7
0x81771C24  mr       r3, r28
0x81771C28  bl       0x8176c368
0x81771C2C  cmplwi   r3, 0
0x81771C30  bne      0x81771c54
0x81771C34  mr       r4, r27
0x81771C38  lwz      r3, 0x80(r1)
0x81771C3C  bl       0x8172e040
0x81771C40  cmpwi    r3, 0
0x81771C44  bne      0x81771c54
0x81771C48  lwz      r11, 0xec(r31)
0x81771C4C  oris     r11, r11, 0x80
0x81771C50  stw      r11, 0xec(r31)
0x81771C54  lwz      r3, 0x4bc(r31)
0x81771C58  cmplwi   cr6, r3, 0
0x81771C5C  beq      cr6, 0x81771c78
0x81771C60  lwz      r11, 0(r28)
0x81771C64  cmplwi   cr6, r11, 0x130
0x81771C68  beq      cr6, 0x81771d6c
0x81771C6C  li       r4, 1
0x81771C70  bl       0x816d61a0
0x81771C74  stw      r26, 0x4bc(r31)
0x81771C78  lwz      r11, 0(r28)
0x81771C7C  cmplwi   cr6, r11, 0x64
0x81771C80  stw      r11, 0x84(r1)
0x81771C84  bne      cr6, 0x81771dc4
0x81771C88  ld       r11, 0(r29)
0x81771C8C  cmpldi   cr6, r11, 0
0x81771C90  beq      cr6, 0x81771c9c
0x81771C94  cmpdi    cr6, r11, -1
0x81771C98  bne      cr6, 0x81771fa8
0x81771C9C  lwz      r11, 0xe8(r31)
0x81771CA0  cmplwi   cr6, r11, 0
0x81771CA4  beq      cr6, 0x81771e48
0x81771CA8  addi     r11, r11, -1
0x81771CAC  lwz      r4, 0xdc(r31)
0x81771CB0  addi     r3, r31, 8
0x81771CB4  stw      r11, 0xe8(r31)
0x81771CB8  lwz      r11, 0xc(r31)
0x81771CBC  cmplwi   cr6, r11, 0
0x81771CC0  beq      cr6, 0x81771ce8
0x81771CC4  lwz      r10, 8(r3)
0x81771CC8  rlwinm.  r10, r10, 0, 0x10, 0x10
0x81771CCC  beq      0x81771ce8
0x81771CD0  lis      r5, 0
0x81771CD4  mtctr    r11
0x81771CD8  li       r7, 4
0x81771CDC  addi     r6, r1, 0x84
0x81771CE0  ori      r5, r5, 0x8000
0x81771CE4  bctrl    
0x81771CE8  lwz      r11, 0xec(r31)
0x81771CEC  mr       r3, r28
0x81771CF0  rlwinm   r11, r11, 0, 0xc, 9
0x81771CF4  stw      r11, 0xec(r31)
0x81771CF8  bl       0x8176c1a8
0x81771CFC  lwz      r5, 0x64(r1)
0x81771D00  std      r26, 0(r29)
0x81771D04  cmplwi   cr6, r5, 0
0x81771D08  beq      cr6, 0x81771f40
0x81771D0C  lwz      r4, 0x68(r1)
0x81771D10  lwz      r3, 0xd4(r31)
0x81771D14  bl       0x8172df80
0x81771D18  lwz      r5, 0xd4(r31)
0x81771D1C  li       r10, 0
0x81771D20  lwz      r11, 0x64(r1)
0x81771D24  addi     r9, r1, 0x64
0x81771D28  addi     r8, r1, 0x68
0x81771D2C  add      r11, r5, r11
0x81771D30  addi     r7, r1, 0x6c
0x81771D34  stw      r11, 0xac(r31)
0x81771D38  li       r6, 2
0x81771D3C  lwz      r4, 0xd4(r31)
0x81771D40  mr       r3, r28
0x81771D44  li       r29, 1
0x81771D48  lwz      r5, 0xac(r31)
0x81771D4C  lwz      r11, 0xec(r31)
0x81771D50  rlwinm   r11, r11, 0x1a, 0x1f, 0x1f
0x81771D54  subf     r5, r4, r5
0x81771D58  stw      r11, 0x54(r1)
0x81771D5C  bl       0x8176d700
0x81771D60  or.      r30, r3, r3
0x81771D64  beq      0x81771b1c
0x81771D68  b        0x81771ff4
0x81771D6C  lwz      r11, 0xec(r31)
0x81771D70  addi     r6, r1, 0x70
0x81771D74  addi     r5, r1, 0x98
0x81771D78  ori      r11, r11, 0x1000
0x81771D7C  addi     r4, r1, 0x78
0x81771D80  stw      r11, 0xec(r31)
0x81771D84  mr       r3, r31
0x81771D88  bl       0x8176f388
0x81771D8C  lwz      r11, 0xec(r31)
0x81771D90  rlwinm.  r11, r11, 0, 0x15, 0x15
0x81771D94  bne      0x81771da4
0x81771D98  ld       r11, 0x70(r1)
0x81771D9C  cmpdi    cr6, r11, 0
0x81771DA0  ble      cr6, 0x81771db0
0x81771DA4  addi     r4, r1, 0x70
0x81771DA8  lwz      r3, 0x4bc(r31)
0x81771DAC  bl       0x816d5df0
0x81771DB0  mr       r3, r31
0x81771DB4  bl       0x81770cc8
0x81771DB8  or.      r30, r3, r3
0x81771DBC  bne      0x81771ff4
0x81771DC0  b        0x81772034
0x81771DC4  cmplwi   cr6, r11, 0xc8
0x81771DC8  beq      cr6, 0x81771f28
0x81771DCC  cmplwi   cr6, r11, 0x12b
0x81771DD0  ble      cr6, 0x81771e48
0x81771DD4  cmplwi   cr6, r11, 0x12f
0x81771DD8  ble      cr6, 0x81771ecc
0x81771DDC  cmplwi   cr6, r11, 0x131
0x81771DE0  beq      cr6, 0x81771ecc
0x81771DE4  cmplwi   cr6, r11, 0x133
0x81771DE8  beq      cr6, 0x81771ecc
0x81771DEC  cmplwi   cr6, r11, 0x191
0x81771DF0  bne      cr6, 0x81771e48
0x81771DF4  lis      r11, -0x7ea0
0x81771DF8  li       r5, 0
0x81771DFC  addi     r4, r11, 0x9f8
0x81771E00  mr       r3, r28
0x81771E04  bl       0x8176c208
0x81771E08  mr       r4, r3
0x81771E0C  cmpwi    cr6, r3, -1
0x81771E10  beq      cr6, 0x81771e48
0x81771E14  stw      r26, 0x70(r1)
0x81771E18  addi     r7, r1, 0x78
0x81771E1C  stw      r26, 0x78(r1)
0x81771E20  addi     r6, r1, 0x70
0x81771E24  lis      r5, 0x800
0x81771E28  mr       r3, r28
0x81771E2C  bl       0x8176c2c8
0x81771E30  cmpwi    r3, 0
0x81771E34  beq      0x81771e48
0x81771E38  lwz      r11, 0x70(r1)
0x81771E3C  lwz      r10, 0x78(r1)
0x81771E40  stw      r11, 0x4b4(r31)
0x81771E44  stw      r10, 0x4b8(r31)
0x81771E48  lwz      r10, 0x64(r1)
0x81771E4C  cmplwi   cr6, r10, 0
0x81771E50  beq      cr6, 0x81771e8c
0x81771E54  ld       r11, 0(r29)
0x81771E58  cmpdi    cr6, r11, -1
0x81771E5C  beq      cr6, 0x81771e74
0x81771E60  clrldi   r9, r10, 0x20
0x81771E64  cmpld    cr6, r9, r11
0x81771E68  ble      cr6, 0x81771e74
0x81771E6C  slwi     r10, r11, 0
0x81771E70  stw      r10, 0x64(r1)
0x81771E74  subfic   r11, r10, 0
0x81771E78  lwz      r9, 0x68(r1)
0x81771E7C  stw      r10, 0x494(r31)
0x81771E80  subfe    r11, r11, r11
0x81771E84  and      r11, r11, r9
0x81771E88  stw      r11, 0x490(r31)
0x81771E8C  lwz      r11, 0xec(r31)
0x81771E90  addi     r3, r31, 8
0x81771E94  lwz      r10, 0xd4(r31)
0x81771E98  oris     r11, r11, 0x2000
0x81771E9C  stw      r11, 0xec(r31)
0x81771EA0  stw      r10, 0xac(r31)
0x81771EA4  lwz      r11, 0xc(r31)
0x81771EA8  cmplwi   cr6, r11, 0
0x81771EAC  beq      cr6, 0x81772034
0x81771EB0  lwz      r10, 8(r3)
0x81771EB4  rlwinm.  r10, r10, 0, 0xe, 0xe
0x81771EB8  beq      0x81772034
0x81771EBC  li       r7, 0
0x81771EC0  li       r6, 0
0x81771EC4  lis      r5, 2
0x81771EC8  b        0x81772028
0x81771ECC  lwz      r11, 0xe0(r31)
0x81771ED0  cmplwi   cr6, r11, 0
0x81771ED4  beq      cr6, 0x81771e48
0x81771ED8  addi     r11, r11, -1
0x81771EDC  stw      r26, 0x60(r1)
0x81771EE0  addi     r7, r1, 0x60
0x81771EE4  stw      r11, 0xe0(r31)
0x81771EE8  addi     r6, r1, 0x88
0x81771EEC  lis      r5, 0x800
0x81771EF0  li       r4, 0x16
0x81771EF4  mr       r3, r28
0x81771EF8  bl       0x8176c368
0x81771EFC  or.      r30, r3, r3
0x81771F00  bne      0x81771ff4
0x81771F04  mr       r3, r31
0x81771F08  lwz      r5, 0x60(r1)
0x81771F0C  lwz      r4, 0x88(r1)
0x81771F10  bl       0x8176fe98
0x81771F14  or.      r30, r3, r3
0x81771F18  beq      0x81772034
0x81771F1C  cmplwi   cr6, r30, 0x2043
0x81771F20  bne      cr6, 0x81771ff4
0x81771F24  b        0x81771e48
0x81771F28  lwz      r11, 0xec(r31)
0x81771F2C  rlwinm.  r11, r11, 0, 0x10, 0x10
0x81771F30  beq      0x81771e48
0x81771F34  mr       r3, r31
0x81771F38  bl       0x81770f08
0x81771F3C  b        0x81771e48
0x81771F40  lwz      r11, 0xd4(r31)
0x81771F44  b        0x81771f74
0x81771F48  lwz      r5, 0x64(r1)
0x81771F4C  cmplwi   cr6, r5, 0
0x81771F50  beq      cr6, 0x81771f6c
0x81771F54  lwz      r3, 0xd4(r31)
0x81771F58  lwz      r4, 0x68(r1)
0x81771F5C  cmplw    cr6, r4, r3
0x81771F60  beq      cr6, 0x81771f6c
0x81771F64  bl       0x8172df80
0x81771F68  lwz      r5, 0x64(r1)
0x81771F6C  lwz      r11, 0xd4(r31)
0x81771F70  add      r11, r11, r5
0x81771F74  stw      r11, 0xac(r31)
0x81771F78  lwz      r11, 8(r31)
0x81771F7C  cmpwi    cr6, r11, 4
0x81771F80  blt      cr6, 0x81771f8c
0x81771F84  li       r30, 0x4c7
0x81771F88  b        0x81771ff4
0x81771F8C  lwz      r11, 0xac(r31)
0x81771F90  lwz      r10, 0x4a8(r31)
0x81771F94  lwz      r27, 0x1c(r31)
0x81771F98  subf     r10, r11, r10
0x81771F9C  addis    r30, r10, 1
0x81771FA0  addic.   r30, r30, -0x7f00
0x81771FA4  bne      0x81771fb0
0x81771FA8  li       r30, 0x1f
0x81771FAC  b        0x81771ff4
0x81771FB0  stw      r11, 0xa0(r31)
0x81771FB4  addi     r29, r31, 0x20
0x81771FB8  stw      r30, 0xa4(r31)
0x81771FBC  li       r4, -1
0x81771FC0  mr       r3, r29
0x81771FC4  lwz      r5, 0xe4(r31)
0x81771FC8  addi     r28, r31, 0x74
0x81771FCC  bl       0x8185fb20
0x81771FD0  mr       r6, r28
0x81771FD4  mr       r5, r30
0x81771FD8  lwz      r4, 0xac(r31)
0x81771FDC  mr       r3, r27
0x81771FE0  bl       0x81774d28
0x81771FE4  or.      r30, r3, r3
0x81771FE8  beq      0x81772034
0x81771FEC  mr       r3, r29
0x81771FF0  bl       0x8185fc00
0x81771FF4  lwz      r11, 0xc(r31)
0x81771FF8  li       r10, 1
0x81771FFC  addi     r3, r31, 8
0x81772000  stw      r30, 0x94(r1)
0x81772004  stw      r10, 0x90(r1)
0x81772008  cmplwi   cr6, r11, 0
0x8177200C  beq      cr6, 0x81772034
0x81772010  lwz      r10, 8(r3)
0x81772014  rlwinm.  r10, r10, 0, 0xa, 0xa
0x81772018  beq      0x81772034
0x8177201C  li       r7, 8
0x81772020  addi     r6, r1, 0x90
0x81772024  lis      r5, 0x20
0x81772028  lwz      r4, 0xdc(r31)
0x8177202C  mtctr    r11
0x81772030  bctrl    
0x81772034  addi     r1, r1, 0xe0
0x81772038  b        0x8172d40c
~~~

### 0x81772860 (size 208)
- 0x81772894 computes 0x81AC7C38

~~~asm
0x81772860  mflr     r12
0x81772864  bl       0x8172d3cc
0x81772868  stwu     r1, -0x70(r1)
0x8177286C  lis      r11, -0x7ea0
0x81772870  mr       r31, r3
0x81772874  addi     r11, r11, 0xa24
0x81772878  stw      r11, 0(r3)
0x8177287C  bl       0x81770c68
0x81772880  lwz      r5, 0x4a8(r31)
0x81772884  cmplwi   cr6, r5, 0
0x81772888  beq      cr6, 0x817728ac
0x8177288C  lwz      r4, 0x18(r31)
0x81772890  lis      r11, -0x7e54
0x81772894  addi     r11, r11, 0x7c38
0x81772898  slwi     r10, r4, 2
0x8177289C  add      r11, r10, r11
0x817728A0  lwz      r11, -4(r11)
0x817728A4  addi     r3, r11, 8
0x817728A8  bl       0x8176d930
0x817728AC  lwz      r11, 0x1c(r31)
0x817728B0  li       r29, 0
0x817728B4  cmplwi   cr6, r11, 0
0x817728B8  beq      cr6, 0x817728c0
0x817728BC  stw      r29, 0x4e0(r11)
0x817728C0  addi     r3, r31, 0x74
0x817728C4  bl       0x81943c80
0x817728C8  addi     r3, r31, 0x48
0x817728CC  bl       0x81943c80
0x817728D0  addi     r30, r31, 0x20
0x817728D4  mr       r3, r30
0x817728D8  bl       0x81909780
0x817728DC  lwz      r3, 0x4bc(r31)
0x817728E0  cmplwi   cr6, r3, 0
0x817728E4  beq      cr6, 0x817728f4
0x817728E8  li       r4, 0
0x817728EC  bl       0x816d61a0
0x817728F0  stw      r29, 0x4bc(r31)
0x817728F4  addi     r3, r31, 0xf0
0x817728F8  bl       0x8176c1a8
0x817728FC  addi     r3, r31, 0x78
0x81772900  bl       0x81909780
0x81772904  addi     r3, r31, 0x4c
0x81772908  bl       0x81909780
0x8177290C  mr       r3, r30
0x81772910  bl       0x81909780
0x81772914  lis      r11, -0x7e9d
0x81772918  addi     r3, r31, 8
0x8177291C  addi     r11, r11, 0x3b50
0x81772920  stw      r11, 0(r31)
0x81772924  bl       0x81909780
0x81772928  addi     r1, r1, 0x70
0x8177292C  b        0x8172d41c
~~~

### 0x81772930 (size 68)
- 0x8177294C computes 0x81AC7C38

~~~asm
0x81772930  mflr     r12
0x81772934  bl       0x8172d3cc
0x81772938  stwu     r1, -0x70(r1)
0x8177293C  lwz      r29, 0x18(r3)
0x81772940  lis      r11, -0x7e54
0x81772944  mr       r30, r3
0x81772948  slwi     r10, r29, 2
0x8177294C  addi     r11, r11, 0x7c38
0x81772950  add      r11, r10, r11
0x81772954  lwz      r31, -4(r11)
0x81772958  bl       0x81772860
0x8177295C  mr       r5, r30
0x81772960  mr       r4, r29
0x81772964  addi     r3, r31, 8
0x81772968  bl       0x8176d930
0x8177296C  addi     r1, r1, 0x70
0x81772970  b        0x8172d41c
~~~

### 0x81772978 (size 456)
- 0x81772B04 computes 0x81AC7C38

~~~asm
0x81772978  mflr     r12
0x8177297C  bl       0x8172d3b4
0x81772980  stwu     r1, -0xa0(r1)
0x81772984  mr       r31, r3
0x81772988  mr       r25, r4
0x8177298C  addi     r3, r3, 8
0x81772990  li       r4, 1
0x81772994  mr       r24, r5
0x81772998  mr       r23, r6
0x8177299C  bl       0x817761a8
0x817729A0  lis      r11, -0x7ea0
0x817729A4  li       r30, 0
0x817729A8  addi     r11, r11, 0xa24
0x817729AC  stw      r30, 4(r31)
0x817729B0  addi     r29, r31, 0x20
0x817729B4  stw      r11, 0(r31)
0x817729B8  li       r4, 0
0x817729BC  mr       r3, r29
0x817729C0  bl       0x8185fce0
0x817729C4  addi     r28, r31, 0x48
0x817729C8  li       r5, 0
0x817729CC  addi     r3, r28, 4
0x817729D0  li       r4, 0
0x817729D4  bl       0x8173bf60
0x817729D8  lis      r11, -0x7ea0
0x817729DC  addi     r27, r31, 0x74
0x817729E0  addi     r11, r11, 0xa1c
0x817729E4  addi     r3, r27, 4
0x817729E8  stw      r11, 0x48(r31)
0x817729EC  li       r5, 0
0x817729F0  li       r4, 0
0x817729F4  bl       0x8173bf60
0x817729F8  lis      r11, -0x7ea0
0x817729FC  addi     r26, r31, 0xf0
0x81772A00  addi     r11, r11, 0xa20
0x81772A04  mr       r3, r26
0x81772A08  stw      r11, 0x74(r31)
0x81772A0C  bl       0x8176cf70
0x81772A10  lwz      r11, 0x10(r23)
0x81772A14  mr       r4, r31
0x81772A18  mr       r3, r29
0x81772A1C  stw      r11, 0x18(r31)
0x81772A20  lwz      r11, 0x14(r23)
0x81772A24  addi     r11, r11, 0x14
0x81772A28  stw      r11, 4(r31)
0x81772A2C  lwz      r11, 4(r23)
0x81772A30  stw      r11, 0xc(r31)
0x81772A34  lwz      r11, 8(r23)
0x81772A38  stw      r11, 0x10(r31)
0x81772A3C  stw      r23, 0x1c(r31)
0x81772A40  stw      r31, 0x4e0(r23)
0x81772A44  bl       0x8185fce0
0x81772A48  li       r5, 0
0x81772A4C  mr       r4, r31
0x81772A50  mr       r3, r28
0x81772A54  bl       0x81776968
0x81772A58  li       r5, 0
0x81772A5C  mr       r4, r31
0x81772A60  mr       r3, r27
0x81772A64  bl       0x81776910
0x81772A68  lis      r10, 2
0x81772A6C  slwi     r11, r24, 0x1f
0x81772A70  stw      r30, 0xac(r31)
0x81772A74  ori      r10, r10, 0xbf20
0x81772A78  stw      r30, 0xb4(r31)
0x81772A7C  li       r9, -1
0x81772A80  stw      r30, 0xb8(r31)
0x81772A84  stw      r10, 0xe4(r31)
0x81772A88  li       r8, 0xa
0x81772A8C  stw      r9, 0xb0(r31)
0x81772A90  stw      r30, 0xbc(r31)
0x81772A94  stw      r30, 0xc0(r31)
0x81772A98  stw      r30, 0xc4(r31)
0x81772A9C  stw      r30, 0xc8(r31)
0x81772AA0  stw      r30, 0xcc(r31)
0x81772AA4  stw      r30, 0xd0(r31)
0x81772AA8  stw      r30, 0xd4(r31)
0x81772AAC  stw      r30, 0xd8(r31)
0x81772AB0  stw      r30, 0xdc(r31)
0x81772AB4  stw      r30, 0xe0(r31)
0x81772AB8  stw      r8, 0xe8(r31)
0x81772ABC  lwz      r10, 0xec(r31)
0x81772AC0  clrlwi   r10, r10, 0x1a
0x81772AC4  or       r11, r10, r11
0x81772AC8  rlwinm   r11, r11, 0, 0x1a, 0
0x81772ACC  stw      r30, 0x490(r31)
0x81772AD0  stw      r30, 0x494(r31)
0x81772AD4  addi     r4, r31, 0x4d0
0x81772AD8  stw      r11, 0xec(r31)
0x81772ADC  addi     r5, r25, -0x4d0
0x81772AE0  std      r30, 0x498(r31)
0x81772AE4  mr       r3, r26
0x81772AE8  std      r30, 0x4a0(r31)
0x81772AEC  stw      r30, 0x4bc(r31)
0x81772AF0  stw      r30, 0x4cc(r31)
0x81772AF4  bl       0x8176c198
0x81772AF8  lwz      r4, 0x18(r31)
0x81772AFC  lis      r11, -0x7e54
0x81772B00  slwi     r10, r4, 2
0x81772B04  addi     r11, r11, 0x7c38
0x81772B08  lis      r5, 0
0x81772B0C  add      r11, r10, r11
0x81772B10  ori      r5, r5, 0x8100
0x81772B14  lwz      r11, -4(r11)
0x81772B18  addi     r3, r11, 8
0x81772B1C  bl       0x8176db88
0x81772B20  stw      r3, 0x4a8(r31)
0x81772B24  stw      r30, 0x4b4(r31)
0x81772B28  mr       r3, r31
0x81772B2C  stw      r30, 0x4b8(r31)
0x81772B30  stw      r30, 0x4ac(r31)
0x81772B34  stw      r30, 0x4b0(r31)
0x81772B38  addi     r1, r1, 0xa0
0x81772B3C  b        0x8172d404
~~~

### 0x81772CD8 (size 116)
- 0x81772CF8 computes 0x81AC7C38

~~~asm
0x81772CD8  mflr     r12
0x81772CDC  stw      r12, -8(r1)
0x81772CE0  std      r30, -0x18(r1)
0x81772CE4  std      r31, -0x10(r1)
0x81772CE8  stwu     r1, -0x70(r1)
0x81772CEC  lwz      r4, 0x10(r3)
0x81772CF0  lis      r11, -0x7e54
0x81772CF4  mr       r30, r3
0x81772CF8  addi     r11, r11, 0x7c38
0x81772CFC  slwi     r10, r4, 2
0x81772D00  li       r5, 0x11d0
0x81772D04  add      r11, r10, r11
0x81772D08  lwz      r11, -4(r11)
0x81772D0C  addi     r3, r11, 8
0x81772D10  bl       0x8176db88
0x81772D14  or.      r31, r3, r3
0x81772D18  beq      0x81772d30
0x81772D1C  mr       r6, r30
0x81772D20  li       r5, 0
0x81772D24  li       r4, 0x11d0
0x81772D28  mr       r3, r31
0x81772D2C  bl       0x81772978
0x81772D30  mr       r3, r31
0x81772D34  addi     r1, r1, 0x70
0x81772D38  lwz      r12, -8(r1)
0x81772D3C  mtlr     r12
0x81772D40  ld       r30, -0x18(r1)
0x81772D44  ld       r31, -0x10(r1)
0x81772D48  blr      
~~~

### 0x81773558 (size 500)
- 0x817735C0 computes 0x81AC7C38

~~~asm
0x81773558  mflr     r12
0x8177355C  bl       0x8172d3b8
0x81773560  stwu     r1, -0x1b0(r1)
0x81773564  lwz      r11, 0x38(r3)
0x81773568  li       r26, 0
0x8177356C  mr       r31, r3
0x81773570  rlwinm.  r10, r11, 0, 9, 9
0x81773574  mr       r30, r26
0x81773578  beq      0x81773740
0x8177357C  rlwinm.  r11, r11, 0, 0xf, 0xf
0x81773580  beq      0x81773740
0x81773584  lwz      r11, 0x20(r3)
0x81773588  li       r24, 1
0x8177358C  stw      r26, 0x50(r1)
0x81773590  addi     r8, r1, 0x50
0x81773594  stw      r24, 0x60(r1)
0x81773598  li       r7, 0
0x8177359C  stw      r26, 0x54(r1)
0x817735A0  addi     r6, r1, 0x60
0x817735A4  li       r5, 0
0x817735A8  lwz      r3, 0x10(r3)
0x817735AC  stw      r11, 0x64(r1)
0x817735B0  li       r4, 0
0x817735B4  bl       0x81741c50
0x817735B8  lis      r11, -0x7e54
0x817735BC  cmpwi    cr6, r3, -1
0x817735C0  addi     r25, r11, 0x7c38
0x817735C4  bne      cr6, 0x817735d4
0x817735C8  bl       0x817428d8
0x817735CC  mr       r30, r3
0x817735D0  b        0x817736b4
0x817735D4  cmpwi    cr6, r3, 0
0x817735D8  ble      cr6, 0x8177373c
0x817735DC  lwz      r4, 0x10(r31)
0x817735E0  lis      r5, 0
0x817735E4  slwi     r11, r4, 2
0x817735E8  ori      r5, r5, 0x8000
0x817735EC  add      r11, r11, r25
0x817735F0  lwz      r11, -4(r11)
0x817735F4  addi     r3, r11, 8
0x817735F8  bl       0x8176db88
0x817735FC  cmplwi   r3, 0
0x81773600  stw      r3, 0x6b0(r31)
0x81773604  beq      0x817736b4
0x81773608  stw      r26, 0x6b4(r31)
0x8177360C  addi     r3, r31, 0x40
0x81773610  bl       0x8176c1a8
0x81773614  lis      r10, -0x7ea0
0x81773618  lis      r11, -0x7ea0
0x8177361C  addi     r30, r31, 0x50c
0x81773620  addi     r29, r11, 0xa40
0x81773624  mr       r6, r30
0x81773628  mr       r5, r29
0x8177362C  li       r4, 0x7ff8
0x81773630  lwz      r11, 0x6b0(r31)
0x81773634  ld       r10, 0xa48(r10)
0x81773638  addi     r28, r11, 8
0x8177363C  mr       r3, r28
0x81773640  std      r10, 0(r11)
0x81773644  lhz      r7, 0x3c(r31)
0x81773648  bl       0x81a722e4
0x8177364C  cmpwi    r3, 0
0x81773650  ble      0x817736b0
0x81773654  subfic   r27, r3, 0x7ff8
0x81773658  add      r28, r3, r28
0x8177365C  cmplwi   cr6, r27, 0x11
0x81773660  ble      cr6, 0x817736b0
0x81773664  lis      r11, -0x7ea0
0x81773668  mr       r3, r28
0x8177366C  addi     r4, r11, 0xa2c
0x81773670  li       r5, 0x11
0x81773674  bl       0x8172d590
0x81773678  addi     r28, r28, 0x11
0x8177367C  addi     r27, r27, -0x11
0x81773680  lhz      r7, 0x3c(r31)
0x81773684  mr       r5, r29
0x81773688  mr       r6, r30
0x8177368C  mr       r4, r27
0x81773690  mr       r3, r28
0x81773694  bl       0x81a722e4
0x81773698  cmpwi    r3, 0
0x8177369C  ble      0x817736b0
0x817736A0  subf     r10, r3, r27
0x817736A4  add      r11, r3, r28
0x817736A8  cmplwi   cr6, r10, 4
0x817736AC  bgt      cr6, 0x817736e0
0x817736B0  li       r30, 8
0x817736B4  lwz      r5, 0x6b0(r31)
0x817736B8  cmplwi   cr6, r5, 0
0x817736BC  beq      cr6, 0x81773740
0x817736C0  lwz      r4, 0x10(r31)
0x817736C4  slwi     r11, r4, 2
0x817736C8  add      r11, r11, r25
0x817736CC  lwz      r11, -4(r11)
0x817736D0  addi     r3, r11, 8
0x817736D4  bl       0x8176d930
0x817736D8  stw      r26, 0x6b0(r31)
0x817736DC  b        0x81773740
0x817736E0  lis      r10, -0x7ea0
0x817736E4  li       r7, 0
0x817736E8  lwz      r10, 0x954(r10)
0x817736EC  stw      r10, 0(r11)
0x817736F0  addi     r11, r11, 4
0x817736F4  lwz      r4, 0x20(r31)
0x817736F8  lwz      r3, 0x10(r31)
0x817736FC  lwz      r5, 0x6b0(r31)
0x81773700  subf     r30, r5, r11
0x81773704  mr       r6, r30
0x81773708  bl       0x81741db0
0x8177370C  cmpwi    cr6, r3, -1
0x81773710  bne      cr6, 0x81773720
0x81773714  bl       0x817428d8
0x81773718  mr       r30, r3
0x8177371C  b        0x81773740
0x81773720  cmpw     cr6, r3, r30
0x81773724  beq      cr6, 0x81773730
0x81773728  li       r30, 0x3e4
0x8177372C  b        0x81773740
0x81773730  lwz      r11, 0x38(r31)
0x81773734  rlwimi   r11, r24, 0x1a, 5, 6
0x81773738  stw      r11, 0x38(r31)
0x8177373C  mr       r30, r26
0x81773740  mr       r3, r30
0x81773744  addi     r1, r1, 0x1b0
0x81773748  b        0x8172d408
~~~

### 0x81773750 (size 492)
- 0x817738C0 computes 0x81AC7C38

~~~asm
0x81773750  mflr     r12
0x81773754  bl       0x8172d3bc
0x81773758  stwu     r1, -0x2f0(r1)
0x8177375C  lwz      r11, 0x38(r3)
0x81773760  mr       r31, r3
0x81773764  rlwinm.  r11, r11, 0, 9, 9
0x81773768  bne      0x81773774
0x8177376C  li       r30, 0
0x81773770  b        0x81773930
0x81773774  lis      r10, -0x7ea1
0x81773778  lwz      r11, 0x10(r31)
0x8177377C  addi     r5, r31, 0x50c
0x81773780  addi     r4, r10, 0x3a4c
0x81773784  addi     r3, r1, 0xb0
0x81773788  addi     r29, r11, -1
0x8177378C  bl       0x81a735c4
0x81773790  addi     r11, r1, 0xa0
0x81773794  addi     r10, r1, 0x98
0x81773798  stw      r10, 0x64(r1)
0x8177379C  stw      r11, 0x6c(r1)
0x817737A0  mr       r7, r29
0x817737A4  lwz      r4, 0x614(r31)
0x817737A8  addi     r9, r1, 0x80
0x817737AC  addi     r30, r31, 0x610
0x817737B0  lis      r6, 0
0x817737B4  stw      r9, 0x5c(r1)
0x817737B8  li       r28, 0
0x817737BC  stw      r30, 0x54(r1)
0x817737C0  li       r11, 2
0x817737C4  li       r27, 1
0x817737C8  addi     r26, r1, 0x70
0x817737CC  li       r10, 0
0x817737D0  li       r9, 0
0x817737D4  li       r8, 0x10
0x817737D8  ori      r6, r6, 0xc11c
0x817737DC  addi     r5, r1, 0xb0
0x817737E0  addi     r3, r1, 0x90
0x817737E4  lwz      r29, 0x610(r31)
0x817737E8  lwz      r25, 0x14(r31)
0x817737EC  or       r4, r4, r29
0x817737F0  subfic   r4, r4, 0
0x817737F4  ld       r29, 0x30(r25)
0x817737F8  subfe    r4, r4, r4
0x817737FC  stw      r28, 0x78(r1)
0x81773800  and      r4, r4, r30
0x81773804  stw      r11, 0x74(r1)
0x81773808  stw      r28, 0x70(r1)
0x8177380C  stw      r27, 0x84(r1)
0x81773810  std      r29, 0x90(r1)
0x81773814  stw      r26, 0x88(r1)
0x81773818  stw      r28, 0x80(r1)
0x8177381C  bl       0x81961fb0
0x81773820  lis      r11, 9
0x81773824  stw      r3, 0x60c(r31)
0x81773828  ori      r11, r11, 0x312
0x8177382C  cmpw     cr6, r3, r11
0x81773830  beq      cr6, 0x81773844
0x81773834  cmpwi    cr6, r3, 0
0x81773838  beq      cr6, 0x81773844
0x8177383C  li       r30, 0x274d
0x81773840  b        0x81773930
0x81773844  lwz      r6, 0x70(r1)
0x81773848  lwz      r5, 0x78(r1)
0x8177384C  cmplwi   cr6, r6, 0
0x81773850  beq      cr6, 0x8177388c
0x81773854  cmplwi   cr6, r5, 0
0x81773858  beq      cr6, 0x8177388c
0x8177385C  li       r7, 0
0x81773860  lwz      r4, 0x20(r31)
0x81773864  lwz      r3, 0x10(r31)
0x81773868  bl       0x81741db0
0x8177386C  cmpwi    cr6, r3, -1
0x81773870  beq      cr6, 0x8177390c
0x81773874  cmplwi   cr6, r3, 0
0x81773878  beq      cr6, 0x8177390c
0x8177387C  lwz      r3, 0x78(r1)
0x81773880  bl       0x81964210
0x81773884  mr       r5, r28
0x81773888  stw      r28, 0x78(r1)
0x8177388C  lwz      r11, 0x38(r31)
0x81773890  lis      r10, 1
0x81773894  lwz      r9, 0x6b0(r31)
0x81773898  rlwimi   r11, r27, 0x18, 7, 8
0x8177389C  stw      r28, 0x508(r31)
0x817738A0  ori      r10, r10, 0xd4c0
0x817738A4  stw      r11, 0x38(r31)
0x817738A8  cmplwi   cr6, r9, 0
0x817738AC  stw      r10, 0x678(r31)
0x817738B0  bne      cr6, 0x817738e4
0x817738B4  lwz      r4, 0x10(r31)
0x817738B8  lis      r11, -0x7e54
0x817738BC  lis      r5, 0
0x817738C0  addi     r11, r11, 0x7c38
0x817738C4  slwi     r10, r4, 2
0x817738C8  ori      r5, r5, 0x8000
0x817738CC  add      r11, r10, r11
0x817738D0  lwz      r11, -4(r11)
0x817738D4  addi     r3, r11, 8
0x817738D8  bl       0x8176db88
0x817738DC  lwz      r5, 0x78(r1)
0x817738E0  stw      r3, 0x6b0(r31)
0x817738E4  lwz      r11, 0x6b0(r31)
0x817738E8  cmplwi   cr6, r11, 0
0x817738EC  bne      cr6, 0x81773928
0x817738F0  lis      r30, -0x7ff7
0x817738F4  cmplwi   cr6, r5, 0
0x817738F8  ori      r30, r30, 0x304
0x817738FC  beq      cr6, 0x81773930
0x81773900  mr       r3, r5
0x81773904  bl       0x81964210
0x81773908  b        0x81773930
0x8177390C  lwz      r3, 0x78(r1)
0x81773910  bl       0x81964210
0x81773914  mr       r3, r30
0x81773918  bl       0x81962910
0x8177391C  bl       0x817428d8
0x81773920  mr       r30, r3
0x81773924  b        0x81773930
0x81773928  mr       r30, r28
0x8177392C  stw      r28, 0x6b4(r31)
0x81773930  mr       r3, r30
0x81773934  addi     r1, r1, 0x2f0
0x81773938  b        0x8172d40c
~~~

### 0x81773940 (size 1696)
- 0x817739B4 computes 0x81AC7C38

~~~asm
0x81773940  mflr     r12
0x81773944  bl       0x8172d3ac
0x81773948  stwu     r1, -0x440(r1)
0x8177394C  lwz      r11, 0x38(r3)
0x81773950  mr       r31, r3
0x81773954  rlwinm.  r10, r11, 0, 9, 9
0x81773958  beq      0x81773fd0
0x8177395C  rlwinm.  r11, r11, 0, 8, 8
0x81773960  bne      0x81773fd0
0x81773964  lwz      r11, 0x20(r3)
0x81773968  li       r25, 1
0x8177396C  li       r26, 0
0x81773970  lwz      r3, 0x10(r3)
0x81773974  stw      r25, 0x2d0(r1)
0x81773978  addi     r8, r1, 0x70
0x8177397C  stw      r25, 0xb0(r1)
0x81773980  addi     r7, r1, 0x1c0
0x81773984  stw      r25, 0x1c0(r1)
0x81773988  addi     r6, r1, 0xb0
0x8177398C  stw      r26, 0x70(r1)
0x81773990  addi     r5, r1, 0x2d0
0x81773994  stw      r26, 0x74(r1)
0x81773998  li       r4, 0
0x8177399C  stw      r11, 0x2d4(r1)
0x817739A0  stw      r11, 0xb4(r1)
0x817739A4  stw      r11, 0x1c4(r1)
0x817739A8  bl       0x81741c50
0x817739AC  lis      r11, -0x7e54
0x817739B0  cmpwi    cr6, r3, -1
0x817739B4  addi     r24, r11, 0x7c38
0x817739B8  bne      cr6, 0x817739c8
0x817739BC  bl       0x817428d8
0x817739C0  mr       r30, r3
0x817739C4  b        0x81773f50
0x817739C8  cmpwi    cr6, r3, 0
0x817739CC  ble      cr6, 0x81773ca0
0x817739D0  addi     r4, r1, 0x1c0
0x817739D4  lwz      r3, 0x20(r31)
0x817739D8  bl       0x81742aa8
0x817739DC  cmpwi    r3, 0
0x817739E0  beq      0x817739ec
0x817739E4  li       r30, 0x274d
0x817739E8  b        0x81773f50
0x817739EC  lwz      r11, 0x508(r31)
0x817739F0  lis      r10, 9
0x817739F4  lis      r9, -0x7ff7
0x817739F8  ori      r29, r10, 0x312
0x817739FC  ori      r28, r9, 0x318
0x81773A00  li       r27, 2
0x81773A04  cmplwi   cr6, r11, 1
0x81773A08  blt      cr6, 0x81773aa8
0x81773A0C  beq      cr6, 0x81773b24
0x81773A10  cmplwi   cr6, r11, 3
0x81773A14  blt      cr6, 0x81773a24
0x81773A18  beq      cr6, 0x81773c08
0x81773A1C  li       r30, 0x274d
0x81773A20  b        0x81773fd4
0x81773A24  lwz      r11, 0x67c(r31)
0x81773A28  addi     r29, r31, 0x67c
0x81773A2C  addi     r11, r11, -0x3e5
0x81773A30  addic    r10, r11, -1
0x81773A34  subfe    r11, r10, r11
0x81773A38  clrlwi.  r11, r11, 0x18
0x81773A3C  beq      0x81773ca0
0x81773A40  li       r5, 0
0x81773A44  li       r4, 0
0x81773A48  mr       r3, r29
0x81773A4C  bl       0x817223b8
0x81773A50  or.      r30, r3, r3
0x81773A54  beq      0x81773a6c
0x81773A58  cmplwi   cr6, r30, 0x65b
0x81773A5C  bne      cr6, 0x81773f50
0x81773A60  mr       r3, r29
0x81773A64  bl       0x81722390
0x81773A68  b        0x817739c0
0x81773A6C  lwz      r3, 0x670(r31)
0x81773A70  bl       0x81964210
0x81773A74  stw      r26, 0x670(r31)
0x81773A78  li       r4, 0
0x81773A7C  addi     r3, r31, 0x610
0x81773A80  bl       0x819628a8
0x81773A84  cmpwi    r3, 0
0x81773A88  stw      r3, 0x60c(r31)
0x81773A8C  bne      0x817739c0
0x81773A90  lis      r11, 9
0x81773A94  stw      r25, 0x508(r31)
0x81773A98  li       r30, 0x2734
0x81773A9C  ori      r11, r11, 0x312
0x81773AA0  stw      r11, 0x60c(r31)
0x81773AA4  b        0x81773fd4
0x81773AA8  lwz      r11, 0x6b4(r31)
0x81773AAC  cmplwi   cr6, r11, 0
0x81773AB0  beq      cr6, 0x81773ac0
0x81773AB4  lwz      r11, 0x60c(r31)
0x81773AB8  cmpw     cr6, r11, r28
0x81773ABC  bne      cr6, 0x81773b24
0x81773AC0  addi     r4, r1, 0x2d0
0x81773AC4  lwz      r3, 0x20(r31)
0x81773AC8  bl       0x81742aa8
0x81773ACC  cmpwi    r3, 0
0x81773AD0  beq      0x81773ca0
0x81773AD4  lis      r9, 0
0x81773AD8  lwz      r11, 0x6b4(r31)
0x81773ADC  lwz      r10, 0x6b0(r31)
0x81773AE0  li       r7, 0
0x81773AE4  ori      r9, r9, 0x8000
0x81773AE8  lwz      r4, 0x20(r31)
0x81773AEC  add      r5, r10, r11
0x81773AF0  lwz      r3, 0x10(r31)
0x81773AF4  subf     r6, r11, r9
0x81773AF8  bl       0x81741cb8
0x81773AFC  cmpwi    cr6, r3, -1
0x81773B00  beq      cr6, 0x817739bc
0x81773B04  cmplwi   cr6, r3, 0
0x81773B08  bne      cr6, 0x81773b18
0x81773B0C  lis      r30, -0x7ff7
0x81773B10  ori      r30, r30, 0x304
0x81773B14  b        0x81773f50
0x81773B18  lwz      r11, 0x6b4(r31)
0x81773B1C  add      r11, r11, r3
0x81773B20  stw      r11, 0x6b4(r31)
0x81773B24  addi     r30, r31, 0x674
0x81773B28  stw      r30, 0x64(r1)
0x81773B2C  addi     r22, r1, 0xa0
0x81773B30  stw      r22, 0x6c(r1)
0x81773B34  addi     r21, r1, 0x88
0x81773B38  stw      r21, 0x5c(r1)
0x81773B3C  lwz      r9, 0x6b0(r31)
0x81773B40  addi     r10, r31, 0x650
0x81773B44  lwz      r8, 0x6b4(r31)
0x81773B48  addi     r11, r31, 0x668
0x81773B4C  lwz      r23, 0x14(r31)
0x81773B50  lis      r6, 0
0x81773B54  stw      r10, 0x80(r1)
0x81773B58  li       r10, 0
0x81773B5C  stw      r27, 0x654(r31)
0x81773B60  li       r7, 0
0x81773B64  stw      r9, 0x658(r31)
0x81773B68  addi     r9, r1, 0x78
0x81773B6C  stw      r8, 0x650(r31)
0x81773B70  li       r8, 0x10
0x81773B74  stw      r27, 0x7c(r1)
0x81773B78  ori      r6, r6, 0xc11c
0x81773B7C  stw      r26, 0x664(r31)
0x81773B80  li       r5, 0
0x81773B84  stw      r26, 0x78(r1)
0x81773B88  addi     r4, r31, 0x610
0x81773B8C  stw      r25, 0x8c(r1)
0x81773B90  addi     r3, r1, 0x98
0x81773B94  stw      r11, 0x90(r1)
0x81773B98  stw      r26, 0x88(r1)
0x81773B9C  stw      r26, 0x65c(r31)
0x81773BA0  stw      r26, 0x660(r31)
0x81773BA4  stw      r27, 0x66c(r31)
0x81773BA8  stw      r26, 0x668(r31)
0x81773BAC  ld       r11, 0x30(r23)
0x81773BB0  std      r11, 0x98(r1)
0x81773BB4  stw      r26, 0x54(r1)
0x81773BB8  bl       0x81961fb0
0x81773BBC  stw      r3, 0x60c(r31)
0x81773BC0  cmpwi    r3, 0
0x81773BC4  beq      0x81773be4
0x81773BC8  cmpw     cr6, r3, r29
0x81773BCC  beq      cr6, 0x81773be4
0x81773BD0  cmpwi    cr6, r3, 0
0x81773BD4  bge      cr6, 0x81773c08
0x81773BD8  lwz      r11, 0(r30)
0x81773BDC  rlwinm.  r11, r11, 0, 0x11, 0x11
0x81773BE0  beq      0x81773c08
0x81773BE4  addi     r4, r1, 0xb0
0x81773BE8  lwz      r3, 0x20(r31)
0x81773BEC  bl       0x81742aa8
0x81773BF0  cmpwi    r3, 0
0x81773BF4  bne      0x81773c08
0x81773BF8  li       r11, 3
0x81773BFC  li       r30, 0x2734
0x81773C00  stw      r11, 0x508(r31)
0x81773C04  b        0x81773fd4
0x81773C08  lwz      r11, 0x60c(r31)
0x81773C0C  cmpwi    cr6, r11, 0
0x81773C10  beq      cr6, 0x81773c30
0x81773C14  cmpw     cr6, r11, r29
0x81773C18  beq      cr6, 0x81773c30
0x81773C1C  cmpwi    cr6, r11, 0
0x81773C20  bge      cr6, 0x81773cb0
0x81773C24  lwz      r11, 0x674(r31)
0x81773C28  rlwinm.  r11, r11, 0, 0x11, 0x11
0x81773C2C  beq      0x81773cb0
0x81773C30  lwz      r11, 0x668(r31)
0x81773C34  cmplwi   cr6, r11, 0
0x81773C38  beq      cr6, 0x81773cb0
0x81773C3C  lwz      r11, 0x670(r31)
0x81773C40  cmplwi   cr6, r11, 0
0x81773C44  beq      cr6, 0x81773cb0
0x81773C48  addi     r4, r1, 0xb0
0x81773C4C  lwz      r3, 0x20(r31)
0x81773C50  bl       0x81742aa8
0x81773C54  cmpwi    r3, 0
0x81773C58  beq      0x81773ca0
0x81773C5C  li       r7, 0
0x81773C60  lwz      r6, 0x668(r31)
0x81773C64  lwz      r5, 0x670(r31)
0x81773C68  lwz      r4, 0x20(r31)
0x81773C6C  lwz      r3, 0x10(r31)
0x81773C70  bl       0x81741db0
0x81773C74  mr       r11, r3
0x81773C78  cmpwi    cr6, r3, -1
0x81773C7C  beq      cr6, 0x817739bc
0x81773C80  lwz      r10, 0x668(r31)
0x81773C84  cmplw    cr6, r3, r10
0x81773C88  lwz      r3, 0x670(r31)
0x81773C8C  bge      cr6, 0x81773ca8
0x81773C90  subf     r5, r11, r10
0x81773C94  add      r4, r3, r11
0x81773C98  stw      r5, 0x668(r31)
0x81773C9C  bl       0x8172df80
0x81773CA0  li       r30, 0x2734
0x81773CA4  b        0x81773fd4
0x81773CA8  bl       0x81964210
0x81773CAC  stw      r26, 0x670(r31)
0x81773CB0  lwz      r11, 0x60c(r31)
0x81773CB4  cmpw     cr6, r11, r28
0x81773CB8  beq      cr6, 0x81773fc4
0x81773CBC  cmpwi    cr6, r11, 0
0x81773CC0  bne      cr6, 0x81773e58
0x81773CC4  addi     r29, r31, 0x610
0x81773CC8  li       r5, 0
0x81773CCC  addi     r4, r31, 0x50c
0x81773CD0  mr       r3, r29
0x81773CD4  bl       0x81964638
0x81773CD8  cmpwi    r3, 0
0x81773CDC  bne      0x817739c0
0x81773CE0  addi     r30, r31, 0x634
0x81773CE4  li       r4, 4
0x81773CE8  mr       r5, r30
0x81773CEC  mr       r3, r29
0x81773CF0  bl       0x81963388
0x81773CF4  cmpwi    r3, 0
0x81773CF8  bne      0x81773b0c
0x81773CFC  lwz      r10, 0x63c(r31)
0x81773D00  lwz      r11, 0x638(r31)
0x81773D04  lwz      r9, 0(r30)
0x81773D08  add      r11, r10, r11
0x81773D0C  add      r11, r11, r9
0x81773D10  stw      r11, 0x69c(r31)
0x81773D14  cmplwi   cr6, r11, 0x4800
0x81773D18  bgt      cr6, 0x81773d24
0x81773D1C  li       r11, 0x4800
0x81773D20  stw      r11, 0x69c(r31)
0x81773D24  lwz      r5, 0x69c(r31)
0x81773D28  lwz      r11, 0x648(r31)
0x81773D2C  cmplwi   cr6, r11, 0
0x81773D30  stw      r5, 0x64c(r31)
0x81773D34  bne      cr6, 0x81773d54
0x81773D38  lwz      r4, 0x10(r31)
0x81773D3C  slwi     r11, r4, 2
0x81773D40  add      r11, r11, r24
0x81773D44  lwz      r11, -4(r11)
0x81773D48  addi     r3, r11, 8
0x81773D4C  bl       0x8176db88
0x81773D50  stw      r3, 0x648(r31)
0x81773D54  lwz      r11, 0x648(r31)
0x81773D58  cmplwi   cr6, r11, 0
0x81773D5C  bne      cr6, 0x81773d68
0x81773D60  li       r30, 8
0x81773D64  b        0x81773f50
0x81773D68  lwz      r11, 0x698(r31)
0x81773D6C  cmplwi   cr6, r11, 0
0x81773D70  bne      cr6, 0x81773d94
0x81773D74  lwz      r4, 0x10(r31)
0x81773D78  lwz      r5, 0x69c(r31)
0x81773D7C  slwi     r11, r4, 2
0x81773D80  add      r11, r11, r24
0x81773D84  lwz      r11, -4(r11)
0x81773D88  addi     r3, r11, 8
0x81773D8C  bl       0x8176db88
0x81773D90  stw      r3, 0x698(r31)
0x81773D94  lwz      r11, 0x698(r31)
0x81773D98  cmplwi   cr6, r11, 0
0x81773D9C  beq      cr6, 0x81773d60
0x81773DA0  lwz      r11, 0x6a8(r31)
0x81773DA4  cmplwi   cr6, r11, 0
0x81773DA8  bne      cr6, 0x81773dcc
0x81773DAC  lwz      r4, 0x10(r31)
0x81773DB0  lwz      r5, 0x69c(r31)
0x81773DB4  slwi     r11, r4, 2
0x81773DB8  add      r11, r11, r24
0x81773DBC  lwz      r11, -4(r11)
0x81773DC0  addi     r3, r11, 8
0x81773DC4  bl       0x8176db88
0x81773DC8  stw      r3, 0x6a8(r31)
0x81773DCC  lwz      r3, 0x6a8(r31)
0x81773DD0  cmplwi   cr6, r3, 0
0x81773DD4  beq      cr6, 0x81773d60
0x81773DD8  lwz      r11, 0x660(r31)
0x81773DDC  cmplwi   cr6, r11, 5
0x81773DE0  bne      cr6, 0x81773e14
0x81773DE4  lwz      r11, 0x69c(r31)
0x81773DE8  lwz      r5, 0x65c(r31)
0x81773DEC  cmplw    cr6, r5, r11
0x81773DF0  bgt      cr6, 0x81773d60
0x81773DF4  lwz      r10, 0x6b4(r31)
0x81773DF8  lwz      r11, 0x6b0(r31)
0x81773DFC  add      r11, r10, r11
0x81773E00  subf     r4, r5, r11
0x81773E04  bl       0x8172df80
0x81773E08  lwz      r11, 0x65c(r31)
0x81773E0C  stw      r11, 0x6ac(r31)
0x81773E10  b        0x81773e18
0x81773E14  stw      r26, 0x6ac(r31)
0x81773E18  lwz      r4, 0x10(r31)
0x81773E1C  lwz      r5, 0x6b0(r31)
0x81773E20  slwi     r11, r4, 2
0x81773E24  add      r11, r11, r24
0x81773E28  lwz      r11, -4(r11)
0x81773E2C  addi     r3, r11, 8
0x81773E30  bl       0x8176d930
0x81773E34  stw      r26, 0x6b0(r31)
0x81773E38  li       r4, -1
0x81773E3C  mr       r3, r31
0x81773E40  bl       0x81772d50
0x81773E44  lwz      r11, 0x38(r31)
0x81773E48  mr       r30, r26
0x81773E4C  rlwimi   r11, r25, 0x17, 7, 8
0x81773E50  stw      r11, 0x38(r31)
0x81773E54  b        0x81773fd4
0x81773E58  bge      cr6, 0x81773e68
0x81773E5C  lis      r30, -0x7ff7
0x81773E60  ori      r30, r30, 0x304
0x81773E64  b        0x81773f54
0x81773E68  lis      r10, 9
0x81773E6C  ori      r30, r10, 0x320
0x81773E70  cmpw     cr6, r11, r30
0x81773E74  bne      cr6, 0x81773e88
0x81773E78  stw      r29, 0x60c(r31)
0x81773E7C  li       r30, 0x2734
0x81773E80  stw      r25, 0x508(r31)
0x81773E84  b        0x81773fd4
0x81773E88  lwz      r11, 0x660(r31)
0x81773E8C  cmplwi   cr6, r11, 5
0x81773E90  bne      cr6, 0x81773ec0
0x81773E94  lwz      r11, 0x6b4(r31)
0x81773E98  lwz      r5, 0x65c(r31)
0x81773E9C  cmplw    cr6, r5, r11
0x81773EA0  bgt      cr6, 0x81773d60
0x81773EA4  lwz      r3, 0x6b0(r31)
0x81773EA8  subf     r10, r5, r3
0x81773EAC  add      r4, r10, r11
0x81773EB0  bl       0x8172df80
0x81773EB4  lwz      r11, 0x65c(r31)
0x81773EB8  stw      r11, 0x6b4(r31)
0x81773EBC  b        0x81773ec4
0x81773EC0  stw      r26, 0x6b4(r31)
0x81773EC4  lwz      r11, 0x60c(r31)
0x81773EC8  cmpw     cr6, r11, r29
0x81773ECC  beq      cr6, 0x81773fc4
0x81773ED0  cmpw     cr6, r11, r28
0x81773ED4  beq      cr6, 0x81773fc4
0x81773ED8  cmpw     cr6, r11, r30
0x81773EDC  beq      cr6, 0x81773fc4
0x81773EE0  lis      r10, 9
0x81773EE4  ori      r10, r10, 0x313
0x81773EE8  cmpw     cr6, r11, r10
0x81773EEC  bne      cr6, 0x81773a1c
0x81773EF0  lwz      r10, 0x668(r31)
0x81773EF4  cmplwi   cr6, r10, 0
0x81773EF8  beq      cr6, 0x81773f4c
0x81773EFC  cmplwi   cr6, r10, 0xffff
0x81773F00  bgt      cr6, 0x81773f4c
0x81773F04  lwz      r11, 0x38(r31)
0x81773F08  mr       r5, r26
0x81773F0C  rlwinm.  r9, r11, 0, 0xc, 0xc
0x81773F10  beq      0x81773f18
0x81773F14  mr       r5, r25
0x81773F18  rlwinm.  r11, r11, 0, 0xd, 0xd
0x81773F1C  beq      0x81773f24
0x81773F20  ori      r5, r5, 2
0x81773F24  addi     r6, r31, 0x67c
0x81773F28  lwz      r3, 0x670(r31)
0x81773F2C  clrlwi   r4, r10, 0x10
0x81773F30  bl       0x81828fb0
0x81773F34  mr       r30, r3
0x81773F38  cmplwi   cr6, r3, 0x3e5
0x81773F3C  bne      cr6, 0x81773f50
0x81773F40  li       r30, 0x2734
0x81773F44  stw      r27, 0x508(r31)
0x81773F48  b        0x81773fd4
0x81773F4C  li       r30, 0x54f
0x81773F50  mr       r11, r30
0x81773F54  mr       r4, r11
0x81773F58  mr       r3, r31
0x81773F5C  bl       0x81772d50
0x81773F60  lwz      r11, 0x38(r31)
0x81773F64  lwz      r5, 0x6b0(r31)
0x81773F68  rlwinm   r11, r11, 0, 9, 6
0x81773F6C  cmplwi   cr6, r5, 0
0x81773F70  stw      r11, 0x38(r31)
0x81773F74  beq      cr6, 0x81773f94
0x81773F78  lwz      r4, 0x10(r31)
0x81773F7C  slwi     r11, r4, 2
0x81773F80  add      r11, r11, r24
0x81773F84  lwz      r11, -4(r11)
0x81773F88  addi     r3, r11, 8
0x81773F8C  bl       0x8176d930
0x81773F90  stw      r26, 0x6b0(r31)
0x81773F94  lwz      r3, 0x670(r31)
0x81773F98  cmplwi   cr6, r3, 0
0x81773F9C  beq      cr6, 0x81773fa8
0x81773FA0  bl       0x81964210
0x81773FA4  stw      r26, 0x670(r31)
0x81773FA8  lwz      r11, 0x14(r31)
0x81773FAC  lwz      r3, 0x40(r11)
0x81773FB0  cmpwi    cr6, r3, 0
0x81773FB4  beq      cr6, 0x81773fd4
0x81773FB8  li       r4, 0
0x81773FBC  bl       0x8176e0d8
0x81773FC0  b        0x81773fd4
0x81773FC4  li       r30, 0x2734
0x81773FC8  stw      r26, 0x508(r31)
0x81773FCC  b        0x81773fd4
0x81773FD0  li       r30, 0
0x81773FD4  mr       r3, r30
0x81773FD8  addi     r1, r1, 0x440
0x81773FDC  b        0x8172d3fc
~~~

### 0x817740D8 (size 316)
- 0x81774180 computes 0x81AC7C38

~~~asm
0x817740D8  mflr     r12
0x817740DC  bl       0x8172d3cc
0x817740E0  stwu     r1, -0x70(r1)
0x817740E4  lwz      r4, 0x20(r3)
0x817740E8  mr       r31, r3
0x817740EC  cmpwi    cr6, r4, -1
0x817740F0  beq      cr6, 0x8177413c
0x817740F4  lwz      r11, 0x38(r3)
0x817740F8  rlwinm   r11, r11, 0, 4, 2
0x817740FC  rlwinm.  r10, r11, 0, 4, 4
0x81774100  stw      r11, 0x38(r3)
0x81774104  beq      0x81774128
0x81774108  li       r5, 0
0x8177410C  lwz      r3, 0x10(r3)
0x81774110  bl       0x81741b10
0x81774114  lis      r12, -0xa83
0x81774118  lwz      r11, 0x38(r31)
0x8177411C  ori      r12, r12, 0xffff
0x81774120  and      r11, r11, r12
0x81774124  stw      r11, 0x38(r31)
0x81774128  lwz      r4, 0x20(r31)
0x8177412C  lwz      r3, 0x10(r31)
0x81774130  bl       0x81741af8
0x81774134  li       r11, -1
0x81774138  stw      r11, 0x20(r31)
0x8177413C  lwz      r11, 0x67c(r31)
0x81774140  addi     r3, r31, 0x67c
0x81774144  cmplwi   cr6, r11, 0x3e5
0x81774148  bne      cr6, 0x81774154
0x8177414C  li       r4, 1
0x81774150  bl       0x816a26f8
0x81774154  lwz      r11, 0x614(r31)
0x81774158  addi     r30, r31, 0x610
0x8177415C  lwz      r10, 0x610(r31)
0x81774160  li       r29, 0
0x81774164  or.      r11, r11, r10
0x81774168  beq      0x81774178
0x8177416C  mr       r3, r30
0x81774170  bl       0x81962910
0x81774174  std      r29, 0(r30)
0x81774178  lwz      r5, 0x648(r31)
0x8177417C  lis      r11, -0x7e54
0x81774180  addi     r30, r11, 0x7c38
0x81774184  cmplwi   cr6, r5, 0
0x81774188  beq      cr6, 0x817741a8
0x8177418C  lwz      r4, 0x10(r31)
0x81774190  slwi     r11, r4, 2
0x81774194  add      r11, r11, r30
0x81774198  lwz      r11, -4(r11)
0x8177419C  addi     r3, r11, 8
0x817741A0  bl       0x8176d930
0x817741A4  stw      r29, 0x648(r31)
0x817741A8  lwz      r3, 0x670(r31)
0x817741AC  cmplwi   cr6, r3, 0
0x817741B0  beq      cr6, 0x817741bc
0x817741B4  bl       0x81964210
0x817741B8  stw      r29, 0x670(r31)
0x817741BC  lwz      r5, 0x698(r31)
0x817741C0  cmplwi   cr6, r5, 0
0x817741C4  beq      cr6, 0x817741e4
0x817741C8  lwz      r4, 0x10(r31)
0x817741CC  slwi     r11, r4, 2
0x817741D0  add      r11, r11, r30
0x817741D4  lwz      r11, -4(r11)
0x817741D8  addi     r3, r11, 8
0x817741DC  bl       0x8176d930
0x817741E0  stw      r29, 0x698(r31)
0x817741E4  lwz      r5, 0x6a8(r31)
0x817741E8  cmplwi   cr6, r5, 0
0x817741EC  beq      cr6, 0x8177420c
0x817741F0  lwz      r4, 0x10(r31)
0x817741F4  slwi     r11, r4, 2
0x817741F8  add      r11, r11, r30
0x817741FC  lwz      r11, -4(r11)
0x81774200  addi     r3, r11, 8
0x81774204  bl       0x8176d930
0x81774208  stw      r29, 0x6a8(r31)
0x8177420C  addi     r1, r1, 0x70
0x81774210  b        0x8172d41c
~~~

### 0x81774380 (size 116)
- 0x81774394 computes 0x81AC7C38

~~~asm
0x81774380  mflr     r12
0x81774384  bl       0x8172d3c8
0x81774388  stwu     r1, -0x80(r1)
0x8177438C  lis      r11, -0x7e54
0x81774390  slwi     r10, r3, 2
0x81774394  addi     r11, r11, 0x7c38
0x81774398  mr       r29, r4
0x8177439C  add      r11, r10, r11
0x817743A0  mr       r30, r3
0x817743A4  mr       r28, r5
0x817743A8  mr       r4, r3
0x817743AC  li       r5, 0x6c0
0x817743B0  lwz      r11, -4(r11)
0x817743B4  addi     r3, r11, 8
0x817743B8  bl       0x8176db88
0x817743BC  or.      r31, r3, r3
0x817743C0  beq      0x817743e8
0x817743C4  mr       r6, r28
0x817743C8  mr       r5, r29
0x817743CC  mr       r4, r30
0x817743D0  mr       r3, r31
0x817743D4  bl       0x817731a0
0x817743D8  li       r5, 0x100
0x817743DC  addi     r4, r31, 0x3e0
0x817743E0  addi     r3, r31, 0x40
0x817743E4  bl       0x8176c198
0x817743E8  mr       r3, r31
0x817743EC  addi     r1, r1, 0x80
0x817743F0  b        0x8172d418
~~~

### 0x817743F8 (size 116)
- 0x81774414 computes 0x81AC7C38

~~~asm
0x817743F8  mflr     r12
0x817743FC  bl       0x8172d3cc
0x81774400  stwu     r1, -0x70(r1)
0x81774404  lwz      r30, 0x10(r3)
0x81774408  lis      r11, -0x7e54
0x8177440C  lwz      r5, 0x6b0(r3)
0x81774410  mr       r31, r3
0x81774414  addi     r11, r11, 0x7c38
0x81774418  slwi     r10, r30, 2
0x8177441C  cmplwi   cr6, r5, 0
0x81774420  add      r11, r10, r11
0x81774424  lwz      r11, -4(r11)
0x81774428  addi     r29, r11, 8
0x8177442C  beq      cr6, 0x81774444
0x81774430  mr       r4, r30
0x81774434  mr       r3, r29
0x81774438  bl       0x8176d930
0x8177443C  li       r11, 0
0x81774440  stw      r11, 0x6b0(r31)
0x81774444  addi     r3, r31, 0x40
0x81774448  bl       0x8176c1a8
0x8177444C  mr       r3, r31
0x81774450  bl       0x81909780
0x81774454  mr       r5, r31
0x81774458  mr       r4, r30
0x8177445C  mr       r3, r29
0x81774460  bl       0x8176d930
0x81774464  addi     r1, r1, 0x70
0x81774468  b        0x8172d41c
~~~

### 0x817749E8 (size 496)
- 0x81774B98 computes 0x81AC7C38

~~~asm
0x817749E8  mflr     r12
0x817749EC  bl       0x8172d3c4
0x817749F0  stwu     r1, -0x1c0(r1)
0x817749F4  lwz      r11, 0x38(r3)
0x817749F8  mr       r31, r3
0x817749FC  rlwinm.  r10, r11, 0, 6, 6
0x81774A00  bne      0x81774bc8
0x81774A04  rlwinm.  r10, r11, 0, 9, 9
0x81774A08  li       r27, 0
0x81774A0C  beq      0x81774b74
0x81774A10  rlwinm.  r11, r11, 0, 0xf, 0xf
0x81774A14  beq      0x81774b74
0x81774A18  lwz      r11, 0x20(r3)
0x81774A1C  li       r28, 1
0x81774A20  stw      r27, 0x70(r1)
0x81774A24  addi     r8, r1, 0x70
0x81774A28  stw      r28, 0x80(r1)
0x81774A2C  li       r7, 0
0x81774A30  stw      r27, 0x74(r1)
0x81774A34  li       r6, 0
0x81774A38  addi     r5, r1, 0x80
0x81774A3C  lwz      r3, 0x10(r3)
0x81774A40  stw      r11, 0x84(r1)
0x81774A44  li       r4, 0
0x81774A48  bl       0x81741c50
0x81774A4C  cmpwi    cr6, r3, -1
0x81774A50  beq      cr6, 0x81774aa4
0x81774A54  cmpwi    cr6, r3, 0
0x81774A58  ble      cr6, 0x81774b6c
0x81774A5C  addi     r4, r1, 0x80
0x81774A60  lwz      r3, 0x20(r31)
0x81774A64  bl       0x81742aa8
0x81774A68  cmpwi    r3, 0
0x81774A6C  beq      0x81774b6c
0x81774A70  lis      r9, 0
0x81774A74  lwz      r11, 0x6b4(r31)
0x81774A78  lwz      r10, 0x6b0(r31)
0x81774A7C  li       r7, 0
0x81774A80  ori      r9, r9, 0x8000
0x81774A84  lwz      r4, 0x20(r31)
0x81774A88  add      r5, r11, r10
0x81774A8C  lwz      r3, 0x10(r31)
0x81774A90  subf     r6, r11, r9
0x81774A94  bl       0x81741cb8
0x81774A98  mr       r5, r3
0x81774A9C  cmpwi    cr6, r3, -1
0x81774AA0  bne      cr6, 0x81774ab0
0x81774AA4  bl       0x817428d8
0x81774AA8  mr       r30, r3
0x81774AAC  b        0x81774b84
0x81774AB0  cmplwi   cr6, r5, 0
0x81774AB4  bne      cr6, 0x81774ac4
0x81774AB8  lis      r30, -0x7ff7
0x81774ABC  ori      r30, r30, 0x304
0x81774AC0  b        0x81774b84
0x81774AC4  lwz      r6, 0x4e0(r31)
0x81774AC8  addi     r29, r31, 0x40
0x81774ACC  lwz      r4, 0x6b0(r31)
0x81774AD0  li       r10, 0
0x81774AD4  lwz      r11, 0x6b4(r31)
0x81774AD8  addi     r9, r1, 0x60
0x81774ADC  addi     r8, r1, 0x64
0x81774AE0  addi     r7, r1, 0x68
0x81774AE4  lwz      r3, 0xec(r6)
0x81774AE8  li       r6, 2
0x81774AEC  add      r4, r4, r11
0x81774AF0  rlwinm   r30, r3, 0x1a, 0x1f, 0x1f
0x81774AF4  mr       r3, r29
0x81774AF8  stw      r30, 0x54(r1)
0x81774AFC  bl       0x8176d700
0x81774B00  or.      r30, r3, r3
0x81774B04  bne      0x81774b84
0x81774B08  lwz      r11, 0x68(r1)
0x81774B0C  cmpwi    cr6, r11, 0
0x81774B10  bne      cr6, 0x81774b34
0x81774B14  lwz      r5, 0x60(r1)
0x81774B18  lwz      r4, 0x64(r1)
0x81774B1C  lwz      r3, 0x6b0(r31)
0x81774B20  bl       0x8172df80
0x81774B24  lwz      r11, 0x60(r1)
0x81774B28  li       r30, 0x2734
0x81774B2C  stw      r11, 0x6b4(r31)
0x81774B30  b        0x81774bcc
0x81774B34  lwz      r11, 0(r29)
0x81774B38  cmplwi   cr6, r11, 0xc8
0x81774B3C  beq      cr6, 0x81774b48
0x81774B40  li       r30, 0x4c9
0x81774B44  b        0x81774b84
0x81774B48  mr       r3, r31
0x81774B4C  bl       0x81773750
0x81774B50  or.      r30, r3, r3
0x81774B54  bne      0x81774b84
0x81774B58  lwz      r11, 0x38(r31)
0x81774B5C  mr       r30, r27
0x81774B60  rlwimi   r11, r28, 0x19, 5, 6
0x81774B64  stw      r11, 0x38(r31)
0x81774B68  b        0x81774bcc
0x81774B6C  li       r30, 0x2734
0x81774B70  b        0x81774bcc
0x81774B74  mr       r3, r31
0x81774B78  bl       0x81773750
0x81774B7C  or.      r30, r3, r3
0x81774B80  beq      0x81774bb8
0x81774B84  lwz      r5, 0x6b0(r31)
0x81774B88  cmplwi   cr6, r5, 0
0x81774B8C  beq      cr6, 0x81774bcc
0x81774B90  lwz      r4, 0x10(r31)
0x81774B94  lis      r11, -0x7e54
0x81774B98  addi     r11, r11, 0x7c38
0x81774B9C  slwi     r10, r4, 2
0x81774BA0  add      r11, r10, r11
0x81774BA4  lwz      r11, -4(r11)
0x81774BA8  addi     r3, r11, 8
0x81774BAC  bl       0x8176d930
0x81774BB0  stw      r27, 0x6b0(r31)
0x81774BB4  b        0x81774bcc
0x81774BB8  lwz      r11, 0x38(r31)
0x81774BBC  li       r10, 1
0x81774BC0  rlwimi   r11, r10, 0x19, 5, 6
0x81774BC4  stw      r11, 0x38(r31)
0x81774BC8  li       r30, 0
0x81774BCC  mr       r3, r30
0x81774BD0  addi     r1, r1, 0x1c0
0x81774BD4  b        0x8172d414
~~~

### 0x81775950 (size 1512)
- 0x81775B08 computes 0x81AC7C38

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

### 0x81776270 (size 792)
- 0x81776364 computes 0x81AC7C38

~~~asm
0x81776270  mflr     r12
0x81776274  bl       0x8172d3cc
0x81776278  stwu     r1, -0xb0(r1)
0x8177627C  lwz      r30, -0x2c(r3)
0x81776280  addi     r5, r3, 0x14
0x81776284  addi     r8, r1, 0x54
0x81776288  li       r7, 0
0x8177628C  addi     r6, r1, 0x50
0x81776290  mr       r29, r3
0x81776294  addi     r31, r3, -0x48
0x81776298  lwz      r4, 0x20(r30)
0x8177629C  lwz      r3, 0x10(r30)
0x817762A0  bl       0x81741c78
0x817762A4  cmpwi    r3, 0
0x817762A8  bne      0x81776358
0x817762AC  bl       0x8173fe70
0x817762B0  lwz      r10, 0xec(r31)
0x817762B4  mr       r11, r3
0x817762B8  rlwinm.  r9, r10, 0, 1, 1
0x817762BC  addi     r3, r31, 8
0x817762C0  bne      0x8177632c
0x817762C4  oris     r10, r10, 0x4000
0x817762C8  rlwinm.  r9, r10, 0, 9, 9
0x817762CC  stw      r10, 0xec(r31)
0x817762D0  bne      0x81776300
0x817762D4  stw      r11, 0x5c(r1)
0x817762D8  li       r10, 5
0x817762DC  lwz      r11, 0xc(r31)
0x817762E0  stw      r10, 0x58(r1)
0x817762E4  cmplwi   cr6, r11, 0
0x817762E8  beq      cr6, 0x81776580
0x817762EC  lwz      r10, 8(r3)
0x817762F0  rlwinm.  r10, r10, 0, 0xa, 0xa
0x817762F4  beq      0x81776580
0x817762F8  addi     r6, r1, 0x58
0x817762FC  b        0x8177656c
0x81776300  stw      r11, 0x64(r1)
0x81776304  li       r10, 1
0x81776308  lwz      r11, 0xc(r31)
0x8177630C  stw      r10, 0x60(r1)
0x81776310  cmplwi   cr6, r11, 0
0x81776314  beq      cr6, 0x81776580
0x81776318  lwz      r10, 8(r3)
0x8177631C  rlwinm.  r10, r10, 0, 0xa, 0xa
0x81776320  beq      0x81776580
0x81776324  addi     r6, r1, 0x60
0x81776328  b        0x8177656c
0x8177632C  stw      r11, 0x6c(r1)
0x81776330  li       r10, 4
0x81776334  lwz      r11, 0xc(r31)
0x81776338  stw      r10, 0x68(r1)
0x8177633C  cmplwi   cr6, r11, 0
0x81776340  beq      cr6, 0x81776580
0x81776344  lwz      r10, 8(r3)
0x81776348  rlwinm.  r10, r10, 0, 0xa, 0xa
0x8177634C  beq      0x81776580
0x81776350  addi     r6, r1, 0x68
0x81776354  b        0x8177656c
0x81776358  lwz      r10, 0x10(r30)
0x8177635C  lis      r11, -0x7e54
0x81776360  lwz      r4, 0x50(r1)
0x81776364  addi     r11, r11, 0x7c38
0x81776368  slwi     r10, r10, 2
0x8177636C  add      r11, r10, r11
0x81776370  lwz      r3, -4(r11)
0x81776374  bl       0x817761c0
0x81776378  mr       r3, r30
0x8177637C  lwz      r4, 0x50(r1)
0x81776380  bl       0x81773fe0
0x81776384  mr       r4, r29
0x81776388  mr       r3, r30
0x8177638C  bl       0x81774bd8
0x81776390  mr       r11, r3
0x81776394  cmplwi   cr6, r3, 0x103
0x81776398  bne      cr6, 0x817764c4
0x8177639C  lwz      r10, 0xec(r31)
0x817763A0  rlwinm.  r11, r10, 0, 1, 1
0x817763A4  bne      0x81776490
0x817763A8  lwz      r11, 0x1c(r31)
0x817763AC  lwz      r11, 0x38(r11)
0x817763B0  rlwinm.  r9, r11, 0, 0, 0
0x817763B4  beq      0x81776448
0x817763B8  rlwinm.  r9, r11, 0, 9, 9
0x817763BC  beq      0x81776448
0x817763C0  rlwinm.  r11, r11, 0, 0xe, 0xe
0x817763C4  bne      0x81776448
0x817763C8  lwz      r11, 0x38(r30)
0x817763CC  mr       r8, r29
0x817763D0  mr       r3, r30
0x817763D4  oris     r11, r11, 2
0x817763D8  stw      r11, 0x38(r30)
0x817763DC  lwz      r11, 0x4a8(r31)
0x817763E0  lwz      r10, 0xd4(r31)
0x817763E4  lwz      r6, 0xcc(r31)
0x817763E8  lwz      r9, 0xb0(r31)
0x817763EC  lwz      r7, 0xd0(r31)
0x817763F0  subf     r9, r7, r9
0x817763F4  stw      r9, 0xb0(r31)
0x817763F8  subf     r10, r11, r10
0x817763FC  addi     r4, r11, 1
0x81776400  addi     r5, r10, -1
0x81776404  bl       0x81774ef0
0x81776408  or.      r29, r3, r3
0x8177640C  beq      0x81776580
0x81776410  mr       r3, r30
0x81776414  bl       0x817740d8
0x81776418  lwz      r11, 0xc(r31)
0x8177641C  li       r10, 5
0x81776420  stw      r29, 0x74(r1)
0x81776424  addi     r3, r31, 8
0x81776428  stw      r10, 0x70(r1)
0x8177642C  cmplwi   cr6, r11, 0
0x81776430  beq      cr6, 0x81776580
0x81776434  lwz      r10, 8(r3)
0x81776438  rlwinm.  r10, r10, 0, 0xa, 0xa
0x8177643C  beq      0x81776580
0x81776440  addi     r6, r1, 0x70
0x81776444  b        0x8177656c
0x81776448  oris     r11, r10, 0x4000
0x8177644C  rlwinm.  r10, r11, 0, 9, 9
0x81776450  stw      r11, 0xec(r31)
0x81776454  bne      0x81776484
0x81776458  lwz      r11, 0xc(r31)
0x8177645C  addi     r3, r31, 8
0x81776460  cmplwi   cr6, r11, 0
0x81776464  beq      cr6, 0x81776580
0x81776468  lwz      r10, 8(r3)
0x8177646C  rlwinm.  r10, r10, 0, 9, 9
0x81776470  beq      0x81776580
0x81776474  li       r7, 0
0x81776478  li       r6, 0
0x8177647C  lis      r5, 0x40
0x81776480  b        0x81776574
0x81776484  mr       r3, r31
0x81776488  bl       0x81772228
0x8177648C  b        0x81776580
0x81776490  lwz      r10, 0x504(r30)
0x81776494  addi     r3, r31, 8
0x81776498  lwz      r11, 0xc(r31)
0x8177649C  cmplwi   cr6, r11, 0
0x817764A0  stw      r10, 0x50(r1)
0x817764A4  beq      cr6, 0x81776580
0x817764A8  lwz      r10, 8(r3)
0x817764AC  rlwinm.  r10, r10, 0, 0xb, 0xb
0x817764B0  beq      0x81776580
0x817764B4  li       r7, 4
0x817764B8  addi     r6, r1, 0x50
0x817764BC  lis      r5, 0x10
0x817764C0  b        0x81776574
0x817764C4  cmplwi   cr6, r11, 0
0x817764C8  beq      cr6, 0x81776580
0x817764CC  lwz      r10, 0xec(r31)
0x817764D0  addi     r3, r31, 8
0x817764D4  rlwinm.  r9, r10, 0, 1, 1
0x817764D8  bne      0x81776544
0x817764DC  oris     r10, r10, 0x4000
0x817764E0  rlwinm.  r9, r10, 0, 9, 9
0x817764E4  stw      r10, 0xec(r31)
0x817764E8  bne      0x81776518
0x817764EC  stw      r11, 0x7c(r1)
0x817764F0  li       r10, 5
0x817764F4  lwz      r11, 0xc(r31)
0x817764F8  stw      r10, 0x78(r1)
0x817764FC  cmplwi   cr6, r11, 0
0x81776500  beq      cr6, 0x81776580
0x81776504  lwz      r10, 8(r3)
0x81776508  rlwinm.  r10, r10, 0, 0xa, 0xa
0x8177650C  beq      0x81776580
0x81776510  addi     r6, r1, 0x78
0x81776514  b        0x8177656c
0x81776518  stw      r11, 0x84(r1)
0x8177651C  li       r10, 1
0x81776520  lwz      r11, 0xc(r31)
0x81776524  stw      r10, 0x80(r1)
0x81776528  cmplwi   cr6, r11, 0
0x8177652C  beq      cr6, 0x81776580
0x81776530  lwz      r10, 8(r3)
0x81776534  rlwinm.  r10, r10, 0, 0xa, 0xa
0x81776538  beq      0x81776580
0x8177653C  addi     r6, r1, 0x80
0x81776540  b        0x8177656c
0x81776544  stw      r11, 0x8c(r1)
0x81776548  li       r10, 4
0x8177654C  lwz      r11, 0xc(r31)
0x81776550  stw      r10, 0x88(r1)
0x81776554  cmplwi   cr6, r11, 0
0x81776558  beq      cr6, 0x81776580
0x8177655C  lwz      r10, 8(r3)
0x81776560  rlwinm.  r10, r10, 0, 0xa, 0xa
0x81776564  beq      0x81776580
0x81776568  addi     r6, r1, 0x88
0x8177656C  li       r7, 8
0x81776570  lis      r5, 0x20
0x81776574  lwz      r4, 0xdc(r31)
0x81776578  mtctr    r11
0x8177657C  bctrl    
0x81776580  addi     r1, r1, 0xb0
0x81776584  b        0x8172d41c
~~~

### 0x81776588 (size 96)
- 0x817765A0 computes 0x81AC7C38

~~~asm
0x81776588  mflr     r12
0x8177658C  bl       0x8172d3cc
0x81776590  stwu     r1, -0x70(r1)
0x81776594  lwz      r10, -0x5c(r3)
0x81776598  lis      r11, -0x7e54
0x8177659C  mr       r30, r3
0x817765A0  addi     r11, r11, 0x7c38
0x817765A4  slwi     r10, r10, 2
0x817765A8  addi     r31, r3, -0x74
0x817765AC  add      r11, r10, r11
0x817765B0  mr       r29, r4
0x817765B4  lwz      r3, -4(r11)
0x817765B8  bl       0x81776218
0x817765BC  lwz      r11, 0x78(r30)
0x817765C0  mr       r5, r29
0x817765C4  lwz      r4, 0x2c(r30)
0x817765C8  mr       r3, r31
0x817765CC  rlwinm.  r11, r11, 0, 2, 2
0x817765D0  beq      0x817765dc
0x817765D4  bl       0x81772040
0x817765D8  b        0x817765e0
0x817765DC  bl       0x81771a00
0x817765E0  addi     r1, r1, 0x70
0x817765E4  b        0x8172d41c
~~~

### 0x81778E50 (size 88)
- 0x81778E74 computes 0x81AC7C58

~~~asm
0x81778E50  mflr     r12
0x81778E54  stw      r12, -8(r1)
0x81778E58  std      r31, -0x10(r1)
0x81778E5C  stwu     r1, -0x60(r1)
0x81778E60  bl       0x81a722d4
0x81778E64  lis      r31, -0x7e58
0x81778E68  lwz      r3, 0x6cc0(r31)
0x81778E6C  bl       0x81a72384
0x81778E70  lis      r11, -0x7e54
0x81778E74  addi     r3, r11, 0x7c58
0x81778E78  bl       0x8177a0c0
0x81778E7C  lwz      r11, 0x6cc0(r31)
0x81778E80  mr       r31, r3
0x81778E84  mr       r3, r11
0x81778E88  bl       0x81a72394
0x81778E8C  bl       0x81a722c4
0x81778E90  mr       r3, r31
0x81778E94  addi     r1, r1, 0x60
0x81778E98  lwz      r12, -8(r1)
0x81778E9C  mtlr     r12
0x81778EA0  ld       r31, -0x10(r1)
0x81778EA4  blr      
~~~

### 0x81778EA8 (size 88)
- 0x81778ECC computes 0x81AC7C58

~~~asm
0x81778EA8  mflr     r12
0x81778EAC  stw      r12, -8(r1)
0x81778EB0  std      r31, -0x10(r1)
0x81778EB4  stwu     r1, -0x60(r1)
0x81778EB8  bl       0x81a722d4
0x81778EBC  lis      r31, -0x7e58
0x81778EC0  lwz      r3, 0x6cc0(r31)
0x81778EC4  bl       0x81a72384
0x81778EC8  lis      r11, -0x7e54
0x81778ECC  addi     r3, r11, 0x7c58
0x81778ED0  bl       0x81779108
0x81778ED4  lwz      r11, 0x6cc0(r31)
0x81778ED8  mr       r31, r3
0x81778EDC  mr       r3, r11
0x81778EE0  bl       0x81a72394
0x81778EE4  bl       0x81a722c4
0x81778EE8  mr       r3, r31
0x81778EEC  addi     r1, r1, 0x60
0x81778EF0  lwz      r12, -8(r1)
0x81778EF4  mtlr     r12
0x81778EF8  ld       r31, -0x10(r1)
0x81778EFC  blr      
~~~

### 0x81778F00 (size 104)
- 0x81778F24 computes 0x81AC7C58

~~~asm
0x81778F00  mflr     r12
0x81778F04  bl       0x8172d3cc
0x81778F08  stwu     r1, -0x70(r1)
0x81778F0C  mr       r29, r3
0x81778F10  bl       0x81a722d4
0x81778F14  lis      r30, -0x7e58
0x81778F18  lwz      r3, 0x6cc0(r30)
0x81778F1C  bl       0x81a72384
0x81778F20  lis      r11, -0x7e54
0x81778F24  addi     r31, r11, 0x7c58
0x81778F28  mr       r3, r31
0x81778F2C  bl       0x817791e0
0x81778F30  mr       r3, r31
0x81778F34  mr       r4, r29
0x81778F38  bl       0x817796f0
0x81778F3C  cmpwi    r3, 0
0x81778F40  mr       r3, r31
0x81778F44  beq      0x81778f50
0x81778F48  bl       0x81779bd0
0x81778F4C  b        0x81778f54
0x81778F50  bl       0x817798e8
0x81778F54  lwz      r3, 0x6cc0(r30)
0x81778F58  bl       0x81a72394
0x81778F5C  bl       0x81a722c4
0x81778F60  addi     r1, r1, 0x70
0x81778F64  b        0x8172d41c
~~~

### 0x81778FE8 (size 220)
- 0x8177903C computes 0x81AC7C58

~~~asm
0x81778FE8  mflr     r12
0x81778FEC  bl       0x8172d3bc
0x81778FF0  stwu     r1, -0x90(r1)
0x81778FF4  mr       r30, r3
0x81778FF8  mr       r31, r4
0x81778FFC  mr       r28, r5
0x81779000  li       r27, 0
0x81779004  li       r25, 0
0x81779008  bl       0x81a722d4
0x8177900C  lis      r26, -0x7e58
0x81779010  lwz      r3, 0x6cc0(r26)
0x81779014  bl       0x81a72384
0x81779018  clrlwi   r11, r30, 0x18
0x8177901C  cmplwi   cr6, r11, 1
0x81779020  blt      cr6, 0x81779090
0x81779024  cmplwi   cr6, r31, 0
0x81779028  beq      cr6, 0x81779090
0x8177902C  cmplwi   cr6, r28, 0
0x81779030  beq      cr6, 0x81779090
0x81779034  lis      r11, -0x7e54
0x81779038  mr       r25, r31
0x8177903C  addi     r29, r11, 0x7c58
0x81779040  mr       r3, r29
0x81779044  bl       0x81779108
0x81779048  cmpwi    r3, 0
0x8177904C  beq      0x81779058
0x81779050  li       r31, 0x65b
0x81779054  b        0x81779094
0x81779058  lis      r11, -0x7e88
0x8177905C  mr       r3, r29
0x81779060  li       r8, 0
0x81779064  addi     r7, r11, -0x7028
0x81779068  mr       r6, r28
0x8177906C  mr       r5, r31
0x81779070  mr       r4, r30
0x81779074  li       r27, 1
0x81779078  bl       0x81779db8
0x8177907C  or.      r31, r3, r3
0x81779080  bne      0x81779094
0x81779084  mr       r3, r29
0x81779088  bl       0x8177a030
0x8177908C  b        0x81779094
0x81779090  li       r31, 0x57
0x81779094  lwz      r3, 0x6cc0(r26)
0x81779098  bl       0x81a72394
0x8177909C  bl       0x81a722c4
0x817790A0  cmpwi    cr6, r27, 0
0x817790A4  bne      cr6, 0x817790b8
0x817790A8  cmplwi   cr6, r25, 0
0x817790AC  beq      cr6, 0x817790b8
0x817790B0  mr       r3, r25
0x817790B4  bl       0x81a72184
0x817790B8  mr       r3, r31
0x817790BC  addi     r1, r1, 0x90
0x817790C0  b        0x8172d40c
~~~

### 0x81779C88 (size 116)
- 0x81779CB4 computes 0x81AC7C58

~~~asm
0x81779C88  mflr     r12
0x81779C8C  stw      r12, -8(r1)
0x81779C90  std      r31, -0x10(r1)
0x81779C94  stwu     r1, -0x60(r1)
0x81779C98  bl       0x81a722d4
0x81779C9C  lis      r31, -0x7e58
0x81779CA0  lwz      r3, 0x6cf4(r31)
0x81779CA4  bl       0x81a72384
0x81779CA8  lis      r10, -0x7e54
0x81779CAC  lwz      r3, 0x6cf4(r31)
0x81779CB0  li       r11, 1
0x81779CB4  addi     r31, r10, 0x7c58
0x81779CB8  stw      r11, 0x68(r31)
0x81779CBC  bl       0x81a72394
0x81779CC0  bl       0x81a722c4
0x81779CC4  mr       r3, r31
0x81779CC8  bl       0x81779108
0x81779CCC  cmpwi    r3, 0
0x81779CD0  beq      0x81779ce8
0x81779CD4  mr       r3, r31
0x81779CD8  li       r4, 3
0x81779CDC  bl       0x817793e8
0x81779CE0  mr       r3, r31
0x81779CE4  bl       0x81779af0
0x81779CE8  addi     r1, r1, 0x60
0x81779CEC  lwz      r12, -8(r1)
0x81779CF0  mtlr     r12
0x81779CF4  ld       r31, -0x10(r1)
0x81779CF8  blr      
~~~

### 0x81942498 (size 144)
- 0x819424AC computes 0x81AC7C00

~~~asm
0x81942498  mflr     r12
0x8194249C  bl       0x8172d3c8
0x819424A0  stwu     r1, -0xa0(r1)
0x819424A4  lis      r11, -0x7e54
0x819424A8  lwz      r31, 0(r4)
0x819424AC  addi     r29, r11, 0x7c00
0x819424B0  mr       r3, r29
0x819424B4  bl       0x81763388
0x819424B8  addi     r30, r31, 0x9a0
0x819424BC  mr       r28, r3
0x819424C0  mr       r3, r30
0x819424C4  bl       0x819d9e78
0x819424C8  cmpwi    r3, 0
0x819424CC  beq      0x81942514
0x819424D0  mr       r3, r30
0x819424D4  bl       0x81943a80
0x819424D8  addi     r9, r1, 0x50
0x819424DC  li       r11, 0
0x819424E0  li       r10, 4
0x819424E4  li       r8, 0xd
0x819424E8  addi     r4, r1, 0x50
0x819424EC  std      r11, 0(r9)
0x819424F0  mr       r3, r31
0x819424F4  std      r11, 8(r9)
0x819424F8  std      r11, 0x10(r9)
0x819424FC  std      r11, 0x18(r9)
0x81942500  std      r11, 0x20(r9)
0x81942504  stw      r10, 0x54(r1)
0x81942508  stw      r8, 0x58(r1)
0x8194250C  stw      r10, 0x50(r1)
0x81942510  bl       0x819421b8
0x81942514  mr       r3, r29
0x81942518  mr       r4, r28
0x8194251C  bl       0x81763410
0x81942520  addi     r1, r1, 0xa0
0x81942524  b        0x8172d418
~~~

### 0x819425B8 (size 176)
- 0x819425CC computes 0x81AC7C00

~~~asm
0x819425B8  mflr     r12
0x819425BC  bl       0x8172d3c8
0x819425C0  stwu     r1, -0xa0(r1)
0x819425C4  lis      r11, -0x7e54
0x819425C8  lwz      r30, 0(r4)
0x819425CC  addi     r29, r11, 0x7c00
0x819425D0  mr       r3, r29
0x819425D4  bl       0x81763388
0x819425D8  addi     r31, r30, 0xa20
0x819425DC  mr       r28, r3
0x819425E0  mr       r3, r31
0x819425E4  bl       0x819d9e78
0x819425E8  cmpwi    r3, 0
0x819425EC  beq      0x81942654
0x819425F0  mr       r3, r31
0x819425F4  bl       0x81943a80
0x819425F8  addi     r10, r1, 0x50
0x819425FC  li       r11, 0
0x81942600  li       r9, 4
0x81942604  li       r8, 0xd
0x81942608  li       r7, 6
0x8194260C  std      r11, 0(r10)
0x81942610  std      r11, 8(r10)
0x81942614  std      r11, 0x10(r10)
0x81942618  std      r11, 0x18(r10)
0x8194261C  std      r11, 0x20(r10)
0x81942620  stw      r9, 0x54(r1)
0x81942624  stw      r8, 0x58(r1)
0x81942628  stw      r7, 0x50(r1)
0x8194262C  lwz      r11, 0x17c(r30)
0x81942630  cmplwi   cr6, r11, 0
0x81942634  beq      cr6, 0x81942648
0x81942638  lwz      r10, 0(r11)
0x8194263C  rlwinm.  r10, r10, 0, 0, 0
0x81942640  beq      0x81942648
0x81942644  stw      r11, 0x5c(r1)
0x81942648  addi     r4, r1, 0x50
0x8194264C  mr       r3, r30
0x81942650  bl       0x819421b8
0x81942654  mr       r3, r29
0x81942658  mr       r4, r28
0x8194265C  bl       0x81763410
0x81942660  addi     r1, r1, 0xa0
0x81942664  b        0x8172d418
~~~

### 0x81942668 (size 156)
- 0x81942680 computes 0x81AC7C00

~~~asm
0x81942668  mflr     r12
0x8194266C  bl       0x8172d3c4
0x81942670  stwu     r1, -0xb0(r1)
0x81942674  lis      r11, -0x7e54
0x81942678  lwz      r31, 0(r4)
0x8194267C  lwz      r28, 4(r4)
0x81942680  addi     r29, r11, 0x7c00
0x81942684  mr       r3, r29
0x81942688  bl       0x81763388
0x8194268C  addi     r30, r31, 0xa78
0x81942690  mr       r27, r3
0x81942694  mr       r3, r30
0x81942698  bl       0x819d9e78
0x8194269C  cmpwi    r3, 0
0x819426A0  beq      0x819426f0
0x819426A4  mr       r3, r30
0x819426A8  bl       0x81943a80
0x819426AC  addi     r10, r1, 0x50
0x819426B0  li       r11, 0
0x819426B4  li       r9, 4
0x819426B8  li       r8, 0xd
0x819426BC  li       r7, 7
0x819426C0  std      r11, 0(r10)
0x819426C4  addi     r4, r1, 0x50
0x819426C8  std      r11, 8(r10)
0x819426CC  mr       r3, r31
0x819426D0  std      r11, 0x10(r10)
0x819426D4  std      r11, 0x18(r10)
0x819426D8  std      r11, 0x20(r10)
0x819426DC  stw      r9, 0x54(r1)
0x819426E0  stw      r8, 0x58(r1)
0x819426E4  stw      r7, 0x50(r1)
0x819426E8  stw      r28, 0x5c(r1)
0x819426EC  bl       0x819421b8
0x819426F0  mr       r3, r29
0x819426F4  mr       r4, r27
0x819426F8  bl       0x81763410
0x819426FC  addi     r1, r1, 0xb0
0x81942700  b        0x8172d414
~~~

### 0x81943B10 (size 96)
- 0x81943B34 computes 0x81AC7C00

~~~asm
0x81943B10  mflr     r12
0x81943B14  bl       0x8172d3c8
0x81943B18  stwu     r1, -0x80(r1)
0x81943B1C  lwz      r11, 0x14(r3)
0x81943B20  mr       r31, r3
0x81943B24  cmpwi    cr6, r11, 0
0x81943B28  beq      cr6, 0x81943b68
0x81943B2C  lis      r11, -0x7e54
0x81943B30  lwz      r30, 0x10(r3)
0x81943B34  addi     r29, r11, 0x7c00
0x81943B38  mr       r3, r29
0x81943B3C  bl       0x81763388
0x81943B40  mr       r28, r3
0x81943B44  li       r5, -1
0x81943B48  mr       r4, r31
0x81943B4C  mr       r3, r30
0x81943B50  bl       0x817484a0
0x81943B54  li       r11, 0
0x81943B58  mr       r3, r29
0x81943B5C  stw      r11, 0x14(r31)
0x81943B60  mr       r4, r28
0x81943B64  bl       0x81763410
0x81943B68  addi     r1, r1, 0x80
0x81943B6C  b        0x8172d418
~~~

### 0x81943B70 (size 192)
- 0x81943B88 computes 0x81AC7C00

~~~asm
0x81943B70  mflr     r12
0x81943B74  bl       0x8172d3c0
0x81943B78  stwu     r1, -0x90(r1)
0x81943B7C  lis      r11, -0x7e54
0x81943B80  lwz      r30, 0x10(r3)
0x81943B84  mr       r31, r3
0x81943B88  addi     r29, r11, 0x7c00
0x81943B8C  mr       r26, r4
0x81943B90  mr       r3, r29
0x81943B94  mr       r28, r5
0x81943B98  bl       0x81763388
0x81943B9C  mr       r27, r3
0x81943BA0  mr       r3, r31
0x81943BA4  bl       0x81943b10
0x81943BA8  lis      r11, -0x7ea1
0x81943BAC  stw      r26, 0x18(r31)
0x81943BB0  lwz      r10, 0x5c(r30)
0x81943BB4  lwz      r11, 0x46c(r11)
0x81943BB8  lwz      r11, 0x10(r11)
0x81943BBC  subf     r11, r10, r11
0x81943BC0  cmplwi   cr6, r11, 0xc8
0x81943BC4  ble      cr6, 0x81943bcc
0x81943BC8  li       r11, 0xc8
0x81943BCC  subfic   r11, r11, 0xc8
0x81943BD0  addi     r10, r28, 0x19
0x81943BD4  cmplw    cr6, r10, r11
0x81943BD8  bge      cr6, 0x81943be4
0x81943BDC  li       r10, 0
0x81943BE0  b        0x81943bf8
0x81943BE4  subf     r11, r11, r10
0x81943BE8  li       r10, 0x3e8
0x81943BEC  addi     r11, r11, 0xc7
0x81943BF0  mulli    r11, r11, 5
0x81943BF4  divwu    r10, r11, r10
0x81943BF8  li       r9, 1
0x81943BFC  lwz      r11, 0x58(r30)
0x81943C00  mr       r4, r31
0x81943C04  stw      r9, 0x14(r31)
0x81943C08  add      r11, r11, r10
0x81943C0C  mr       r3, r30
0x81943C10  addi     r5, r11, 1
0x81943C14  bl       0x817484a0
0x81943C18  mr       r3, r29
0x81943C1C  mr       r4, r27
0x81943C20  bl       0x81763410
0x81943C24  li       r3, 0
0x81943C28  addi     r1, r1, 0x90
0x81943C2C  b        0x8172d410
~~~

### 0x81A70170 (size 52)
- 0x81A70180 computes 0x81AC7C58

~~~asm
0x81A70170  mflr     r12
0x81A70174  stw      r12, -8(r1)
0x81A70178  stwu     r1, -0x60(r1)
0x81A7017C  lis      r11, -0x7e54
0x81A70180  addi     r3, r11, 0x7c58
0x81A70184  bl       0x81779d00
0x81A70188  lis      r11, -0x7e59
0x81A7018C  addi     r3, r11, 0x1878
0x81A70190  bl       0x819c8bf0
0x81A70194  addi     r1, r1, 0x60
0x81A70198  lwz      r12, -8(r1)
0x81A7019C  mtlr     r12
0x81A701A0  blr      
~~~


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

## NetDll_XmlDownloadContinue (0x0098)
- Export address: 0x817769B8
- PDATA function: not in PDATA

~~~asm
0x817769B8  mr       r3, r4
0x817769BC  mr       r4, r5
0x817769C0  b        0x817784e0
~~~

## NetDll_XmlDownloadStop (0x0099)
- Export address: 0x817769C8
- PDATA function: 0x817769C8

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

## NetDll_XmlDownloadGetParseTime (0x009A)
- Export address: 0x81776A08
- PDATA function: not in PDATA

~~~asm
0x81776A08  lwz      r3, 0x958(r4)
0x81776A0C  blr      
0x81776A10  lwz      r3, 0x944(r4)
0x81776A14  blr      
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
~~~

## NetDll_XmlDownloadGetReceivedDataSize (0x009B)
- Export address: 0x81776A10
- PDATA function: not in PDATA

~~~asm
0x81776A10  lwz      r3, 0x944(r4)
0x81776A14  blr      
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
~~~

## NetDll_XHttpOpen (0x00CB)
- Export address: 0x8176BC90
- PDATA function: not in PDATA

~~~asm
0x8176BC90  lis      r11, -0x7e54
0x8176BC94  slwi     r10, r3, 2
0x8176BC98  addi     r11, r11, 0x7c38
0x8176BC9C  add      r11, r10, r11
0x8176BCA0  lwz      r3, -4(r11)
0x8176BCA4  b        0x81769f60
0x8176BCA8  lis      r11, -0x7e54
0x8176BCAC  slwi     r10, r3, 2
0x8176BCB0  addi     r11, r11, 0x7c38
0x8176BCB4  add      r11, r10, r11
0x8176BCB8  lwz      r3, -4(r11)
0x8176BCBC  b        0x8176a0f0
0x8176BCC0  lis      r11, -0x7e54
0x8176BCC4  slwi     r10, r3, 2
0x8176BCC8  addi     r11, r11, 0x7c38
0x8176BCCC  add      r11, r10, r11
0x8176BCD0  lwz      r3, -4(r11)
0x8176BCD4  b        0x8176a200
0x8176BCD8  mflr     r12
0x8176BCDC  stw      r12, -8(r1)
0x8176BCE0  std      r31, -0x10(r1)
0x8176BCE4  stwu     r1, -0x60(r1)
0x8176BCE8  cmplwi   cr6, r4, 0
0x8176BCEC  bne      cr6, 0x8176bcfc
0x8176BCF0  li       r31, 0
0x8176BCF4  li       r3, 0x2ef2
0x8176BCF8  b        0x8176bd0c
0x8176BCFC  lwz      r31, 4(r4)
0x8176BD00  li       r3, 0
0x8176BD04  stw      r5, 4(r4)
0x8176BD08  stw      r6, 8(r4)
0x8176BD0C  bl       0x81722020
0x8176BD10  mr       r3, r31
0x8176BD14  addi     r1, r1, 0x60
0x8176BD18  lwz      r12, -8(r1)
0x8176BD1C  mtlr     r12
0x8176BD20  ld       r31, -0x10(r1)
0x8176BD24  blr      
0x8176BD28  mflr     r12
0x8176BD2C  stw      r12, -8(r1)
~~~

## NetDll_XHttpSetStatusCallback (0x00CE)
- Export address: 0x8176BCD8
- PDATA function: 0x8176BCD8

~~~asm
0x8176BCD8  mflr     r12
0x8176BCDC  stw      r12, -8(r1)
0x8176BCE0  std      r31, -0x10(r1)
0x8176BCE4  stwu     r1, -0x60(r1)
0x8176BCE8  cmplwi   cr6, r4, 0
0x8176BCEC  bne      cr6, 0x8176bcfc
0x8176BCF0  li       r31, 0
0x8176BCF4  li       r3, 0x2ef2
0x8176BCF8  b        0x8176bd0c
0x8176BCFC  lwz      r31, 4(r4)
0x8176BD00  li       r3, 0
0x8176BD04  stw      r5, 4(r4)
0x8176BD08  stw      r6, 8(r4)
0x8176BD0C  bl       0x81722020
0x8176BD10  mr       r3, r31
0x8176BD14  addi     r1, r1, 0x60
0x8176BD18  lwz      r12, -8(r1)
0x8176BD1C  mtlr     r12
0x8176BD20  ld       r31, -0x10(r1)
0x8176BD24  blr      
~~~

## NetDll_XHttpOpenRequest (0x00CF)
- Export address: 0x8176C138
- PDATA function: 0x8176C138

~~~asm
0x8176C138  mflr     r12
0x8176C13C  stw      r12, -8(r1)
0x8176C140  std      r31, -0x10(r1)
0x8176C144  stwu     r1, -0x70(r1)
0x8176C148  lis      r11, -0x7e54
0x8176C14C  stw      r10, 0x5c(r1)
0x8176C150  slwi     r10, r3, 2
0x8176C154  addi     r11, r11, 0x7c38
0x8176C158  li       r3, 0
0x8176C15C  add      r11, r10, r11
0x8176C160  li       r10, 0
0x8176C164  stw      r3, 0x54(r1)
0x8176C168  lwz      r3, -4(r11)
0x8176C16C  bl       0x8176a398
0x8176C170  mr       r31, r3
0x8176C174  bl       0x8171c888
0x8176C178  bl       0x81722020
0x8176C17C  mr       r3, r31
0x8176C180  addi     r1, r1, 0x70
0x8176C184  lwz      r12, -8(r1)
0x8176C188  mtlr     r12
0x8176C18C  ld       r31, -0x10(r1)
0x8176C190  blr      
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

## XML response/download object vtable (0x81600B1C)

| Slot | Stored value | Resolved export | PDATA function |
|---:|---:|---:|---|
| 0 | 0x81777C78 | — | — |
| 1 | 0x81777ED0 | — | — |
| 2 | 0x81778008 | — | — |
| 3 | 0x81964638 | — | — |
| 4 | 0x81777AA0 | — | — |
| 5 | 0x81964638 | — | — |
| 6 | 0x81778168 | — | — |
| 7 | 0x81778210 | — | — |
| 8 | 0x81777ED0 | — | — |
| 9 | 0x81778008 | — | — |
| 10 | 0x81964638 | — | — |
| 11 | 0x81777AA0 | — | — |
| 12 | 0x81964638 | — | — |
| 13 | 0x817781C0 | — | — |
| 14 | 0x81778488 | — | — |
| 15 | 0x81778570 | — | — |

## secondary XML response object vtable (0x81600B78)

| Slot | Stored value | Resolved export | PDATA function |
|---:|---:|---:|---|
| 0 | 0x81778D68 | — | — |
| 1 | 0x81778700 | — | — |
| 2 | 0x00000000 | — | — |
| 3 | 0x00000000 | — | — |
| 4 | 0x00000000 | — | — |
| 5 | 0x00000000 | — | — |
| 6 | 0x5C446576 | — | — |
| 7 | 0x6963655C | — | — |
| 8 | 0x4364526F | — | — |
| 9 | 0x6D300000 | — | — |
| 10 | 0x5C446576 | — | — |
| 11 | 0x6963655C | — | — |
| 12 | 0x4364526F | — | — |
| 13 | 0x6D305C64 | — | — |
| 14 | 0x65666175 | — | — |
| 15 | 0x6C742E78 | — | — |

## XML HTTP request object creation and validation (0x8176A398)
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

## XML download XHttpSetStatusCallback registration (0x8176BCD8)
- PDATA function: 0x8176BCD8

~~~asm
0x8176BCD8  mflr     r12
0x8176BCDC  stw      r12, -8(r1)
0x8176BCE0  std      r31, -0x10(r1)
0x8176BCE4  stwu     r1, -0x60(r1)
0x8176BCE8  cmplwi   cr6, r4, 0
0x8176BCEC  bne      cr6, 0x8176bcfc
0x8176BCF0  li       r31, 0
0x8176BCF4  li       r3, 0x2ef2
0x8176BCF8  b        0x8176bd0c
0x8176BCFC  lwz      r31, 4(r4)
0x8176BD00  li       r3, 0
0x8176BD04  stw      r5, 4(r4)
0x8176BD08  stw      r6, 8(r4)
0x8176BD0C  bl       0x81722020
0x8176BD10  mr       r3, r31
0x8176BD14  addi     r1, r1, 0x60
0x8176BD18  lwz      r12, -8(r1)
0x8176BD1C  mtlr     r12
0x8176BD20  ld       r31, -0x10(r1)
0x8176BD24  blr      
~~~

## XML download XHttpOpen session creation (0x8176BC90)
- PDATA function: not in PDATA

~~~asm
0x8176BC90  lis      r11, -0x7e54
0x8176BC94  slwi     r10, r3, 2
0x8176BC98  addi     r11, r11, 0x7c38
0x8176BC9C  add      r11, r10, r11
0x8176BCA0  lwz      r3, -4(r11)
0x8176BCA4  b        0x81769f60
0x8176BCA8  lis      r11, -0x7e54
0x8176BCAC  slwi     r10, r3, 2
0x8176BCB0  addi     r11, r11, 0x7c38
0x8176BCB4  add      r11, r10, r11
0x8176BCB8  lwz      r3, -4(r11)
0x8176BCBC  b        0x8176a0f0
0x8176BCC0  lis      r11, -0x7e54
0x8176BCC4  slwi     r10, r3, 2
0x8176BCC8  addi     r11, r11, 0x7c38
0x8176BCCC  add      r11, r10, r11
0x8176BCD0  lwz      r3, -4(r11)
0x8176BCD4  b        0x8176a200
0x8176BCD8  mflr     r12
0x8176BCDC  stw      r12, -8(r1)
0x8176BCE0  std      r31, -0x10(r1)
0x8176BCE4  stwu     r1, -0x60(r1)
0x8176BCE8  cmplwi   cr6, r4, 0
0x8176BCEC  bne      cr6, 0x8176bcfc
0x8176BCF0  li       r31, 0
0x8176BCF4  li       r3, 0x2ef2
0x8176BCF8  b        0x8176bd0c
0x8176BCFC  lwz      r31, 4(r4)
0x8176BD00  li       r3, 0
0x8176BD04  stw      r5, 4(r4)
0x8176BD08  stw      r6, 8(r4)
0x8176BD0C  bl       0x81722020
0x8176BD10  mr       r3, r31
0x8176BD14  addi     r1, r1, 0x60
0x8176BD18  lwz      r12, -8(r1)
0x8176BD1C  mtlr     r12
0x8176BD20  ld       r31, -0x10(r1)
0x8176BD24  blr      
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
~~~

## XML download XHttpConnect (0x8176BCC0)
- PDATA function: not in PDATA

~~~asm
0x8176BCC0  lis      r11, -0x7e54
0x8176BCC4  slwi     r10, r3, 2
0x8176BCC8  addi     r11, r11, 0x7c38
0x8176BCCC  add      r11, r10, r11
0x8176BCD0  lwz      r3, -4(r11)
0x8176BCD4  b        0x8176a200
0x8176BCD8  mflr     r12
0x8176BCDC  stw      r12, -8(r1)
0x8176BCE0  std      r31, -0x10(r1)
0x8176BCE4  stwu     r1, -0x60(r1)
0x8176BCE8  cmplwi   cr6, r4, 0
0x8176BCEC  bne      cr6, 0x8176bcfc
0x8176BCF0  li       r31, 0
0x8176BCF4  li       r3, 0x2ef2
0x8176BCF8  b        0x8176bd0c
0x8176BCFC  lwz      r31, 4(r4)
0x8176BD00  li       r3, 0
0x8176BD04  stw      r5, 4(r4)
0x8176BD08  stw      r6, 8(r4)
0x8176BD0C  bl       0x81722020
0x8176BD10  mr       r3, r31
0x8176BD14  addi     r1, r1, 0x60
0x8176BD18  lwz      r12, -8(r1)
0x8176BD1C  mtlr     r12
0x8176BD20  ld       r31, -0x10(r1)
0x8176BD24  blr      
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

## XML download XHttpOpenRequest (0x8176C138)
- PDATA function: 0x8176C138

~~~asm
0x8176C138  mflr     r12
0x8176C13C  stw      r12, -8(r1)
0x8176C140  std      r31, -0x10(r1)
0x8176C144  stwu     r1, -0x70(r1)
0x8176C148  lis      r11, -0x7e54
0x8176C14C  stw      r10, 0x5c(r1)
0x8176C150  slwi     r10, r3, 2
0x8176C154  addi     r11, r11, 0x7c38
0x8176C158  li       r3, 0
0x8176C15C  add      r11, r10, r11
0x8176C160  li       r10, 0
0x8176C164  stw      r3, 0x54(r1)
0x8176C168  lwz      r3, -4(r11)
0x8176C16C  bl       0x8176a398
0x8176C170  mr       r31, r3
0x8176C174  bl       0x8171c888
0x8176C178  bl       0x81722020
0x8176C17C  mr       r3, r31
0x8176C180  addi     r1, r1, 0x70
0x8176C184  lwz      r12, -8(r1)
0x8176C188  mtlr     r12
0x8176C18C  ld       r31, -0x10(r1)
0x8176C190  blr      
~~~

## XML response object size/state validation helper (0x817786A8)
- PDATA function: not in PDATA

~~~asm
0x817786A8  lis      r11, 2
0x817786AC  cmplw    cr6, r5, r11
0x817786B0  beq      cr6, 0x817786f0
0x817786B4  lis      r11, 8
0x817786B8  cmplw    cr6, r5, r11
0x817786BC  beq      cr6, 0x817786f0
0x817786C0  lis      r11, 0x10
0x817786C4  cmplw    cr6, r5, r11
0x817786C8  beq      cr6, 0x817786f0
0x817786CC  lis      r11, 0x20
0x817786D0  cmplw    cr6, r5, r11
0x817786D4  bne      cr6, 0x817786f0
0x817786D8  lwz      r11, 4(r6)
0x817786DC  cmpwi    cr6, r11, 0
0x817786E0  ble      cr6, 0x817786f8
0x817786E4  clrlwi   r11, r11, 0x10
0x817786E8  oris     r11, r11, 0x8007
0x817786EC  b        0x817786f8
0x817786F0  li       r11, 0
0x817786F4  stw      r7, 0x28(r4)
0x817786F8  stw      r11, 0xc(r4)
0x817786FC  blr      
0x81778700  lwz      r11, 0(r5)
0x81778704  li       r3, 0
0x81778708  add      r11, r11, r4
0x8177870C  stw      r11, 0(r5)
0x81778710  blr      
~~~

## XML download continue state machine (0x817784E0)
- PDATA function: 0x817784E0

~~~asm
0x817784E0  mflr     r12
0x817784E4  stw      r12, -8(r1)
0x817784E8  std      r31, -0x10(r1)
0x817784EC  stwu     r1, -0x60(r1)
0x817784F0  mr       r31, r3
0x817784F4  lwz      r3, 0x948(r3)
0x817784F8  cmpwi    cr6, r3, 1
0x817784FC  bne      cr6, 0x81778558
0x81778500  addi     r3, r31, 0x904
0x81778504  bl       0x81778a48
0x81778508  cmpwi    r3, 0
0x8177850C  beq      0x8177851c
0x81778510  cmpwi    cr6, r3, 1
0x81778514  bne      cr6, 0x81778548
0x81778518  b        0x81778558
0x8177851C  lwz      r11, 0x944(r31)
0x81778520  cmplwi   cr6, r11, 0
0x81778524  bne      cr6, 0x81778534
0x81778528  lis      r3, -0x7ff9
0x8177852C  ori      r3, r3, 0x45d
0x81778530  b        0x81778548
0x81778534  lwz      r10, 0x954(r31)
0x81778538  cmplw    cr6, r10, r11
0x8177853C  beq      cr6, 0x81778550
0x81778540  lis      r3, -0x7ff9
0x81778544  ori      r3, r3, 0xb
0x81778548  stw      r3, 0x948(r31)
0x8177854C  b        0x81778558
0x81778550  li       r11, 0
0x81778554  stw      r11, 0x948(r31)
0x81778558  addi     r1, r1, 0x60
0x8177855C  lwz      r12, -8(r1)
0x81778560  mtlr     r12
0x81778564  ld       r31, -0x10(r1)
0x81778568  blr      
~~~

## XML download continue nested response processing helper (0x81778A48)
- PDATA function: 0x81778A48

~~~asm
0x81778A48  mflr     r12
0x81778A4C  bl       0x8172d3c0
0x81778A50  stwu     r1, -0x90(r1)
0x81778A54  lwz      r11, 8(r3)
0x81778A58  mr       r31, r3
0x81778A5C  mr       r5, r4
0x81778A60  cmpwi    cr6, r11, 4
0x81778A64  bne      cr6, 0x81778a70
0x81778A68  lwz      r30, 0xc(r3)
0x81778A6C  b        0x81778cf0
0x81778A70  lwz      r4, 0x18(r31)
0x81778A74  lwz      r3, 4(r31)
0x81778A78  bl       0x8176be28
0x81778A7C  li       r26, 4
0x81778A80  li       r27, 0
0x81778A84  cmpwi    r3, 0
0x81778A88  beq      0x81778cd8
0x81778A8C  lwz      r30, 0xc(r31)
0x81778A90  cmpwi    cr6, r30, 1
0x81778A94  beq      cr6, 0x81778cf0
0x81778A98  cmpwi    cr6, r30, 0
0x81778A9C  bne      cr6, 0x81778c3c
0x81778AA0  lwz      r11, 8(r31)
0x81778AA4  cmpwi    cr6, r11, 1
0x81778AA8  beq      cr6, 0x81778cb0
0x81778AAC  cmpwi    cr6, r11, 2
0x81778AB0  beq      cr6, 0x81778ba4
0x81778AB4  lwz      r11, 0x40(r31)
0x81778AB8  mr       r28, r27
0x81778ABC  lwz      r4, 0x28(r31)
0x81778AC0  add      r10, r4, r11
0x81778AC4  lwz      r11, 0x24(r31)
0x81778AC8  stw      r10, 0x40(r31)
0x81778ACC  cmpwi    cr6, r11, -1
0x81778AD0  beq      cr6, 0x81778b54
0x81778AD4  subf.    r11, r4, r11
0x81778AD8  stw      r11, 0x24(r31)
0x81778ADC  bne      0x81778b6c
0x81778AE0  li       r28, 1
0x81778AE4  lwz      r11, 0(r31)
0x81778AE8  addi     r29, r31, 0x2c
0x81778AEC  mr       r6, r28
0x81778AF0  mr       r5, r29
0x81778AF4  mr       r3, r31
0x81778AF8  lwz      r11, 4(r11)
0x81778AFC  mtctr    r11
0x81778B00  bctrl    
0x81778B04  or.      r30, r3, r3
0x81778B08  blt      0x81778c3c
0x81778B0C  cmpwi    cr6, r28, 0
0x81778B10  bne      cr6, 0x81778c80
0x81778B14  lwz      r11, 0x10(r31)
0x81778B18  li       r9, 1
0x81778B1C  lwz      r10, 0x14(r31)
0x81778B20  lwz      r5, 0(r29)
0x81778B24  add      r10, r10, r11
0x81778B28  lwz      r11, 0x24(r31)
0x81778B2C  stw      r9, 0xc(r31)
0x81778B30  subf     r6, r5, r10
0x81778B34  cmpwi    cr6, r11, -1
0x81778B38  stw      r6, 0x50(r1)
0x81778B3C  beq      cr6, 0x81778b88
0x81778B40  cmplw    cr6, r6, r11
0x81778B44  ble      cr6, 0x81778b90
0x81778B48  mr       r6, r11
0x81778B4C  stw      r11, 0x50(r1)
0x81778B50  b        0x81778b90
0x81778B54  lwz      r9, 0x3c(r31)
0x81778B58  cmplw    cr6, r10, r9
0x81778B5C  ble      cr6, 0x81778b6c
0x81778B60  lis      r30, -0x7ff9
0x81778B64  ori      r30, r30, 0xea
0x81778B68  b        0x81778c3c
0x81778B6C  cmplwi   cr6, r4, 0
0x81778B70  bne      cr6, 0x81778ae4
0x81778B74  cmpwi    cr6, r11, -1
0x81778B78  beq      cr6, 0x81778ae0
0x81778B7C  lis      r30, -0x7ff9
0x81778B80  ori      r30, r30, 0x45d
0x81778B84  b        0x81778c3c
0x81778B88  cmplwi   cr6, r6, 0
0x81778B8C  beq      cr6, 0x81778c80
0x81778B90  li       r7, 0
0x81778B94  lwz      r4, 0x20(r31)
0x81778B98  lwz      r3, 4(r31)
0x81778B9C  bl       0x8176bdc8
0x81778BA0  b        0x81778cd0
0x81778BA4  stw      r26, 0x50(r1)
0x81778BA8  addi     r30, r31, 0x30
0x81778BAC  lis      r5, 0x2000
0x81778BB0  lwz      r3, 4(r31)
0x81778BB4  li       r9, 0
0x81778BB8  lwz      r4, 0x20(r31)
0x81778BBC  addi     r8, r1, 0x50
0x81778BC0  mr       r7, r30
0x81778BC4  li       r6, 0
0x81778BC8  ori      r5, r5, 0xfffe
0x81778BCC  bl       0x8176bdb0
0x81778BD0  cmpwi    r3, 0
0x81778BD4  beq      0x81778cd8
0x81778BD8  lwz      r11, 0(r30)
0x81778BDC  cmplwi   cr6, r11, 0xc8
0x81778BE0  beq      cr6, 0x81778bec
0x81778BE4  cmplwi   cr6, r11, 0x1f4
0x81778BE8  bne      cr6, 0x81778b7c
0x81778BEC  stw      r26, 0x50(r1)
0x81778BF0  addi     r29, r31, 0x24
0x81778BF4  lis      r5, 0x2000
0x81778BF8  lwz      r4, 0x20(r31)
0x81778BFC  li       r9, 0
0x81778C00  lwz      r3, 4(r31)
0x81778C04  addi     r8, r1, 0x50
0x81778C08  mr       r7, r29
0x81778C0C  li       r6, 0
0x81778C10  ori      r5, r5, 9
0x81778C14  bl       0x8176bdb0
0x81778C18  cmpwi    r3, 0
0x81778C1C  bne      0x81778c74
0x81778C20  bl       0x8171c888
0x81778C24  cmplwi   cr6, r3, 0x2f76
0x81778C28  beq      cr6, 0x81778c68
0x81778C2C  cmpwi    cr6, r3, 0
0x81778C30  ble      cr6, 0x81778ce4
0x81778C34  clrlwi   r11, r3, 0x10
0x81778C38  oris     r30, r11, 0x8007
0x81778C3C  lwz      r4, 0x1c(r31)
0x81778C40  lwz      r3, 4(r31)
0x81778C44  bl       0x8176bca8
0x81778C48  stw      r27, 0x1c(r31)
0x81778C4C  lwz      r4, 0x18(r31)
0x81778C50  lwz      r3, 4(r31)
0x81778C54  bl       0x8176bca8
0x81778C58  stw      r30, 0xc(r31)
0x81778C5C  stw      r27, 0x18(r31)
0x81778C60  stw      r26, 8(r31)
0x81778C64  b        0x81778cf0
0x81778C68  li       r11, -1
0x81778C6C  stw      r11, 0(r29)
0x81778C70  b        0x81778c94
0x81778C74  lwz      r11, 0(r29)
0x81778C78  cmplwi   cr6, r11, 0
0x81778C7C  bne      cr6, 0x81778c88
0x81778C80  mr       r30, r27
0x81778C84  b        0x81778c3c
0x81778C88  lwz      r10, 0x3c(r31)
0x81778C8C  cmplw    cr6, r11, r10
0x81778C90  bgt      cr6, 0x81778b60
0x81778C94  li       r11, 3
0x81778C98  lwz      r6, 0x14(r31)
0x81778C9C  li       r10, 1
0x81778CA0  lwz      r5, 0x10(r31)
0x81778CA4  stw      r11, 8(r31)
0x81778CA8  stw      r10, 0xc(r31)
0x81778CAC  b        0x81778b90
0x81778CB0  li       r11, 2
0x81778CB4  lwz      r4, 0x20(r31)
0x81778CB8  li       r10, 1
0x81778CBC  lwz      r3, 4(r31)
0x81778CC0  stw      r11, 8(r31)
0x81778CC4  li       r5, 0
0x81778CC8  stw      r10, 0xc(r31)
0x81778CCC  bl       0x8176bd98
0x81778CD0  cmpwi    r3, 0
0x81778CD4  bne      0x81778cec
0x81778CD8  bl       0x8171c888
0x81778CDC  cmpwi    r3, 0
0x81778CE0  bgt      0x81778c34
0x81778CE4  mr       r30, r3
0x81778CE8  b        0x81778c3c
0x81778CEC  li       r30, 1
0x81778CF0  mr       r3, r30
0x81778CF4  addi     r1, r1, 0x90
0x81778CF8  b        0x8172d410
~~~

## XML download continue export implementation (0x817769B8)
- PDATA function: not in PDATA

~~~asm
0x817769B8  mr       r3, r4
0x817769BC  mr       r4, r5
0x817769C0  b        0x817784e0
~~~

## XHTTP caller-buffer initialization helper (0x81772978)
- PDATA function: 0x81772978

~~~asm
0x81772978  mflr     r12
0x8177297C  bl       0x8172d3b4
0x81772980  stwu     r1, -0xa0(r1)
0x81772984  mr       r31, r3
0x81772988  mr       r25, r4
0x8177298C  addi     r3, r3, 8
0x81772990  li       r4, 1
0x81772994  mr       r24, r5
0x81772998  mr       r23, r6
0x8177299C  bl       0x817761a8
0x817729A0  lis      r11, -0x7ea0
0x817729A4  li       r30, 0
0x817729A8  addi     r11, r11, 0xa24
0x817729AC  stw      r30, 4(r31)
0x817729B0  addi     r29, r31, 0x20
0x817729B4  stw      r11, 0(r31)
0x817729B8  li       r4, 0
0x817729BC  mr       r3, r29
0x817729C0  bl       0x8185fce0
0x817729C4  addi     r28, r31, 0x48
0x817729C8  li       r5, 0
0x817729CC  addi     r3, r28, 4
0x817729D0  li       r4, 0
0x817729D4  bl       0x8173bf60
0x817729D8  lis      r11, -0x7ea0
0x817729DC  addi     r27, r31, 0x74
0x817729E0  addi     r11, r11, 0xa1c
0x817729E4  addi     r3, r27, 4
0x817729E8  stw      r11, 0x48(r31)
0x817729EC  li       r5, 0
0x817729F0  li       r4, 0
0x817729F4  bl       0x8173bf60
0x817729F8  lis      r11, -0x7ea0
0x817729FC  addi     r26, r31, 0xf0
0x81772A00  addi     r11, r11, 0xa20
0x81772A04  mr       r3, r26
0x81772A08  stw      r11, 0x74(r31)
0x81772A0C  bl       0x8176cf70
0x81772A10  lwz      r11, 0x10(r23)
0x81772A14  mr       r4, r31
0x81772A18  mr       r3, r29
0x81772A1C  stw      r11, 0x18(r31)
0x81772A20  lwz      r11, 0x14(r23)
0x81772A24  addi     r11, r11, 0x14
0x81772A28  stw      r11, 4(r31)
0x81772A2C  lwz      r11, 4(r23)
0x81772A30  stw      r11, 0xc(r31)
0x81772A34  lwz      r11, 8(r23)
0x81772A38  stw      r11, 0x10(r31)
0x81772A3C  stw      r23, 0x1c(r31)
0x81772A40  stw      r31, 0x4e0(r23)
0x81772A44  bl       0x8185fce0
0x81772A48  li       r5, 0
0x81772A4C  mr       r4, r31
0x81772A50  mr       r3, r28
0x81772A54  bl       0x81776968
0x81772A58  li       r5, 0
0x81772A5C  mr       r4, r31
0x81772A60  mr       r3, r27
0x81772A64  bl       0x81776910
0x81772A68  lis      r10, 2
0x81772A6C  slwi     r11, r24, 0x1f
0x81772A70  stw      r30, 0xac(r31)
0x81772A74  ori      r10, r10, 0xbf20
0x81772A78  stw      r30, 0xb4(r31)
0x81772A7C  li       r9, -1
0x81772A80  stw      r30, 0xb8(r31)
0x81772A84  stw      r10, 0xe4(r31)
0x81772A88  li       r8, 0xa
0x81772A8C  stw      r9, 0xb0(r31)
0x81772A90  stw      r30, 0xbc(r31)
0x81772A94  stw      r30, 0xc0(r31)
0x81772A98  stw      r30, 0xc4(r31)
0x81772A9C  stw      r30, 0xc8(r31)
0x81772AA0  stw      r30, 0xcc(r31)
0x81772AA4  stw      r30, 0xd0(r31)
0x81772AA8  stw      r30, 0xd4(r31)
0x81772AAC  stw      r30, 0xd8(r31)
0x81772AB0  stw      r30, 0xdc(r31)
0x81772AB4  stw      r30, 0xe0(r31)
0x81772AB8  stw      r8, 0xe8(r31)
0x81772ABC  lwz      r10, 0xec(r31)
0x81772AC0  clrlwi   r10, r10, 0x1a
0x81772AC4  or       r11, r10, r11
0x81772AC8  rlwinm   r11, r11, 0, 0x1a, 0
0x81772ACC  stw      r30, 0x490(r31)
0x81772AD0  stw      r30, 0x494(r31)
0x81772AD4  addi     r4, r31, 0x4d0
0x81772AD8  stw      r11, 0xec(r31)
0x81772ADC  addi     r5, r25, -0x4d0
0x81772AE0  std      r30, 0x498(r31)
0x81772AE4  mr       r3, r26
0x81772AE8  std      r30, 0x4a0(r31)
0x81772AEC  stw      r30, 0x4bc(r31)
0x81772AF0  stw      r30, 0x4cc(r31)
0x81772AF4  bl       0x8176c198
0x81772AF8  lwz      r4, 0x18(r31)
0x81772AFC  lis      r11, -0x7e54
0x81772B00  slwi     r10, r4, 2
0x81772B04  addi     r11, r11, 0x7c38
0x81772B08  lis      r5, 0
0x81772B0C  add      r11, r10, r11
0x81772B10  ori      r5, r5, 0x8100
0x81772B14  lwz      r11, -4(r11)
0x81772B18  addi     r3, r11, 8
0x81772B1C  bl       0x8176db88
0x81772B20  stw      r3, 0x4a8(r31)
0x81772B24  stw      r30, 0x4b4(r31)
0x81772B28  mr       r3, r31
0x81772B2C  stw      r30, 0x4b8(r31)
0x81772B30  stw      r30, 0x4ac(r31)
0x81772B34  stw      r30, 0x4b0(r31)
0x81772B38  addi     r1, r1, 0xa0
0x81772B3C  b        0x8172d404
~~~

## XHTTP asynchronous response read continuation implementation (0x8176FC90)
- PDATA function: 0x8176FC90

~~~asm
0x8176FC90  mflr     r12
0x8176FC94  bl       0x8172d3cc
0x8176FC98  stwu     r1, -0x70(r1)
0x8176FC9C  lwz      r11, 0xb0(r3)
0x8176FCA0  mr       r31, r3
0x8176FCA4  mr       r29, r5
0x8176FCA8  cmpwi    cr6, r11, -1
0x8176FCAC  beq      cr6, 0x8176fd90
0x8176FCB0  lwz      r10, 0xec(r3)
0x8176FCB4  rlwinm.  r9, r10, 0, 1, 1
0x8176FCB8  beq      0x8176fd90
0x8176FCBC  rlwinm.  r9, r10, 0x19, 0x1f, 0x1f
0x8176FCC0  beq      0x8176fccc
0x8176FCC4  stw      r5, 0xb0(r3)
0x8176FCC8  b        0x8176fcd4
0x8176FCCC  cmplwi   cr6, r11, 0
0x8176FCD0  beq      cr6, 0x8176fd90
0x8176FCD4  rlwinm.  r11, r10, 0, 2, 2
0x8176FCD8  bne      0x8176fd90
0x8176FCDC  lwz      r11, 0x5c(r31)
0x8176FCE0  cmplwi   cr6, r11, 0x103
0x8176FCE4  beq      cr6, 0x8176fd90
0x8176FCE8  lwz      r11, 0xb0(r31)
0x8176FCEC  cmplw    cr6, r29, r11
0x8176FCF0  ble      cr6, 0x8176fcfc
0x8176FCF4  li       r30, 0x6f
0x8176FCF8  b        0x8176fd94
0x8176FCFC  lwz      r11, 0xe0(r31)
0x8176FD00  li       r30, 0
0x8176FD04  cmplwi   cr6, r11, 0
0x8176FD08  ble      cr6, 0x8176fd10
0x8176FD0C  stw      r30, 0xe0(r31)
0x8176FD10  cmplwi   cr6, r9, 0
0x8176FD14  beq      cr6, 0x8176fd60
0x8176FD18  cmplwi   cr6, r4, 0
0x8176FD1C  bne      cr6, 0x8176fd60
0x8176FD20  cmplwi   cr6, r29, 0
0x8176FD24  bne      cr6, 0x8176fd60
0x8176FD28  lwz      r11, 0xc(r31)
0x8176FD2C  addi     r3, r31, 8
0x8176FD30  cmplwi   cr6, r11, 0
0x8176FD34  beq      cr6, 0x8176fd94
0x8176FD38  lwz      r10, 8(r3)
0x8176FD3C  rlwinm.  r10, r10, 0, 0xb, 0xb
0x8176FD40  beq      0x8176fd94
0x8176FD44  li       r7, 4
0x8176FD48  lwz      r4, 0xdc(r31)
0x8176FD4C  li       r6, 0
0x8176FD50  mtctr    r11
0x8176FD54  lis      r5, 0x10
0x8176FD58  bctrl    
0x8176FD5C  b        0x8176fd94
0x8176FD60  addi     r8, r31, 0x48
0x8176FD64  lwz      r3, 0x1c(r31)
0x8176FD68  li       r7, 0
0x8176FD6C  li       r6, 0
0x8176FD70  mr       r5, r29
0x8176FD74  bl       0x81774ef0
0x8176FD78  or.      r30, r3, r3
0x8176FD7C  bne      0x8176fd94
0x8176FD80  lwz      r11, 0xb0(r31)
0x8176FD84  subf     r11, r29, r11
0x8176FD88  stw      r11, 0xb0(r31)
0x8176FD8C  b        0x8176fd94
0x8176FD90  li       r30, 0x2ef3
0x8176FD94  mr       r3, r30
0x8176FD98  addi     r1, r1, 0x70
0x8176FD9C  b        0x8172d41c
~~~

## XHTTP buffered response transfer implementation (0x81770E70)
- PDATA function: 0x81770E70

~~~asm
0x81770E70  mflr     r12
0x81770E74  bl       0x8172d3cc
0x81770E78  stwu     r1, -0x70(r1)
0x81770E7C  ld       r11, 0x498(r3)
0x81770E80  clrldi   r10, r5, 0x20
0x81770E84  mr       r31, r3
0x81770E88  mr       r29, r4
0x81770E8C  mr       r30, r5
0x81770E90  cmpld    cr6, r10, r11
0x81770E94  ble      cr6, 0x81770e9c
0x81770E98  slwi     r30, r11, 0
0x81770E9C  clrldi   r10, r30, 0x20
0x81770EA0  lwz      r3, 0x4bc(r31)
0x81770EA4  mr       r5, r30
0x81770EA8  subf     r11, r10, r11
0x81770EAC  mr       r4, r29
0x81770EB0  std      r11, 0x498(r31)
0x81770EB4  bl       0x816d6180
0x81770EB8  cmplwi   r3, 0
0x81770EBC  bne      0x81770efc
0x81770EC0  lwz      r11, 0xc(r31)
0x81770EC4  addi     r3, r31, 8
0x81770EC8  cmplwi   cr6, r11, 0
0x81770ECC  beq      cr6, 0x81770ef4
0x81770ED0  lwz      r10, 8(r3)
0x81770ED4  rlwinm.  r10, r10, 0, 0xc, 0xc
0x81770ED8  beq      0x81770ef4
0x81770EDC  mr       r7, r30
0x81770EE0  lwz      r4, 0xdc(r31)
0x81770EE4  mr       r6, r29
0x81770EE8  mtctr    r11
0x81770EEC  lis      r5, 8
0x81770EF0  bctrl    
0x81770EF4  li       r3, 0
0x81770EF8  b        0x81770f00
0x81770EFC  li       r3, 0x45d
0x81770F00  addi     r1, r1, 0x70
0x81770F04  b        0x8172d41c
~~~

## XHTTP response body read buffer helper (0x817726A8)
- PDATA function: 0x817726A8

~~~asm
0x817726A8  mflr     r12
0x817726AC  bl       0x8172d3c0
0x817726B0  stwu     r1, -0x90(r1)
0x817726B4  lwz      r11, 0xb0(r3)
0x817726B8  mr       r31, r3
0x817726BC  mr       r28, r4
0x817726C0  mr       r29, r5
0x817726C4  cmplwi   cr6, r11, 0
0x817726C8  bne      cr6, 0x817727fc
0x817726CC  lwz      r10, 0xec(r3)
0x817726D0  rlwinm.  r11, r10, 0, 2, 2
0x817726D4  beq      0x817727fc
0x817726D8  lwz      r5, 0x494(r3)
0x817726DC  cmplwi   cr6, r5, 0
0x817726E0  beq      cr6, 0x8177275c
0x817726E4  lwz      r4, 0x490(r3)
0x817726E8  li       r27, 0
0x817726EC  cmplw    cr6, r29, r5
0x817726F0  mr       r3, r28
0x817726F4  blt      cr6, 0x8177270c
0x817726F8  mr       r30, r5
0x817726FC  bl       0x8172d590
0x81772700  stw      r27, 0x490(r31)
0x81772704  stw      r27, 0x494(r31)
0x81772708  b        0x81772730
0x8177270C  mr       r5, r29
0x81772710  mr       r30, r29
0x81772714  bl       0x8172d590
0x81772718  lwz      r11, 0x490(r31)
0x8177271C  add      r11, r29, r11
0x81772720  stw      r11, 0x490(r31)
0x81772724  lwz      r11, 0x494(r31)
0x81772728  subf     r11, r29, r11
0x8177272C  stw      r11, 0x494(r31)
0x81772730  stw      r28, 0xa0(r31)
0x81772734  mr       r5, r30
0x81772738  stw      r29, 0xa4(r31)
0x8177273C  mr       r4, r28
0x81772740  lwz      r11, 0xec(r31)
0x81772744  rlwinm   r11, r11, 0, 8, 6
0x81772748  stw      r11, 0xec(r31)
0x8177274C  mr       r3, r31
0x81772750  bl       0x81772040
0x81772754  mr       r31, r27
0x81772758  b        0x81772850
0x8177275C  ld       r11, 0x498(r31)
0x81772760  cmpldi   cr6, r11, 0
0x81772764  bne      cr6, 0x817727a4
0x81772768  lwz      r11, 0xc(r31)
0x8177276C  addi     r3, r31, 8
0x81772770  cmplwi   cr6, r11, 0
0x81772774  beq      cr6, 0x8177279c
0x81772778  lwz      r10, 8(r3)
0x8177277C  rlwinm.  r10, r10, 0, 0xc, 0xc
0x81772780  beq      0x8177279c
0x81772784  li       r7, 0
0x81772788  lwz      r4, 0xdc(r31)
0x8177278C  li       r6, 0
0x81772790  mtctr    r11
0x81772794  lis      r5, 8
0x81772798  bctrl    
0x8177279C  li       r31, 0
0x817727A0  b        0x81772850
0x817727A4  rlwinm.  r11, r10, 0, 0x13, 0x13
0x817727A8  beq      0x817727c4
0x817727AC  mr       r5, r29
0x817727B0  mr       r4, r28
0x817727B4  mr       r3, r31
0x817727B8  bl       0x81770e70
0x817727BC  mr       r31, r3
0x817727C0  b        0x81772850
0x817727C4  lwz      r26, 0x1c(r31)
0x817727C8  lwz      r11, 0x38(r26)
0x817727CC  rlwinm.  r9, r11, 0, 9, 9
0x817727D0  beq      0x817727dc
0x817727D4  rlwinm   r11, r11, 9, 0x1f, 0x1f
0x817727D8  b        0x817727e0
0x817727DC  rlwinm   r11, r11, 5, 0x1f, 0x1f
0x817727E0  cmpwi    cr6, r11, 0
0x817727E4  bne      cr6, 0x817727f0
0x817727E8  li       r31, 0x2efe
0x817727EC  b        0x81772850
0x817727F0  lwz      r11, 0x88(r31)
0x817727F4  cmplwi   cr6, r11, 0x103
0x817727F8  bne      cr6, 0x81772804
0x817727FC  li       r31, 0x2ef3
0x81772800  b        0x81772850
0x81772804  rlwinm   r11, r10, 0, 8, 6
0x81772808  addi     r27, r31, 0x20
0x8177280C  stw      r11, 0xec(r31)
0x81772810  li       r4, -1
0x81772814  stw      r28, 0xa0(r31)
0x81772818  mr       r3, r27
0x8177281C  stw      r29, 0xa4(r31)
0x81772820  addi     r30, r31, 0x74
0x81772824  lwz      r5, 0xe4(r31)
0x81772828  bl       0x8185fb20
0x8177282C  mr       r6, r30
0x81772830  mr       r5, r29
0x81772834  mr       r4, r28
0x81772838  mr       r3, r26
0x8177283C  bl       0x81774d28
0x81772840  or.      r31, r3, r3
0x81772844  beq      0x81772850
0x81772848  mr       r3, r27
0x8177284C  bl       0x8185fc00
0x81772850  mr       r3, r31
0x81772854  addi     r1, r1, 0x90
0x81772858  b        0x8172d410
~~~

## XML download start path (0x81776A18)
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

## XHTTP request construction / submission helper (0x8176F8D0)
- PDATA function: 0x8176F8D0

~~~asm
0x8176F8D0  mflr     r12
0x8176F8D4  bl       0x8172d3b8
0x8176F8D8  stwu     r1, -0x1a0(r1)
0x8176F8DC  mr       r31, r3
0x8176F8E0  lwz      r3, 0x4a8(r3)
0x8176F8E4  mr       r26, r5
0x8176F8E8  mr       r27, r6
0x8176F8EC  mr       r25, r7
0x8176F8F0  mr       r24, r9
0x8176F8F4  cmplwi   cr6, r3, 0
0x8176F8F8  beq      cr6, 0x8176fbb4
0x8176F8FC  mr       r11, r4
0x8176F900  stw      r3, 0xac(r31)
0x8176F904  lbz      r10, 0(r11)
0x8176F908  addi     r11, r11, 1
0x8176F90C  cmplwi   cr6, r10, 0
0x8176F910  bne      cr6, 0x8176f904
0x8176F914  subf     r11, r4, r11
0x8176F918  addi     r11, r11, -1
0x8176F91C  slwi     r30, r11, 0
0x8176F920  addi     r11, r30, 1
0x8176F924  stw      r30, 0xb8(r31)
0x8176F928  cmplw    cr6, r30, r11
0x8176F92C  bge      cr6, 0x8176fba4
0x8176F930  cmplwi   cr6, r11, 0x8100
0x8176F934  bge      cr6, 0x8176fbb4
0x8176F938  stw      r3, 0xb4(r31)
0x8176F93C  mr       r5, r30
0x8176F940  bl       0x8172d590
0x8176F944  lwz      r11, 0xac(r31)
0x8176F948  lis      r28, -0x7ea1
0x8176F94C  add      r11, r11, r30
0x8176F950  lis      r10, 0
0x8176F954  stw      r11, 0xac(r31)
0x8176F958  ori      r9, r10, 0x80ff
0x8176F95C  subf     r29, r30, r9
0x8176F960  lbz      r10, 0x4408(r28)
0x8176F964  stb      r10, 0(r11)
0x8176F968  lwz      r11, 0x1c(r31)
0x8176F96C  lwz      r10, 0xac(r31)
0x8176F970  addi     r10, r10, 1
0x8176F974  stw      r10, 0xac(r31)
0x8176F978  lwz      r10, 0x38(r11)
0x8176F97C  rlwinm.  r9, r10, 0, 9, 9
0x8176F980  bne      0x8176f9d8
0x8176F984  rlwinm.  r10, r10, 0, 0xf, 0xf
0x8176F988  beq      0x8176f9d8
0x8176F98C  lis      r9, -0x7ea0
0x8176F990  lhz      r7, 0x3c(r11)
0x8176F994  addi     r6, r11, 0x50c
0x8176F998  addi     r5, r9, 0x8a8
0x8176F99C  li       r4, 0xff
0x8176F9A0  addi     r3, r1, 0x50
0x8176F9A4  bl       0x81a722e4
0x8176F9A8  or.      r30, r3, r3
0x8176F9AC  ble      0x8176fbb4
0x8176F9B0  cmplw    cr6, r29, r30
0x8176F9B4  ble      cr6, 0x8176fbb4
0x8176F9B8  mr       r5, r30
0x8176F9BC  lwz      r3, 0xac(r31)
0x8176F9C0  addi     r4, r1, 0x50
0x8176F9C4  bl       0x8172d590
0x8176F9C8  lwz      r11, 0xac(r31)
0x8176F9CC  subf     r29, r30, r29
0x8176F9D0  add      r11, r11, r30
0x8176F9D4  stw      r11, 0xac(r31)
0x8176F9D8  mr       r11, r26
0x8176F9DC  lbz      r10, 0(r11)
0x8176F9E0  addi     r11, r11, 1
0x8176F9E4  cmplwi   cr6, r10, 0
0x8176F9E8  bne      cr6, 0x8176f9dc
0x8176F9EC  subf     r11, r26, r11
0x8176F9F0  addi     r11, r11, -1
0x8176F9F4  slwi     r30, r11, 0
0x8176F9F8  addi     r11, r30, 1
0x8176F9FC  cmplw    cr6, r30, r11
0x8176FA00  bge      cr6, 0x8176fba4
0x8176FA04  cmplw    cr6, r29, r11
0x8176FA08  ble      cr6, 0x8176fbb4
0x8176FA0C  lwz      r3, 0xac(r31)
0x8176FA10  mr       r5, r30
0x8176FA14  stw      r30, 0xc0(r31)
0x8176FA18  mr       r4, r26
0x8176FA1C  stw      r3, 0xbc(r31)
0x8176FA20  bl       0x8172d590
0x8176FA24  subf     r11, r30, r29
0x8176FA28  cmplwi   cr6, r27, 0
0x8176FA2C  addi     r29, r11, -1
0x8176FA30  lwz      r11, 0xac(r31)
0x8176FA34  add      r11, r11, r30
0x8176FA38  stw      r11, 0xac(r31)
0x8176FA3C  lbz      r10, 0x4408(r28)
0x8176FA40  stb      r10, 0(r11)
0x8176FA44  lwz      r11, 0xac(r31)
0x8176FA48  addi     r11, r11, 1
0x8176FA4C  stw      r11, 0xac(r31)
0x8176FA50  bne      cr6, 0x8176fa60
0x8176FA54  lis      r11, -0x7ea0
0x8176FA58  addi     r27, r11, 0x89c
0x8176FA5C  b        0x8176fa84
0x8176FA60  lis      r11, -0x7ea0
0x8176FA64  mr       r3, r27
0x8176FA68  addi     r4, r11, 0x890
0x8176FA6C  bl       0x8172e040
0x8176FA70  cmpwi    r3, 0
0x8176FA74  bne      0x8176fa84
0x8176FA78  lwz      r11, 0xec(r31)
0x8176FA7C  oris     r11, r11, 0x1800
0x8176FA80  stw      r11, 0xec(r31)
0x8176FA84  mr       r11, r27
0x8176FA88  lbz      r10, 0(r11)
0x8176FA8C  addi     r11, r11, 1
0x8176FA90  cmplwi   cr6, r10, 0
0x8176FA94  bne      cr6, 0x8176fa88
0x8176FA98  subf     r11, r27, r11
0x8176FA9C  addi     r11, r11, -1
0x8176FAA0  slwi     r30, r11, 0
0x8176FAA4  addi     r11, r30, 0xe
0x8176FAA8  cmplw    cr6, r30, r11
0x8176FAAC  bge      cr6, 0x8176fba4
0x8176FAB0  cmplw    cr6, r29, r11
0x8176FAB4  ble      cr6, 0x8176fbb4
0x8176FAB8  mr       r5, r30
0x8176FABC  lwz      r3, 0xac(r31)
0x8176FAC0  mr       r4, r27
0x8176FAC4  bl       0x8172d590
0x8176FAC8  lwz      r11, 0xac(r31)
0x8176FACC  lis      r10, -0x7ea0
0x8176FAD0  add      r3, r11, r30
0x8176FAD4  addi     r4, r10, 0x880
0x8176FAD8  stw      r3, 0xac(r31)
0x8176FADC  li       r5, 0xe
0x8176FAE0  bl       0x8172d590
0x8176FAE4  subf     r11, r30, r29
0x8176FAE8  addi     r28, r11, -0xe
0x8176FAEC  lwz      r11, 0xac(r31)
0x8176FAF0  lwz      r27, 0x1c(r31)
0x8176FAF4  addi     r11, r11, 0xe
0x8176FAF8  stw      r11, 0xac(r31)
0x8176FAFC  lwz      r11, 0x14(r27)
0x8176FB00  addi     r4, r11, 0xa4
0x8176FB04  mr       r11, r4
0x8176FB08  lbz      r10, 0(r11)
0x8176FB0C  addi     r11, r11, 1
0x8176FB10  cmplwi   cr6, r10, 0
0x8176FB14  bne      cr6, 0x8176fb08
0x8176FB18  subf     r11, r4, r11
0x8176FB1C  addi     r11, r11, -1
0x8176FB20  slwi     r30, r11, 0
0x8176FB24  addi     r11, r30, 2
0x8176FB28  cmplw    cr6, r30, r11
0x8176FB2C  bge      cr6, 0x8176fba4
0x8176FB30  cmplw    cr6, r28, r11
0x8176FB34  ble      cr6, 0x8176fbb4
0x8176FB38  mr       r5, r30
0x8176FB3C  lwz      r3, 0xac(r31)
0x8176FB40  bl       0x8172d590
0x8176FB44  subf     r11, r30, r28
0x8176FB48  lis      r29, -0x7ea0
0x8176FB4C  addi     r9, r11, -2
0x8176FB50  cmplwi   cr6, r25, 0
0x8176FB54  lwz      r11, 0xac(r31)
0x8176FB58  add      r11, r11, r30
0x8176FB5C  stw      r11, 0xac(r31)
0x8176FB60  lhz      r10, 0x708(r29)
0x8176FB64  sth      r10, 0(r11)
0x8176FB68  lwz      r11, 0xac(r31)
0x8176FB6C  addi     r11, r11, 2
0x8176FB70  stw      r11, 0xac(r31)
0x8176FB74  beq      cr6, 0x8176fc10
0x8176FB78  mr       r11, r25
0x8176FB7C  lbz      r10, 0(r11)
0x8176FB80  addi     r11, r11, 1
0x8176FB84  cmplwi   cr6, r10, 0
0x8176FB88  bne      cr6, 0x8176fb7c
0x8176FB8C  subf     r11, r25, r11
0x8176FB90  addi     r11, r11, -1
0x8176FB94  slwi     r30, r11, 0
0x8176FB98  addi     r11, r30, 0xb
0x8176FB9C  cmplw    cr6, r30, r11
0x8176FBA0  blt      cr6, 0x8176fbac
0x8176FBA4  li       r3, 0x57
0x8176FBA8  b        0x8176fbb8
0x8176FBAC  cmplw    cr6, r9, r11
0x8176FBB0  bgt      cr6, 0x8176fbc4
0x8176FBB4  li       r3, 8
0x8176FBB8  li       r11, 0
0x8176FBBC  stw      r11, 0xac(r31)
0x8176FBC0  b        0x8176fc84
0x8176FBC4  lis      r11, -0x7ea0
0x8176FBC8  lwz      r3, 0xac(r31)
0x8176FBCC  li       r5, 9
0x8176FBD0  addi     r4, r11, 0x874
0x8176FBD4  bl       0x8172d590
0x8176FBD8  lwz      r11, 0xac(r31)
0x8176FBDC  mr       r5, r30
0x8176FBE0  addi     r3, r11, 9
0x8176FBE4  mr       r4, r25
0x8176FBE8  stw      r3, 0xac(r31)
0x8176FBEC  bl       0x8172d590
0x8176FBF0  lwz      r11, 0xac(r31)
0x8176FBF4  add      r11, r11, r30
0x8176FBF8  stw      r11, 0xac(r31)
0x8176FBFC  lhz      r10, 0x708(r29)
0x8176FC00  sth      r10, 0(r11)
0x8176FC04  lwz      r11, 0xac(r31)
0x8176FC08  addi     r11, r11, 2
0x8176FC0C  stw      r11, 0xac(r31)
0x8176FC10  lwz      r10, 0xec(r31)
0x8176FC14  rlwinm.  r9, r10, 0, 4, 4
0x8176FC18  bne      0x8176fc7c
0x8176FC1C  rlwinm.  r9, r24, 0, 0, 0
0x8176FC20  beq      0x8176fc2c
0x8176FC24  ori      r10, r10, 0x4000
0x8176FC28  stw      r10, 0xec(r31)
0x8176FC2C  rlwinm.  r10, r24, 0, 5, 5
0x8176FC30  beq      0x8176fc54
0x8176FC34  lwz      r10, 0x38(r27)
0x8176FC38  rlwinm.  r10, r10, 0, 9, 9
0x8176FC3C  beq      0x8176fc48
0x8176FC40  rlwinm.  r10, r24, 0, 6, 6
0x8176FC44  beq      0x8176fc54
0x8176FC48  lwz      r10, 0xec(r31)
0x8176FC4C  ori      r10, r10, 0x8000
0x8176FC50  stw      r10, 0xec(r31)
0x8176FC54  rlwinm.  r10, r24, 0, 7, 7
0x8176FC58  beq      0x8176fc68
0x8176FC5C  lwz      r10, 0xec(r31)
0x8176FC60  ori      r10, r10, 0x2000
0x8176FC64  stw      r10, 0xec(r31)
0x8176FC68  rlwinm.  r10, r24, 0, 0xb, 0xb
0x8176FC6C  beq      0x8176fc7c
0x8176FC70  lwz      r10, 0xec(r31)
0x8176FC74  ori      r10, r10, 0x40
0x8176FC78  stw      r10, 0xec(r31)
0x8176FC7C  stw      r11, 0xd8(r31)
0x8176FC80  li       r3, 0
0x8176FC84  addi     r1, r1, 0x1a0
0x8176FC88  b        0x8172d408
~~~

## XHTTP request buffer allocation helper (0x81772CD8)
- PDATA function: 0x81772CD8

~~~asm
0x81772CD8  mflr     r12
0x81772CDC  stw      r12, -8(r1)
0x81772CE0  std      r30, -0x18(r1)
0x81772CE4  std      r31, -0x10(r1)
0x81772CE8  stwu     r1, -0x70(r1)
0x81772CEC  lwz      r4, 0x10(r3)
0x81772CF0  lis      r11, -0x7e54
0x81772CF4  mr       r30, r3
0x81772CF8  addi     r11, r11, 0x7c38
0x81772CFC  slwi     r10, r4, 2
0x81772D00  li       r5, 0x11d0
0x81772D04  add      r11, r10, r11
0x81772D08  lwz      r11, -4(r11)
0x81772D0C  addi     r3, r11, 8
0x81772D10  bl       0x8176db88
0x81772D14  or.      r31, r3, r3
0x81772D18  beq      0x81772d30
0x81772D1C  mr       r6, r30
0x81772D20  li       r5, 0
0x81772D24  li       r4, 0x11d0
0x81772D28  mr       r3, r31
0x81772D2C  bl       0x81772978
0x81772D30  mr       r3, r31
0x81772D34  addi     r1, r1, 0x70
0x81772D38  lwz      r12, -8(r1)
0x81772D3C  mtlr     r12
0x81772D40  ld       r30, -0x18(r1)
0x81772D44  ld       r31, -0x10(r1)
0x81772D48  blr      
~~~

## XHTTP session/handle lookup helper (0x81773170)
- PDATA function: not in PDATA

~~~asm
0x81773170  cmplwi   cr6, r4, 0
0x81773174  beq      cr6, 0x81773190
0x81773178  lwz      r11, 0(r4)
0x8177317C  cmpwi    cr6, r11, 2
0x81773180  bne      cr6, 0x81773190
0x81773184  lwz      r11, 0x10(r4)
0x81773188  cmpw     cr6, r11, r3
0x8177318C  beq      cr6, 0x81773194
0x81773190  li       r4, 0
0x81773194  mr       r3, r4
0x81773198  blr      
~~~

## XHTTP handle-state helper (0x81769C28)
- PDATA function: 0x81769C28

~~~asm
0x81769C28  mflr     r12
0x81769C2C  stw      r12, -8(r1)
0x81769C30  std      r31, -0x10(r1)
0x81769C34  stwu     r1, -0x60(r1)
0x81769C38  mr       r31, r3
0x81769C3C  bl       0x81a722d4
0x81769C40  lwz      r9, 0x100(r13)
0x81769C44  addi     r10, r31, 0xc
0x81769C48  li       r11, 0
0x81769C4C  mfmsr    r7
0x81769C50  mtmsrd   r13, 1
0x81769C54  lwarx    r8, 0, r10
0x81769C58  cmpw     cr6, r8, r11
0x81769C5C  bne      cr6, 0x81769c70
0x81769C60  stwcx.   r9, 0, r10
0x81769C64  mtmsrd   r7, 1
0x81769C68  bne      0x81769c4c
0x81769C6C  b        0x81769c78
0x81769C70  stwcx.   r8, 0, r10
0x81769C74  mtmsrd   r7, 1
0x81769C78  mr       r11, r8
0x81769C7C  cmpwi    cr6, r8, 0
0x81769C80  bne      cr6, 0x81769c48
0x81769C84  addi     r1, r1, 0x60
0x81769C88  lwz      r12, -8(r1)
0x81769C8C  mtlr     r12
0x81769C90  ld       r31, -0x10(r1)
0x81769C94  blr      
~~~

## XML response setup and callback registration chain (0x817782F0)
- PDATA function: 0x817782F0

~~~asm
0x817782F0  mflr     r12
0x817782F4  bl       0x8172d3c4
0x817782F8  stwu     r1, -0x80(r1)
0x817782FC  mr       r30, r4
0x81778300  mr       r4, r5
0x81778304  mr       r5, r6
0x81778308  mr       r6, r7
0x8177830C  mr       r31, r3
0x81778310  mr       r29, r8
0x81778314  mr       r28, r9
0x81778318  mr       r27, r10
0x8177831C  bl       0x81777af8
0x81778320  addi     r3, r31, 0x904
0x81778324  lwz      r7, 0xd4(r1)
0x81778328  mr       r6, r28
0x8177832C  mr       r5, r29
0x81778330  mr       r4, r30
0x81778334  bl       0x81778658
0x81778338  lis      r10, -0x7ea0
0x8177833C  lis      r9, -0x7ea0
0x81778340  stw      r27, 0x94c(r31)
0x81778344  li       r11, 0
0x81778348  addi     r10, r10, 0xb5c
0x8177834C  addi     r9, r9, 0xb54
0x81778350  stw      r11, 0x950(r31)
0x81778354  li       r8, 1
0x81778358  stw      r10, 0(r31)
0x8177835C  stw      r9, 0x904(r31)
0x81778360  mr       r3, r31
0x81778364  stw      r8, 0x948(r31)
0x81778368  stw      r11, 0x954(r31)
0x8177836C  stw      r11, 0x958(r31)
0x81778370  addi     r1, r1, 0x80
0x81778374  b        0x8172d414
~~~

## XML download request initialization helper (0x81778408)
- PDATA function: 0x81778408

~~~asm
0x81778408  mflr     r12
0x8177840C  bl       0x8172d3cc
0x81778410  stwu     r1, -0x90(r1)
0x81778414  lhz      r11, 0xfe(r1)
0x81778418  addi     r3, r3, 0x904
0x8177841C  lwz      r31, 0xf4(r1)
0x81778420  lwz      r30, 0xec(r1)
0x81778424  lwz      r29, 0xe4(r1)
0x81778428  sth      r11, 0x6e(r1)
0x8177842C  stw      r31, 0x64(r1)
0x81778430  stw      r30, 0x5c(r1)
0x81778434  stw      r29, 0x54(r1)
0x81778438  bl       0x81778768
0x8177843C  addi     r1, r1, 0x90
0x81778440  b        0x8172d41c
~~~

## XML download object cleanup helper (0x81778378)
- PDATA function: 0x81778378

~~~asm
0x81778378  mflr     r12
0x8177837C  stw      r12, -8(r1)
0x81778380  std      r31, -0x10(r1)
0x81778384  stwu     r1, -0x60(r1)
0x81778388  mr       r31, r3
0x8177838C  lis      r11, -0x7ea0
0x81778390  lis      r10, -0x7ea0
0x81778394  addi     r11, r11, 0xb5c
0x81778398  addi     r10, r10, 0xb54
0x8177839C  stw      r11, 0(r3)
0x817783A0  addi     r3, r3, 0x904
0x817783A4  stw      r10, 0x904(r31)
0x817783A8  bl       0x81778718
0x817783AC  mr       r3, r31
0x817783B0  bl       0x81777b50
0x817783B4  addi     r1, r1, 0x60
0x817783B8  lwz      r12, -8(r1)
0x817783BC  mtlr     r12
0x817783C0  ld       r31, -0x10(r1)
0x817783C4  blr      
~~~

## XML download object stop helper (0x81778448)
- PDATA function: 0x81778448

~~~asm
0x81778448  mflr     r12
0x8177844C  stw      r12, -8(r1)
0x81778450  std      r31, -0x10(r1)
0x81778454  stwu     r1, -0x60(r1)
0x81778458  mr       r31, r3
0x8177845C  addi     r3, r3, 0x904
0x81778460  bl       0x817789c8
0x81778464  li       r11, 0
0x81778468  stw      r11, 0x954(r31)
0x8177846C  stw      r11, 0x950(r31)
0x81778470  stw      r11, 0x958(r31)
0x81778474  addi     r1, r1, 0x60
0x81778478  lwz      r12, -8(r1)
0x8177847C  mtlr     r12
0x81778480  ld       r31, -0x10(r1)
0x81778484  blr      
~~~

## XML HTTP request configuration implementation (0x8176A200)
- PDATA function: 0x8176A200

~~~asm
0x8176A200  mflr     r12
0x8176A204  bl       0x8172d3bc
0x8176A208  stwu     r1, -0x90(r1)
0x8176A20C  mr       r29, r3
0x8176A210  lwz      r3, 0(r3)
0x8176A214  mr       r28, r5
0x8176A218  mr       r25, r6
0x8176A21C  mr       r27, r7
0x8176A220  bl       0x8176e138
0x8176A224  or.      r26, r3, r3
0x8176A228  bne      0x8176a234
0x8176A22C  li       r31, 0x2ef2
0x8176A230  b        0x8176a354
0x8176A234  cmplwi   cr6, r28, 0
0x8176A238  bne      cr6, 0x8176a244
0x8176A23C  li       r31, 0x57
0x8176A240  b        0x8176a354
0x8176A244  mr       r11, r28
0x8176A248  lbz      r10, 0(r11)
0x8176A24C  addi     r11, r11, 1
0x8176A250  cmplwi   cr6, r10, 0
0x8176A254  bne      cr6, 0x8176a248
0x8176A258  subf     r11, r28, r11
0x8176A25C  addi     r11, r11, -1
0x8176A260  rotlwi.  r5, r11, 0
0x8176A264  beq      0x8176a23c
0x8176A268  cmplwi   cr6, r5, 0x100
0x8176A26C  bge      cr6, 0x8176a23c
0x8176A270  clrlwi.  r11, r25, 0x10
0x8176A274  bne      0x8176a28c
0x8176A278  rlwinm   r11, r27, 0, 8, 8
0x8176A27C  subfic   r11, r11, 0
0x8176A280  subfe    r11, r11, r11
0x8176A284  andi.    r11, r11, 0x16b
0x8176A288  addi     r25, r11, 0x50
0x8176A28C  rlwinm   r11, r27, 0, 0, 0x1d
0x8176A290  rlwinm.  r11, r11, 0, 0xa, 7
0x8176A294  bne      0x8176a23c
0x8176A298  mr       r4, r28
0x8176A29C  lwz      r3, 0(r29)
0x8176A2A0  bl       0x81774380
0x8176A2A4  or.      r30, r3, r3
0x8176A2A8  bne      0x8176a2b4
0x8176A2AC  li       r31, 8
0x8176A2B0  b        0x8176a354
0x8176A2B4  rlwinm.  r11, r27, 0, 8, 8
0x8176A2B8  beq      0x8176a2e4
0x8176A2BC  mr       r3, r26
0x8176A2C0  bl       0x8176e748
0x8176A2C4  or.      r31, r3, r3
0x8176A2C8  bne      0x8176a34c
0x8176A2CC  lwz      r11, 0x38(r30)
0x8176A2D0  lis      r10, 1
0x8176A2D4  ori      r10, r10, 0xd4c0
0x8176A2D8  oris     r11, r11, 0x40
0x8176A2DC  stw      r10, 0x678(r30)
0x8176A2E0  stw      r11, 0x38(r30)
0x8176A2E4  lwz      r11, 0(r29)
0x8176A2E8  cmpwi    cr6, r11, 1
0x8176A2EC  bne      cr6, 0x8176a328
0x8176A2F0  rlwinm.  r11, r27, 0, 9, 9
0x8176A2F4  li       r31, 0
0x8176A2F8  beq      0x8176a30c
0x8176A2FC  lwz      r11, 0x38(r30)
0x8176A300  ori      r11, r11, 0x4000
0x8176A304  stw      r11, 0x38(r30)
0x8176A308  b        0x8176a32c
0x8176A30C  mr       r4, r28
0x8176A310  mr       r3, r26
0x8176A314  bl       0x8176df68
0x8176A318  cmpwi    r3, 0
0x8176A31C  bne      0x8176a32c
0x8176A320  li       r31, 1
0x8176A324  b        0x8176a32c
0x8176A328  clrlwi   r31, r27, 0x1f
0x8176A32C  rlwinm   r7, r27, 0, 0x1e, 0x1e
0x8176A330  mr       r6, r31
0x8176A334  mr       r5, r25
0x8176A338  mr       r4, r26
0x8176A33C  mr       r3, r30
0x8176A340  bl       0x81774470
0x8176A344  or.      r31, r3, r3
0x8176A348  beq      0x8176a35c
0x8176A34C  mr       r3, r30
0x8176A350  bl       0x817743f8
0x8176A354  li       r30, 0
0x8176A358  b        0x8176a380
0x8176A35C  mr       r3, r29
0x8176A360  li       r31, 0
0x8176A364  bl       0x81769c28
0x8176A368  lwz      r11, 0x14(r29)
0x8176A36C  li       r10, 0
0x8176A370  addi     r11, r11, 1
0x8176A374  stw      r10, 0xc(r29)
0x8176A378  stw      r11, 0x14(r29)
0x8176A37C  bl       0x81a722c4
0x8176A380  mr       r3, r31
0x8176A384  bl       0x81722020
0x8176A388  mr       r3, r30
0x8176A38C  addi     r1, r1, 0x90
0x8176A390  b        0x8172d40c
~~~

## XML HTTP request send implementation (0x8176A4F8)
- PDATA function: 0x8176A4F8

~~~asm
0x8176A4F8  mflr     r12
0x8176A4FC  bl       0x8172d3c0
0x8176A500  stwu     r1, -0x90(r1)
0x8176A504  lwz      r3, 0(r3)
0x8176A508  mr       r31, r5
0x8176A50C  mr       r30, r6
0x8176A510  mr       r29, r7
0x8176A514  mr       r28, r8
0x8176A518  mr       r27, r9
0x8176A51C  mr       r26, r10
0x8176A520  bl       0x8176f8a0
0x8176A524  cmplwi   r3, 0
0x8176A528  bne      0x8176a534
0x8176A52C  li       r31, 0x2ef2
0x8176A530  b        0x8176a554
0x8176A534  mr       r9, r26
0x8176A538  mr       r8, r27
0x8176A53C  mr       r7, r28
0x8176A540  mr       r6, r29
0x8176A544  mr       r5, r30
0x8176A548  mr       r4, r31
0x8176A54C  bl       0x81770fe0
0x8176A550  mr       r31, r3
0x8176A554  mr       r3, r31
0x8176A558  bl       0x81722020
0x8176A55C  cntlzw   r11, r31
0x8176A560  rlwinm   r3, r11, 0x1b, 0x1f, 0x1f
0x8176A564  addi     r1, r1, 0x90
0x8176A568  b        0x8172d410
~~~

## XML HTTP response receive implementation (0x8176A640)
- PDATA function: 0x8176A640

~~~asm
0x8176A640  mflr     r12
0x8176A644  stw      r12, -8(r1)
0x8176A648  std      r31, -0x10(r1)
0x8176A64C  stwu     r1, -0x60(r1)
0x8176A650  lwz      r3, 0(r3)
0x8176A654  bl       0x8176f8a0
0x8176A658  cmplwi   r3, 0
0x8176A65C  bne      0x8176a668
0x8176A660  li       r31, 0x2ef2
0x8176A664  b        0x8176a670
0x8176A668  bl       0x81771760
0x8176A66C  mr       r31, r3
0x8176A670  mr       r3, r31
0x8176A674  bl       0x81722020
0x8176A678  cntlzw   r11, r31
0x8176A67C  rlwinm   r3, r11, 0x1b, 0x1f, 0x1f
0x8176A680  addi     r1, r1, 0x60
0x8176A684  lwz      r12, -8(r1)
0x8176A688  mtlr     r12
0x8176A68C  ld       r31, -0x10(r1)
0x8176A690  blr      
~~~

## XML HTTP response header query implementation (0x8176A698)
- PDATA function: 0x8176A698

~~~asm
0x8176A698  mflr     r12
0x8176A69C  bl       0x8172d3c4
0x8176A6A0  stwu     r1, -0x80(r1)
0x8176A6A4  lwz      r3, 0(r3)
0x8176A6A8  mr       r31, r5
0x8176A6AC  mr       r30, r6
0x8176A6B0  mr       r28, r7
0x8176A6B4  mr       r29, r8
0x8176A6B8  mr       r27, r9
0x8176A6BC  bl       0x8176f8a0
0x8176A6C0  cmplwi   r3, 0
0x8176A6C4  bne      0x8176a6d0
0x8176A6C8  li       r31, 0x2ef2
0x8176A6CC  b        0x8176a798
0x8176A6D0  clrlwi   r11, r31, 5
0x8176A6D4  cmplwi   cr6, r11, 0xffff
0x8176A6D8  bne      cr6, 0x8176a6e8
0x8176A6DC  cmplwi   cr6, r30, 0
0x8176A6E0  bne      cr6, 0x8176a6f0
0x8176A6E4  b        0x8176a774
0x8176A6E8  cmplwi   cr6, r30, 0
0x8176A6EC  bne      cr6, 0x8176a774
0x8176A6F0  rlwinm.  r11, r31, 0, 1, 1
0x8176A6F4  beq      0x8176a700
0x8176A6F8  rlwinm.  r10, r31, 0, 2, 2
0x8176A6FC  bne      0x8176a774
0x8176A700  cmplwi   cr6, r11, 0
0x8176A704  beq      cr6, 0x8176a720
0x8176A708  rlwinm.  r10, r31, 0, 3, 3
0x8176A70C  bne      0x8176a774
0x8176A710  cmplwi   cr6, r11, 0
0x8176A714  beq      cr6, 0x8176a720
0x8176A718  rlwinm.  r11, r31, 0, 4, 4
0x8176A71C  bne      0x8176a774
0x8176A720  rlwinm.  r11, r31, 0, 2, 2
0x8176A724  beq      0x8176a730
0x8176A728  rlwinm.  r10, r31, 0, 3, 3
0x8176A72C  bne      0x8176a774
0x8176A730  cmplwi   cr6, r11, 0
0x8176A734  beq      cr6, 0x8176a740
0x8176A738  rlwinm.  r11, r31, 0, 4, 4
0x8176A73C  bne      0x8176a774
0x8176A740  rlwinm.  r11, r31, 0, 3, 3
0x8176A744  beq      0x8176a750
0x8176A748  rlwinm.  r11, r31, 0, 4, 4
0x8176A74C  bne      0x8176a774
0x8176A750  cmplwi   cr6, r29, 0
0x8176A754  beq      cr6, 0x8176a774
0x8176A758  rlwinm.  r11, r31, 0, 4, 4
0x8176A75C  beq      0x8176a77c
0x8176A760  cmplwi   cr6, r28, 0
0x8176A764  beq      cr6, 0x8176a774
0x8176A768  lwz      r11, 0(r29)
0x8176A76C  cmplwi   cr6, r11, 0
0x8176A770  beq      cr6, 0x8176a77c
0x8176A774  li       r31, 0x57
0x8176A778  b        0x8176a798
0x8176A77C  mr       r8, r27
0x8176A780  mr       r7, r29
0x8176A784  mr       r6, r28
0x8176A788  mr       r5, r30
0x8176A78C  mr       r4, r31
0x8176A790  bl       0x81771820
0x8176A794  mr       r31, r3
0x8176A798  mr       r3, r31
0x8176A79C  bl       0x81722020
0x8176A7A0  cntlzw   r11, r31
0x8176A7A4  rlwinm   r3, r11, 0x1b, 0x1f, 0x1f
0x8176A7A8  addi     r1, r1, 0x80
0x8176A7AC  b        0x8172d414
~~~

## XML HTTP response body read implementation (0x8176A7B0)
- PDATA function: 0x8176A7B0

~~~asm
0x8176A7B0  mflr     r12
0x8176A7B4  stw      r12, -8(r1)
0x8176A7B8  std      r30, -0x18(r1)
0x8176A7BC  std      r31, -0x10(r1)
0x8176A7C0  stwu     r1, -0x70(r1)
0x8176A7C4  lwz      r3, 0(r3)
0x8176A7C8  mr       r31, r5
0x8176A7CC  mr       r30, r6
0x8176A7D0  bl       0x8176f8a0
0x8176A7D4  cmplwi   r3, 0
0x8176A7D8  bne      0x8176a7e4
0x8176A7DC  li       r31, 0x2ef2
0x8176A7E0  b        0x8176a7f4
0x8176A7E4  mr       r5, r30
0x8176A7E8  mr       r4, r31
0x8176A7EC  bl       0x817726a8
0x8176A7F0  mr       r31, r3
0x8176A7F4  mr       r3, r31
0x8176A7F8  bl       0x81722020
0x8176A7FC  cntlzw   r11, r31
0x8176A800  rlwinm   r3, r11, 0x1b, 0x1f, 0x1f
0x8176A804  addi     r1, r1, 0x70
0x8176A808  lwz      r12, -8(r1)
0x8176A80C  mtlr     r12
0x8176A810  ld       r30, -0x18(r1)
0x8176A814  ld       r31, -0x10(r1)
0x8176A818  blr      
~~~

## XML HTTP response read continuation (0x8176A820)
- PDATA function: 0x8176A820

~~~asm
0x8176A820  mflr     r12
0x8176A824  bl       0x8172d3cc
0x8176A828  stwu     r1, -0x70(r1)
0x8176A82C  lwz      r3, 0(r3)
0x8176A830  mr       r31, r5
0x8176A834  mr       r30, r6
0x8176A838  mr       r29, r7
0x8176A83C  bl       0x8176f8a0
0x8176A840  cmplwi   r3, 0
0x8176A844  bne      0x8176a850
0x8176A848  li       r31, 0x2ef2
0x8176A84C  b        0x8176a864
0x8176A850  mr       r6, r29
0x8176A854  mr       r5, r30
0x8176A858  mr       r4, r31
0x8176A85C  bl       0x8176fc90
0x8176A860  mr       r31, r3
0x8176A864  mr       r3, r31
0x8176A868  bl       0x81722020
0x8176A86C  cntlzw   r11, r31
0x8176A870  rlwinm   r3, r11, 0x1b, 0x1f, 0x1f
0x8176A874  addi     r1, r1, 0x70
0x8176A878  b        0x8172d41c
~~~

## XML HTTP status/metadata query implementation (0x8176ABA0)
- PDATA function: 0x8176ABA0

~~~asm
0x8176ABA0  mflr     r12
0x8176ABA4  bl       0x8172d3cc
0x8176ABA8  stwu     r1, -0x70(r1)
0x8176ABAC  mr       r9, r3
0x8176ABB0  mr       r31, r4
0x8176ABB4  mr       r11, r5
0x8176ABB8  mr       r29, r6
0x8176ABBC  li       r30, 0
0x8176ABC0  cmplwi   cr6, r5, 0x67
0x8176ABC4  bgt      cr6, 0x8176ad64
0x8176ABC8  beq      cr6, 0x8176ad48
0x8176ABCC  cmplwi   cr6, r5, 0x3f
0x8176ABD0  bgt      cr6, 0x8176ac4c
0x8176ABD4  beq      cr6, 0x8176acb4
0x8176ABD8  cmplwi   cr6, r5, 1
0x8176ABDC  beq      cr6, 0x8176ac28
0x8176ABE0  cmplwi   cr6, r5, 6
0x8176ABE4  beq      cr6, 0x8176acb4
0x8176ABE8  cmplwi   cr6, r5, 0xc
0x8176ABEC  bne      cr6, 0x8176ad9c
0x8176ABF0  cmplwi   cr6, r4, 0
0x8176ABF4  bne      cr6, 0x8176ac00
0x8176ABF8  li       r30, 6
0x8176ABFC  b        0x8176aef0
0x8176AC00  lwz      r11, 0(r31)
0x8176AC04  cmpwi    cr6, r11, 2
0x8176AC08  bne      cr6, 0x8176aedc
0x8176AC0C  cmplwi   cr6, r7, 4
0x8176AC10  beq      cr6, 0x8176ac1c
0x8176AC14  li       r30, 0x57
0x8176AC18  b        0x8176aef0
0x8176AC1C  lwz      r11, 0(r29)
0x8176AC20  stw      r11, 0x6b8(r31)
0x8176AC24  b        0x8176aef0
0x8176AC28  cmplwi   cr6, r31, 0
0x8176AC2C  beq      cr6, 0x8176abf8
0x8176AC30  cmplwi   cr6, r7, 4
0x8176AC34  bne      cr6, 0x8176ac14
0x8176AC38  lwz      r11, 0(r29)
0x8176AC3C  li       r10, -1
0x8176AC40  stw      r10, 8(r31)
0x8176AC44  stw      r11, 4(r31)
0x8176AC48  b        0x8176aef0
0x8176AC4C  cmplwi   cr6, r11, 0x58
0x8176AC50  blt      cr6, 0x8176ad9c
0x8176AC54  cmplwi   cr6, r11, 0x5a
0x8176AC58  ble      cr6, 0x8176acb4
0x8176AC5C  cmplwi   cr6, r11, 0x64
0x8176AC60  beq      cr6, 0x8176acac
0x8176AC64  cmplwi   cr6, r11, 0x65
0x8176AC68  bne      cr6, 0x8176ad9c
0x8176AC6C  cmplwi   cr6, r31, 0
0x8176AC70  beq      cr6, 0x8176abf8
0x8176AC74  lwz      r11, 0(r31)
0x8176AC78  cmpwi    cr6, r11, 2
0x8176AC7C  bne      cr6, 0x8176aedc
0x8176AC80  lwz      r11, 0x10(r31)
0x8176AC84  lwz      r10, 0(r9)
0x8176AC88  cmpw     cr6, r11, r10
0x8176AC8C  bne      cr6, 0x8176abf8
0x8176AC90  cmplwi   cr6, r7, 4
0x8176AC94  bne      cr6, 0x8176ac14
0x8176AC98  mr       r3, r31
0x8176AC9C  lwz      r4, 0(r29)
0x8176ACA0  bl       0x81774330
0x8176ACA4  mr       r30, r3
0x8176ACA8  b        0x8176aef0
0x8176ACAC  li       r30, 0x2eeb
0x8176ACB0  b        0x8176aef0
0x8176ACB4  cmplwi   cr6, r31, 0
0x8176ACB8  beq      cr6, 0x8176abf8
0x8176ACBC  lwz      r10, 0(r31)
0x8176ACC0  cmpwi    cr6, r10, 1
0x8176ACC4  beq      cr6, 0x8176acd4
0x8176ACC8  cmpwi    cr6, r10, 5
0x8176ACCC  bne      cr6, 0x8176aedc
0x8176ACD0  b        0x8176abf8
0x8176ACD4  lwz      r10, 0(r9)
0x8176ACD8  addi     r3, r31, -8
0x8176ACDC  lwz      r9, 0x10(r31)
0x8176ACE0  cmpw     cr6, r9, r10
0x8176ACE4  bne      cr6, 0x8176abf8
0x8176ACE8  cmplwi   cr6, r7, 4
0x8176ACEC  bne      cr6, 0x8176ac14
0x8176ACF0  cmplwi   cr6, r11, 0x3f
0x8176ACF4  bne      cr6, 0x8176ad04
0x8176ACF8  lwz      r4, 0(r29)
0x8176ACFC  bl       0x8176fda0
0x8176AD00  b        0x8176aca4
0x8176AD04  cmplwi   cr6, r11, 0x58
0x8176AD08  bne      cr6, 0x8176ad18
0x8176AD0C  lwz      r4, 0(r29)
0x8176AD10  bl       0x8176f068
0x8176AD14  b        0x8176aca4
0x8176AD18  cmplwi   cr6, r11, 0x59
0x8176AD1C  bne      cr6, 0x8176ad2c
0x8176AD20  lwz      r11, 0(r29)
0x8176AD24  stw      r11, 0xe0(r3)
0x8176AD28  b        0x8176aef0
0x8176AD2C  cmplwi   cr6, r11, 6
0x8176AD30  lwz      r11, 0(r29)
0x8176AD34  bne      cr6, 0x8176ad40
0x8176AD38  stw      r11, 0xe4(r3)
0x8176AD3C  b        0x8176aef0
0x8176AD40  stw      r11, 0xe8(r3)
0x8176AD44  b        0x8176aef0
0x8176AD48  cmplwi   cr6, r31, 0
0x8176AD4C  beq      cr6, 0x8176abf8
0x8176AD50  cmplwi   cr6, r7, 4
0x8176AD54  bne      cr6, 0x8176ac14
0x8176AD58  lwz      r11, 0(r29)
0x8176AD5C  stw      r11, 0xc(r31)
0x8176AD60  b        0x8176aef0
0x8176AD64  cmplwi   cr6, r11, 0x68
0x8176AD68  beq      cr6, 0x8176aef0
0x8176AD6C  cmplwi   cr6, r11, 0x69
0x8176AD70  beq      cr6, 0x8176aec8
0x8176AD74  cmplwi   cr6, r11, 0x6c
0x8176AD78  beq      cr6, 0x8176aea4
0x8176AD7C  cmplwi   cr6, r11, 0x6e
0x8176AD80  beq      cr6, 0x8176ae64
0x8176AD84  cmplwi   cr6, r11, 0x71
0x8176AD88  beq      cr6, 0x8176ae3c
0x8176AD8C  cmplwi   cr6, r11, 0x72
0x8176AD90  beq      cr6, 0x8176ade0
0x8176AD94  cmplwi   cr6, r11, 0x73
0x8176AD98  beq      cr6, 0x8176ada4
0x8176AD9C  li       r30, 0x2ee9
0x8176ADA0  b        0x8176aef0
0x8176ADA4  cmplwi   cr6, r31, 0
0x8176ADA8  beq      cr6, 0x8176abf8
0x8176ADAC  lwz      r11, 0(r31)
0x8176ADB0  cmpwi    cr6, r11, 3
0x8176ADB4  bne      cr6, 0x8176aedc
0x8176ADB8  cmplwi   cr6, r7, 4
0x8176ADBC  bne      cr6, 0x8176ac14
0x8176ADC0  lwz      r11, 0(r29)
0x8176ADC4  cmpwi    cr6, r11, 0
0x8176ADC8  lwz      r11, 0x48(r31)
0x8176ADCC  beq      cr6, 0x8176add8
0x8176ADD0  oris     r11, r11, 1
0x8176ADD4  b        0x8176ae9c
0x8176ADD8  rlwinm   r11, r11, 0, 0x10, 0xe
0x8176ADDC  b        0x8176ae9c
0x8176ADE0  cmplwi   cr6, r31, 0
0x8176ADE4  beq      cr6, 0x8176abf8
0x8176ADE8  lwz      r11, 0(r31)
0x8176ADEC  cmpwi    cr6, r11, 3
0x8176ADF0  bne      cr6, 0x8176aedc
0x8176ADF4  bl       0x8168af28
0x8176ADF8  cmpwi    r3, 0
0x8176ADFC  bne      0x8176ae08
0x8176AE00  li       r30, 0x2ee4
0x8176AE04  b        0x8176aef0
0x8176AE08  lwz      r11, 0(r29)
0x8176AE0C  cmpwi    cr6, r11, 0
0x8176AE10  lwz      r11, 0x48(r31)
0x8176AE14  beq      cr6, 0x8176ae20
0x8176AE18  ori      r11, r11, 0x8000
0x8176AE1C  b        0x8176ae24
0x8176AE20  rlwinm   r11, r11, 0, 0x11, 0xf
0x8176AE24  stw      r11, 0x48(r31)
0x8176AE28  mr       r3, r31
0x8176AE2C  stw      r30, 0x3c(r31)
0x8176AE30  stw      r30, 0x38(r31)
0x8176AE34  bl       0x8176e748
0x8176AE38  b        0x8176aca4
0x8176AE3C  cmplwi   cr6, r31, 0
0x8176AE40  beq      cr6, 0x8176abf8
0x8176AE44  lwz      r11, 0(r31)
0x8176AE48  cmpwi    cr6, r11, 3
0x8176AE4C  bne      cr6, 0x8176aedc
0x8176AE50  mr       r5, r7
0x8176AE54  mr       r4, r29
0x8176AE58  mr       r3, r31
0x8176AE5C  bl       0x8176e410
0x8176AE60  b        0x8176aef0
0x8176AE64  cmplwi   cr6, r31, 0
0x8176AE68  beq      cr6, 0x8176abf8
0x8176AE6C  lwz      r11, 0(r31)
0x8176AE70  cmpwi    cr6, r11, 3
0x8176AE74  bne      cr6, 0x8176aedc
0x8176AE78  cmplwi   cr6, r7, 4
0x8176AE7C  bne      cr6, 0x8176ac14
0x8176AE80  lwz      r11, 0(r29)
0x8176AE84  cmpwi    cr6, r11, 0
0x8176AE88  lwz      r11, 0x48(r31)
0x8176AE8C  beq      cr6, 0x8176ae98
0x8176AE90  ori      r11, r11, 4
0x8176AE94  b        0x8176ae9c
0x8176AE98  rlwinm   r11, r11, 0, 0x1e, 0x1c
0x8176AE9C  stw      r11, 0x48(r31)
0x8176AEA0  b        0x8176aef0
0x8176AEA4  cmplwi   cr6, r31, 0
0x8176AEA8  beq      cr6, 0x8176abf8
0x8176AEAC  lwz      r11, 0(r31)
0x8176AEB0  cmpwi    cr6, r11, 3
0x8176AEB4  bne      cr6, 0x8176aedc
0x8176AEB8  mr       r3, r31
0x8176AEBC  lbz      r4, 0(r29)
0x8176AEC0  bl       0x8176de90
0x8176AEC4  b        0x8176aef0
0x8176AEC8  cmplwi   cr6, r31, 0
0x8176AECC  beq      cr6, 0x8176abf8
0x8176AED0  lwz      r11, 0(r31)
0x8176AED4  cmpwi    cr6, r11, 3
0x8176AED8  beq      cr6, 0x8176aee4
0x8176AEDC  li       r30, 0x2ef2
0x8176AEE0  b        0x8176aef0
0x8176AEE4  mr       r4, r29
0x8176AEE8  mr       r3, r31
0x8176AEEC  bl       0x8176e358
0x8176AEF0  mr       r3, r30
0x8176AEF4  bl       0x81722020
0x8176AEF8  cntlzw   r11, r30
0x8176AEFC  rlwinm   r3, r11, 0x1b, 0x1f, 0x1f
0x8176AF00  addi     r1, r1, 0x70
0x8176AF04  b        0x8172d41c
~~~

## XML HTTP request header query implementation (0x8176A570)
- PDATA function: 0x8176A570

~~~asm
0x8176A570  mflr     r12
0x8176A574  bl       0x8172d3c4
0x8176A578  stwu     r1, -0x80(r1)
0x8176A57C  lwz      r3, 0(r3)
0x8176A580  mr       r31, r5
0x8176A584  mr       r30, r6
0x8176A588  mr       r29, r7
0x8176A58C  mr       r28, r8
0x8176A590  mr       r27, r9
0x8176A594  bl       0x8176f8a0
0x8176A598  cmplwi   r3, 0
0x8176A59C  bne      0x8176a5a8
0x8176A5A0  li       r31, 0x2ef2
0x8176A5A4  b        0x8176a5c4
0x8176A5A8  mr       r8, r27
0x8176A5AC  mr       r7, r28
0x8176A5B0  mr       r6, r29
0x8176A5B4  mr       r5, r30
0x8176A5B8  mr       r4, r31
0x8176A5BC  bl       0x817716f8
0x8176A5C0  mr       r31, r3
0x8176A5C4  mr       r3, r31
0x8176A5C8  bl       0x81722020
0x8176A5CC  cntlzw   r11, r31
0x8176A5D0  rlwinm   r3, r11, 0x1b, 0x1f, 0x1f
0x8176A5D4  addi     r1, r1, 0x80
0x8176A5D8  b        0x8172d414
~~~

## XML HTTP request header lookup implementation (0x8176A5E0)
- PDATA function: 0x8176A5E0

~~~asm
0x8176A5E0  mflr     r12
0x8176A5E4  bl       0x8172d3cc
0x8176A5E8  stwu     r1, -0x70(r1)
0x8176A5EC  lwz      r3, 0(r3)
0x8176A5F0  mr       r31, r5
0x8176A5F4  mr       r30, r6
0x8176A5F8  mr       r29, r7
0x8176A5FC  bl       0x8176f8a0
0x8176A600  cmplwi   r3, 0
0x8176A604  bne      0x8176a610
0x8176A608  li       r31, 0x2ef2
0x8176A60C  b        0x8176a624
0x8176A610  mr       r6, r29
0x8176A614  mr       r5, r30
0x8176A618  mr       r4, r31
0x8176A61C  bl       0x8176efa0
0x8176A620  mr       r31, r3
0x8176A624  mr       r3, r31
0x8176A628  bl       0x81722020
0x8176A62C  cntlzw   r11, r31
0x8176A630  rlwinm   r3, r11, 0x1b, 0x1f, 0x1f
0x8176A634  addi     r1, r1, 0x70
0x8176A638  b        0x8172d41c
~~~

## XML HTTP response buffer handling (0x8176A7E0)
- PDATA function: 0x8176A7B0

~~~asm
0x8176A7E0  b        0x8176a7f4
0x8176A7E4  mr       r5, r30
0x8176A7E8  mr       r4, r31
0x8176A7EC  bl       0x817726a8
0x8176A7F0  mr       r31, r3
0x8176A7F4  mr       r3, r31
0x8176A7F8  bl       0x81722020
0x8176A7FC  cntlzw   r11, r31
0x8176A800  rlwinm   r3, r11, 0x1b, 0x1f, 0x1f
0x8176A804  addi     r1, r1, 0x70
0x8176A808  lwz      r12, -8(r1)
0x8176A80C  mtlr     r12
0x8176A810  ld       r30, -0x18(r1)
0x8176A814  ld       r31, -0x10(r1)
0x8176A818  blr      
~~~

## XML HTTP response data transfer (0x8176A8A0)
- PDATA function: 0x8176A880

~~~asm
0x8176A8A0  mr       r30, r7
0x8176A8A4  cmplwi   cr6, r7, 0
0x8176A8A8  beq      cr6, 0x8176a8c0
0x8176A8AC  lwz      r9, 0(r7)
0x8176A8B0  cmplwi   cr6, r9, 0
0x8176A8B4  beq      cr6, 0x8176a8c8
0x8176A8B8  cmplwi   cr6, r6, 0
0x8176A8BC  bne      cr6, 0x8176a8c8
0x8176A8C0  li       r31, 0x57
0x8176A8C4  b        0x8176ab78
0x8176A8C8  cmplwi   cr6, r5, 0x5a
0x8176A8CC  bgt      cr6, 0x8176aa28
0x8176A8D0  cmplwi   cr6, r5, 0x58
0x8176A8D4  bge      cr6, 0x8176a900
0x8176A8D8  cmplwi   cr6, r5, 1
0x8176A8DC  beq      cr6, 0x8176a980
0x8176A8E0  cmplwi   cr6, r5, 6
0x8176A8E4  beq      cr6, 0x8176a900
0x8176A8E8  cmplwi   cr6, r5, 0x16
0x8176A8EC  beq      cr6, 0x8176a948
0x8176A8F0  cmplwi   cr6, r5, 0x17
0x8176A8F4  beq      cr6, 0x8176a920
0x8176A8F8  cmplwi   cr6, r5, 0x3f
0x8176A8FC  bne      cr6, 0x8176aa50
0x8176A900  cmplwi   cr6, r3, 0
0x8176A904  beq      cr6, 0x8176ab64
0x8176A908  lwz      r11, 0(r3)
0x8176A90C  cmpwi    cr6, r11, 1
0x8176A910  beq      cr6, 0x8176a9b0
0x8176A914  cmpwi    cr6, r11, 5
0x8176A918  bne      cr6, 0x8176aa6c
0x8176A91C  b        0x8176ab64
0x8176A920  cmplwi   cr6, r3, 0
0x8176A924  beq      cr6, 0x8176ab64
0x8176A928  lwz      r11, 0(r3)
0x8176A92C  cmpwi    cr6, r11, 1
0x8176A930  bne      cr6, 0x8176aa6c
0x8176A934  addi     r3, r3, -8
0x8176A938  cmplwi   cr6, r9, 4
0x8176A93C  blt      cr6, 0x8176a994
0x8176A940  bl       0x8176fe78
0x8176A944  b        0x8176a9a0
0x8176A948  cmplwi   cr6, r3, 0
0x8176A94C  beq      cr6, 0x8176ab64
0x8176A950  lwz      r11, 0(r3)
0x8176A954  cmpwi    cr6, r11, 1
0x8176A958  bne      cr6, 0x8176aa6c
0x8176A95C  addi     r3, r3, -8
0x8176A960  lwz      r11, 0(r10)
0x8176A964  lwz      r10, 0x18(r3)
0x8176A968  cmpw     cr6, r10, r11
0x8176A96C  bne      cr6, 0x8176ab64
0x8176A970  cmplwi   cr6, r9, 4
0x8176A974  blt      cr6, 0x8176a994
0x8176A978  bl       0x8176fe18
0x8176A97C  b        0x8176a9a0
0x8176A980  cmplwi   cr6, r3, 0
0x8176A984  beq      cr6, 0x8176ab64
0x8176A988  lwz      r11, 4(r3)
0x8176A98C  cmplwi   cr6, r9, 4
0x8176A990  bge      cr6, 0x8176a99c
0x8176A994  li       r31, 0x7a
0x8176A998  b        0x8176a9a4
0x8176A99C  stw      r11, 0(r4)
0x8176A9A0  li       r31, 0
0x8176A9A4  li       r11, 4
0x8176A9A8  stw      r11, 0(r30)
0x8176A9AC  b        0x8176ab78
0x8176A9B0  addi     r3, r3, -8
0x8176A9B4  lwz      r11, 0(r10)
0x8176A9B8  lwz      r10, 0x18(r3)
0x8176A9BC  cmpw     cr6, r10, r11
0x8176A9C0  bne      cr6, 0x8176ab64
0x8176A9C4  lwz      r11, 0xb0(r3)
0x8176A9C8  cmpwi    cr6, r11, -1
0x8176A9CC  beq      cr6, 0x8176a9d8
0x8176A9D0  li       r31, 0x2ef3
0x8176A9D4  b        0x8176ab78
0x8176A9D8  cmplwi   cr6, r9, 4
0x8176A9DC  blt      cr6, 0x8176a994
0x8176A9E0  cmplwi   cr6, r5, 0x3f
0x8176A9E4  bne      cr6, 0x8176a9f0
0x8176A9E8  bl       0x8176fde0
0x8176A9EC  b        0x8176a9a0
0x8176A9F0  cmplwi   cr6, r5, 0x58
0x8176A9F4  bne      cr6, 0x8176aa00
0x8176A9F8  bl       0x8176f030
0x8176A9FC  b        0x8176a9a0
0x8176AA00  cmplwi   cr6, r5, 0x59
0x8176AA04  bne      cr6, 0x8176aa10
0x8176AA08  lwz      r11, 0xe0(r3)
0x8176AA0C  b        0x8176a99c
0x8176AA10  cmplwi   cr6, r5, 6
0x8176AA14  bne      cr6, 0x8176aa20
0x8176AA18  lwz      r11, 0xe4(r3)
0x8176AA1C  b        0x8176a99c
0x8176AA20  lwz      r11, 0xe8(r3)
0x8176AA24  b        0x8176a99c
0x8176AA28  cmplwi   cr6, r5, 0x64
0x8176AA2C  beq      cr6, 0x8176ab38
0x8176AA30  cmplwi   cr6, r5, 0x65
0x8176AA34  beq      cr6, 0x8176ab04
0x8176AA38  cmplwi   cr6, r5, 0x67
0x8176AA3C  beq      cr6, 0x8176aaec
0x8176AA40  cmplwi   cr6, r5, 0x6a
0x8176AA44  beq      cr6, 0x8176aa88
0x8176AA48  cmplwi   cr6, r5, 0x73
0x8176AA4C  beq      cr6, 0x8176aa58
0x8176AA50  li       r31, 0x2ee9
0x8176AA54  b        0x8176ab78
0x8176AA58  cmplwi   cr6, r3, 0
0x8176AA5C  beq      cr6, 0x8176ab64
0x8176AA60  lwz      r11, 0(r3)
0x8176AA64  cmpwi    cr6, r11, 3
0x8176AA68  beq      cr6, 0x8176aa74
0x8176AA6C  li       r31, 0x2ef2
0x8176AA70  b        0x8176ab78
0x8176AA74  cmplwi   cr6, r9, 4
0x8176AA78  blt      cr6, 0x8176a994
0x8176AA7C  lwz      r11, 0x48(r3)
0x8176AA80  rlwinm   r11, r11, 0x10, 0x1f, 0x1f
0x8176AA84  b        0x8176a99c
0x8176AA88  cmplwi   cr6, r3, 0
0x8176AA8C  beq      cr6, 0x8176ab64
0x8176AA90  lwz      r11, 0(r3)
0x8176AA94  cmpwi    cr6, r11, 1
0x8176AA98  bne      cr6, 0x8176aa6c
0x8176AA9C  cmplwi   cr6, r9, 4
0x8176AAA0  blt      cr6, 0x8176a994
0x8176AAA4  lwz      r10, 0xe4(r3)
0x8176AAA8  li       r11, 0
0x8176AAAC  rlwinm.  r9, r10, 0, 0x13, 0x13
0x8176AAB0  beq      0x8176aab8
0x8176AAB4  li       r11, 1
0x8176AAB8  rlwinm.  r9, r10, 0, 0x10, 0x10
0x8176AABC  beq      0x8176aac4
0x8176AAC0  ori      r11, r11, 2
0x8176AAC4  rlwinm.  r9, r10, 0, 0x14, 0x14
0x8176AAC8  beq      0x8176aad0
0x8176AACC  ori      r11, r11, 4
0x8176AAD0  rlwinm.  r9, r10, 0, 0x11, 0x11
0x8176AAD4  beq      0x8176aadc
0x8176AAD8  ori      r11, r11, 8
0x8176AADC  rlwinm.  r10, r10, 0, 0x12, 0x12
0x8176AAE0  beq      0x8176a99c
0x8176AAE4  ori      r11, r11, 0x10
0x8176AAE8  b        0x8176a99c
0x8176AAEC  cmplwi   cr6, r3, 0
0x8176AAF0  beq      cr6, 0x8176ab64
0x8176AAF4  cmplwi   cr6, r9, 4
0x8176AAF8  blt      cr6, 0x8176a994
0x8176AAFC  lwz      r11, 0xc(r3)
0x8176AB00  b        0x8176a99c
0x8176AB04  cmplwi   cr6, r3, 0
0x8176AB08  beq      cr6, 0x8176ab64
0x8176AB0C  lwz      r11, 0(r3)
0x8176AB10  cmpwi    cr6, r11, 2
0x8176AB14  bne      cr6, 0x8176aa6c
0x8176AB18  lwz      r11, 0x10(r3)
0x8176AB1C  lwz      r10, 0(r10)
0x8176AB20  cmpw     cr6, r11, r10
0x8176AB24  bne      cr6, 0x8176ab64
0x8176AB28  cmplwi   cr6, r9, 4
0x8176AB2C  blt      cr6, 0x8176a994
0x8176AB30  bl       0x81773138
0x8176AB34  b        0x8176a9a0
0x8176AB38  cmplwi   cr6, r3, 0
0x8176AB3C  beq      cr6, 0x8176ab64
0x8176AB40  lwz      r11, 0(r3)
0x8176AB44  cmpwi    cr6, r11, 2
0x8176AB48  beq      cr6, 0x8176ab54
0x8176AB4C  cmpwi    cr6, r11, 6
0x8176AB50  b        0x8176a918
0x8176AB54  lwz      r11, 0x10(r3)
0x8176AB58  lwz      r10, 0(r10)
0x8176AB5C  cmpw     cr6, r11, r10
0x8176AB60  beq      cr6, 0x8176ab6c
0x8176AB64  li       r31, 6
0x8176AB68  b        0x8176ab78
0x8176AB6C  mr       r5, r30
0x8176AB70  bl       0x81774050
0x8176AB74  mr       r31, r3
0x8176AB78  mr       r3, r31
0x8176AB7C  bl       0x81722020
0x8176AB80  cntlzw   r11, r31
0x8176AB84  rlwinm   r3, r11, 0x1b, 0x1f, 0x1f
0x8176AB88  addi     r1, r1, 0x70
0x8176AB8C  lwz      r12, -8(r1)
0x8176AB90  mtlr     r12
0x8176AB94  ld       r30, -0x18(r1)
0x8176AB98  ld       r31, -0x10(r1)
0x8176AB9C  blr      
0x8176ABA0  mflr     r12
0x8176ABA4  bl       0x8172d3cc
0x8176ABA8  stwu     r1, -0x70(r1)
0x8176ABAC  mr       r9, r3
0x8176ABB0  mr       r31, r4
0x8176ABB4  mr       r11, r5
0x8176ABB8  mr       r29, r6
0x8176ABBC  li       r30, 0
~~~

## XHTTP response transfer callback helper (0x8176FE78)
- PDATA function: not in PDATA

~~~asm
0x8176FE78  lwz      r10, 0xec(r3)
0x8176FE7C  li       r11, 0
0x8176FE80  rlwinm.  r10, r10, 0, 0x13, 0x13
0x8176FE84  beq      0x8176fe8c
0x8176FE88  li       r11, 1
0x8176FE8C  stw      r11, 0(r4)
0x8176FE90  blr      
~~~

## XHTTP response transfer state helper (0x8176FE18)
- PDATA function: not in PDATA

~~~asm
0x8176FE18  lwz      r11, 0x1c(r3)
0x8176FE1C  lwz      r11, 0x38(r11)
0x8176FE20  rlwinm.  r11, r11, 0, 4, 4
0x8176FE24  beq      0x8176fe68
0x8176FE28  lwz      r11, 0xec(r3)
0x8176FE2C  rlwinm.  r10, r11, 0, 3, 3
0x8176FE30  bne      0x8176fe68
0x8176FE34  rlwinm.  r10, r11, 0, 0xf, 0xf
0x8176FE38  bne      0x8176fe68
0x8176FE3C  rlwinm.  r10, r11, 0, 2, 2
0x8176FE40  beq      0x8176fe68
0x8176FE44  rlwinm.  r10, r11, 0, 8, 8
0x8176FE48  bne      0x8176fe68
0x8176FE4C  ld       r10, 0x498(r3)
0x8176FE50  cmpldi   cr6, r10, 0
0x8176FE54  beq      cr6, 0x8176fe60
0x8176FE58  rlwinm.  r11, r11, 0, 0x13, 0x13
0x8176FE5C  beq      0x8176fe68
0x8176FE60  li       r11, 1
0x8176FE64  b        0x8176fe6c
0x8176FE68  li       r11, 0
0x8176FE6C  stw      r11, 0(r4)
0x8176FE70  blr      
~~~

## XHTTP response transfer completion helper (0x8176FDE0)
- PDATA function: not in PDATA

~~~asm
0x8176FDE0  li       r11, 0
0x8176FDE4  stw      r11, 0(r4)
0x8176FDE8  lwz      r11, 0xec(r3)
0x8176FDEC  rlwinm.  r11, r11, 0, 3, 3
0x8176FDF0  beq      0x8176fdfc
0x8176FDF4  li       r11, 8
0x8176FDF8  stw      r11, 0(r4)
0x8176FDFC  lwz      r11, 0xec(r3)
0x8176FE00  rlwinm.  r11, r11, 0, 5, 5
0x8176FE04  beqlr    
0x8176FE08  lwz      r11, 0(r4)
0x8176FE0C  ori      r11, r11, 0x10
0x8176FE10  stw      r11, 0(r4)
0x8176FE14  blr      
0x8176FE18  lwz      r11, 0x1c(r3)
0x8176FE1C  lwz      r11, 0x38(r11)
0x8176FE20  rlwinm.  r11, r11, 0, 4, 4
0x8176FE24  beq      0x8176fe68
0x8176FE28  lwz      r11, 0xec(r3)
0x8176FE2C  rlwinm.  r10, r11, 0, 3, 3
0x8176FE30  bne      0x8176fe68
0x8176FE34  rlwinm.  r10, r11, 0, 0xf, 0xf
0x8176FE38  bne      0x8176fe68
0x8176FE3C  rlwinm.  r10, r11, 0, 2, 2
0x8176FE40  beq      0x8176fe68
0x8176FE44  rlwinm.  r10, r11, 0, 8, 8
0x8176FE48  bne      0x8176fe68
0x8176FE4C  ld       r10, 0x498(r3)
0x8176FE50  cmpldi   cr6, r10, 0
0x8176FE54  beq      cr6, 0x8176fe60
0x8176FE58  rlwinm.  r11, r11, 0, 0x13, 0x13
0x8176FE5C  beq      0x8176fe68
0x8176FE60  li       r11, 1
0x8176FE64  b        0x8176fe6c
0x8176FE68  li       r11, 0
0x8176FE6C  stw      r11, 0(r4)
0x8176FE70  blr      
~~~

## XHTTP response data copy helper (0x8176F030)
- PDATA function: not in PDATA

~~~asm
0x8176F030  lwz      r11, 0xe0(r3)
0x8176F034  cmplwi   cr6, r11, 0
0x8176F038  beq      cr6, 0x8176f04c
0x8176F03C  lwz      r11, 0xec(r3)
0x8176F040  rlwinm.  r10, r11, 0, 0x16, 0x16
0x8176F044  beq      0x8176f054
0x8176F048  li       r11, 2
0x8176F04C  stw      r11, 0(r4)
0x8176F050  blr      
0x8176F054  nor      r11, r11, r11
0x8176F058  li       r10, 1
0x8176F05C  rlwimi   r10, r11, 0x19, 0x1e, 0x1e
0x8176F060  stw      r10, 0(r4)
0x8176F064  blr      
0x8176F068  cmplwi   cr6, r4, 1
0x8176F06C  blt      cr6, 0x8176f0f0
0x8176F070  beq      cr6, 0x8176f0c8
0x8176F074  cmplwi   cr6, r4, 3
0x8176F078  blt      cr6, 0x8176f0a8
0x8176F07C  beq      cr6, 0x8176f088
0x8176F080  li       r3, 0x2ee9
0x8176F084  blr      
0x8176F088  lwz      r11, 0xe0(r3)
0x8176F08C  cmplwi   cr6, r11, 0
0x8176F090  bne      cr6, 0x8176f09c
0x8176F094  li       r11, 0xa
0x8176F098  stw      r11, 0xe0(r3)
0x8176F09C  lwz      r11, 0xec(r3)
0x8176F0A0  rlwinm   r11, r11, 0, 0x18, 0x15
0x8176F0A4  b        0x8176f0e8
0x8176F0A8  lwz      r11, 0xe0(r3)
0x8176F0AC  cmplwi   cr6, r11, 0
0x8176F0B0  bne      cr6, 0x8176f0bc
0x8176F0B4  li       r11, 0xa
0x8176F0B8  stw      r11, 0xe0(r3)
0x8176F0BC  lwz      r11, 0xec(r3)
0x8176F0C0  ori      r11, r11, 0x300
0x8176F0C4  b        0x8176f0e8
0x8176F0C8  lwz      r11, 0xe0(r3)
0x8176F0CC  cmplwi   cr6, r11, 0
0x8176F0D0  bne      cr6, 0x8176f0dc
0x8176F0D4  li       r11, 0xa
0x8176F0D8  stw      r11, 0xe0(r3)
0x8176F0DC  lwz      r11, 0xec(r3)
0x8176F0E0  li       r10, 1
0x8176F0E4  rlwimi   r11, r10, 8, 0x16, 0x17
0x8176F0E8  stw      r11, 0xec(r3)
0x8176F0EC  b        0x8176f100
~~~

## XHTTP response object callback dispatch (0x81773138)
- PDATA function: not in PDATA

~~~asm
0x81773138  li       r11, 0
0x8177313C  stw      r11, 0(r4)
0x81773140  lwz      r11, 0x38(r3)
0x81773144  rlwinm.  r11, r11, 0, 0xc, 0xc
0x81773148  beq      0x81773154
0x8177314C  lis      r11, 1
0x81773150  stw      r11, 0(r4)
0x81773154  lwz      r11, 0x38(r3)
0x81773158  rlwinm.  r11, r11, 0, 0xd, 0xd
0x8177315C  beqlr    
0x81773160  lwz      r11, 0(r4)
0x81773164  oris     r11, r11, 2
0x81773168  stw      r11, 0(r4)
0x8177316C  blr      
0x81773170  cmplwi   cr6, r4, 0
0x81773174  beq      cr6, 0x81773190
0x81773178  lwz      r11, 0(r4)
0x8177317C  cmpwi    cr6, r11, 2
0x81773180  bne      cr6, 0x81773190
0x81773184  lwz      r11, 0x10(r4)
0x81773188  cmpw     cr6, r11, r3
0x8177318C  beq      cr6, 0x81773194
0x81773190  li       r4, 0
0x81773194  mr       r3, r4
0x81773198  blr      
~~~

## XHTTP response buffer append helper (0x81774050)
- PDATA function: 0x81774050

~~~asm
0x81774050  mflr     r12
0x81774054  bl       0x8172d3cc
0x81774058  stwu     r1, -0x90(r1)
0x8177405C  lwz      r11, 0x38(r3)
0x81774060  mr       r31, r4
0x81774064  mr       r30, r5
0x81774068  rlwinm.  r11, r11, 0, 4, 4
0x8177406C  bne      0x81774078
0x81774070  li       r3, 0x2ef3
0x81774074  b        0x817740d0
0x81774078  li       r29, 0x10
0x8177407C  lwz      r4, 0x20(r3)
0x81774080  addi     r6, r1, 0x50
0x81774084  lwz      r3, 0x10(r3)
0x81774088  stw      r29, 0x50(r1)
0x8177408C  addi     r5, r1, 0x60
0x81774090  bl       0x81741bb8
0x81774094  cmpwi    r3, 0
0x81774098  beq      0x817740a4
0x8177409C  bl       0x817428d8
0x817740A0  b        0x817740d0
0x817740A4  lwz      r11, 0(r30)
0x817740A8  cmplwi   cr6, r11, 0x10
0x817740AC  bge      cr6, 0x817740b8
0x817740B0  li       r3, 0x7a
0x817740B4  b        0x817740cc
0x817740B8  addi     r4, r1, 0x60
0x817740BC  li       r5, 0x10
0x817740C0  mr       r3, r31
0x817740C4  bl       0x8172d590
0x817740C8  li       r3, 0
0x817740CC  stw      r29, 0(r30)
0x817740D0  addi     r1, r1, 0x90
0x817740D4  b        0x8172d41c
~~~

## XHTTP request/response handle validation implementation (0x8176F8A0)
- PDATA function: not in PDATA

~~~asm
0x8176F8A0  cmplwi   cr6, r4, 0
0x8176F8A4  beq      cr6, 0x8176f8c4
0x8176F8A8  lwz      r11, 0(r4)
0x8176F8AC  cmpwi    cr6, r11, 1
0x8176F8B0  bne      cr6, 0x8176f8c4
0x8176F8B4  lwz      r10, 0x10(r4)
0x8176F8B8  addi     r11, r4, -8
0x8176F8BC  cmpw     cr6, r10, r3
0x8176F8C0  beq      cr6, 0x8176f8c8
0x8176F8C4  li       r11, 0
0x8176F8C8  mr       r3, r11
0x8176F8CC  blr      
0x8176F8D0  mflr     r12
0x8176F8D4  bl       0x8172d3b8
0x8176F8D8  stwu     r1, -0x1a0(r1)
0x8176F8DC  mr       r31, r3
0x8176F8E0  lwz      r3, 0x4a8(r3)
0x8176F8E4  mr       r26, r5
0x8176F8E8  mr       r27, r6
0x8176F8EC  mr       r25, r7
0x8176F8F0  mr       r24, r9
0x8176F8F4  cmplwi   cr6, r3, 0
0x8176F8F8  beq      cr6, 0x8176fbb4
0x8176F8FC  mr       r11, r4
0x8176F900  stw      r3, 0xac(r31)
0x8176F904  lbz      r10, 0(r11)
0x8176F908  addi     r11, r11, 1
0x8176F90C  cmplwi   cr6, r10, 0
0x8176F910  bne      cr6, 0x8176f904
0x8176F914  subf     r11, r4, r11
0x8176F918  addi     r11, r11, -1
0x8176F91C  slwi     r30, r11, 0
0x8176F920  addi     r11, r30, 1
0x8176F924  stw      r30, 0xb8(r31)
0x8176F928  cmplw    cr6, r30, r11
0x8176F92C  bge      cr6, 0x8176fba4
0x8176F930  cmplwi   cr6, r11, 0x8100
0x8176F934  bge      cr6, 0x8176fbb4
0x8176F938  stw      r3, 0xb4(r31)
0x8176F93C  mr       r5, r30
0x8176F940  bl       0x8172d590
0x8176F944  lwz      r11, 0xac(r31)
0x8176F948  lis      r28, -0x7ea1
0x8176F94C  add      r11, r11, r30
0x8176F950  lis      r10, 0
0x8176F954  stw      r11, 0xac(r31)
0x8176F958  ori      r9, r10, 0x80ff
0x8176F95C  subf     r29, r30, r9
~~~

## XML download object constructor (0x81776B48)
- PDATA function: not in PDATA

~~~asm
0x81776B48  lis      r11, -0x7ea0
0x81776B4C  addi     r11, r11, 0xae4
0x81776B50  stw      r11, 0(r3)
0x81776B54  blr      
0x81776B58  mflr     r12
0x81776B5C  stw      r12, -8(r1)
0x81776B60  std      r31, -0x10(r1)
0x81776B64  stwu     r1, -0x60(r1)
0x81776B68  lis      r11, -0x7ea0
0x81776B6C  mr       r31, r3
0x81776B70  addi     r11, r11, 0xae4
0x81776B74  clrlwi.  r10, r4, 0x1f
0x81776B78  stw      r11, 0(r3)
0x81776B7C  beq      0x81776b84
0x81776B80  bl       0x816e6b10
0x81776B84  mr       r3, r31
0x81776B88  addi     r1, r1, 0x60
0x81776B8C  lwz      r12, -8(r1)
0x81776B90  mtlr     r12
0x81776B94  ld       r31, -0x10(r1)
0x81776B98  blr      
~~~

## XML download transfer/parser start helper (0x81778768)
- PDATA function: 0x81778768

~~~asm
0x81778768  mflr     r12
0x8177876C  bl       0x8172d3ac
0x81778770  stwu     r1, -0xb0(r1)
0x81778774  lhz      r27, 0x11e(r1)
0x81778778  mr       r31, r3
0x8177877C  li       r21, 0
0x81778780  lwz      r3, 4(r3)
0x81778784  mr       r30, r4
0x81778788  mr       r29, r5
0x8177878C  li       r5, 0
0x81778790  stw      r21, 0x38(r31)
0x81778794  li       r4, 0
0x81778798  sth      r27, 0x34(r31)
0x8177879C  mr       r28, r6
0x817787A0  mr       r26, r7
0x817787A4  mr       r25, r8
0x817787A8  mr       r24, r9
0x817787AC  mr       r23, r10
0x817787B0  bl       0x8176bef8
0x817787B4  cmpwi    r3, 0
0x817787B8  beq      0x817788a4
0x817787BC  li       r22, 1
0x817787C0  lwz      r3, 4(r31)
0x817787C4  lis      r8, 0x1000
0x817787C8  stw      r22, 0x38(r31)
0x817787CC  li       r7, 0
0x817787D0  li       r6, 0
0x817787D4  li       r5, 0
0x817787D8  mr       r4, r30
0x817787DC  bl       0x8176bc90
0x817787E0  or.      r4, r3, r3
0x817787E4  stw      r4, 0x18(r31)
0x817787E8  beq      0x817788a4
0x817787EC  lis      r11, -0x7e88
0x817787F0  lwz      r3, 4(r31)
0x817787F4  li       r7, 0
0x817787F8  lis      r6, 0x7a
0x817787FC  addi     r5, r11, -0x7958
0x81778800  bl       0x8176bcd8
0x81778804  clrlwi   r30, r27, 0x10
0x81778808  mr       r6, r28
0x8177880C  lwz      r4, 0x18(r31)
0x81778810  nor      r11, r30, r30
0x81778814  lwz      r3, 4(r31)
0x81778818  mr       r5, r29
0x8177881C  rlwinm   r7, r11, 0x1f, 0x1f, 0x1f
0x81778820  bl       0x8176bcc0
0x81778824  or.      r4, r3, r3
0x81778828  stw      r4, 0x1c(r31)
0x8177882C  beq      0x817788a4
0x81778830  rlwinm   r10, r30, 0x1a, 5, 5
0x81778834  lwz      r3, 4(r31)
0x81778838  li       r9, 0
0x8177883C  li       r8, 0
0x81778840  li       r7, 0
0x81778844  mr       r6, r25
0x81778848  mr       r5, r26
0x8177884C  bl       0x8176c138
0x81778850  or.      r4, r3, r3
0x81778854  stw      r4, 0x20(r31)
0x81778858  beq      0x817788a4
0x8177885C  li       r7, 4
0x81778860  lwz      r3, 4(r31)
0x81778864  addi     r6, r1, 0x114
0x81778868  li       r5, 0x59
0x8177886C  bl       0x8176be10
0x81778870  cmpwi    r3, 0
0x81778874  beq      0x817788a4
0x81778878  lwz      r9, 0x10c(r1)
0x8177887C  mr       r10, r31
0x81778880  mr       r6, r23
0x81778884  lwz      r4, 0x20(r31)
0x81778888  mr       r5, r24
0x8177888C  lwz      r3, 4(r31)
0x81778890  mr       r8, r9
0x81778894  lwz      r7, 0x104(r1)
0x81778898  bl       0x8176bd80
0x8177889C  cmpwi    r3, 0
0x817788A0  bne      0x81778924
0x817788A4  bl       0x8171c888
0x817788A8  cmpwi    r3, 0
0x817788AC  bgt      0x817788b8
0x817788B0  mr       r30, r3
0x817788B4  b        0x817788c0
0x817788B8  clrlwi   r11, r3, 0x10
0x817788BC  oris     r30, r11, 0x8007
0x817788C0  lwz      r4, 0x20(r31)
0x817788C4  cmplwi   cr6, r4, 0
0x817788C8  beq      cr6, 0x817788d8
0x817788CC  lwz      r3, 4(r31)
0x817788D0  bl       0x8176bca8
0x817788D4  stw      r21, 0x20(r31)
0x817788D8  lwz      r4, 0x1c(r31)
0x817788DC  cmplwi   cr6, r4, 0
0x817788E0  beq      cr6, 0x817788f0
0x817788E4  lwz      r3, 4(r31)
0x817788E8  bl       0x8176bca8
0x817788EC  stw      r21, 0x1c(r31)
0x817788F0  lwz      r4, 0x18(r31)
0x817788F4  cmplwi   cr6, r4, 0
0x817788F8  beq      cr6, 0x81778908
0x817788FC  lwz      r3, 4(r31)
0x81778900  bl       0x8176bca8
0x81778904  stw      r21, 0x18(r31)
0x81778908  lwz      r11, 0x38(r31)
0x8177890C  cmpwi    cr6, r11, 0
0x81778910  beq      cr6, 0x8177892c
0x81778914  lwz      r3, 4(r31)
0x81778918  bl       0x8176c020
0x8177891C  stw      r21, 0x38(r31)
0x81778920  b        0x8177892c
0x81778924  mr       r30, r21
0x81778928  stw      r22, 8(r31)
0x8177892C  mr       r3, r30
0x81778930  addi     r1, r1, 0xb0
0x81778934  b        0x8172d3fc
~~~

## XHTTP response body stream read implementation (0x81774D28)
- PDATA function: 0x81774D28

~~~asm
0x81774D28  mflr     r12
0x81774D2C  stw      r12, -8(r1)
0x81774D30  std      r30, -0x18(r1)
0x81774D34  std      r31, -0x10(r1)
0x81774D38  stwu     r1, -0x80(r1)
0x81774D3C  lwz      r11, 0x38(r3)
0x81774D40  li       r10, 0
0x81774D44  mr       r31, r3
0x81774D48  mr       r30, r6
0x81774D4C  stw      r10, 0x50(r1)
0x81774D50  rlwinm.  r11, r11, 0, 9, 9
0x81774D54  beq      0x81774d7c
0x81774D58  lwz      r11, 0x69c(r3)
0x81774D5C  lwz      r10, 0x6ac(r3)
0x81774D60  lwz      r9, 0x698(r3)
0x81774D64  subf     r11, r10, r11
0x81774D68  stw      r4, 0x6a0(r3)
0x81774D6C  stw      r5, 0x6a4(r3)
0x81774D70  stw      r11, 0x58(r1)
0x81774D74  stw      r9, 0x5c(r1)
0x81774D78  b        0x81774d84
0x81774D7C  stw      r5, 0x58(r1)
0x81774D80  stw      r4, 0x5c(r1)
0x81774D84  li       r10, 0
0x81774D88  lwz      r4, 0x20(r31)
0x81774D8C  addi     r9, r30, 0x14
0x81774D90  lwz      r3, 0x10(r31)
0x81774D94  addi     r8, r1, 0x50
0x81774D98  addi     r7, r1, 0x54
0x81774D9C  li       r6, 1
0x81774DA0  addi     r5, r1, 0x58
0x81774DA4  bl       0x81741cd8
0x81774DA8  cmpwi    r3, 0
0x81774DAC  beq      0x81774de4
0x81774DB0  bl       0x817428d8
0x81774DB4  cmpwi    cr6, r3, 0x3e5
0x81774DB8  bne      cr6, 0x81774dcc
0x81774DBC  li       r4, -1
0x81774DC0  addi     r3, r30, 4
0x81774DC4  bl       0x8185fd00
0x81774DC8  b        0x81774df4
0x81774DCC  cmpwi    cr6, r3, 0x2746
0x81774DD0  bne      cr6, 0x81774df8
0x81774DD4  mr       r3, r31
0x81774DD8  bl       0x817740d8
0x81774DDC  li       r3, 0x2efe
0x81774DE0  b        0x81774df8
0x81774DE4  li       r5, 0
0x81774DE8  li       r4, -1
0x81774DEC  addi     r3, r30, 4
0x81774DF0  bl       0x8185fb20
0x81774DF4  li       r3, 0
0x81774DF8  addi     r1, r1, 0x80
0x81774DFC  lwz      r12, -8(r1)
0x81774E00  mtlr     r12
0x81774E04  ld       r30, -0x18(r1)
0x81774E08  ld       r31, -0x10(r1)
0x81774E0C  blr      
~~~

## XHTTP receive response implementation (0x81771760)
- PDATA function: 0x81771760

~~~asm
0x81771760  mflr     r12
0x81771764  bl       0x8172d3c4
0x81771768  stwu     r1, -0x80(r1)
0x8177176C  lwz      r11, 0xec(r3)
0x81771770  mr       r31, r3
0x81771774  rlwinm.  r10, r11, 0, 1, 1
0x81771778  beq      0x81771784
0x8177177C  rlwinm.  r10, r11, 0, 2, 2
0x81771780  beq      0x8177178c
0x81771784  li       r31, 0x2ef3
0x81771788  b        0x81771814
0x8177178C  rlwinm.  r11, r11, 0, 0x13, 0x13
0x81771790  beq      0x817717a4
0x81771794  mr       r3, r31
0x81771798  bl       0x81770cc8
0x8177179C  mr       r31, r3
0x817717A0  b        0x81771814
0x817717A4  lwz      r10, 0x4a8(r31)
0x817717A8  lwz      r11, 0xac(r31)
0x817717AC  lwz      r27, 0x1c(r31)
0x817717B0  subf     r10, r11, r10
0x817717B4  addis    r30, r10, 1
0x817717B8  addic.   r30, r30, -0x7f00
0x817717BC  bne      0x817717c8
0x817717C0  li       r31, 0x1f
0x817717C4  b        0x81771814
0x817717C8  stw      r11, 0xa0(r31)
0x817717CC  mr       r3, r31
0x817717D0  stw      r30, 0xa4(r31)
0x817717D4  addi     r28, r31, 0x74
0x817717D8  bl       0x81770c68
0x817717DC  addi     r29, r31, 0x20
0x817717E0  li       r4, -1
0x817717E4  lwz      r5, 0xe4(r31)
0x817717E8  mr       r3, r29
0x817717EC  bl       0x8185fb20
0x817717F0  mr       r6, r28
0x817717F4  mr       r5, r30
0x817717F8  lwz      r4, 0xac(r31)
0x817717FC  mr       r3, r27
0x81771800  bl       0x81774d28
0x81771804  or.      r31, r3, r3
0x81771808  beq      0x81771814
0x8177180C  mr       r3, r29
0x81771810  bl       0x8185fc00
0x81771814  mr       r3, r31
0x81771818  addi     r1, r1, 0x80
0x8177181C  b        0x8172d414
~~~

## XHTTP asynchronous request send implementation (0x81770FE0)
- PDATA function: 0x81770FE0

~~~asm
0x81770FE0  mflr     r12
0x81770FE4  bl       0x8172d39c
0x81770FE8  stwu     r1, -0x160(r1)
0x81770FEC  mr       r31, r3
0x81770FF0  mr       r26, r4
0x81770FF4  mr       r28, r5
0x81770FF8  mr       r19, r6
0x81770FFC  mr       r20, r7
0x81771000  mr       r23, r8
0x81771004  mr       r21, r9
0x81771008  cmplwi   cr6, r8, 0
0x8177100C  bne      cr6, 0x81771028
0x81771010  cmplwi   cr6, r6, 0
0x81771014  bne      cr6, 0x81771020
0x81771018  cmplwi   cr6, r7, 0
0x8177101C  beq      cr6, 0x81771028
0x81771020  li       r30, 0x57
0x81771024  b        0x817716e8
0x81771028  lwz      r11, 0xec(r31)
0x8177102C  li       r25, 0
0x81771030  addi     r22, r31, 0xf0
0x81771034  rlwinm   r11, r11, 0, 3, 0
0x81771038  stw      r25, 0x490(r31)
0x8177103C  stw      r25, 0x494(r31)
0x81771040  mr       r3, r22
0x81771044  std      r25, 0x498(r31)
0x81771048  std      r25, 0x4a0(r31)
0x8177104C  stw      r11, 0xec(r31)
0x81771050  bl       0x8176c1a8
0x81771054  lwz      r11, 0xec(r31)
0x81771058  lwz      r3, 0xac(r31)
0x8177105C  lis      r10, 0
0x81771060  rlwinm.  r9, r11, 0, 3, 3
0x81771064  stw      r25, 0x4b0(r31)
0x81771068  ori      r10, r10, 0x8100
0x8177106C  stw      r25, 0x4b4(r31)
0x81771070  stw      r25, 0x4b8(r31)
0x81771074  lwz      r9, 0x4a8(r31)
0x81771078  lwz      r24, 0x1c(r31)
0x8177107C  subf     r27, r9, r3
0x81771080  subf     r30, r27, r10
0x81771084  bne      0x817710b4
0x81771088  cmplwi   cr6, r30, 0x18
0x8177108C  ble      cr6, 0x817713e4
0x81771090  lis      r11, -0x7ea0
0x81771094  li       r5, 0x18
0x81771098  addi     r4, r11, 0x9dc
0x8177109C  bl       0x8172d590
0x817710A0  lwz      r11, 0xac(r31)
0x817710A4  addi     r27, r27, 0x18
0x817710A8  addi     r11, r11, 0x18
0x817710AC  addi     r30, r30, -0x18
0x817710B0  b        0x817710e4
0x817710B4  rlwinm.  r11, r11, 0, 4, 4
0x817710B8  bne      0x817710e8
0x817710BC  cmplwi   cr6, r30, 0x13
0x817710C0  ble      cr6, 0x817713e4
0x817710C4  lis      r11, -0x7ea0
0x817710C8  li       r5, 0x13
0x817710CC  addi     r4, r11, 0x9c8
0x817710D0  bl       0x8172d590
0x817710D4  lwz      r11, 0xac(r31)
0x817710D8  addi     r27, r27, 0x13
0x817710DC  addi     r11, r11, 0x13
0x817710E0  addi     r30, r30, -0x13
0x817710E4  stw      r11, 0xac(r31)
0x817710E8  lwz      r11, 0xec(r31)
0x817710EC  rlwinm.  r11, r11, 0, 5, 5
0x817710F0  bne      0x8177118c
0x817710F4  lwz      r11, 0x38(r24)
0x817710F8  rlwinm.  r10, r11, 0xa, 0x1f, 0x1f
0x817710FC  beq      0x8177110c
0x81771100  lhz      r11, 0x3c(r24)
0x81771104  cmplwi   cr6, r11, 0x1bb
0x81771108  bne      cr6, 0x81771120
0x8177110C  cmplwi   cr6, r10, 0
0x81771110  bne      cr6, 0x81771140
0x81771114  lhz      r11, 0x3c(r24)
0x81771118  cmplwi   cr6, r11, 0x50
0x8177111C  beq      cr6, 0x81771140
0x81771120  lis      r10, -0x7ea0
0x81771124  lwz      r3, 0xac(r31)
0x81771128  clrlwi   r7, r11, 0x10
0x8177112C  addi     r5, r10, 0x9b8
0x81771130  addi     r6, r24, 0x50c
0x81771134  mr       r4, r30
0x81771138  bl       0x81a722e4
0x8177113C  b        0x81771158
0x81771140  lis      r11, -0x7ea0
0x81771144  lwz      r3, 0xac(r31)
0x81771148  addi     r6, r24, 0x50c
0x8177114C  addi     r5, r11, 0x9ac
0x81771150  mr       r4, r30
0x81771154  bl       0x81a722e4
0x81771158  cmpwi    cr6, r3, 0
0x8177115C  ble      cr6, 0x817713e4
0x81771160  lwz      r11, 0xac(r31)
0x81771164  add      r27, r3, r27
0x81771168  lwz      r10, 0xc0(r31)
0x8177116C  subf     r30, r3, r30
0x81771170  add      r8, r11, r3
0x81771174  lwz      r9, 0xbc(r31)
0x81771178  subf     r11, r10, r11
0x8177117C  stw      r3, 0xc8(r31)
0x81771180  stw      r8, 0xac(r31)
0x81771184  subf     r11, r9, r11
0x81771188  stw      r11, 0xc4(r31)
0x8177118C  cmplwi   cr6, r20, 0
0x81771190  bne      cr6, 0x817711c4
0x81771194  cmplwi   cr6, r23, 0
0x81771198  bne      cr6, 0x817711c4
0x8177119C  lwz      r11, 0xb8(r31)
0x817711A0  cmplwi   cr6, r11, 3
0x817711A4  bne      cr6, 0x817711c4
0x817711A8  lis      r11, -0x7ea1
0x817711AC  lwz      r3, 0xb4(r31)
0x817711B0  li       r5, 1
0x817711B4  addi     r4, r11, 0x4020
0x817711B8  bl       0x8172e188
0x817711BC  cmpwi    r3, 0
0x817711C0  beq      0x817711d8
0x817711C4  lwz      r11, 0xec(r31)
0x817711C8  rlwinm.  r10, r11, 0, 0x12, 0x12
0x817711CC  bne      0x8177140c
0x817711D0  rlwinm   r11, r11, 0, 0x11, 0xf
0x817711D4  stw      r11, 0xec(r31)
0x817711D8  lwz      r11, 0xec(r31)
0x817711DC  rlwinm.  r10, r11, 0, 0x10, 0x10
0x817711E0  beq      0x817711ec
0x817711E4  rlwinm.  r10, r11, 0, 0x11, 0x11
0x817711E8  beq      0x817711f4
0x817711EC  rlwinm.  r11, r11, 0, 0x12, 0x12
0x817711F0  beq      0x81771364
0x817711F4  lwz      r9, 0x1c(r31)
0x817711F8  addi     r11, r9, 0x50c
0x817711FC  stw      r11, 0xa0(r1)
0x81771200  mr       r10, r11
0x81771204  lbz      r8, 0(r10)
0x81771208  addi     r10, r10, 1
0x8177120C  cmplwi   cr6, r8, 0
0x81771210  bne      cr6, 0x81771204
0x81771214  subf     r11, r11, r10
0x81771218  lwz      r10, 0xbc(r31)
0x8177121C  lwz      r8, 0xc0(r31)
0x81771220  addi     r29, r31, 0x4bc
0x81771224  addi     r11, r11, -1
0x81771228  addi     r5, r1, 0xc0
0x8177122C  stw      r11, 0xa4(r1)
0x81771230  addi     r4, r1, 0xa0
0x81771234  stw      r10, 0xa8(r1)
0x81771238  mr       r3, r29
0x8177123C  stw      r8, 0xac(r1)
0x81771240  lhz      r11, 0x3c(r9)
0x81771244  sth      r11, 0xb0(r1)
0x81771248  bl       0x816d73e0
0x8177124C  cmplwi   r3, 0
0x81771250  bne      0x81771400
0x81771254  ld       r11, 0xc0(r1)
0x81771258  addi     r3, r1, 0x70
0x8177125C  lwz      r10, 0xd8(r1)
0x81771260  std      r11, 0x4c0(r31)
0x81771264  stw      r10, 0x4c8(r31)
0x81771268  bl       0x81a72414
0x8177126C  ld       r11, 0xd0(r1)
0x81771270  cmpdi    cr6, r11, 0
0x81771274  ble      cr6, 0x81771284
0x81771278  ld       r10, 0x70(r1)
0x8177127C  cmpd     cr6, r10, r11
0x81771280  blt      cr6, 0x81771290
0x81771284  lwz      r11, 0xec(r31)
0x81771288  rlwinm.  r11, r11, 0, 0x12, 0x12
0x8177128C  beq      0x8177129c
0x81771290  lwz      r11, 0xec(r31)
0x81771294  ori      r11, r11, 0x1000
0x81771298  b        0x81771360
0x8177129C  ld       r11, 0xc8(r1)
0x817712A0  cmpdi    cr6, r11, 0
0x817712A4  ble      cr6, 0x817713ec
0x817712A8  addi     r4, r1, 0x90
0x817712AC  addi     r3, r1, 0xc8
0x817712B0  bl       0x81a73284
0x817712B4  cmplwi   cr6, r30, 0x31
0x817712B8  ble      cr6, 0x817713e4
0x817712BC  lha      r9, 0x90(r1)
0x817712C0  cmpwi    cr6, r9, 0x2710
0x817712C4  blt      cr6, 0x817712cc
0x817712C8  li       r9, 0x270f
0x817712CC  lha      r11, 0x92(r1)
0x817712D0  lis      r8, -0x7ea0
0x817712D4  lha      r5, 0x9a(r1)
0x817712D8  slwi     r10, r11, 2
0x817712DC  lha      r29, 0x98(r1)
0x817712E0  addi     r11, r8, 0x4bc
0x817712E4  mr       r8, r5
0x817712E8  stw      r29, 0x54(r1)
0x817712EC  lha      r6, 0x9e(r1)
0x817712F0  lis      r7, -0x7ea0
0x817712F4  stw      r8, 0x5c(r1)
0x817712F8  slwi     r4, r6, 2
0x817712FC  add      r11, r10, r11
0x81771300  lha      r18, 0x96(r1)
0x81771304  addi     r6, r7, 0x4a0
0x81771308  lha      r17, 0x94(r1)
0x8177130C  lis      r10, -0x7ea0
0x81771310  lwz      r3, 0xac(r31)
0x81771314  add      r6, r4, r6
0x81771318  addi     r5, r10, 0x974
0x8177131C  mr       r7, r29
0x81771320  mr       r10, r18
0x81771324  addi     r8, r11, -4
0x81771328  mr       r7, r17
0x8177132C  li       r4, 0x31
0x81771330  bl       0x81a722e4
0x81771334  lwz      r11, 0xac(r31)
0x81771338  addi     r27, r27, 0x31
0x8177133C  addi     r10, r11, 0x31
0x81771340  addi     r30, r30, -0x31
0x81771344  stw      r10, 0xac(r31)
0x81771348  stw      r11, 0x4cc(r31)
0x8177134C  ld       r11, 0xd0(r1)
0x81771350  cmpdi    cr6, r11, 0
0x81771354  ble      cr6, 0x81771364
0x81771358  lwz      r11, 0xec(r31)
0x8177135C  ori      r11, r11, 0x400
0x81771360  stw      r11, 0xec(r31)
0x81771364  cmplwi   cr6, r26, 0
0x81771368  beq      cr6, 0x817713c0
0x8177136C  cmpwi    cr6, r28, -1
0x81771370  bne      cr6, 0x81771394
0x81771374  mr       r11, r26
0x81771378  lbz      r10, 0(r11)
0x8177137C  addi     r11, r11, 1
0x81771380  cmplwi   cr6, r10, 0
0x81771384  bne      cr6, 0x81771378
0x81771388  subf     r11, r26, r11
0x8177138C  addi     r11, r11, -1
0x81771390  slwi     r28, r11, 0
0x81771394  cmplw    cr6, r28, r30
0x81771398  bgt      cr6, 0x817713e4
0x8177139C  mr       r5, r28
0x817713A0  lwz      r3, 0xac(r31)
0x817713A4  mr       r4, r26
0x817713A8  bl       0x8172d590
0x817713AC  lwz      r11, 0xac(r31)
0x817713B0  add      r27, r27, r28
0x817713B4  add      r11, r11, r28
0x817713B8  subf     r30, r28, r30
0x817713BC  stw      r11, 0xac(r31)
0x817713C0  mr       r3, r31
0x817713C4  bl       0x8176f690
0x817713C8  cmpwi    r3, 0
0x817713CC  bne      0x81771430
0x817713D0  cmplwi   cr6, r23, 0
0x817713D4  bne      cr6, 0x81771430
0x817713D8  li       r28, 2
0x817713DC  cmplwi   cr6, r30, 2
0x817713E0  bge      cr6, 0x81771414
0x817713E4  li       r30, 8
0x817713E8  b        0x817716e8
0x817713EC  li       r4, 1
0x817713F0  lwz      r3, 0(r29)
0x817713F4  bl       0x816d61a0
0x817713F8  stw      r25, 0(r29)
0x817713FC  b        0x81771364
0x81771400  lwz      r11, 0xec(r31)
0x81771404  rlwinm.  r11, r11, 0, 0x12, 0x12
0x81771408  beq      0x81771364
0x8177140C  li       r30, 2
0x81771410  b        0x817716e8
0x81771414  lis      r11, -0x7ea0
0x81771418  lwz      r10, 0xac(r31)
0x8177141C  lhz      r11, 0x708(r11)
0x81771420  sth      r11, 0(r10)
0x81771424  lwz      r11, 0xac(r31)
0x81771428  addi     r11, r11, 2
0x8177142C  b        0x817714c0
0x81771430  lis      r11, -0x7ea0
0x81771434  mr       r5, r23
0x81771438  addi     r4, r11, 0x970
0x8177143C  addi     r3, r1, 0x80
0x81771440  bl       0x81a723e4
0x81771444  addi     r11, r1, 0x80
0x81771448  mr       r10, r11
0x8177144C  lbz      r9, 0(r11)
0x81771450  addi     r11, r11, 1
0x81771454  cmplwi   cr6, r9, 0
0x81771458  bne      cr6, 0x8177144c
0x8177145C  subf     r11, r10, r11
0x81771460  addi     r11, r11, -1
0x81771464  slwi     r29, r11, 0
0x81771468  addi     r28, r29, 0x14
0x8177146C  cmplw    cr6, r30, r28
0x81771470  blt      cr6, 0x817713e4
0x81771474  lis      r11, -0x7ea0
0x81771478  lwz      r3, 0xac(r31)
0x8177147C  li       r5, 0x10
0x81771480  addi     r4, r11, 0x95c
0x81771484  bl       0x8172d590
0x81771488  lwz      r11, 0xac(r31)
0x8177148C  mr       r5, r29
0x81771490  addi     r3, r11, 0x10
0x81771494  addi     r4, r1, 0x80
0x81771498  stw      r3, 0xac(r31)
0x8177149C  bl       0x8172d590
0x817714A0  lwz      r11, 0xac(r31)
0x817714A4  lis      r10, -0x7ea0
0x817714A8  add      r11, r11, r29
0x817714AC  stw      r11, 0xac(r31)
0x817714B0  lwz      r10, 0x954(r10)
0x817714B4  stw      r10, 0(r11)
0x817714B8  lwz      r11, 0xac(r31)
0x817714BC  addi     r11, r11, 4
0x817714C0  stw      r11, 0xac(r31)
0x817714C4  slwi     r11, r11, 0
0x817714C8  lwz      r10, 0xfc(r31)
0x817714CC  add      r30, r28, r27
0x817714D0  stw      r19, 0xcc(r31)
0x817714D4  stw      r20, 0xd0(r31)
0x817714D8  cmplw    cr6, r10, r30
0x817714DC  stw      r23, 0xb0(r31)
0x817714E0  stw      r21, 0xdc(r31)
0x817714E4  stw      r11, 0xd4(r31)
0x817714E8  blt      cr6, 0x817715b0
0x817714EC  cmplwi   cr6, r23, 0
0x817714F0  bne      cr6, 0x817715b0
0x817714F4  lis      r11, -0x7ea1
0x817714F8  lwz      r3, 0x4a8(r31)
0x817714FC  li       r5, 4
0x81771500  addi     r4, r11, 0x3d98
0x81771504  bl       0x8172e188
0x81771508  cmpwi    r3, 0
0x8177150C  beq      0x8177152c
0x81771510  lis      r11, -0x7ea1
0x81771514  lwz      r3, 0x4a8(r31)
0x81771518  li       r5, 3
0x8177151C  addi     r4, r11, 0x77c4
0x81771520  bl       0x8172e188
0x81771524  cmpwi    r3, 0
0x81771528  bne      0x817715b0
0x8177152C  li       r10, 0
0x81771530  lwz      r4, 0x4a8(r31)
0x81771534  addi     r9, r1, 0x68
0x81771538  stw      r25, 0x54(r1)
0x8177153C  addi     r8, r1, 0x6c
0x81771540  stw      r25, 0x60(r1)
0x81771544  addi     r7, r1, 0x70
0x81771548  li       r6, 0
0x8177154C  mr       r5, r30
0x81771550  mr       r3, r22
0x81771554  bl       0x8176d700
0x81771558  cmplwi   r3, 0
0x8177155C  bne      0x817715a8
0x81771560  addi     r7, r1, 0x60
0x81771564  addi     r6, r1, 0x64
0x81771568  lis      r5, 0x800
0x8177156C  li       r4, 0x23
0x81771570  mr       r3, r22
0x81771574  bl       0x8176c368
0x81771578  cmplwi   r3, 0
0x8177157C  bne      0x817715a8
0x81771580  lis      r11, -0x7ea0
0x81771584  lwz      r3, 0x64(r1)
0x81771588  li       r5, 8
0x8177158C  addi     r4, r11, 0x948
0x81771590  bl       0x8172e188
0x81771594  addic    r10, r3, -1
0x81771598  lwz      r11, 0xec(r31)
0x8177159C  subfe    r10, r10, r3
0x817715A0  rlwimi   r11, r10, 7, 0x18, 0x18
0x817715A4  stw      r11, 0xec(r31)
0x817715A8  mr       r3, r22
0x817715AC  bl       0x8176c1a8
0x817715B0  lwz      r11, 0xec(r31)
0x817715B4  rlwinm.  r11, r11, 0, 0x13, 0x13
0x817715B8  beq      0x8177167c
0x817715BC  mr       r3, r24
0x817715C0  bl       0x81774758
0x817715C4  mr       r30, r3
0x817715C8  cmplwi   cr6, r3, 0x2734
0x817715CC  bne      cr6, 0x817715e4
0x817715D0  li       r5, 1
0x817715D4  li       r4, -1
0x817715D8  addi     r3, r31, 0x20
0x817715DC  bl       0x8185fb20
0x817715E0  b        0x81771674
0x817715E4  lwz      r11, 0xec(r31)
0x817715E8  cmplwi   cr6, r30, 0
0x817715EC  addi     r3, r31, 8
0x817715F0  beq      cr6, 0x8177163c
0x817715F4  rlwinm   r11, r11, 0, 0x14, 0x12
0x817715F8  stw      r30, 0x7c(r1)
0x817715FC  li       r10, 5
0x81771600  stw      r11, 0xec(r31)
0x81771604  stw      r10, 0x78(r1)
0x81771608  lwz      r11, 0xc(r31)
0x8177160C  cmplwi   cr6, r11, 0
0x81771610  beq      cr6, 0x817716e8
0x81771614  lwz      r10, 8(r3)
0x81771618  rlwinm.  r10, r10, 0, 0xa, 0xa
0x8177161C  beq      0x817716e8
0x81771620  li       r7, 8
0x81771624  lwz      r4, 0xdc(r31)
0x81771628  addi     r6, r1, 0x78
0x8177162C  mtctr    r11
0x81771630  lis      r5, 0x20
0x81771634  bctrl    
0x81771638  b        0x817716e8
0x8177163C  oris     r11, r11, 0x4000
0x81771640  stw      r11, 0xec(r31)
0x81771644  lwz      r11, 0xc(r31)
0x81771648  cmplwi   cr6, r11, 0
0x8177164C  beq      cr6, 0x81771674
0x81771650  lwz      r10, 8(r3)
0x81771654  rlwinm.  r10, r10, 0, 9, 9
0x81771658  beq      0x81771674
0x8177165C  li       r7, 0
0x81771660  lwz      r4, 0xdc(r31)
0x81771664  li       r6, 0
0x81771668  mtctr    r11
0x8177166C  lis      r5, 0x40
0x81771670  bctrl    
0x81771674  mr       r30, r25
0x81771678  b        0x817716e8
0x8177167C  lwz      r11, 0x38(r24)
0x81771680  rlwinm.  r10, r11, 0, 9, 9
0x81771684  beq      0x81771690
0x81771688  rlwinm   r11, r11, 9, 0x1f, 0x1f
0x8177168C  b        0x81771694
0x81771690  rlwinm   r11, r11, 5, 0x1f, 0x1f
0x81771694  cmpwi    cr6, r11, 0
0x81771698  mr       r3, r24
0x8177169C  bne      cr6, 0x817716c0
0x817716A0  bl       0x817732a8
0x817716A4  or.      r30, r3, r3
0x817716A8  bne      0x817716e8
0x817716AC  li       r5, 1
0x817716B0  li       r4, -1
0x817716B4  addi     r3, r31, 0x20
0x817716B8  bl       0x8185fb20
0x817716BC  b        0x817716e8
0x817716C0  lwz      r11, 0xb0(r31)
0x817716C4  addi     r8, r31, 0x48
0x817716C8  mr       r7, r20
0x817716CC  lwz      r4, 0x4a8(r31)
0x817716D0  subf     r11, r20, r11
0x817716D4  mr       r6, r19
0x817716D8  stw      r11, 0xb0(r31)
0x817716DC  mr       r5, r30
0x817716E0  bl       0x81774ef0
0x817716E4  mr       r30, r3
0x817716E8  mr       r3, r30
0x817716EC  addi     r1, r1, 0x160
0x817716F0  b        0x8172d3ec
~~~

## XHTTP request URL/path preparation helper (0x81774380)
- PDATA function: 0x81774380

~~~asm
0x81774380  mflr     r12
0x81774384  bl       0x8172d3c8
0x81774388  stwu     r1, -0x80(r1)
0x8177438C  lis      r11, -0x7e54
0x81774390  slwi     r10, r3, 2
0x81774394  addi     r11, r11, 0x7c38
0x81774398  mr       r29, r4
0x8177439C  add      r11, r10, r11
0x817743A0  mr       r30, r3
0x817743A4  mr       r28, r5
0x817743A8  mr       r4, r3
0x817743AC  li       r5, 0x6c0
0x817743B0  lwz      r11, -4(r11)
0x817743B4  addi     r3, r11, 8
0x817743B8  bl       0x8176db88
0x817743BC  or.      r31, r3, r3
0x817743C0  beq      0x817743e8
0x817743C4  mr       r6, r28
0x817743C8  mr       r5, r29
0x817743CC  mr       r4, r30
0x817743D0  mr       r3, r31
0x817743D4  bl       0x817731a0
0x817743D8  li       r5, 0x100
0x817743DC  addi     r4, r31, 0x3e0
0x817743E0  addi     r3, r31, 0x40
0x817743E4  bl       0x8176c198
0x817743E8  mr       r3, r31
0x817743EC  addi     r1, r1, 0x80
0x817743F0  b        0x8172d418
~~~

## XHTTP request submission state helper (0x81774470)
- PDATA function: 0x81774470

~~~asm
0x81774470  mflr     r12
0x81774474  bl       0x8172d3bc
0x81774478  stwu     r1, -0xa0(r1)
0x8177447C  mr       r30, r4
0x81774480  mr       r25, r5
0x81774484  mr       r27, r6
0x81774488  li       r6, 6
0x8177448C  li       r5, 1
0x81774490  li       r4, 2
0x81774494  mr       r31, r3
0x81774498  lwz      r3, 0x10(r3)
0x8177449C  mr       r26, r7
0x817744A0  bl       0x81741ad8
0x817744A4  cmpwi    cr6, r3, -1
0x817744A8  stw      r3, 0x20(r31)
0x817744AC  beq      cr6, 0x8177460c
0x817744B0  lwz      r11, 0x10(r31)
0x817744B4  lis      r10, 0
0x817744B8  li       r28, 1
0x817744BC  ori      r29, r10, 0xffff
0x817744C0  cmpwi    cr6, r11, 1
0x817744C4  bne      cr6, 0x81774548
0x817744C8  lwz      r11, 0x38(r31)
0x817744CC  rlwinm.  r11, r11, 0, 0x11, 0x11
0x817744D0  beq      0x81774548
0x817744D4  stw      r28, 0x50(r1)
0x817744D8  bl       0x81810058
0x817744DC  cmpwi    r3, 0
0x817744E0  bne      0x817744f0
0x817744E4  lis      r30, -0x7feb
0x817744E8  ori      r30, r30, 0x8407
0x817744EC  b        0x81774614
0x817744F0  li       r8, 4
0x817744F4  lwz      r4, 0x20(r31)
0x817744F8  addi     r7, r1, 0x50
0x817744FC  lwz      r3, 0x10(r31)
0x81774500  li       r6, 0x5802
0x81774504  mr       r5, r29
0x81774508  bl       0x81741b48
0x8177450C  cmpwi    r3, 0
0x81774510  bne      0x8177460c
0x81774514  li       r8, 4
0x81774518  lwz      r4, 0x20(r31)
0x8177451C  addi     r7, r1, 0x50
0x81774520  lwz      r3, 0x10(r31)
0x81774524  li       r6, 0x5803
0x81774528  mr       r5, r29
0x8177452C  bl       0x81741b48
0x81774530  cmpwi    r3, 0
0x81774534  bne      0x8177460c
0x81774538  lwz      r11, 0x38(r31)
0x8177453C  oris     r11, r11, 0x4000
0x81774540  ori      r11, r11, 0x8000
0x81774544  stw      r11, 0x38(r31)
0x81774548  stw      r28, 0x54(r1)
0x8177454C  lis      r5, -0x7ffc
0x81774550  addi     r6, r1, 0x54
0x81774554  lwz      r4, 0x20(r31)
0x81774558  ori      r5, r5, 0x667e
0x8177455C  lwz      r3, 0x10(r31)
0x81774560  bl       0x81741b28
0x81774564  cmpwi    r3, 0
0x81774568  bne      0x8177460c
0x8177456C  cmpwi    cr6, r27, 0
0x81774570  beq      cr6, 0x817745d0
0x81774574  lwz      r11, 0x38(r31)
0x81774578  lwz      r10, 0x10(r31)
0x8177457C  oris     r11, r11, 0x8000
0x81774580  cmpwi    cr6, r10, 1
0x81774584  stw      r11, 0x38(r31)
0x81774588  bne      cr6, 0x8177459c
0x8177458C  li       r3, 6
0x81774590  bl       0x81a72254
0x81774594  cmplwi   r3, 0
0x81774598  beq      0x817745d0
0x8177459C  stw      r28, 0x58(r1)
0x817745A0  li       r8, 4
0x817745A4  addi     r7, r1, 0x58
0x817745A8  lwz      r4, 0x20(r31)
0x817745AC  li       r6, 0x5801
0x817745B0  lwz      r3, 0x10(r31)
0x817745B4  mr       r5, r29
0x817745B8  bl       0x81741b48
0x817745BC  cmpwi    r3, 0
0x817745C0  bne      0x8177460c
0x817745C4  lwz      r11, 0x38(r31)
0x817745C8  oris     r11, r11, 0x4000
0x817745CC  stw      r11, 0x38(r31)
0x817745D0  cmpwi    cr6, r26, 0
0x817745D4  beq      cr6, 0x81774620
0x817745D8  lwz      r11, 0x38(r31)
0x817745DC  li       r8, 4
0x817745E0  stw      r28, 0x5c(r1)
0x817745E4  addi     r7, r1, 0x5c
0x817745E8  oris     r11, r11, 0x20
0x817745EC  lwz      r4, 0x20(r31)
0x817745F0  li       r6, 0x5805
0x817745F4  lwz      r3, 0x10(r31)
0x817745F8  stw      r11, 0x38(r31)
0x817745FC  li       r5, 6
0x81774600  bl       0x81741b48
0x81774604  cmpwi    r3, 0
0x81774608  beq      0x81774620
0x8177460C  bl       0x817428d8
0x81774610  mr       r30, r3
0x81774614  mr       r3, r31
0x81774618  bl       0x817740d8
0x8177461C  b        0x817746a4
0x81774620  cmplwi   cr6, r30, 0
0x81774624  beq      cr6, 0x8177465c
0x81774628  lwz      r9, 4(r30)
0x8177462C  addi     r11, r30, 0x20
0x81774630  addi     r10, r31, 0x18
0x81774634  stw      r9, 4(r31)
0x81774638  lwz      r9, 8(r30)
0x8177463C  stw      r9, 8(r31)
0x81774640  stw      r11, 0x18(r31)
0x81774644  lwz      r11, 0x24(r30)
0x81774648  stw      r11, 0x1c(r31)
0x8177464C  lwz      r11, 0x24(r30)
0x81774650  stw      r10, 0(r11)
0x81774654  stw      r10, 0x24(r30)
0x81774658  stw      r30, 0x14(r31)
0x8177465C  sth      r25, 0x3c(r31)
0x81774660  addi     r4, r31, 0x50c
0x81774664  lwz      r3, 0x14(r31)
0x81774668  bl       0x8176dfb0
0x8177466C  cmpwi    r3, 0
0x81774670  beq      0x81774690
0x81774674  lwz      r11, 0x14(r31)
0x81774678  lwz      r10, 0x38(r31)
0x8177467C  oris     r10, r10, 1
0x81774680  lwz      r11, 0x2c(r11)
0x81774684  stw      r10, 0x38(r31)
0x81774688  sth      r11, 0x26(r31)
0x8177468C  b        0x817746a0
0x81774690  lwz      r11, 0x38(r31)
0x81774694  sth      r25, 0x26(r31)
0x81774698  rlwinm   r11, r11, 0, 0x10, 0xe
0x8177469C  stw      r11, 0x38(r31)
0x817746A0  li       r30, 0
0x817746A4  mr       r3, r30
0x817746A8  addi     r1, r1, 0xa0
0x817746AC  b        0x8172d40c
~~~

## XHTTP response buffered data allocation helper (0x81741BB8)
- PDATA function: not in PDATA

~~~asm
0x81741BB8  lis      r11, -0x7e54
0x81741BBC  mr       r7, r6
0x81741BC0  mr       r6, r5
0x81741BC4  mr       r5, r4
0x81741BC8  mr       r4, r3
0x81741BCC  lwz      r3, 0x7c04(r11)
0x81741BD0  b        0x817436f8
~~~

## XHTTP response stream buffer setup helper (0x8185FB20)
- PDATA function: 0x8185FB20

~~~asm
0x8185FB20  mflr     r12
0x8185FB24  bl       0x8172d3cc
0x8185FB28  stwu     r1, -0x70(r1)
0x8185FB2C  lwz      r11, 0(r3)
0x8185FB30  mr       r30, r3
0x8185FB34  mr       r29, r5
0x8185FB38  cmpwi    cr6, r4, -1
0x8185FB3C  lwz      r31, 4(r11)
0x8185FB40  bne      cr6, 0x8185fb50
0x8185FB44  mr       r3, r31
0x8185FB48  bl       0x8185f840
0x8185FB4C  mr       r4, r3
0x8185FB50  lwz      r11, 4(r31)
0x8185FB54  slwi     r10, r4, 2
0x8185FB58  lwzx     r31, r11, r10
0x8185FB5C  stw      r31, 0xc(r30)
0x8185FB60  bl       0x8171ca98
0x8185FB64  add      r11, r3, r29
0x8185FB68  addi     r29, r31, 0x10
0x8185FB6C  stw      r11, 0x24(r30)
0x8185FB70  mr       r3, r29
0x8185FB74  bl       0x81a72384
0x8185FB78  lwz      r11, 0(r31)
0x8185FB7C  cmplw    cr6, r11, r31
0x8185FB80  beq      cr6, 0x8185fbb0
0x8185FB84  cmplwi   r11, 0
0x8185FB88  beq      0x8185fbb0
0x8185FB8C  lwz      r10, 0x24(r30)
0x8185FB90  lwz      r9, 0x20(r11)
0x8185FB94  subf.    r9, r10, r9
0x8185FB98  bgt      0x8185fbdc
0x8185FB9C  lwz      r11, 0(r11)
0x8185FBA0  cmplw    cr6, r11, r31
0x8185FBA4  beq      cr6, 0x8185fbb0
0x8185FBA8  cmplwi   r11, 0
0x8185FBAC  bne      0x8185fb90
0x8185FBB0  stw      r31, 4(r30)
0x8185FBB4  addi     r11, r30, 4
0x8185FBB8  lwz      r10, 4(r31)
0x8185FBBC  stw      r10, 8(r30)
0x8185FBC0  lwz      r10, 4(r31)
0x8185FBC4  stw      r11, 0(r10)
0x8185FBC8  stw      r11, 4(r31)
0x8185FBCC  mr       r3, r29
0x8185FBD0  bl       0x81a72394
0x8185FBD4  addi     r1, r1, 0x70
0x8185FBD8  b        0x8172d41c
0x8185FBDC  stw      r11, 4(r30)
0x8185FBE0  addi     r10, r30, 4
0x8185FBE4  lwz      r9, 4(r11)
0x8185FBE8  stw      r9, 8(r30)
0x8185FBEC  lwz      r9, 4(r11)
0x8185FBF0  stw      r10, 0(r9)
0x8185FBF4  stw      r10, 4(r11)
0x8185FBF8  b        0x8185fbcc
~~~

## XHTTP response stream buffer cleanup helper (0x8185FC00)
- PDATA function: 0x8185FC00

~~~asm
0x8185FC00  mflr     r12
0x8185FC04  bl       0x8172d3cc
0x8185FC08  stwu     r1, -0x70(r1)
0x8185FC0C  lwz      r11, 0xc(r3)
0x8185FC10  mr       r31, r3
0x8185FC14  cmplwi   cr6, r11, 0
0x8185FC18  beq      cr6, 0x8185fc74
0x8185FC1C  addi     r29, r11, 0x10
0x8185FC20  mr       r3, r29
0x8185FC24  bl       0x81a72384
0x8185FC28  lwz      r10, 4(r31)
0x8185FC2C  addi     r11, r31, 4
0x8185FC30  cmplw    cr6, r10, r11
0x8185FC34  beq      cr6, 0x8185fc60
0x8185FC38  lwz      r9, 4(r11)
0x8185FC3C  li       r30, 0
0x8185FC40  stw      r9, 4(r10)
0x8185FC44  lwz      r10, 4(r11)
0x8185FC48  lwz      r9, 0(r11)
0x8185FC4C  stw      r9, 0(r10)
0x8185FC50  stw      r11, 0(r11)
0x8185FC54  stw      r11, 4(r11)
0x8185FC58  stw      r30, 0xc(r31)
0x8185FC5C  b        0x8185fc68
0x8185FC60  lis      r30, -0x8000
0x8185FC64  ori      r30, r30, 0x4005
0x8185FC68  mr       r3, r29
0x8185FC6C  bl       0x81a72394
0x8185FC70  b        0x8185fc7c
0x8185FC74  lis      r30, -0x8000
0x8185FC78  ori      r30, r30, 0x4005
0x8185FC7C  mr       r3, r30
0x8185FC80  addi     r1, r1, 0x70
0x8185FC84  b        0x8172d41c
~~~

## XHTTP response receive initialization helper (0x81770CC8)
- PDATA function: 0x81770CC8

~~~asm
0x81770CC8  mflr     r12
0x81770CCC  bl       0x8172d3c0
0x81770CD0  stwu     r1, -0xb0(r1)
0x81770CD4  li       r26, 0
0x81770CD8  mr       r31, r3
0x81770CDC  stw      r26, 0x60(r1)
0x81770CE0  mr       r27, r26
0x81770CE4  bl       0x81770c68
0x81770CE8  lwz      r4, 0x18(r31)
0x81770CEC  lis      r11, -0x7e54
0x81770CF0  slwi     r10, r4, 2
0x81770CF4  addi     r11, r11, 0x7c38
0x81770CF8  add      r11, r10, r11
0x81770CFC  lwz      r29, 0x4c8(r31)
0x81770D00  lwz      r11, -4(r11)
0x81770D04  mr       r5, r29
0x81770D08  addi     r3, r11, 8
0x81770D0C  bl       0x8176db88
0x81770D10  or.      r30, r3, r3
0x81770D14  bne      0x81770d20
0x81770D18  li       r30, 8
0x81770D1C  b        0x81770e50
0x81770D20  stw      r30, 0x4ac(r31)
0x81770D24  mr       r4, r30
0x81770D28  stw      r29, 0x4b0(r31)
0x81770D2C  lwz      r3, 0x4bc(r31)
0x81770D30  bl       0x816d5ea8
0x81770D34  cmplwi   r3, 0
0x81770D38  bne      0x81770db8
0x81770D3C  addi     r28, r31, 0xf0
0x81770D40  mr       r3, r28
0x81770D44  bl       0x8176c1a8
0x81770D48  lwz      r11, 0xec(r31)
0x81770D4C  li       r10, 0
0x81770D50  rlwinm   r11, r11, 0x1a, 0x1f, 0x1f
0x81770D54  addi     r9, r1, 0x64
0x81770D58  addi     r8, r1, 0x6c
0x81770D5C  stw      r11, 0x54(r1)
0x81770D60  addi     r7, r1, 0x60
0x81770D64  li       r6, 2
0x81770D68  mr       r5, r29
0x81770D6C  mr       r4, r30
0x81770D70  mr       r3, r28
0x81770D74  bl       0x8176d700
0x81770D78  cmplwi   r3, 0
0x81770D7C  bne      0x81770e48
0x81770D80  lwz      r11, 0x60(r1)
0x81770D84  cmpwi    cr6, r11, 0
0x81770D88  beq      cr6, 0x81770e48
0x81770D8C  lwz      r11, 0x64(r1)
0x81770D90  cmplwi   cr6, r11, 0
0x81770D94  bne      cr6, 0x81770e48
0x81770D98  lwz      r11, 0(r28)
0x81770D9C  cmplwi   cr6, r11, 0xc8
0x81770DA0  bne      cr6, 0x81770e48
0x81770DA4  mr       r4, r30
0x81770DA8  lwz      r3, 0x4bc(r31)
0x81770DAC  bl       0x816d5ea8
0x81770DB0  cmplwi   r3, 0
0x81770DB4  beq      0x81770dc0
0x81770DB8  li       r30, 2
0x81770DBC  b        0x81770e50
0x81770DC0  li       r11, 8
0x81770DC4  addi     r30, r31, 0x498
0x81770DC8  stw      r11, 0x68(r1)
0x81770DCC  addi     r7, r1, 0x68
0x81770DD0  mr       r6, r30
0x81770DD4  lis      r5, 0x2000
0x81770DD8  li       r4, 9
0x81770DDC  mr       r3, r28
0x81770DE0  bl       0x8176c368
0x81770DE4  cmplwi   r3, 0
0x81770DE8  bne      0x81770e44
0x81770DEC  ld       r11, 0(r30)
0x81770DF0  ld       r10, 0x4c0(r31)
0x81770DF4  cmpld    cr6, r11, r10
0x81770DF8  bne      cr6, 0x81770e44
0x81770DFC  lwz      r11, 0xec(r31)
0x81770E00  addi     r3, r31, 8
0x81770E04  oris     r11, r11, 0x2000
0x81770E08  stw      r11, 0xec(r31)
0x81770E0C  lwz      r11, 0xc(r31)
0x81770E10  cmplwi   cr6, r11, 0
0x81770E14  beq      cr6, 0x81770e3c
0x81770E18  lwz      r10, 8(r3)
0x81770E1C  rlwinm.  r10, r10, 0, 0xe, 0xe
0x81770E20  beq      0x81770e3c
0x81770E24  li       r7, 0
0x81770E28  lwz      r4, 0xdc(r31)
0x81770E2C  li       r6, 0
0x81770E30  mtctr    r11
0x81770E34  lis      r5, 2
0x81770E38  bctrl    
0x81770E3C  mr       r30, r26
0x81770E40  b        0x81770e60
0x81770E44  std      r26, 0(r30)
0x81770E48  li       r27, 1
0x81770E4C  li       r30, 0x1f
0x81770E50  clrlwi   r4, r27, 0x18
0x81770E54  lwz      r3, 0x4bc(r31)
0x81770E58  bl       0x816d61a0
0x81770E5C  stw      r26, 0x4bc(r31)
0x81770E60  mr       r3, r30
0x81770E64  addi     r1, r1, 0xb0
0x81770E68  b        0x8172d410
~~~

## XHTTP response receive state helper (0x81770C68)
- PDATA function: 0x81770C68

~~~asm
0x81770C68  mflr     r12
0x81770C6C  stw      r12, -8(r1)
0x81770C70  std      r31, -0x10(r1)
0x81770C74  stwu     r1, -0x60(r1)
0x81770C78  lwz      r5, 0x4ac(r3)
0x81770C7C  mr       r31, r3
0x81770C80  cmplwi   cr6, r5, 0
0x81770C84  beq      cr6, 0x81770ca8
0x81770C88  lwz      r4, 0x18(r3)
0x81770C8C  lis      r11, -0x7e54
0x81770C90  addi     r11, r11, 0x7c38
0x81770C94  slwi     r10, r4, 2
0x81770C98  add      r11, r10, r11
0x81770C9C  lwz      r11, -4(r11)
0x81770CA0  addi     r3, r11, 8
0x81770CA4  bl       0x8176d930
0x81770CA8  li       r11, 0
0x81770CAC  stw      r11, 0x4ac(r31)
0x81770CB0  stw      r11, 0x4b0(r31)
0x81770CB4  addi     r1, r1, 0x60
0x81770CB8  lwz      r12, -8(r1)
0x81770CBC  mtlr     r12
0x81770CC0  ld       r31, -0x10(r1)
0x81770CC4  blr      
~~~

## XHTTP stream buffer data operation (0x817740D8)
- PDATA function: 0x817740D8

~~~asm
0x817740D8  mflr     r12
0x817740DC  bl       0x8172d3cc
0x817740E0  stwu     r1, -0x70(r1)
0x817740E4  lwz      r4, 0x20(r3)
0x817740E8  mr       r31, r3
0x817740EC  cmpwi    cr6, r4, -1
0x817740F0  beq      cr6, 0x8177413c
0x817740F4  lwz      r11, 0x38(r3)
0x817740F8  rlwinm   r11, r11, 0, 4, 2
0x817740FC  rlwinm.  r10, r11, 0, 4, 4
0x81774100  stw      r11, 0x38(r3)
0x81774104  beq      0x81774128
0x81774108  li       r5, 0
0x8177410C  lwz      r3, 0x10(r3)
0x81774110  bl       0x81741b10
0x81774114  lis      r12, -0xa83
0x81774118  lwz      r11, 0x38(r31)
0x8177411C  ori      r12, r12, 0xffff
0x81774120  and      r11, r11, r12
0x81774124  stw      r11, 0x38(r31)
0x81774128  lwz      r4, 0x20(r31)
0x8177412C  lwz      r3, 0x10(r31)
0x81774130  bl       0x81741af8
0x81774134  li       r11, -1
0x81774138  stw      r11, 0x20(r31)
0x8177413C  lwz      r11, 0x67c(r31)
0x81774140  addi     r3, r31, 0x67c
0x81774144  cmplwi   cr6, r11, 0x3e5
0x81774148  bne      cr6, 0x81774154
0x8177414C  li       r4, 1
0x81774150  bl       0x816a26f8
0x81774154  lwz      r11, 0x614(r31)
0x81774158  addi     r30, r31, 0x610
0x8177415C  lwz      r10, 0x610(r31)
0x81774160  li       r29, 0
0x81774164  or.      r11, r11, r10
0x81774168  beq      0x81774178
0x8177416C  mr       r3, r30
0x81774170  bl       0x81962910
0x81774174  std      r29, 0(r30)
0x81774178  lwz      r5, 0x648(r31)
0x8177417C  lis      r11, -0x7e54
0x81774180  addi     r30, r11, 0x7c38
0x81774184  cmplwi   cr6, r5, 0
0x81774188  beq      cr6, 0x817741a8
0x8177418C  lwz      r4, 0x10(r31)
0x81774190  slwi     r11, r4, 2
0x81774194  add      r11, r11, r30
0x81774198  lwz      r11, -4(r11)
0x8177419C  addi     r3, r11, 8
0x817741A0  bl       0x8176d930
0x817741A4  stw      r29, 0x648(r31)
0x817741A8  lwz      r3, 0x670(r31)
0x817741AC  cmplwi   cr6, r3, 0
0x817741B0  beq      cr6, 0x817741bc
0x817741B4  bl       0x81964210
0x817741B8  stw      r29, 0x670(r31)
0x817741BC  lwz      r5, 0x698(r31)
0x817741C0  cmplwi   cr6, r5, 0
0x817741C4  beq      cr6, 0x817741e4
0x817741C8  lwz      r4, 0x10(r31)
0x817741CC  slwi     r11, r4, 2
0x817741D0  add      r11, r11, r30
0x817741D4  lwz      r11, -4(r11)
0x817741D8  addi     r3, r11, 8
0x817741DC  bl       0x8176d930
0x817741E0  stw      r29, 0x698(r31)
0x817741E4  lwz      r5, 0x6a8(r31)
0x817741E8  cmplwi   cr6, r5, 0
0x817741EC  beq      cr6, 0x8177420c
0x817741F0  lwz      r4, 0x10(r31)
0x817741F4  slwi     r11, r4, 2
0x817741F8  add      r11, r11, r30
0x817741FC  lwz      r11, -4(r11)
0x81774200  addi     r3, r11, 8
0x81774204  bl       0x8176d930
0x81774208  stw      r29, 0x6a8(r31)
0x8177420C  addi     r1, r1, 0x70
0x81774210  b        0x8172d41c
~~~

## XHTTP stream buffer read operation (0x8185FD00)
- PDATA function: 0x8185FD00

~~~asm
0x8185FD00  mflr     r12
0x8185FD04  bl       0x8172d3cc
0x8185FD08  stwu     r1, -0x70(r1)
0x8185FD0C  lwz      r11, 0(r3)
0x8185FD10  mr       r30, r3
0x8185FD14  cmpwi    cr6, r4, -1
0x8185FD18  lwz      r31, 4(r11)
0x8185FD1C  bne      cr6, 0x8185fd2c
0x8185FD20  mr       r3, r31
0x8185FD24  bl       0x8185f840
0x8185FD28  mr       r4, r3
0x8185FD2C  lwz      r11, 4(r31)
0x8185FD30  slwi     r10, r4, 2
0x8185FD34  lwzx     r31, r11, r10
0x8185FD38  addi     r29, r31, 0x10
0x8185FD3C  mr       r3, r29
0x8185FD40  bl       0x81a72384
0x8185FD44  addi     r10, r31, 8
0x8185FD48  addi     r11, r30, 4
0x8185FD4C  stw      r10, 4(r30)
0x8185FD50  mr       r3, r29
0x8185FD54  lwz      r10, 0xc(r31)
0x8185FD58  stw      r10, 8(r30)
0x8185FD5C  lwz      r10, 0xc(r31)
0x8185FD60  stw      r11, 0(r10)
0x8185FD64  stw      r11, 0xc(r31)
0x8185FD68  bl       0x81a72394
0x8185FD6C  addi     r1, r1, 0x70
0x8185FD70  b        0x8172d41c
~~~

## XHTTP stream allocation helper (0x81741CD8)
- PDATA function: 0x81741CD8

~~~asm
0x81741CD8  mflr     r12
0x81741CDC  stw      r12, -8(r1)
0x81741CE0  std      r31, -0x10(r1)
0x81741CE4  stwu     r1, -0x70(r1)
0x81741CE8  lis      r31, -0x7e54
0x81741CEC  mr       r11, r10
0x81741CF0  mr       r10, r9
0x81741CF4  mr       r9, r8
0x81741CF8  stw      r11, 0x54(r1)
0x81741CFC  mr       r8, r7
0x81741D00  mr       r7, r6
0x81741D04  lwz      r11, 0x7c04(r31)
0x81741D08  mr       r6, r5
0x81741D0C  mr       r5, r4
0x81741D10  mr       r4, r3
0x81741D14  mr       r3, r11
0x81741D18  bl       0x81746528
0x81741D1C  addi     r1, r1, 0x70
0x81741D20  lwz      r12, -8(r1)
0x81741D24  mtlr     r12
0x81741D28  ld       r31, -0x10(r1)
0x81741D2C  blr      
~~~

## XHTTP stream buffer transfer helper (0x817428D8)
- PDATA function: not in PDATA

~~~asm
0x817428D8  b        0x8171c888
~~~

## XHTTP asynchronous stream completion helper (0x81774EF0)
- PDATA function: 0x81774EF0

~~~asm
0x81774EF0  mflr     r12
0x81774EF4  bl       0x8172d3c0
0x81774EF8  stwu     r1, -0x90(r1)
0x81774EFC  lwz      r11, 0x38(r3)
0x81774F00  mr       r31, r3
0x81774F04  mr       r28, r4
0x81774F08  mr       r30, r5
0x81774F0C  mr       r27, r6
0x81774F10  mr       r29, r7
0x81774F14  mr       r26, r8
0x81774F18  rlwinm.  r10, r11, 0, 0x10, 0x10
0x81774F1C  beq      0x81774f48
0x81774F20  rlwinm.  r11, r11, 0, 0x11, 0x11
0x81774F24  bne      0x81774f48
0x81774F28  bl       0x81773508
0x81774F2C  cmpwi    r3, 0
0x81774F30  bge      0x81774f48
0x81774F34  lwz      r11, 0x38(r31)
0x81774F38  rlwinm   r11, r11, 0, 0x11, 0xf
0x81774F3C  rlwinm   r11, r11, 0, 2, 0
0x81774F40  stw      r11, 0x38(r31)
0x81774F44  b        0x81774f80
0x81774F48  li       r11, 0
0x81774F4C  stw      r28, 0x4e8(r31)
0x81774F50  stw      r30, 0x4e4(r31)
0x81774F54  add      r10, r30, r29
0x81774F58  stw      r27, 0x4f0(r31)
0x81774F5C  mr       r4, r26
0x81774F60  stw      r29, 0x4ec(r31)
0x81774F64  mr       r3, r31
0x81774F68  stw      r11, 0x4f4(r31)
0x81774F6C  stw      r11, 0x4f8(r31)
0x81774F70  stw      r11, 0x4fc(r31)
0x81774F74  stw      r11, 0x500(r31)
0x81774F78  stw      r10, 0x504(r31)
0x81774F7C  bl       0x81774bd8
0x81774F80  addi     r1, r1, 0x90
0x81774F84  b        0x8172d410
~~~

## XML download session/handle validation (0x8176BEF8)
- PDATA function: 0x8176BEF8

~~~asm
0x8176BEF8  mflr     r12
0x8176BEFC  bl       0x8172d3c0
0x8176BF00  stwu     r1, -0x90(r1)
0x8176BF04  mr       r31, r3
0x8176BF08  mr       r27, r5
0x8176BF0C  li       r26, 0
0x8176BF10  addi     r28, r3, -1
0x8176BF14  bl       0x81769bb8
0x8176BF18  lis      r11, -0x7e54
0x8176BF1C  slwi     r10, r31, 2
0x8176BF20  addi     r11, r11, 0x7c38
0x8176BF24  add      r30, r10, r11
0x8176BF28  lwz      r29, -4(r30)
0x8176BF2C  cmplwi   cr6, r29, 0
0x8176BF30  bne      cr6, 0x8176bfd0
0x8176BF34  mr       r3, r31
0x8176BF38  bl       0x81769d10
0x8176BF3C  or.      r31, r3, r3
0x8176BF40  bne      0x8176bf4c
0x8176BF44  li       r29, 0xe
0x8176BF48  b        0x8176bf98
0x8176BF4C  mr       r3, r31
0x8176BF50  bl       0x8176bc40
0x8176BF54  or.      r29, r3, r3
0x8176BF58  bne      0x8176bf98
0x8176BF5C  stw      r31, -4(r30)
0x8176BF60  mr       r4, r28
0x8176BF64  mr       r3, r27
0x8176BF68  li       r26, 1
0x8176BF6C  bl       0x819638c0
0x8176BF70  cmpwi    r3, 0
0x8176BF74  bne      0x8176bff0
0x8176BF78  mr       r4, r28
0x8176BF7C  li       r3, 3
0x8176BF80  bl       0x81963920
0x8176BF84  li       r11, 0
0x8176BF88  stw      r11, -4(r30)
0x8176BF8C  lwz      r11, 4(r31)
0x8176BF90  addi     r11, r11, -1
0x8176BF94  stw      r11, 4(r31)
0x8176BF98  lis      r10, -0x7e54
0x8176BF9C  li       r11, 0
0x8176BFA0  stw      r11, 0x7c34(r10)
0x8176BFA4  bl       0x81a722c4
0x8176BFA8  cmplwi   cr6, r31, 0
0x8176BFAC  beq      cr6, 0x8176bfc8
0x8176BFB0  cmpwi    cr6, r26, 0
0x8176BFB4  beq      cr6, 0x8176bfc0
0x8176BFB8  lwz      r3, 0(r31)
0x8176BFBC  bl       0x81742440
0x8176BFC0  mr       r3, r31
0x8176BFC4  bl       0x81769db0
0x8176BFC8  li       r31, 0
0x8176BFCC  b        0x8176c008
0x8176BFD0  cmplwi   cr6, r27, 0
0x8176BFD4  beq      cr6, 0x8176bfe4
0x8176BFD8  mr       r4, r28
0x8176BFDC  mr       r3, r27
0x8176BFE0  bl       0x81963840
0x8176BFE4  lwz      r11, 4(r29)
0x8176BFE8  addi     r11, r11, 1
0x8176BFEC  stw      r11, 4(r29)
0x8176BFF0  lis      r10, -0x7e54
0x8176BFF4  li       r11, 0
0x8176BFF8  stw      r11, 0x7c34(r10)
0x8176BFFC  bl       0x81a722c4
0x8176C000  li       r31, 1
0x8176C004  li       r29, 0
0x8176C008  mr       r3, r29
0x8176C00C  bl       0x81722020
0x8176C010  mr       r3, r31
0x8176C014  addi     r1, r1, 0x90
0x8176C018  b        0x8172d410
~~~

## XHTTP response body buffer setup (0x8176F068)
- PDATA function: not in PDATA

~~~asm
0x8176F068  cmplwi   cr6, r4, 1
0x8176F06C  blt      cr6, 0x8176f0f0
0x8176F070  beq      cr6, 0x8176f0c8
0x8176F074  cmplwi   cr6, r4, 3
0x8176F078  blt      cr6, 0x8176f0a8
0x8176F07C  beq      cr6, 0x8176f088
0x8176F080  li       r3, 0x2ee9
0x8176F084  blr      
0x8176F088  lwz      r11, 0xe0(r3)
0x8176F08C  cmplwi   cr6, r11, 0
0x8176F090  bne      cr6, 0x8176f09c
0x8176F094  li       r11, 0xa
0x8176F098  stw      r11, 0xe0(r3)
0x8176F09C  lwz      r11, 0xec(r3)
0x8176F0A0  rlwinm   r11, r11, 0, 0x18, 0x15
0x8176F0A4  b        0x8176f0e8
0x8176F0A8  lwz      r11, 0xe0(r3)
0x8176F0AC  cmplwi   cr6, r11, 0
0x8176F0B0  bne      cr6, 0x8176f0bc
0x8176F0B4  li       r11, 0xa
0x8176F0B8  stw      r11, 0xe0(r3)
0x8176F0BC  lwz      r11, 0xec(r3)
0x8176F0C0  ori      r11, r11, 0x300
0x8176F0C4  b        0x8176f0e8
0x8176F0C8  lwz      r11, 0xe0(r3)
0x8176F0CC  cmplwi   cr6, r11, 0
0x8176F0D0  bne      cr6, 0x8176f0dc
0x8176F0D4  li       r11, 0xa
0x8176F0D8  stw      r11, 0xe0(r3)
0x8176F0DC  lwz      r11, 0xec(r3)
0x8176F0E0  li       r10, 1
0x8176F0E4  rlwimi   r11, r10, 8, 0x16, 0x17
0x8176F0E8  stw      r11, 0xec(r3)
0x8176F0EC  b        0x8176f100
0x8176F0F0  lwz      r11, 0xe0(r3)
0x8176F0F4  li       r3, 0x2ee9
0x8176F0F8  cmplwi   cr6, r11, 0
0x8176F0FC  bgtlr    cr6
0x8176F100  li       r3, 0
0x8176F104  blr      
0x8176F108  mflr     r12
0x8176F10C  stw      r12, -8(r1)
0x8176F110  std      r30, -0x18(r1)
0x8176F114  std      r31, -0x10(r1)
0x8176F118  stwu     r1, -0x70(r1)
0x8176F11C  lwz      r11, 0x490(r3)
0x8176F120  mr       r31, r3
0x8176F124  mr       r30, r5
~~~

## XHTTP asynchronous receive callback registration (0x8176FDA0)
- PDATA function: not in PDATA

~~~asm
0x8176FDA0  rlwinm.  r11, r4, 0, 0x1d, 0x1a
0x8176FDA4  beq      0x8176fdb0
0x8176FDA8  li       r3, 0x57
0x8176FDAC  blr      
0x8176FDB0  rlwinm.  r11, r4, 0, 0x1c, 0x1c
0x8176FDB4  beq      0x8176fdc4
0x8176FDB8  lwz      r11, 0xec(r3)
0x8176FDBC  oris     r11, r11, 0x1000
0x8176FDC0  stw      r11, 0xec(r3)
0x8176FDC4  rlwinm.  r11, r4, 0, 0x1b, 0x1b
0x8176FDC8  beq      0x8176fdd8
0x8176FDCC  lwz      r11, 0xec(r3)
0x8176FDD0  oris     r11, r11, 0x400
0x8176FDD4  stw      r11, 0xec(r3)
0x8176FDD8  li       r3, 0
0x8176FDDC  blr      
0x8176FDE0  li       r11, 0
0x8176FDE4  stw      r11, 0(r4)
0x8176FDE8  lwz      r11, 0xec(r3)
0x8176FDEC  rlwinm.  r11, r11, 0, 3, 3
0x8176FDF0  beq      0x8176fdfc
0x8176FDF4  li       r11, 8
0x8176FDF8  stw      r11, 0(r4)
0x8176FDFC  lwz      r11, 0xec(r3)
0x8176FE00  rlwinm.  r11, r11, 0, 5, 5
0x8176FE04  beqlr    
0x8176FE08  lwz      r11, 0(r4)
0x8176FE0C  ori      r11, r11, 0x10
0x8176FE10  stw      r11, 0(r4)
0x8176FE14  blr      
0x8176FE18  lwz      r11, 0x1c(r3)
0x8176FE1C  lwz      r11, 0x38(r11)
0x8176FE20  rlwinm.  r11, r11, 0, 4, 4
0x8176FE24  beq      0x8176fe68
0x8176FE28  lwz      r11, 0xec(r3)
0x8176FE2C  rlwinm.  r10, r11, 0, 3, 3
0x8176FE30  bne      0x8176fe68
0x8176FE34  rlwinm.  r10, r11, 0, 0xf, 0xf
0x8176FE38  bne      0x8176fe68
0x8176FE3C  rlwinm.  r10, r11, 0, 2, 2
0x8176FE40  beq      0x8176fe68
0x8176FE44  rlwinm.  r10, r11, 0, 8, 8
0x8176FE48  bne      0x8176fe68
0x8176FE4C  ld       r10, 0x498(r3)
0x8176FE50  cmpldi   cr6, r10, 0
0x8176FE54  beq      cr6, 0x8176fe60
0x8176FE58  rlwinm.  r11, r11, 0, 0x13, 0x13
0x8176FE5C  beq      0x8176fe68
~~~

## XHTTP response status/header parser helper (0x81774330)
- PDATA function: not in PDATA

~~~asm
0x81774330  rlwinm.  r11, r4, 0, 0x13, 0xd
0x81774334  beq      0x81774340
0x81774338  li       r3, 0x57
0x8177433C  blr      
0x81774340  rlwinm.  r11, r4, 0, 0xf, 0xf
0x81774344  lwz      r11, 0x38(r3)
0x81774348  beq      0x81774354
0x8177434C  oris     r11, r11, 8
0x81774350  b        0x81774358
0x81774354  rlwinm   r11, r11, 0, 0xd, 0xb
0x81774358  stw      r11, 0x38(r3)
0x8177435C  rlwinm.  r11, r4, 0, 0xe, 0xe
0x81774360  lwz      r11, 0x38(r3)
0x81774364  beq      0x81774370
0x81774368  oris     r11, r11, 4
0x8177436C  b        0x81774374
0x81774370  rlwinm   r11, r11, 0, 0xe, 0xc
0x81774374  stw      r11, 0x38(r3)
0x81774378  li       r3, 0
0x8177437C  blr      
0x81774380  mflr     r12
0x81774384  bl       0x8172d3c8
0x81774388  stwu     r1, -0x80(r1)
0x8177438C  lis      r11, -0x7e54
0x81774390  slwi     r10, r3, 2
0x81774394  addi     r11, r11, 0x7c38
0x81774398  mr       r29, r4
0x8177439C  add      r11, r10, r11
0x817743A0  mr       r30, r3
0x817743A4  mr       r28, r5
0x817743A8  mr       r4, r3
0x817743AC  li       r5, 0x6c0
0x817743B0  lwz      r11, -4(r11)
0x817743B4  addi     r3, r11, 8
0x817743B8  bl       0x8176db88
0x817743BC  or.      r31, r3, r3
0x817743C0  beq      0x817743e8
0x817743C4  mr       r6, r28
0x817743C8  mr       r5, r29
0x817743CC  mr       r4, r30
0x817743D0  mr       r3, r31
0x817743D4  bl       0x817731a0
0x817743D8  li       r5, 0x100
0x817743DC  addi     r4, r31, 0x3e0
0x817743E0  addi     r3, r31, 0x40
0x817743E4  bl       0x8176c198
0x817743E8  mr       r3, r31
0x817743EC  addi     r1, r1, 0x80
~~~

## XHTTP response header extraction implementation (0x81771820)
- PDATA function: 0x81771820

~~~asm
0x81771820  mflr     r12
0x81771824  bl       0x8172d3bc
0x81771828  stwu     r1, -0x90(r1)
0x8177182C  mr       r26, r5
0x81771830  mr       r31, r3
0x81771834  mr       r27, r4
0x81771838  mr       r28, r6
0x8177183C  mr       r30, r7
0x81771840  li       r5, 0
0x81771844  cmplwi   cr6, r8, 0
0x81771848  beq      cr6, 0x81771850
0x8177184C  lwz      r5, 0(r8)
0x81771850  rlwinm.  r25, r27, 0, 0, 0
0x81771854  bne      0x81771878
0x81771858  lwz      r11, 0xb0(r31)
0x8177185C  cmplwi   cr6, r11, 0
0x81771860  bne      cr6, 0x81771870
0x81771864  lwz      r11, 0xec(r31)
0x81771868  rlwinm.  r11, r11, 0, 2, 2
0x8177186C  bne      0x81771878
0x81771870  li       r3, 0x2ef3
0x81771874  b        0x817719f4
0x81771878  clrlwi   r4, r27, 5
0x8177187C  cmplwi   cr6, r4, 0x16
0x81771880  beq      cr6, 0x81771990
0x81771884  cmplwi   cr6, r4, 0xfffe
0x81771888  beq      cr6, 0x8177194c
0x8177188C  cmplwi   cr6, r4, 0xffff
0x81771890  beq      cr6, 0x817718a4
0x81771894  cmplwi   cr6, r4, 0x2a
0x81771898  ble      cr6, 0x81771920
0x8177189C  li       r3, 0x2ee9
0x817718A0  b        0x817719f4
0x817718A4  cmplwi   cr6, r25, 0
0x817718A8  bne      cr6, 0x81771900
0x817718AC  addi     r29, r31, 0xf0
0x817718B0  mr       r4, r26
0x817718B4  mr       r3, r29
0x817718B8  bl       0x8176c208
0x817718BC  mr       r4, r3
0x817718C0  cmpwi    cr6, r3, -1
0x817718C4  beq      cr6, 0x81771900
0x817718C8  rlwinm.  r11, r27, 0, 1, 3
0x817718CC  beq      0x817718d8
0x817718D0  li       r3, 0x57
0x817718D4  b        0x817719f4
0x817718D8  mr       r7, r30
0x817718DC  mr       r6, r28
0x817718E0  mr       r5, r27
0x817718E4  mr       r3, r29
0x817718E8  bl       0x8176c2c8
0x817718EC  addic    r11, r3, -1
0x817718F0  li       r10, 0x7a
0x817718F4  subfe    r11, r11, r11
0x817718F8  and      r3, r11, r10
0x817718FC  b        0x817719f4
0x81771900  mr       r4, r26
0x81771904  addi     r3, r31, 0xf0
0x81771908  bl       0x8176c270
0x8177190C  mr       r4, r3
0x81771910  cmpwi    cr6, r3, -1
0x81771914  bne      cr6, 0x81771920
0x81771918  li       r3, 0x2f76
0x8177191C  b        0x817719f4
0x81771920  cmplwi   cr6, r25, 0
0x81771924  mr       r7, r30
0x81771928  mr       r6, r28
0x8177192C  mr       r5, r27
0x81771930  beq      cr6, 0x81771940
0x81771934  mr       r3, r31
0x81771938  bl       0x81770740
0x8177193C  b        0x817719f4
0x81771940  addi     r3, r31, 0xf0
0x81771944  bl       0x8176c368
0x81771948  b        0x817719f4
0x8177194C  lwz      r11, 0xf0(r31)
0x81771950  cmplwi   cr6, r25, 0
0x81771954  bne      cr6, 0x817718d0
0x81771958  rlwinm   r10, r27, 0, 1, 4
0x8177195C  lis      r9, 0x2000
0x81771960  cmplw    cr6, r10, r9
0x81771964  bne      cr6, 0x817718d0
0x81771968  lwz      r10, 0(r30)
0x8177196C  cmplwi   cr6, r10, 4
0x81771970  bge      cr6, 0x8177197c
0x81771974  li       r11, 4
0x81771978  b        0x817719e4
0x8177197C  li       r10, 4
0x81771980  stw      r11, 0(r28)
0x81771984  li       r3, 0
0x81771988  stw      r10, 0(r30)
0x8177198C  b        0x817719f4
0x81771990  lwz      r4, 0x4ac(r31)
0x81771994  cmplwi   cr6, r4, 0
0x81771998  beq      cr6, 0x817719f0
0x8177199C  cmplwi   cr6, r28, 0
0x817719A0  beq      cr6, 0x817719dc
0x817719A4  lwz      r5, 0x4b0(r31)
0x817719A8  lwz      r11, 0(r30)
0x817719AC  addi     r10, r5, 1
0x817719B0  cmplw    cr6, r11, r10
0x817719B4  blt      cr6, 0x817719dc
0x817719B8  mr       r3, r28
0x817719BC  bl       0x8172d590
0x817719C0  lwz      r10, 0x4b0(r31)
0x817719C4  li       r11, 0
0x817719C8  li       r3, 0
0x817719CC  stw      r10, 0(r30)
0x817719D0  lwz      r10, 0x4b0(r31)
0x817719D4  stbx     r11, r10, r28
0x817719D8  b        0x817719f4
0x817719DC  lwz      r11, 0x4b0(r31)
0x817719E0  addi     r11, r11, 1
0x817719E4  li       r3, 0x7a
0x817719E8  stw      r11, 0(r30)
0x817719EC  b        0x817719f4
0x817719F0  li       r3, 8
0x817719F4  addi     r1, r1, 0x90
0x817719F8  b        0x8172d40c
~~~

## XML download response object initializer (0x81778658)
- PDATA function: not in PDATA

~~~asm
0x81778658  lis      r10, -0x7ea0
0x8177865C  stw      r4, 4(r3)
0x81778660  li       r11, 0
0x81778664  stw      r5, 0x10(r3)
0x81778668  addi     r10, r10, 0xb78
0x8177866C  stw      r6, 0x14(r3)
0x81778670  li       r9, 1
0x81778674  stw      r11, 8(r3)
0x81778678  stw      r10, 0(r3)
0x8177867C  stw      r9, 0xc(r3)
0x81778680  stw      r11, 0x18(r3)
0x81778684  stw      r11, 0x1c(r3)
0x81778688  stw      r11, 0x20(r3)
0x8177868C  stw      r11, 0x24(r3)
0x81778690  stw      r11, 0x28(r3)
0x81778694  stw      r5, 0x2c(r3)
0x81778698  stw      r11, 0x38(r3)
0x8177869C  stw      r11, 0x40(r3)
0x817786A0  stw      r7, 0x3c(r3)
0x817786A4  blr      
0x817786A8  lis      r11, 2
0x817786AC  cmplw    cr6, r5, r11
0x817786B0  beq      cr6, 0x817786f0
0x817786B4  lis      r11, 8
0x817786B8  cmplw    cr6, r5, r11
0x817786BC  beq      cr6, 0x817786f0
0x817786C0  lis      r11, 0x10
0x817786C4  cmplw    cr6, r5, r11
0x817786C8  beq      cr6, 0x817786f0
0x817786CC  lis      r11, 0x20
0x817786D0  cmplw    cr6, r5, r11
0x817786D4  bne      cr6, 0x817786f0
0x817786D8  lwz      r11, 4(r6)
0x817786DC  cmpwi    cr6, r11, 0
0x817786E0  ble      cr6, 0x817786f8
0x817786E4  clrlwi   r11, r11, 0x10
0x817786E8  oris     r11, r11, 0x8007
0x817786EC  b        0x817786f8
0x817786F0  li       r11, 0
0x817786F4  stw      r7, 0x28(r4)
0x817786F8  stw      r11, 0xc(r4)
0x817786FC  blr      
0x81778700  lwz      r11, 0(r5)
0x81778704  li       r3, 0
0x81778708  add      r11, r11, r4
0x8177870C  stw      r11, 0(r5)
0x81778710  blr      
~~~

## XML download response object release helper (0x81778718)
- PDATA function: 0x81778718

~~~asm
0x81778718  mflr     r12
0x8177871C  stw      r12, -8(r1)
0x81778720  std      r31, -0x10(r1)
0x81778724  stwu     r1, -0x60(r1)
0x81778728  lis      r11, -0x7ea0
0x8177872C  lwz      r10, 0x38(r3)
0x81778730  mr       r31, r3
0x81778734  addi     r11, r11, 0xb78
0x81778738  cmpwi    cr6, r10, 0
0x8177873C  stw      r11, 0(r3)
0x81778740  beq      cr6, 0x81778754
0x81778744  lwz      r3, 4(r3)
0x81778748  bl       0x8176c020
0x8177874C  li       r11, 0
0x81778750  stw      r11, 0x38(r31)
0x81778754  addi     r1, r1, 0x60
0x81778758  lwz      r12, -8(r1)
0x8177875C  mtlr     r12
0x81778760  ld       r31, -0x10(r1)
0x81778764  blr      
~~~

## XML download object release helper (0x81777B50)
- PDATA function: not in PDATA

~~~asm
0x81777B50  lis      r11, -0x7ea0
0x81777B54  addi     r11, r11, 0xb1c
0x81777B58  stw      r11, 0(r3)
0x81777B5C  b        0x81776b48
0x81777B60  mflr     r12
0x81777B64  bl       0x8172d3bc
0x81777B68  stwu     r1, -0x90(r1)
0x81777B6C  mr       r31, r3
0x81777B70  mr       r30, r4
0x81777B74  mr       r29, r5
0x81777B78  mr       r28, r6
0x81777B7C  mr       r27, r7
0x81777B80  mr       r26, r8
0x81777B84  mr       r25, r9
0x81777B88  bl       0x81777ab0
0x81777B8C  addi     r9, r31, 0x928
0x81777B90  stw      r30, 0x930(r31)
0x81777B94  lis      r6, -0x7ea0
0x81777B98  stw      r29, 0x934(r31)
0x81777B9C  stw      r9, 0x94c(r31)
0x81777BA0  li       r11, 0
0x81777BA4  addi     r9, r6, 0xb38
0x81777BA8  stw      r28, 0x938(r31)
0x81777BAC  li       r10, -1
0x81777BB0  stw      r30, 0x90c(r31)
0x81777BB4  addi     r8, r31, 0x94c
0x81777BB8  stw      r11, 0x928(r31)
0x81777BBC  addi     r7, r31, 0x904
0x81777BC0  stw      r11, 0x92c(r31)
0x81777BC4  li       r6, 1
0x81777BC8  stw      r9, 0(r31)
0x81777BCC  stw      r11, 0x93c(r31)
0x81777BD0  mr       r3, r31
0x81777BD4  stw      r11, 0x940(r31)
0x81777BD8  stw      r10, 0x944(r31)
0x81777BDC  stw      r11, 0x948(r31)
0x81777BE0  stw      r11, 0x904(r31)
0x81777BE4  stw      r11, 0x908(r31)
0x81777BE8  stw      r29, 0x910(r31)
0x81777BEC  stw      r28, 0x914(r31)
0x81777BF0  stw      r6, 0x918(r31)
0x81777BF4  stw      r8, 0x91c(r31)
0x81777BF8  stw      r10, 0x920(r31)
0x81777BFC  stw      r11, 0x924(r31)
0x81777C00  stw      r11, 0x428(r31)
0x81777C04  stw      r7, 0x42c(r31)
0x81777C08  stw      r27, 0x430(r31)
0x81777C0C  stw      r26, 0x434(r31)
~~~

## XML download transfer stop helper (0x817789C8)
- PDATA function: 0x817789C8

~~~asm
0x817789C8  mflr     r12
0x817789CC  stw      r12, -8(r1)
0x817789D0  std      r30, -0x18(r1)
0x817789D4  std      r31, -0x10(r1)
0x817789D8  stwu     r1, -0x70(r1)
0x817789DC  lwz      r4, 0x20(r3)
0x817789E0  mr       r31, r3
0x817789E4  li       r30, 0
0x817789E8  cmplwi   cr6, r4, 0
0x817789EC  beq      cr6, 0x817789fc
0x817789F0  lwz      r3, 4(r3)
0x817789F4  bl       0x8176bca8
0x817789F8  stw      r30, 0x20(r31)
0x817789FC  lwz      r4, 0x1c(r31)
0x81778A00  cmplwi   cr6, r4, 0
0x81778A04  beq      cr6, 0x81778a14
0x81778A08  lwz      r3, 4(r31)
0x81778A0C  bl       0x8176bca8
0x81778A10  stw      r30, 0x1c(r31)
0x81778A14  lwz      r4, 0x18(r31)
0x81778A18  cmplwi   cr6, r4, 0
0x81778A1C  beq      cr6, 0x81778a2c
0x81778A20  lwz      r3, 4(r31)
0x81778A24  bl       0x8176bca8
0x81778A28  stw      r30, 0x18(r31)
0x81778A2C  addi     r1, r1, 0x70
0x81778A30  lwz      r12, -8(r1)
0x81778A34  mtlr     r12
0x81778A38  ld       r30, -0x18(r1)
0x81778A3C  ld       r31, -0x10(r1)
0x81778A40  blr      
~~~

## XHTTP response storage allocator (0x8176DB88)
- PDATA function: 0x8176DB88

~~~asm
0x8176DB88  mflr     r12
0x8176DB8C  stw      r12, -8(r1)
0x8176DB90  stwu     r1, -0x60(r1)
0x8176DB94  mr       r3, r5
0x8176DB98  cmpwi    cr6, r4, 2
0x8176DB9C  bne      cr6, 0x8176dbc0
0x8176DBA0  addi     r6, r1, 0x50
0x8176DBA4  lis      r4, 0x500
0x8176DBA8  lis      r3, 0x20b0
0x8176DBAC  bl       0x816e67e8
0x8176DBB0  cmpwi    r3, 0
0x8176DBB4  bge      0x8176dbd4
0x8176DBB8  li       r3, 0
0x8176DBBC  b        0x8176dbd8
0x8176DBC0  lis      r4, 0x4854
0x8176DBC4  li       r5, 1
0x8176DBC8  ori      r4, r4, 0x5450
0x8176DBCC  bl       0x81a72b54
0x8176DBD0  b        0x8176dbd8
0x8176DBD4  lwz      r3, 0x50(r1)
0x8176DBD8  addi     r1, r1, 0x60
0x8176DBDC  lwz      r12, -8(r1)
0x8176DBE0  mtlr     r12
0x8176DBE4  blr      
~~~

## XML response callback setup callsite (0x8177831C)
- PDATA function: 0x817782F0

~~~asm
0x8177831C  bl       0x81777af8
0x81778320  addi     r3, r31, 0x904
0x81778324  lwz      r7, 0xd4(r1)
0x81778328  mr       r6, r28
0x8177832C  mr       r5, r29
0x81778330  mr       r4, r30
0x81778334  bl       0x81778658
0x81778338  lis      r10, -0x7ea0
0x8177833C  lis      r9, -0x7ea0
0x81778340  stw      r27, 0x94c(r31)
0x81778344  li       r11, 0
0x81778348  addi     r10, r10, 0xb5c
0x8177834C  addi     r9, r9, 0xb54
0x81778350  stw      r11, 0x950(r31)
0x81778354  li       r8, 1
0x81778358  stw      r10, 0(r31)
0x8177835C  stw      r9, 0x904(r31)
0x81778360  mr       r3, r31
0x81778364  stw      r8, 0x948(r31)
0x81778368  stw      r11, 0x954(r31)
0x8177836C  stw      r11, 0x958(r31)
0x81778370  addi     r1, r1, 0x80
0x81778374  b        0x8172d414
0x81778378  mflr     r12
0x8177837C  stw      r12, -8(r1)
0x81778380  std      r31, -0x10(r1)
0x81778384  stwu     r1, -0x60(r1)
0x81778388  mr       r31, r3
0x8177838C  lis      r11, -0x7ea0
0x81778390  lis      r10, -0x7ea0
0x81778394  addi     r11, r11, 0xb5c
0x81778398  addi     r10, r10, 0xb54
0x8177839C  stw      r11, 0(r3)
0x817783A0  addi     r3, r3, 0x904
~~~

## XML response object initialization callsite (0x81778334)
- PDATA function: 0x817782F0

~~~asm
0x81778334  bl       0x81778658
0x81778338  lis      r10, -0x7ea0
0x8177833C  lis      r9, -0x7ea0
0x81778340  stw      r27, 0x94c(r31)
0x81778344  li       r11, 0
0x81778348  addi     r10, r10, 0xb5c
0x8177834C  addi     r9, r9, 0xb54
0x81778350  stw      r11, 0x950(r31)
0x81778354  li       r8, 1
0x81778358  stw      r10, 0(r31)
0x8177835C  stw      r9, 0x904(r31)
0x81778360  mr       r3, r31
0x81778364  stw      r8, 0x948(r31)
0x81778368  stw      r11, 0x954(r31)
0x8177836C  stw      r11, 0x958(r31)
0x81778370  addi     r1, r1, 0x80
0x81778374  b        0x8172d414
0x81778378  mflr     r12
0x8177837C  stw      r12, -8(r1)
0x81778380  std      r31, -0x10(r1)
0x81778384  stwu     r1, -0x60(r1)
0x81778388  mr       r31, r3
0x8177838C  lis      r11, -0x7ea0
0x81778390  lis      r10, -0x7ea0
0x81778394  addi     r11, r11, 0xb5c
0x81778398  addi     r10, r10, 0xb54
0x8177839C  stw      r11, 0(r3)
0x817783A0  addi     r3, r3, 0x904
0x817783A4  stw      r10, 0x904(r31)
0x817783A8  bl       0x81778718
0x817783AC  mr       r3, r31
0x817783B0  bl       0x81777b50
0x817783B4  addi     r1, r1, 0x60
0x817783B8  lwz      r12, -8(r1)
~~~

## XML transfer start callsite (0x81778438)
- PDATA function: 0x81778408

~~~asm
0x81778438  bl       0x81778768
0x8177843C  addi     r1, r1, 0x90
0x81778440  b        0x8172d41c
~~~

## XML response transfer callback body (0x81777B60)
- PDATA function: 0x81777B60

~~~asm
0x81777B60  mflr     r12
0x81777B64  bl       0x8172d3bc
0x81777B68  stwu     r1, -0x90(r1)
0x81777B6C  mr       r31, r3
0x81777B70  mr       r30, r4
0x81777B74  mr       r29, r5
0x81777B78  mr       r28, r6
0x81777B7C  mr       r27, r7
0x81777B80  mr       r26, r8
0x81777B84  mr       r25, r9
0x81777B88  bl       0x81777ab0
0x81777B8C  addi     r9, r31, 0x928
0x81777B90  stw      r30, 0x930(r31)
0x81777B94  lis      r6, -0x7ea0
0x81777B98  stw      r29, 0x934(r31)
0x81777B9C  stw      r9, 0x94c(r31)
0x81777BA0  li       r11, 0
0x81777BA4  addi     r9, r6, 0xb38
0x81777BA8  stw      r28, 0x938(r31)
0x81777BAC  li       r10, -1
0x81777BB0  stw      r30, 0x90c(r31)
0x81777BB4  addi     r8, r31, 0x94c
0x81777BB8  stw      r11, 0x928(r31)
0x81777BBC  addi     r7, r31, 0x904
0x81777BC0  stw      r11, 0x92c(r31)
0x81777BC4  li       r6, 1
0x81777BC8  stw      r9, 0(r31)
0x81777BCC  stw      r11, 0x93c(r31)
0x81777BD0  mr       r3, r31
0x81777BD4  stw      r11, 0x940(r31)
0x81777BD8  stw      r10, 0x944(r31)
0x81777BDC  stw      r11, 0x948(r31)
0x81777BE0  stw      r11, 0x904(r31)
0x81777BE4  stw      r11, 0x908(r31)
0x81777BE8  stw      r29, 0x910(r31)
0x81777BEC  stw      r28, 0x914(r31)
0x81777BF0  stw      r6, 0x918(r31)
0x81777BF4  stw      r8, 0x91c(r31)
0x81777BF8  stw      r10, 0x920(r31)
0x81777BFC  stw      r11, 0x924(r31)
0x81777C00  stw      r11, 0x428(r31)
0x81777C04  stw      r7, 0x42c(r31)
0x81777C08  stw      r27, 0x430(r31)
0x81777C0C  stw      r26, 0x434(r31)
0x81777C10  stw      r25, 0x900(r31)
0x81777C14  stw      r11, 0x438(r31)
0x81777C18  stw      r11, 0x8fc(r31)
0x81777C1C  addi     r1, r1, 0x90
0x81777C20  b        0x8172d40c
~~~

## XML download secondary object constructor (0x81777AB0)
- PDATA function: 0x81777AB0

~~~asm
0x81777AB0  mflr     r12
0x81777AB4  stw      r12, -8(r1)
0x81777AB8  std      r31, -0x10(r1)
0x81777ABC  stwu     r1, -0x60(r1)
0x81777AC0  mr       r31, r3
0x81777AC4  bl       0x81776b48
0x81777AC8  lis      r11, -0x7ea0
0x81777ACC  li       r10, 0
0x81777AD0  addi     r11, r11, 0xb1c
0x81777AD4  stw      r10, 0x900(r31)
0x81777AD8  mr       r3, r31
0x81777ADC  stw      r11, 0(r31)
0x81777AE0  addi     r1, r1, 0x60
0x81777AE4  lwz      r12, -8(r1)
0x81777AE8  mtlr     r12
0x81777AEC  ld       r31, -0x10(r1)
0x81777AF0  blr      
~~~

## XML download response callback setup helper (0x81777AF8)
- PDATA function: 0x81777AF8

~~~asm
0x81777AF8  mflr     r12
0x81777AFC  bl       0x8172d3c8
0x81777B00  stwu     r1, -0x80(r1)
0x81777B04  mr       r31, r3
0x81777B08  mr       r30, r4
0x81777B0C  mr       r29, r5
0x81777B10  mr       r28, r6
0x81777B14  bl       0x81776b48
0x81777B18  lis      r10, -0x7ea0
0x81777B1C  stw      r30, 0x42c(r31)
0x81777B20  li       r11, 0
0x81777B24  stw      r29, 0x430(r31)
0x81777B28  addi     r10, r10, 0xb1c
0x81777B2C  stw      r28, 0x434(r31)
0x81777B30  stw      r11, 0x428(r31)
0x81777B34  mr       r3, r31
0x81777B38  stw      r10, 0(r31)
0x81777B3C  stw      r11, 0x900(r31)
0x81777B40  stw      r11, 0x438(r31)
0x81777B44  stw      r11, 0x8fc(r31)
0x81777B48  addi     r1, r1, 0x80
0x81777B4C  b        0x8172d418
~~~

## XML download response metadata query (0x8176BE10)
- PDATA function: not in PDATA

~~~asm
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
0x8176BE68  lwz      r3, -4(r11)
0x8176BE6C  b        0x8176a5e0
0x8176BE70  lis      r11, -0x7e54
0x8176BE74  slwi     r10, r3, 2
0x8176BE78  addi     r11, r11, 0x7c38
0x8176BE7C  add      r11, r10, r11
0x8176BE80  lwz      r3, -4(r11)
0x8176BE84  b        0x8176af08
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
0x8176BEC8  lis      r11, -0x7e54
0x8176BECC  slwi     r10, r3, 2
~~~

## XML download request send (0x8176BD80)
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
0x8176BE20  lwz      r3, -4(r11)
0x8176BE24  b        0x8176aba0
0x8176BE28  lis      r11, -0x7e54
0x8176BE2C  slwi     r10, r3, 2
0x8176BE30  addi     r11, r11, 0x7c38
0x8176BE34  add      r11, r10, r11
0x8176BE38  lwz      r3, -4(r11)
0x8176BE3C  b        0x8176bbe0
~~~

## XML download handle close/release (0x8176BCA8)
- PDATA function: not in PDATA

~~~asm
0x8176BCA8  lis      r11, -0x7e54
0x8176BCAC  slwi     r10, r3, 2
0x8176BCB0  addi     r11, r11, 0x7c38
0x8176BCB4  add      r11, r10, r11
0x8176BCB8  lwz      r3, -4(r11)
0x8176BCBC  b        0x8176a0f0
0x8176BCC0  lis      r11, -0x7e54
0x8176BCC4  slwi     r10, r3, 2
0x8176BCC8  addi     r11, r11, 0x7c38
0x8176BCCC  add      r11, r10, r11
0x8176BCD0  lwz      r3, -4(r11)
0x8176BCD4  b        0x8176a200
0x8176BCD8  mflr     r12
0x8176BCDC  stw      r12, -8(r1)
0x8176BCE0  std      r31, -0x10(r1)
0x8176BCE4  stwu     r1, -0x60(r1)
0x8176BCE8  cmplwi   cr6, r4, 0
0x8176BCEC  bne      cr6, 0x8176bcfc
0x8176BCF0  li       r31, 0
0x8176BCF4  li       r3, 0x2ef2
0x8176BCF8  b        0x8176bd0c
0x8176BCFC  lwz      r31, 4(r4)
0x8176BD00  li       r3, 0
0x8176BD04  stw      r5, 4(r4)
0x8176BD08  stw      r6, 8(r4)
0x8176BD0C  bl       0x81722020
0x8176BD10  mr       r3, r31
0x8176BD14  addi     r1, r1, 0x60
0x8176BD18  lwz      r12, -8(r1)
0x8176BD1C  mtlr     r12
0x8176BD20  ld       r31, -0x10(r1)
0x8176BD24  blr      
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
~~~

## XML download session cleanup (0x8176C020)
- PDATA function: 0x8176C020

~~~asm
0x8176C020  mflr     r12
0x8176C024  bl       0x8172d3cc
0x8176C028  stwu     r1, -0x70(r1)
0x8176C02C  mr       r31, r3
0x8176C030  addi     r29, r3, -1
0x8176C034  bl       0x81769bb8
0x8176C038  lis      r11, -0x7e54
0x8176C03C  slwi     r10, r31, 2
0x8176C040  addi     r11, r11, 0x7c38
0x8176C044  add      r30, r10, r11
0x8176C048  lwz      r31, -4(r30)
0x8176C04C  cmplwi   cr6, r31, 0
0x8176C050  beq      cr6, 0x8176c090
0x8176C054  lwz      r11, 4(r31)
0x8176C058  addic.   r11, r11, -1
0x8176C05C  stw      r11, 4(r31)
0x8176C060  bne      0x8176c088
0x8176C064  mr       r4, r29
0x8176C068  li       r3, 3
0x8176C06C  bl       0x81963920
0x8176C070  li       r11, 0
0x8176C074  stw      r11, -4(r30)
0x8176C078  lwz      r3, 0(r31)
0x8176C07C  bl       0x81742440
0x8176C080  mr       r3, r31
0x8176C084  bl       0x81769db0
0x8176C088  li       r31, 0
0x8176C08C  b        0x8176c094
0x8176C090  li       r31, 0x2f8c
0x8176C094  lis      r10, -0x7e54
0x8176C098  li       r11, 0
0x8176C09C  stw      r11, 0x7c34(r10)
0x8176C0A0  bl       0x81a722c4
0x8176C0A4  mr       r3, r31
0x8176C0A8  bl       0x81722020
0x8176C0AC  addi     r1, r1, 0x70
0x8176C0B0  b        0x8172d41c
~~~

## Limits

- The table base and dashboard index are derived from the verified XAM and dashboard disassemblies; table entries are static pointers, not proof of runtime selection.
- Some exports have no PDATA record, so bounded windows are shown rather than claiming a full function boundary.
- The XML-related vtable entries are static image data; ordinal matches are disassembled at resolved export addresses, but virtual call sites and runtime object reachability must still be confirmed.
- No request or response is injected; no vulnerability is established by a dispatcher or function pointer alone.
