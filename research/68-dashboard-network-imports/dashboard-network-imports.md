# Retail 17559 dashboard network import trace

- Source SHA-256: `3ad8f38d070eaf63cadac0697e3e8802c565cbfd0825a485347c5d718014f927`
- Decoded SHA-256: `06a8446849184331dc1b513a894c08ad3f160dcec8473f70cdcae9f54b7c86f9`
- PDATA functions: 28350

| Import | Ordinal | Direct calls | Thunk slots |
|---|---:|---:|---:|
| NetDll_XNetConnect | `0x0041` | 0 | 0x9293AEFC |
| NetDll_XNetDnsLookup | `0x0043` | 0 | 0x9293AF1C |
| NetDll_XNetDnsRelease | `0x0044` | 0 | 0x9293AF2C |
| NetDll_XNetDnsReverseLookup | `0x0055` | 0 | 0x9293CCDC |
| NetDll_XNetDnsReverseRelease | `0x0056` | 0 | 0x9293CCEC |
| NetDll_XHttpStartup | `0x00C9` | 0 | 0x9293AF7C |
| NetDll_XHttpShutdown | `0x00CA` | 0 | 0x9293AF8C |
| NetDll_XHttpOpen | `0x00CB` | 0 | 0x9293AF9C |
| NetDll_XHttpCloseHandle | `0x00CC` | 0 | 0x9293AFAC |
| NetDll_XHttpConnect | `0x00CD` | 0 | 0x9293AFBC |
| NetDll_XHttpSetStatusCallback | `0x00CE` | 0 | 0x9293AFCC |
| NetDll_XHttpOpenRequest | `0x00CF` | 0 | 0x9293AFDC |
| NetDll_XHttpOpenRequestUsingMemory | `0x00D0` | 1 | 0x9293AFEC |
| NetDll_XHttpSendRequest | `0x00D1` | 0 | 0x9293AFFC |
| NetDll_XHttpReceiveResponse | `0x00D2` | 0 | 0x9293B00C |
| NetDll_XHttpQueryHeaders | `0x00D3` | 0 | 0x9293B01C |
| NetDll_XHttpReadData | `0x00D4` | 0 | 0x9293B02C |
| NetDll_XHttpWriteData | `0x00D5` | 0 | 0x9293B03C |
| NetDll_XHttpQueryOption | `0x00D6` | 0 | 0x9293B04C |
| NetDll_XHttpSetOption | `0x00D7` | 0 | 0x9293B05C |
| NetDll_XHttpDoWork | `0x00D8` | 0 | 0x9293B06C |
| NetDll_XHttpCrackUrlW | `0x00DB` | 0 | 0x9293CD0C |
| NetDll_XHttpCrackUrl | `0x00DC` | 0 | 0x9293CD1C |

## NetDll_XHttpOpenRequestUsingMemory (0x00D0)

- Caller `0x92247B60`, function `0x92247B60`, call `0x92247BA0`.

```asm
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
```

## Limits

- Only statically encoded direct branch-and-link calls to import thunks are counted; indirect dispatch, callbacks, and dynamically resolved APIs may be missed.
- An imported API or call site is not itself a vulnerability.
- This is static analysis; no DNS response is injected and no console behavior is tested.
