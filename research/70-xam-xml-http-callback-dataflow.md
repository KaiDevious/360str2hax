# 70 — Retail 17559 XML download HTTP callback and continuation data flow

**Status:** confirmed static XAM transport/data-flow chain; Marketplace caller linkage remains unproven.  
**Target:** retail Xbox 360 XAM from system update 17559.  
**Method:** offline static disassembly of pinned retail XAM. No console traffic was redirected or modified.

## Input identity

- PIRS SHA-256: `8119312192ad3ac41345336c6302a97bc471af2ab6689f04ffe92e9e07bc7c45`
- Extracted `$flash_xam.xex` SHA-256: `78b3dbd8ae866f4258f5444205486ea9f8451afaa30f469c875dcf345f828467`
- Decoded XAM SHA-256: `f9e44cd6f4b04875ddc5a3b8fd519785ba2b0488b1c4622f818b740ba4064313`
- Image base: `0x815F0000`

## End-to-end XAM XML-download setup

### 1. Export and object creation

`NetDll_XmlDownloadStart` is XAM ordinal `0x0097`, at `0x81776B20`. Its wrapper forwards to `0x81776A18`.

`0x81776A18`:
- Checks the input structure size and selects the corresponding field layout.
- Allocates a `0x95C`-byte object with allocation tag `'XXML'`.
- Calls `0x817782F0` to initialize the main XML-download object and its nested response object.
- Calls `0x81778408`, which enters `0x81778768` with the nested object at main-object offset `+0x904`.

`0x817782F0` initializes:
- The main object with vtable pointer `0x81600B1C` through `0x81777AF8`.
- The nested object at `main + 0x904` with vtable pointer `0x81600B78` through `0x81778658`.

### 2. XHTTP session and callback registration

Function `0x81778768` performs the XHTTP setup. The retail XAM ordinal table maps the relevant exports as follows:

| XAM ordinal | API | XAM address |
|---:|---|---:|
| `0xCB` | `NetDll_XHttpOpen` | `0x8176BC90` |
| `0xCE` | `NetDll_XHttpSetStatusCallback` | `0x8176BCD8` |
| `0xCD` | `NetDll_XHttpConnect` | `0x8176BCC0` |
| `0xCF` | `NetDll_XHttpOpenRequest` | `0x8176C138` |
| `0xD1` | `NetDll_XHttpSendRequest` | `0x8176BD80` |
| `0xD2` | `NetDll_XHttpReceiveResponse` | `0x8176BD98` |
| `0xD3` | `NetDll_XHttpQueryHeaders` | `0x8176BDB0` |
| `0xD4` | `NetDll_XHttpReadData` | `0x8176BDC8` |

The XML-download setup:
- Opens an XHTTP session.
- Registers callback address **`0x817786A8`** using `NetDll_XHttpSetStatusCallback`.
- Supplies notification flags `0x007A0000`.
- Connects and opens the request.
- Queries response metadata (query index `0x59` in the observed setup).
- Sends the request with the nested XML response object as the request context.

The callback target is calculated directly by the caller:
`lis r11, -0x7e88; addi r5, r11, -0x7958` → `r5 = 0x817786A8`.

### 3. Context is retained through the asynchronous XHTTP request

`0x81772978` initializes the internal XHTTP request object. It copies:
- Session callback pointer from session offset `+4` to request offset `+0x0C`.
- Session notification flags from session offset `+8` to request offset `+0x10`.
- Session pointer to request offset `+0x1C`.

The XML transfer call passes the nested XML response object as the request context. `0x81770FE0` stores that context at request offset `+0xDC`.

This establishes a static data-flow connection from the XML-download object to the asynchronous XHTTP callback context.

### 4. Response-read callback

`0x817726A8` is the XHTTP response-body read path. In the inspected buffered-read branch it calls `0x81770E70` with the caller's buffer pointer and read length.

`0x81770E70`:
- Uses the internal request's registered callback pointer at `+0x0C`.
- Retrieves the saved application context from `+0xDC`.
- Calls the callback with the context, status value `0x00080000`, buffer pointer, and byte count.

The value `0x00080000` matches the standard WinHTTP `READ_COMPLETE` status. The WinHTTP callback contract describes the status-information pointer as the buffer supplied to the read operation and the status-information length as the number of bytes read. This is corroborating API-shape evidence, not a claim that the Xbox XHTTP implementation is identical in every detail:
- https://learn.microsoft.com/en-us/windows/win32/api/winhttp/nc-winhttp-winhttp_status_callback
- https://learn.microsoft.com/en-us/windows/win32/api/winhttp/nf-winhttp-winhttpreaddata
- https://github.com/libgit2/libgit2/blob/main/deps/winhttp/winhttp.h

Callback `0x817786A8` receives those arguments. It stores the byte count from `r7` at context offset `+0x28` and updates the context status/error field at `+0x0C`. For status `0x20`, it reads an additional status-information field and constructs an HRESULT-like value; for other statuses it clears the error field.

The callback does not itself parse the body. It records the completion result and byte count for the continuation state machine.

### 5. XmlDownloadContinue consumes the response state

`NetDll_XmlDownloadContinue` is ordinal `0x0098`, wrapper at `0x817769B8`. It forwards its object and output arguments to **`0x817784E0`**.

`0x817784E0`:
- Checks the XML-download state at main-object offset `+0x948`.
- Calls `0x81778A48` with the nested object at `main + 0x904`.
- Checks the received-byte total at main-object offset `+0x944` and the processed-byte count at `+0x954`.
- Marks the state complete when the counts match; otherwise it stores an error/state result.

`0x81778A48` is a 692-byte PDATA function and is the nested response object's HTTP state machine. Its inspected operations include:
- Checking nested state fields at `+8` and `+0x0C`.
- Calling `NetDll_XHttpReceiveResponse` (`0x8176BD98`).
- Querying response headers through `NetDll_XHttpQueryHeaders` (`0x8176BDB0`).
- Calling `NetDll_XHttpReadData` (`0x8176BDC8`).
- Tracking callback-reported bytes at `+0x28`, cumulative bytes at `+0x40`, expected/remaining length at `+0x24`, and a size/capacity boundary at `+0x3C`.
- Using the nested object's second vtable entry at `0x81600B7C`, which resolves to `0x81778700`, a helper that advances a pointer stored through its argument.

The inspected state machine clamps a read to the known remaining length when one is available and checks the cumulative byte count against the stored boundary when the length is unknown. No overflow is confirmed in this trace.

The related public accessors are also simple field reads:
- `NetDll_XmlDownloadGetParseTime` (`0x009A`) returns main-object offset `+0x958`.
- `NetDll_XmlDownloadGetReceivedDataSize` (`0x009B`) returns main-object offset `+0x944`.

## What this establishes

The following static chain is now supported by retail 17559 disassembly:

`XmlDownloadStart` → XHTTP session + callback registration → XHTTP request with nested XML context → response read → `READ_COMPLETE` callback with buffer and length → `XmlDownloadContinue` → nested HTTP read/state machine.

This is materially stronger than merely finding HTTP/XML strings or an isolated parser-adjacent vtable. The XAM XML-download API demonstrably wires a context object into XHTTP and has a continuation path that receives response data through XHTTP reads.

## What it does not establish

- It does **not** prove that Marketplace or `marketplace-xb.xboxlive.com` uses `NetDll_XmlDownloadStart`.
- It does **not** prove that the Marketplace catalog response reaches this particular XAM API.
- It does **not** prove the data is accepted by the separate MP.Core `xParseXml` path.
- It does **not** identify a memory-safety flaw or establish attacker-controlled code execution.
- The callback stores the read length/status; the actual data is written into the read buffer. The relationship between that buffer and any higher-level Marketplace parser still requires tracing.

The NextDNS deny test only establishes that `marketplace-xb.xboxlive.com` is functionally relevant to the tested Marketplace flow. It is not a link to this XML-download API.

## Next static tasks

1. Trace the caller and consumer of the response buffer after `0x81778A48` returns.
2. Trace the main-object methods at vtable `0x81600B1C` and establish whether the primary object parses the downloaded bytes or manages a separate stream.
3. Search all relevant dashboard modules for imports/calls to `NetDll_XmlDownloadStart` and `NetDll_XHttpSetStatusCallback`, especially ContentExplorer and Marketplace components.
4. Separately trace MP.Core's `xParseXml` table association and prove or disprove a call/data-flow link to the XAM XML-download path.
5. Continue auditing bounds, state transitions, callback lifetime, cancellation, and buffer ownership. No malformed-response or production DNS test is justified yet.

## Evidence conclusion

**Confirmed static XAM transport path:** XHTTP response bytes are read into a caller buffer and a `READ_COMPLETE` callback receives the associated context, buffer pointer, and byte count. `XmlDownloadContinue` then advances a state machine that invokes XHTTP response/read APIs and tracks received/processed lengths.

**Still not demonstrated:** Marketplace uses this API, MP.Core's parser consumes these bytes, a vulnerability exists, or a DNS-only exploit can be achieved.

No console test, production endpoint rewrite, malformed response, or network injection was performed.
