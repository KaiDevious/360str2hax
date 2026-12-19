# Retail 17559 XHTTP wrapper caller trace

- Dashboard source SHA-256: 3ad8f38d070eaf63cadac0697e3e8802c565cbfd0825a485347c5d718014f927
- Dashboard decoded SHA-256: 06a8446849184331dc1b513a894c08ad3f160dcec8473f70cdcae9f54b7c86f9
- Wrapper: 0x92247B60
- Direct callers: 2

## Wrapper disassembly

~~~asm
0x92247B60  mflr     r12
0x92247B64  stw      r12, -8(r1)
0x92247B68  std      r31, -0x10(r1)
0x92247B6C  stwu     r1, -0x70(r1)
0x92247B70  mr       r11, r10
0x92247B74  lwz      r31, 0xc4(r1)
0x92247B78  mr       r10, r9
0x92247B7C  mr       r9, r8
0x92247B80  stw      r11, 0x54(r1)
0x92247B84  mr       r8, r7
0x92247B88  mr       r7, r6
0x92247B8C  mr       r6, r5
0x92247B90  stw      r31, 0x5c(r1)
0x92247B94  mr       r5, r4
0x92247B98  mr       r4, r3
0x92247B9C  li       r3, 1
0x92247BA0  bl       0x9293afec
0x92247BA4  addi     r1, r1, 0x70
0x92247BA8  lwz      r12, -8(r1)
0x92247BAC  mtlr     r12
0x92247BB0  ld       r31, -0x10(r1)
0x92247BB4  blr      
~~~

## Upstream callers

### 0x92436F28 at 0x92436FA8

~~~asm
0x92436F48  cmpwi    cr6, r11, 0
0x92436F4C  beq      cr6, 0x92436f5c
0x92436F50  lis      r3, -0x8000
0x92436F54  ori      r3, r3, 0xffff
0x92436F58  b        0x9243734c
0x92436F5C  li       r24, 0
0x92436F60  addi     r28, r31, 0x124c
0x92436F64  stw      r24, 0x124c(r31)
0x92436F68  stw      r24, 0x1254(r31)
0x92436F6C  bl       0x92191998
0x92436F70  stw      r3, 0x1258(r31)
0x92436F74  stw      r24, 0x1250(r31)
0x92436F78  lis      r10, -0x6dfe
0x92436F7C  stb      r24, 0x125c(r31)
0x92436F80  lis      r11, -0x6dfc
0x92436F84  lwz      r3, 0x2e84(r31)
0x92436F88  addi     r4, r10, -0x5700
0x92436F8C  addi     r6, r11, 0x427c
0x92436F90  stw      r24, 0x54(r1)
0x92436F94  li       r10, 0x2500
0x92436F98  addi     r9, r31, 0x3750
0x92436F9C  li       r8, 0
0x92436FA0  li       r7, 0
0x92436FA4  addi     r5, r31, 0x844
0x92436FA8  bl       0x92247b60
0x92436FAC  lis      r26, -0x7ff9
0x92436FB0  stw      r3, 0x2e88(r31)
0x92436FB4  cmplwi   r3, 0
0x92436FB8  beq      0x92436fc4
0x92436FBC  mr       r29, r24
0x92436FC0  b        0x92436ff8
0x92436FC4  bl       0x92192490
0x92436FC8  stw      r3, 0x2f28(r31)
0x92436FCC  cmplwi   r3, 0
0x92436FD0  bne      0x92436fdc
0x92436FD4  mr       r3, r24
0x92436FD8  b        0x92436fec
0x92436FDC  cmpwi    cr6, r3, 0
0x92436FE0  ble      cr6, 0x92436fec
0x92436FE4  clrlwi   r11, r3, 0x10
0x92436FE8  or       r3, r11, r26
0x92436FEC  mr       r29, r3
0x92436FF0  cmpwi    cr6, r3, 0
0x92436FF4  blt      cr6, 0x9243703c
0x92436FF8  lis      r11, -0x6dbd
0x92436FFC  lwz      r3, 0x2e88(r31)
0x92437000  li       r6, 0
0x92437004  li       r5, -1
0x92437008  addi     r4, r11, 0x61f8
~~~

### 0x9288C670 at 0x9288C780

~~~asm
0x9288C720  stw      r31, 0xc(r23)
0x9288C724  mr       r11, r27
0x9288C728  lwz      r9, 0x28(r31)
0x9288C72C  rlwimi   r9, r30, 0x1b, 0x1f, 0x1f
0x9288C730  stw      r9, 0x28(r31)
0x9288C734  beq      0x9288c73c
0x9288C738  lis      r11, 0x400
0x9288C73C  rlwinm.  r10, r30, 0, 0x1c, 0x1c
0x9288C740  beq      0x9288c748
0x9288C744  oris     r11, r11, 0x100
0x9288C748  rlwinm   r9, r30, 0, 0x1e, 0x1e
0x9288C74C  stw      r11, 0x54(r1)
0x9288C750  lis      r8, -0x6df8
0x9288C754  lwz      r3, 4(r23)
0x9288C758  subfic   r9, r9, 0
0x9288C75C  lwz      r10, 0x13c(r1)
0x9288C760  addi     r6, r8, -0x460
0x9288C764  lwz      r9, 0x134(r1)
0x9288C768  subfe    r11, r7, r7
0x9288C76C  li       r8, 0
0x9288C770  and      r6, r11, r6
0x9288C774  li       r7, 0
0x9288C778  mr       r5, r28
0x9288C77C  mr       r4, r29
0x9288C780  bl       0x92247b60
0x9288C784  or.      r29, r3, r3
0x9288C788  bne      0x9288c7ac
0x9288C78C  bl       0x92192490
0x9288C790  cmpwi    r3, 0
0x9288C794  bgt      0x9288c7a0
0x9288C798  mr       r30, r3
0x9288C79C  b        0x9288c8a0
0x9288C7A0  clrlwi   r11, r3, 0x10
0x9288C7A4  oris     r30, r11, 0x8007
0x9288C7A8  b        0x9288c8a0
0x9288C7AC  lis      r11, -0x6d77
0x9288C7B0  li       r6, 0
0x9288C7B4  li       r5, -1
0x9288C7B8  addi     r4, r11, -0x3d18
0x9288C7BC  mr       r3, r29
0x9288C7C0  bl       0x92247b20
0x9288C7C4  rlwinm.  r11, r30, 0, 0x1b, 0x1b
0x9288C7C8  beq      0x9288c7f0
0x9288C7CC  li       r11, 0x10
0x9288C7D0  li       r6, 4
0x9288C7D4  stw      r11, 0x60(r1)
0x9288C7D8  addi     r5, r1, 0x60
0x9288C7DC  li       r4, 0x3f
0x9288C7E0  mr       r3, r29
~~~

## Limits

- Only direct PPC branch-and-link callers are included; indirect calls, callback registration, and runtime dispatch may be missed.
- The wrapper's import target and callers do not prove that a response parser is reachable or vulnerable.
- Static analysis only; no console or network behavior is modified.
