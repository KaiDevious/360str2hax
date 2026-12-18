# 59 — ContentExplorer dashboard imports resolved against retail 17559

**Method:** verified XEX decode, dashboard ordinal-export resolution, ContentExplorer PDATA function map, and direct PPC branch-and-link call-site scan.

- Dashboard source SHA-256: `3ad8f38d070eaf63cadac0697e3e8802c565cbfd0825a485347c5d718014f927`
- Dashboard decoded SHA-256: `06a8446849184331dc1b513a894c08ad3f160dcec8473f70cdcae9f54b7c86f9`
- ContentExplorer source SHA-256: `6ef972c81031f2b557bf9510afeaddc42145bc29b9a0eeddefd980ca52d51ea1`
- ContentExplorer decoded SHA-256: `ffb64d56258c99317a836459b0c4438c408c5ee6c1ceb4e85c1f8c8174b1fa1f`
- ContentExplorer PDATA functions: 59

| Dashboard ordinal | Dashboard target | Section | Containing function | ContentExplorer direct call sites |
|---|---:|---|---|---:|
| `0x2C84` | `0x928F1F40` | .text | not in PDATA | 2 |
| `0x2CAE` | `0x92908658` | .text | not in PDATA | 1 |
| `0x2CCF` | `0x9290D3F8` | .text | not in PDATA | 1 |

## Call-site details

### 0x2C84 → 0x928F1F40

- Caller `0x9B102050`, call instruction `0x9B1020B0`, thunk `0x9B106300`.
- Caller `0x9B102050`, call instruction `0x9B102104`, thunk `0x9B106300`.

### 0x2CAE → 0x92908658

- Caller `0x9B102050`, call instruction `0x9B1020E0`, thunk `0x9B1062E0`.

### 0x2CCF → 0x9290D3F8

- Caller `0x9B102050`, call instruction `0x9B1020D0`, thunk `0x9B1062F0`.

## Limits

- Direct-call scanning finds statically encoded PPC branch-and-link calls to import thunks; indirect calls and runtime-only dispatch are not covered.
- Resolved export addresses identify dashboard targets, but names require symbol evidence or further disassembly.
- This is static analysis only; it does not test or modify the retail console.

This report resolves the import targets but does not by itself establish their semantic names or prove that they parse Marketplace XML.
