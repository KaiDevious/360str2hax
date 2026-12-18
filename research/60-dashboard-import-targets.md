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
0x928F1F3C  00000000  .byte      0x00, 0x00, 0x00, 0x00
0x928F1F40  7D8802A6  mflr       r12  ; <— import target
0x928F1F44  4B8A6CE1  bl         0x92198c24
0x928F1F48  9421FD70  stwu       r1, -0x290(r1)
0x928F1F4C  7C7E1B78  mr         r30, r3
0x928F1F50  7C9D2378  mr         r29, r4
0x928F1F54  3880005C  li         r4, 0x5c
0x928F1F58  7CA32B78  mr         r3, r5
0x928F1F5C  7CBF2B78  mr         r31, r5
0x928F1F60  7CDC3378  mr         r28, r6
0x928F1F64  7CFB3B78  mr         r27, r7
0x928F1F68  4B8A8239  bl         0x9219a1a0
0x928F1F6C  28030000  cmplwi     r3, 0
0x928F1F70  41820008  beq        0x928f1f78
0x928F1F74  3BE30001  addi       r31, r3, 1
0x928F1F78  3D609213  lis        r11, -0x6ded
0x928F1F7C  7F69DB78  mr         r9, r27
0x928F1F80  38AB5170  addi       r5, r11, 0x5170
0x928F1F84  7F88E378  mr         r8, r28
0x928F1F88  7FE7FB78  mr         r7, r31
0x928F1F8C  7FA6EB78  mr         r6, r29
0x928F1F90  38800208  li         r4, 0x208
0x928F1F94  38610050  addi       r3, r1, 0x50
0x928F1F98  48048665  bl         0x9293a5fc
0x928F1F9C  38810050  addi       r4, r1, 0x50
0x928F1FA0  7FC3F378  mr         r3, r30
0x928F1FA4  4BFEDD35  bl         0x928dfcd8
0x928F1FA8  7FC3F378  mr         r3, r30
0x928F1FAC  4BFEEA75  bl         0x928e0a20
0x928F1FB0  38600000  li         r3, 0
0x928F1FB4  38210290  addi       r1, r1, 0x290
0x928F1FB8  4B8A6CBC  b          0x92198c74
0x928F1FBC  00000000  .byte      0x00, 0x00, 0x00, 0x00
0x928F1FC0  7D8802A6  mflr       r12
0x928F1FC4  4B8A6C55  bl         0x92198c18
0x928F1FC8  9421FD50  stwu       r1, -0x2b0(r1)
0x928F1FCC  7C7B1B78  mr         r27, r3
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
0x92908654  00000000  .byte      0x00, 0x00, 0x00, 0x00
0x92908658  38C00000  li         r6, 0  ; <— import target
0x9290865C  4BFFFE8C  b          0x929084e8
0x92908660  7D8802A6  mflr       r12
0x92908664  4B8905C5  bl         0x92198c28
0x92908668  9421FF80  stwu       r1, -0x80(r1)
0x9290866C  7C7F1B78  mr         r31, r3
0x92908670  7C9E2378  mr         r30, r4
0x92908674  7CBD2B78  mr         r29, r5
0x92908678  480320D5  bl         0x9293a74c
0x9290867C  3963FFFF  addi       r11, r3, -1
0x92908680  7D6B0034  cntlzw     r11, r11
0x92908684  557CDFFF  rlwinm.    r28, r11, 0x1b, 0x1f, 0x1f
0x92908688  41820014  beq        0x9290869c
0x9290868C  38A00000  li         r5, 0
0x92908690  38800000  li         r4, 0
0x92908694  7FE3FB78  mr         r3, r31
0x92908698  4BFD8291  bl         0x928e0928
0x9290869C  38C00000  li         r6, 0
0x929086A0  7FA5EB78  mr         r5, r29
0x929086A4  7FC4F378  mr         r4, r30
0x929086A8  7FE3FB78  mr         r3, r31
0x929086AC  4BFFFE3D  bl         0x929084e8
0x929086B0  2C030000  cmpwi      r3, 0
0x929086B4  41820024  beq        0x929086d8
0x929086B8  38C00001  li         r6, 1
0x929086BC  7FA5EB78  mr         r5, r29
0x929086C0  7FC4F378  mr         r4, r30
0x929086C4  7FE3FB78  mr         r3, r31
0x929086C8  4BFFFE21  bl         0x929084e8
0x929086CC  2C030000  cmpwi      r3, 0
0x929086D0  3BC00001  li         r30, 1
0x929086D4  40820008  bne        0x929086dc
0x929086D8  3BC00000  li         r30, 0
0x929086DC  2F1C0000  cmpwi      cr6, r28, 0
0x929086E0  419A0014  beq        cr6, 0x929086f4
0x929086E4  38A00000  li         r5, 0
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
