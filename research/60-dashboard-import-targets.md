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

## ordinal_0x2CAE_tail_target — 0x929084E8

```asm
0x929084B8  3880FFFD  li         r4, -3
0x929084BC  4BFD7D75  bl         0x928e0230
0x929084C0  3880FFFE  li         r4, -2
0x929084C4  7FE3FB78  mr         r3, r31
0x929084C8  4BFD6E89  bl         0x928df350
0x929084CC  38600000  li         r3, 0
0x929084D0  38210070  addi       r1, r1, 0x70
0x929084D4  8181FFF8  lwz        r12, -8(r1)
0x929084D8  7D8803A6  mtlr       r12
0x929084DC  EBC1FFE8  ld         r30, -0x18(r1)
0x929084E0  EBE1FFF0  ld         r31, -0x10(r1)
0x929084E4  4E800020  blr        
0x929084E8  7D8802A6  mflr       r12  ; <— import target
0x929084EC  4B890729  bl         0x92198c14
0x929084F0  9421FB20  stwu       r1, -0x4e0(r1)
0x929084F4  3AE00000  li         r23, 0
0x929084F8  7C791B78  mr         r25, r3
0x929084FC  92E10050  stw        r23, 0x50(r1)
0x92908500  7C832378  mr         r3, r4
0x92908504  7CBA2B78  mr         r26, r5
0x92908508  38A00000  li         r5, 0
0x9290850C  38810050  addi       r4, r1, 0x50
0x92908510  7CD83378  mr         r24, r6
0x92908514  4B8F931D  bl         0x92201830
0x92908518  2C030000  cmpwi      r3, 0
0x9290851C  4180011C  blt        0x92908638
0x92908520  80610050  lwz        r3, 0x50(r1)
0x92908524  4B8F8525  bl         0x92200a48
0x92908528  7C7B1B79  or.        r27, r3, r3
0x9290852C  7EFCBB78  mr         r28, r23
0x92908530  41820104  beq        0x92908634
0x92908534  3D209214  lis        r9, -0x6dec
0x92908538  3D409200  lis        r10, -0x6e00
0x9290853C  3D609201  lis        r11, -0x6dff
0x92908540  3BC9C950  addi       r30, r9, -0x36b0
0x92908544  3BEA41D0  addi       r31, r10, 0x41d0
0x92908548  3BAB8170  addi       r29, r11, -0x7e90
0x9290854C  39600104  li         r11, 0x104
0x92908550  80610050  lwz        r3, 0x50(r1)
0x92908554  39200000  li         r9, 0
0x92908558  91610054  stw        r11, 0x54(r1)
0x9290855C  39000000  li         r8, 0
0x92908560  38E00000  li         r7, 0
0x92908564  38C10054  addi       r6, r1, 0x54
0x92908568  38A10280  addi       r5, r1, 0x280
0x9290856C  7F84E378  mr         r4, r28
0x92908570  4B8F84F9  bl         0x92200a68
0x92908574  2C030000  cmpwi      r3, 0
```

## ordinal_0x2C84_log_helper — 0x9293A5FC

```asm
0x9293A5CC  01010016  .byte      0x01, 0x01, 0x00, 0x16
0x9293A5D0  02010016  .byte      0x02, 0x01, 0x00, 0x16
0x9293A5D4  7D6903A6  mtctr      r11
0x9293A5D8  4E800420  bctr       
0x9293A5DC  01010028  .byte      0x01, 0x01, 0x00, 0x28
0x9293A5E0  02010028  .byte      0x02, 0x01, 0x00, 0x28
0x9293A5E4  7D6903A6  mtctr      r11
0x9293A5E8  4E800420  bctr       
0x9293A5EC  010100C6  .byte      0x01, 0x01, 0x00, 0xc6
0x9293A5F0  020100C6  .byte      0x02, 0x01, 0x00, 0xc6
0x9293A5F4  7D6903A6  mtctr      r11
0x9293A5F8  4E800420  bctr       
0x9293A5FC  0101013A  .byte      0x01, 0x01, 0x01, 0x3a  ; <— import target
0x9293A600  0201013A  .byte      0x02, 0x01, 0x01, 0x3a
0x9293A604  7D6903A6  mtctr      r11
0x9293A608  4E800420  bctr       
0x9293A60C  010100CF  .byte      0x01, 0x01, 0x00, 0xcf
0x9293A610  020100CF  .byte      0x02, 0x01, 0x00, 0xcf
0x9293A614  7D6903A6  mtctr      r11
0x9293A618  4E800420  bctr       
0x9293A61C  010100C4  .byte      0x01, 0x01, 0x00, 0xc4
0x9293A620  020100C4  .byte      0x02, 0x01, 0x00, 0xc4
0x9293A624  7D6903A6  mtctr      r11
0x9293A628  4E800420  bctr       
0x9293A62C  01010083  .byte      0x01, 0x01, 0x00, 0x83
0x9293A630  02010083  .byte      0x02, 0x01, 0x00, 0x83
0x9293A634  7D6903A6  mtctr      r11
0x9293A638  4E800420  bctr       
0x9293A63C  01010197  .byte      0x01, 0x01, 0x01, 0x97
0x9293A640  02010197  .byte      0x02, 0x01, 0x01, 0x97
0x9293A644  7D6903A6  mtctr      r11
0x9293A648  4E800420  bctr       
0x9293A64C  01010195  .byte      0x01, 0x01, 0x01, 0x95
0x9293A650  02010195  .byte      0x02, 0x01, 0x01, 0x95
0x9293A654  7D6903A6  mtctr      r11
0x9293A658  4E800420  bctr       
0x9293A65C  010100FD  .byte      0x01, 0x01, 0x00, 0xfd
0x9293A660  020100FD  .byte      0x02, 0x01, 0x00, 0xfd
0x9293A664  7D6903A6  mtctr      r11
0x9293A668  4E800420  bctr       
0x9293A66C  010100F7  .byte      0x01, 0x01, 0x00, 0xf7
0x9293A670  020100F7  .byte      0x02, 0x01, 0x00, 0xf7
0x9293A674  7D6903A6  mtctr      r11
0x9293A678  4E800420  bctr       
0x9293A67C  010100DF  .byte      0x01, 0x01, 0x00, 0xdf
0x9293A680  020100DF  .byte      0x02, 0x01, 0x00, 0xdf
0x9293A684  7D6903A6  mtctr      r11
0x9293A688  4E800420  bctr       
```

## ContentExplorer caller

The three imports are called from one ContentExplorer function at `0x9B102050`. This is its local startup-path disassembly; exact function boundaries are not inferred here.

```asm
0x9B102030  48000010  b          0x9b102040
0x9B102034  38800000  li         r4, 0
0x9B102038  48000119  bl         0x9b102150
0x9B10203C  38600001  li         r3, 1
0x9B102040  38210060  addi       r1, r1, 0x60
0x9B102044  8181FFF8  lwz        r12, -8(r1)
0x9B102048  7D8803A6  mtlr       r12
0x9B10204C  4E800020  blr        
0x9B102050  7D8802A6  mflr       r12  ; <— caller entry
0x9B102054  480002D5  bl         0x9b102328
0x9B102058  9421FD80  stwu       r1, -0x280(r1)
0x9B10205C  3D609B10  lis        r11, -0x64f0
0x9B102060  3D409B10  lis        r10, -0x64f0
0x9B102064  7C7F1B78  mr         r31, r3
0x9B102068  7CBD2B78  mr         r29, r5
0x9B10206C  7C872378  mr         r7, r4
0x9B102070  38AA0520  addi       r5, r10, 0x520
0x9B102074  38800103  li         r4, 0x103
0x9B102078  38610050  addi       r3, r1, 0x50
0x9B10207C  7CDC3378  mr         r28, r6
0x9B102080  80CB7344  lwz        r6, 0x7344(r11)
0x9B102084  480041BD  bl         0x9b106240
0x9B102088  3D609B10  lis        r11, -0x64f0
0x9B10208C  2C030000  cmpwi      r3, 0
0x9B102090  3BCB04D0  addi       r30, r11, 0x4d0
0x9B102094  41810020  bgt        0x9b1020b4
0x9B102098  3C808000  lis        r4, -0x8000
0x9B10209C  7FC5F378  mr         r5, r30
0x9B1020A0  38E00000  li         r7, 0
0x9B1020A4  38C00030  li         r6, 0x30
0x9B1020A8  6084FFFF  ori        r4, r4, 0xffff
0x9B1020AC  7FE3FB78  mr         r3, r31
0x9B1020B0  48004251  bl         0x9b106300
0x9B1020B4  39600000  li         r11, 0
0x9B1020B8  2B1D0000  cmplwi     cr6, r29, 0
0x9B1020BC  B1610256  sth        r11, 0x256(r1)
0x9B1020C0  419A0014  beq        cr6, 0x9b1020d4
0x9B1020C4  38A10050  addi       r5, r1, 0x50
0x9B1020C8  7FA4EB78  mr         r4, r29
0x9B1020CC  7FE3FB78  mr         r3, r31
0x9B1020D0  48004221  bl         0x9b1062f0
0x9B1020D4  7F85E378  mr         r5, r28
0x9B1020D8  38810050  addi       r4, r1, 0x50
0x9B1020DC  7FE3FB78  mr         r3, r31
0x9B1020E0  48004201  bl         0x9b1062e0
0x9B1020E4  2C030000  cmpwi      r3, 0
0x9B1020E8  40820020  bne        0x9b102108
0x9B1020EC  3C808000  lis        r4, -0x8000
0x9B1020F0  7FC5F378  mr         r5, r30
0x9B1020F4  38E00000  li         r7, 0
0x9B1020F8  38C0003D  li         r6, 0x3d
0x9B1020FC  6084FFFF  ori        r4, r4, 0xffff
0x9B102100  7FE3FB78  mr         r3, r31
0x9B102104  480041FD  bl         0x9b106300
0x9B102108  38210280  addi       r1, r1, 0x280
0x9B10210C  4800026C  b          0x9b102378
0x9B102110  7D8802A6  mflr       r12
0x9B102114  9181FFF8  stw        r12, -8(r1)
0x9B102118  9421FFA0  stwu       r1, -0x60(r1)
0x9B10211C  3D609B10  lis        r11, -0x64f0
0x9B102120  3D409B10  lis        r10, -0x64f0
0x9B102124  38AB0548  addi       r5, r11, 0x548
0x9B102128  388A0540  addi       r4, r10, 0x540
0x9B10212C  38C00000  li         r6, 0
0x9B102130  4BFFFF21  bl         0x9b102050
0x9B102134  38600000  li         r3, 0
0x9B102138  38210060  addi       r1, r1, 0x60
0x9B10213C  8181FFF8  lwz        r12, -8(r1)
0x9B102140  7D8803A6  mtlr       r12
0x9B102144  4E800020  blr        
0x9B102148  9B106250  stb        r24, 0x6250(r16)
0x9B10214C  9B100F98  stb        r24, 0xf98(r16)
0x9B102150  7D8802A6  mflr       r12
0x9B102154  9181FFF8  stw        r12, -8(r1)
0x9B102158  FBC1FFE8  std        r30, -0x18(r1)
0x9B10215C  FBE1FFF0  std        r31, -0x10(r1)
0x9B102160  3BE1FF90  addi       r31, r1, -0x70
0x9B102164  9421FF90  stwu       r1, -0x70(r1)
0x9B102168  7CBE2B78  mr         r30, r5
0x9B10216C  90BF0094  stw        r5, 0x94(r31)
0x9B102170  2B040001  cmplwi     cr6, r4, 1
0x9B102174  409A0094  bne        cr6, 0x9b102208
0x9B102178  480012B1  bl         0x9b103428
0x9B10217C  2C030000  cmpwi      r3, 0
0x9B102180  4082000C  bne        0x9b10218c
0x9B102184  38600000  li         r3, 0
0x9B102188  48000044  b          0x9b1021cc
0x9B10218C  480004A5  bl         0x9b102630
0x9B102190  2C030000  cmpwi      r3, 0
0x9B102194  4082000C  bne        0x9b1021a0
0x9B102198  48001231  bl         0x9b1033c8
0x9B10219C  4BFFFFE8  b          0x9b102184
0x9B1021A0  480011B1  bl         0x9b103350
0x9B1021A4  2C030000  cmpwi      r3, 0
0x9B1021A8  4082003C  bne        0x9b1021e4
0x9B1021AC  480010C5  bl         0x9b103270
0x9B1021B0  2C030000  cmpwi      r3, 0
0x9B1021B4  40820030  bne        0x9b1021e4
0x9B1021B8  3D409B10  lis        r10, -0x64f0
0x9B1021BC  816A7348  lwz        r11, 0x7348(r10)
0x9B1021C0  396B0001  addi       r11, r11, 1
0x9B1021C4  916A7348  stw        r11, 0x7348(r10)
0x9B1021C8  38600001  li         r3, 1
0x9B1021CC  383F0070  addi       r1, r31, 0x70
0x9B1021D0  8181FFF8  lwz        r12, -8(r1)
0x9B1021D4  7D8803A6  mtlr       r12
0x9B1021D8  EBC1FFE8  ld         r30, -0x18(r1)
0x9B1021DC  EBE1FFF0  ld         r31, -0x10(r1)
```

## Data references

- `0x92135170`: ASCII `hr=0x%x location=%s:%d msg=%s...Failed to parse unicode string..e:\bt\1c10e6\core\private\flash\`; UTF-16BE `桲㴰砥砠汯捡瑩潮㴥猺╤⁭獧㴥猀 䙡楬敤⁴漠灡牳攠畮楣潤攠獴物湧 攺屢瑜ㅣ㄰收屣潲敜灲楶慴敜晬慳桜`.
- `0x9214C9D0`: ASCII `.%..@....%.(@....%..@.+..%.p@.7..%.P@.0..%.P@.-..%..@....%..@....%.0@....%..@....%..@.%..%.x@...`; UTF-16BE `鈥䀀ਃ鈥䀀ः鈥䀀⬃鈥䀀㜆鈥䀀〆鈥䀀ⴄ鈥䀀ฃ鈥䀀ᤅ鈥䀀᠅鈥䀀ጃ鈥䀀┃鈥䀀ᨅ`.
- `0x9214D82C`: ASCII `@....'J.@....'K0@....'K.@....'L @....'L.@....'M.@....'M.@....'N.@.'..'N.@....'O.@....'O.@....'P.`; UTF-16BE `䀀ᴃ鈧䪸䀀ᴃ鈧䬰䀀ᴃ鈧䮨䀀ᴃ鈧䰠䀀ᴃ鈧䲘䀀ᴃ鈧䴐䀀ᴃ鈧䶈䀀ᴃ鈧一䀀✃鈧亠䀀ᴃ鈧优䀀ᴃ鈧侐䀀ἃ鈧倐`.

## ContentExplorer referenced data

- `0x9B1004D0`: ASCII `e:\bt\16d5f6\core\private\flash\marketplace\dash\contentexplorer\src\main.cpp....s.e.c.t.i.o.n.:././.%.X.,.%.S..DashUI..UI......`; UTF-16BE `攺屢瑜ㄶ搵昶屣潲敜灲楶慴敜晬慳桜浡牫整灬慣敜摡獨屣潮瑥湴數灬潲敲屳牣屭慩渮捰瀀 section://%X,%S 䑡獨啉 啉   `.
- `0x9B100520`: ASCII `.s.e.c.t.i.o.n.:././.%.X.,.%.S..DashUI..UI......................................................................................`; UTF-16BE `section://%X,%S 䑡獨啉 啉   쀀   쀀   쀀   쀀   쀀   쀀   쀀 `.
- `0x9B100540`: ASCII `DashUI..UI......................................................................................................................`; UTF-16BE `䑡獨啉 啉   쀀   쀀   쀀   쀀   쀀   쀀   쀀   쀀   쀀   쀀`.
- `0x9B100548`: ASCII `UI..............................................................................................................................`; UTF-16BE `啉   쀀   쀀   쀀   쀀   쀀   쀀   쀀   쀀   쀀   쀀   `.
- `0x9B107344`: ASCII `................................................................................................................................`; UTF-16BE `                                                                `.

## Limits

- Disassembly windows are local instruction context, not proven function boundaries.
- PPC control-flow and indirect-call analysis is not complete.
- Instruction semantics must be traced through callers and data references before assigning API names.
