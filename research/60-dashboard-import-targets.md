# 60 — Disassembly of the three resolved dashboard imports

The dashboard XEX and decoded image hashes are checked before disassembly.
Decoder: Capstone PowerPC 32-bit big-endian. Windows are context only; they do not establish function boundaries.

## ordinal_0x2C84 — 0x928F1F40

```asm
0x928F1F10  4BFED6C9  bl         0x928df5d8
0x928F1F14  2C030000  cmpwi      r3, 0
0x928F1F18  40810018  ble        0x928f1f30
0x928F1F1C  3D609213  lis        r11, -0x6ded
0x928F1F20  7FC4F378  mr         r4, r30
0x928F1F24  38AB5154  addi       r5, r11, 0x5154
0x928F1F28  7FE3FB78  mr         r3, r31
0x928F1F2C  4BFEF845  bl         0x928e1770
0x928F1F30  7F83E378  mr         r3, r28
0x928F1F34  38210080  addi       r1, r1, 0x80
0x928F1F38  4B8A6D40  b          0x92198c78
```

## ordinal_0x2CAE — 0x92908658

```asm
0x92908628  3B9C0001  addi       r28, r28, 1
0x9290862C  7F1CD840  cmplw      cr6, r28, r27
0x92908630  4198FF1C  blt        cr6, 0x9290854c
0x92908634  3AE00001  li         r23, 1
0x92908638  80610050  lwz        r3, 0x50(r1)
0x9290863C  2B030000  cmplwi     cr6, r3, 0
0x92908640  419A0008  beq        cr6, 0x92908648
0x92908644  4B8F83B5  bl         0x922009f8
0x92908648  7EE3BB78  mr         r3, r23
0x9290864C  382104E0  addi       r1, r1, 0x4e0
0x92908650  4B890614  b          0x92198c64
```

## ordinal_0x2CCF — 0x9290D3F8

```asm
0x9290D3C8  FC20069C  fcfid      f1, f0
0x9290D3CC  4BFD2855  bl         0x928dfc20
0x9290D3D0  3D609214  lis        r11, -0x6dec
0x9290D3D4  3880D8EE  li         r4, -0x2712
0x9290D3D8  38ABC9D0  addi       r5, r11, -0x3630
0x9290D3DC  7FE3FB78  mr         r3, r31
0x9290D3E0  4BFD2EA1  bl         0x928e0280
0x9290D3E4  38210070  addi       r1, r1, 0x70
0x9290D3E8  8181FFF8  lwz        r12, -8(r1)
0x9290D3EC  7D8803A6  mtlr       r12
0x9290D3F0  EBE1FFF0  ld         r31, -0x10(r1)
0x9290D3F4  4E800020  blr        
0x9290D3F8  7D8802A6  mflr       r12  ; <— import target
0x9290D3FC  4B88B829  bl         0x92198c24
0x9290D400  9421FE70  stwu       r1, -0x190(r1)
0x9290D404  7C7F1B78  mr         r31, r3
0x9290D408  7C9C2378  mr         r28, r4
0x9290D40C  7CBD2B78  mr         r29, r5
0x9290D410  4BFD1F29  bl         0x928df338
0x9290D414  3D609214  lis        r11, -0x6dec
0x9290D418  7C7B1B78  mr         r27, r3
0x9290D41C  3BCBD82C  addi       r30, r11, -0x27d4
0x9290D420  7FE3FB78  mr         r3, r31
0x9290D424  7FC5F378  mr         r5, r30
0x9290D428  3880D8F0  li         r4, -0x2710
0x9290D42C  4BFD2B4D  bl         0x928dff78
0x9290D430  3880FFFF  li         r4, -1
0x9290D434  7FE3FB78  mr         r3, r31
0x9290D438  4BFD21A1  bl         0x928df5d8
0x9290D43C  2F030005  cmpwi      cr6, r3, 5
0x9290D440  419A003C  beq        cr6, 0x9290d47c
0x9290D444  3880FFFE  li         r4, -2
0x9290D448  7FE3FB78  mr         r3, r31
0x9290D44C  4BFD1F05  bl         0x928df350
0x9290D450  38A00001  li         r5, 1
0x9290D454  38800000  li         r4, 0
0x9290D458  7FE3FB78  mr         r3, r31
0x9290D45C  4BFD2C55  bl         0x928e00b0
0x9290D460  3880FFFF  li         r4, -1
0x9290D464  7FE3FB78  mr         r3, r31
0x9290D468  4BFD2129  bl         0x928df590
0x9290D46C  7FC5F378  mr         r5, r30
0x9290D470  3880D8F0  li         r4, -0x2710
0x9290D474  7FE3FB78  mr         r3, r31
0x9290D478  4BFD2E09  bl         0x928e0280
0x9290D47C  38C0FFFF  li         r6, -1
0x9290D480  7F85E378  mr         r5, r28
0x9290D484  38800104  li         r4, 0x104
```

## Limits

- Disassembly windows are local instruction context, not proven function boundaries.
- PPC control-flow and indirect-call analysis is not complete.
- Instruction semantics must be traced through callers and data references before assigning API names.
