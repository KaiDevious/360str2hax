# 63 — MP.Core Marketplace string cross-references

- Verified source SHA-256: `b47f40d0e53fdb887b8a289c95e955fd81e2165354453a1becb129ec75829631`
- Verified decoded SHA-256: `3d94b453651177ed66a7e3a1dc9df1cffb7716c327333552f4583ba6566c4257`
- PDATA functions scanned: 1174
- Candidate strings: 184
- Instruction-pair references: 12
- Functions with references: 12
- Aligned pointer hits: 39

## Important string references

- `0x9EBF16A4`: `QueryResult`
- `0x9EBF1BF0`: `HttpGet`
- `0x9EBF1C04`: `HttpPost`
- `0x9EBF26CC`: `/marketplacecatalog/v1/product`
- `0x9EBF26EC`: `/Catalog/Catalog.asmx/Query`
- `0x9EBF27E8`: `FindGameOffers`
- `0x9EBF27F8`: `FindGames`
- `0x9EC570CC`: `/Catalog/Catalog.asmx/Query?%s`
- `0x9EC570EC`: `/Catalog/Catalog.asmx/Query`

## Referencing functions

### Function `0x9EC0A6F0`
- `0x9EC0A738`: references `0x9EBF41D8` (GetResponse) via lis/addi.

### Function `0x9EC0A880`
- `0x9EC0A8C8`: references `0x9EBF41D8` (GetResponse) via lis/addi.

### Function `0x9EC16128`
- `0x9EC16198`: references `0x9EBF7F2C` (http://xboxlive.com) via lis/addi.

### Function `0x9EC164C8`
- `0x9EC165B4`: references `0x9EBF7F2C` (http://xboxlive.com) via lis/addi.

### Function `0x9EC16660`
- `0x9EC1674C`: references `0x9EBF7F2C` (http://xboxlive.com) via lis/addi.

### Function `0x9EC167F8`
- `0x9EC16910`: references `0x9EBF7F2C` (http://xboxlive.com) via lis/addi.

### Function `0x9EC16D98`
- `0x9EC16E08`: references `0x9EBF7F2C` (http://xboxlive.com) via lis/addi.

### Function `0x9EC16EF0`
- `0x9EC16FC8`: references `0x9EBF7F2C` (http://xboxlive.com) via lis/addi.

### Function `0x9EC17060`
- `0x9EC170E0`: references `0x9EBF7F2C` (http://xboxlive.com) via lis/addi.

### Function `0x9EC172B8`
- `0x9EC173D8`: references `0x9EBF7F2C` (http://xboxlive.com) via lis/addi.

### Function `0x9EC17420`
- `0x9EC17504`: references `0x9EBF7F2C` (http://xboxlive.com) via lis/addi.

### Function `0x9EC17578`
- `0x9EC17660`: references `0x9EBF7F2C` (http://xboxlive.com) via lis/addi.

## Limits

- The scan recognizes only common lis/addis followed by addi/ori sequences within four decoded instructions; other compiler sequences and register copies can be missed.
- Aligned pointer scan finds data words that numerically point into string bytes; it does not prove the pointer is read as a string.
- A static code reference does not prove the function executes in Marketplace browsing or identifies a live network endpoint.
- No HTTP response buffers, parser calls, or vulnerability are established by this pass.

This is a candidate static cross-reference report. It is not a complete PPC data-flow analysis or a runtime request/parser trace.
