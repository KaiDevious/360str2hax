# 72 — MP.Core xParseXml-adjacent function and object-construction path

**Status:** static function body and direct internal call chain inspected; semantic identity remains a candidate, not confirmed XML parsing.  
**Target:** retail Xbox 360 dashboard 17559, pinned `Dash.MP.Core.xex`.  
**Method:** offline review of the MP.Core pointer-function disassembly and pointer-context tables in workflow artifact `17321872655` (run `50518675059`). No console-side experiment was performed.

## The table association

The MP.Core string-pointer context contains:

- `0x9EC4CEE4` → pointer value `0x9EBF8DAC`, within the string beginning at `0x9EBF8DAA` (`xParseXml`).
- Immediately following word `0x9EC4CEE8` → `0x9EC19DC0`, an exact PDATA function start.
- Following word `0x9EC4CEEC` → `0xFFFFFFFF`.

This is a strong adjacent string/function-pointer table candidate. It does not by itself prove that the function is called for every XML document, that it parses Marketplace response data, or even that the string is a parser-registration key rather than a generic method/property name.

## Function 0x9EC19DC0

The complete 192-byte PDATA body shows this sequence:

1. Calls dashboard helper import stub `0x9EC48748`.
2. Calls helper `0x9EC48638` with selector `1`.
3. Calls helper `0x9EC48558` with selector `1`, then checks whether the returned value equals `5`.
4. Initializes a local output pointer and calls `0x9EC19D28`.
5. Checks the returned object pointer.
6. Calls `0x9EC1A7A0` with that object, the original context, and a constant flag `1`.
7. Calls helper `0x9EC48928` with the original context and constructed object.

No direct call to an XAM XML-download or XHTTP API appears in this function. Its body is consistent with a higher-level adapter that retrieves/configures a structured object and passes it to a helper, but the exact semantics of the imported helper APIs and caller-provided context must be resolved before naming it a parser.

## Object construction helper 0x9EC19D28

The 148-byte function:

- Requests an allocation of `0x28E0` bytes through `0x9EC37078`.
- If allocation succeeds, calls `0x9EC1A510` to initialize the object.
- Calls dashboard property/object helpers `0x9EC48958` and `0x9EC48948`.
- Loads the object's first virtual-table pointer and calls its second entry indirectly.
- Stores the object pointer through the caller-provided output pointer.

This proves a structured object is allocated, initialized, configured through generic property helpers, and subjected to an indirect virtual call. It does not prove that the object contains XML response bytes.

## Follow-on helper 0x9EC1A7A0

The 304-byte function:

- Calls `0x9EC1A1F0` to initialize an internal list-like structure at object offset `+0x28D8`.
- Calls `0x9EC1A648` and `0x9EC19ED8` to configure the object.
- Allocates a 16-byte helper object and calls `0x9EC1D310`.
- Stores that helper at object offset `+0x28C8`.
- Calls `0x9EC1C938` with fields derived from offsets `+0x28C8`, `+0x28D8`, and `+0x28DC`.
- Loads the first object's vtable and invokes its first virtual method indirectly.

The related `0x9EC1C938` helper stores arguments at offsets `+0x950`, `+0x954`, `+0x958`, and `+0x95C`, initializes a linked structure at `+0x968`, and returns success. These offsets are local to this MP.Core object and should not be confused with the unrelated XAM XML-download object's similarly named offsets.

## What this establishes—and what it does not

**Established:**

- The `xParseXml` string is adjacent to a pointer to function `0x9EC19DC0` in a data table.
- The function is a real PDATA function and its body can be traced.
- It creates/configures a structured object through `0x9EC19D28` and `0x9EC1A7A0`, including indirect virtual dispatch.
- Its direct body does not call the XAM XmlDownload/XHTTP APIs.

**Not established:**

- That `0x9EC19DC0` is the XML parser implementation.
- That the string/pointer table is used by Marketplace's live request path.
- That the object receives network response bytes.
- That the object is attacker-controlled, has a memory-safety flaw, or enables code execution.

## Next static targets

1. Resolve the exact dashboard export names/signatures behind `0x9EC48748`, `0x9EC48638`, `0x9EC48558`, `0x9EC48928`, `0x9EC48958`, and `0x9EC48948` from the pinned dashboard export map.
2. Find code references to the table region around `0x9EC4CEE4`, including non-`lis/addi` address construction and indirect dispatch.
3. Trace callers and registration/lookup paths for `0x9EC19DC0`; the existing direct-call scan found no ordinary direct callers, which is compatible with table-based invocation but does not prove it.
4. Trace MP.Core's catalog request builder and determine whether its response object reaches this adapter.
5. Keep the XAM XmlDownload path separate unless a real cross-component call or shared-buffer path is found.

No malformed response, production endpoint rewrite, or console test was performed.
