#!/usr/bin/env python3
"""Resolve retail 17559 XAM network dispatch tables and helper windows."""
import argparse
import hashlib
import json
import sys
from pathlib import Path
from capstone import Cs, CS_ARCH_PPC, CS_MODE_32, CS_MODE_BIG_ENDIAN

PIRS_SHA = "8119312192ad3ac41345336c6302a97bc471af2ab6689f04ffe92e9e07bc7c45"
XAM_SHA = "78b3dbd8ae866f4258f5444205486ea9f8451afaa30f469c875dcf345f828467"
TARGET_ORDINALS = {
    0x0043: "NetDll_XNetDnsLookup",
    0x0097: "NetDll_XmlDownloadStart",
    0x0098: "NetDll_XmlDownloadContinue",
    0x0099: "NetDll_XmlDownloadStop",
    0x009A: "NetDll_XmlDownloadGetParseTime",
    0x009B: "NetDll_XmlDownloadGetReceivedDataSize",
    0x00CB: "NetDll_XHttpOpen",
    0x00CE: "NetDll_XHttpSetStatusCallback",
    0x00CF: "NetDll_XHttpOpenRequest",
    0x00D0: "NetDll_XHttpOpenRequestUsingMemory",
    0x00D1: "NetDll_XHttpSendRequest",
    0x00D2: "NetDll_XHttpReceiveResponse",
    0x00D4: "NetDll_XHttpReadData",
    0x00DC: "NetDll_XHttpCrackUrl",
}
HELPERS = {
    0x8176A398: "XHTTP shared request dispatcher helper",
    0x8176BCD8: "XHttpSetStatusCallback implementation",
    0x8176BC90: "XHttpOpen implementation",
    0x8176BCC0: "XHttpConnect implementation",
    0x8176C138: "XHttpOpenRequest implementation",
    0x817786A8: "XML download XHTTP status callback",
    0x817784E0: "XML download continue state machine",
    0x81778A48: "XML download continue nested response processing helper",
    0x817769B8: "XML download continue export implementation",
    0x81772978: "XHTTP request object and session callback initialization",
    0x8176FC90: "XHTTP asynchronous completion callback dispatch",
    0x81770E70: "XHTTP response data callback dispatch",
    0x817726A8: "XHTTP response body read and callback path",
    0x81776A18: "XML download start helper",
    0x81775950: "XHTTP URL-cracking helper",
    0x8176F8D0: "XHTTP request construction / submission helper",
    0x81772CD8: "XHTTP request buffer allocation helper",
    0x81772978: "XHTTP caller-buffer initialization helper",
    0x81773170: "XHTTP session/handle lookup helper",
    0x81769C28: "XHTTP handle-state helper",
    0x817782F0: "XML download response / object setup helper",
    0x81778408: "XML download request initialization helper",
    0x81778378: "XML download object cleanup helper",
    0x81778448: "XML download object stop helper",
    0x8176A398: "XML HTTP request object creation and validation",
    0x8176A200: "XML HTTP request configuration implementation",
    0x8176A4F8: "XML HTTP request send implementation",
    0x8176A640: "XML HTTP response receive implementation",
    0x8176A698: "XML HTTP response header query implementation",
    0x8176A7B0: "XML HTTP response body read implementation",
    0x8176A820: "XML HTTP response read continuation",
    0x8176ABA0: "XML HTTP status/metadata query implementation",
    0x8176A570: "XML HTTP request header query implementation",
    0x8176A5E0: "XML HTTP request header lookup implementation",
    0x8176A7E0: "XML HTTP response buffer handling",
    0x8176A8A0: "XML HTTP response data transfer",
    0x8176FE78: "XHTTP response transfer callback helper",
    0x8176FE18: "XHTTP response transfer state helper",
    0x8176FDE0: "XHTTP response transfer completion helper",
    0x8176F030: "XHTTP response data copy helper",
    0x81773138: "XHTTP response object callback dispatch",
    0x81774050: "XHTTP response buffer append helper",
    0x817726A8: "XHTTP response body read buffer helper",
    0x8176FC90: "XHTTP asynchronous response continuation",
    0x8176F8A0: "XHTTP response handle validation",
    0x81776B48: "XML download callback target",
    0x81776A18: "XML download start path",
    0x81778768: "XML download transfer start and HTTP request chain",
    0x81770E70: "XHTTP buffered response transfer implementation",
    0x81774D28: "XHTTP response body stream read implementation",
    0x81771760: "XHTTP receive response implementation",
    0x81770FE0: "XHTTP asynchronous request send implementation",
    0x8176FC90: "XHTTP asynchronous response read continuation implementation",
    0x8176F8A0: "XHTTP request/response handle validation implementation",
    0x81774380: "XHTTP request URL/path preparation helper",
    0x81774470: "XHTTP request submission state helper",
    0x81741BB8: "XHTTP response buffered data allocation helper",
    0x8185FB20: "XHTTP response stream buffer setup helper",
    0x8185FC00: "XHTTP response stream buffer cleanup helper",
    0x81770CC8: "XHTTP response receive initialization helper",
    0x81770C68: "XHTTP response receive state helper",
    0x817740D8: "XHTTP stream buffer data operation",
    0x8185FD00: "XHTTP stream buffer read operation",
    0x81741CD8: "XHTTP stream allocation helper",
    0x817428D8: "XHTTP stream buffer transfer helper",
    0x81774EF0: "XHTTP asynchronous stream completion helper",
    0x8176BEF8: "XHTTP session/handle validation implementation",
    0x8176F068: "XHTTP response body buffer setup",
    0x8176FDA0: "XHTTP asynchronous receive callback registration",
    0x81774330: "XHTTP response status/header parser helper",
    0x81771820: "XHTTP response header extraction implementation",
    0x81778658: "XML response object initializer",
    0x81778718: "XML response object release",
    0x81777B50: "XML download object release",
    0x817789C8: "XML transfer stop",
    0x8176DB88: "XHTTP response storage allocator",
    0x817786A8: "XML response object size/state validation helper",
    0x817782F0: "XML response setup and callback registration chain",
    0x8177831C: "XML response callback setup callsite",
    0x81778334: "XML response object initialization callsite",
    0x81778438: "XML transfer start callsite",
    0x81777B60: "XML response transfer callback body",
    0x81777AB0: "XML response secondary object constructor",
    0x81777AF8: "XML response callback state initializer",
    0x81777AF8: "XML download callback registration implementation",
    0x81778658: "XML response object initialization implementation",
    0x81778768: "XML transfer/parser start implementation",
    0x817789C8: "XML transfer stop implementation",
    0x81777AF8: "XML download response callback setup helper",
    0x81778658: "XML download response object initializer",
    0x81778768: "XML download transfer/parser start helper",
    0x81778718: "XML download response object release helper",
    0x81777B50: "XML download object release helper",
    0x817789C8: "XML download transfer stop helper",
    0x8176BEF8: "XML download session/handle validation",
    0x8176BC90: "XML download XHttpOpen session creation",
    0x8176BCD8: "XML download XHttpSetStatusCallback registration",
    0x8176BCC0: "XML download XHttpConnect",
    0x8176C138: "XML download XHttpOpenRequest",
    0x8176BE10: "XML download response metadata query",
    0x8176BD80: "XML download request send",
    0x8176BCA8: "XML download handle close/release",
    0x8176C020: "XML download session cleanup",
    0x81776B48: "XML download object constructor",
    0x81777AB0: "XML download secondary object constructor",
}
TABLE_BASE = 0x81AC7C38
DASHBOARD_WRAPPER_INDEX = 1
XML_RESPONSE_VTABLES = {
    0x81600B1C: "XML response/download object vtable",
    0x81600B78: "secondary XML response object vtable",
}

def digest(data):
    return hashlib.sha256(data).hexdigest()

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--upstream", type=Path, required=True)
    ap.add_argument("--lzx", type=Path, required=True)
    ap.add_argument("--output", type=Path, required=True)
    args = ap.parse_args()
    sys.path.insert(0, str(args.upstream / "tools"))
    from decode_image import decode
    from analyze_decoded import pe_info, ordinal_exports
    from pirs import parse as parse_pirs
    from xex import parse as parse_xex

    pirs_path = args.upstream / "originals/x360/Xbox360-Metro-V2-17559/SystemUpdate_17559_USB/$SystemUpdate/su20076000_00000000"
    pirs_raw = pirs_path.read_bytes()
    if digest(pirs_raw) != PIRS_SHA:
        raise SystemExit("pinned 17559 PIRS SHA-256 mismatch")
    members = parse_pirs(pirs_raw)
    raw = members["$flash_xam.xex"]["payload"]
    if digest(raw) != XAM_SHA:
        raise SystemExit("pinned retail XAM SHA-256 mismatch")
    image, info = decode(raw, args.lzx)
    base = info["image_base"]
    if base != 0x815F0000:
        raise SystemExit(f"unexpected XAM preferred image base: {base:08X}")
    exports = dict(ordinal_exports(image, base, raw))
    pe = pe_info(image, base)
    functions = pe.pop("functions")
    starts = [f[0] for f in functions]
    md = Cs(CS_ARCH_PPC, CS_MODE_32 | CS_MODE_BIG_ENDIAN)
    md.detail = False

    def containing(address):
        lo, hi = 0, len(starts)
        while lo < hi:
            mid = (lo + hi) // 2
            if starts[mid] <= address: lo = mid + 1
            else: hi = mid
        idx = lo - 1
        if idx >= 0:
            start, size, packed = functions[idx]
            if start <= address < start + size:
                return {"start": f"0x{start:08X}", "size": size,
                        "offset": address - start, "packed": f"0x{packed:08X}"}
        return None

    def window(address, length=160):
        if not (base <= address < base + len(image)):
            return []
        data = image[address-base:min(len(image), address-base+length)]
        return [{"address": f"0x{ins.address:08X}", "mnemonic": ins.mnemonic,
                 "operands": ins.op_str} for ins in md.disasm(data, address)]

    # Find every PDATA function that materializes the dispatch-table base.
    table_xrefs = []
    for start, size, packed in functions:
        code = image[start-base:start-base+size]
        insns = list(md.disasm(code, start))
        upper = {}
        hits = []
        for ins in insns:
            parts = [x.strip() for x in ins.op_str.split(",")]
            try:
                if ins.mnemonic == "lis" and len(parts) == 2:
                    upper[parts[0]] = (int(parts[1], 0) & 0xFFFF) << 16
                elif ins.mnemonic == "addi" and len(parts) == 3 and parts[1] in upper:
                    value = (upper[parts[1]] + int(parts[2], 0)) & 0xFFFFFFFF
                    if TABLE_BASE - 0x100 <= value <= TABLE_BASE + 0x100:
                        hits.append({"address": f"0x{ins.address:08X}",
                                     "mnemonic": ins.mnemonic, "operands": ins.op_str,
                                     "computed_address": f"0x{value:08X}"})
            except (ValueError, IndexError):
                pass
        if hits:
            table_xrefs.append({"function": f"0x{start:08X}", "size": size,
                                "references": hits,
                                "disassembly": [{"address": f"0x{x.address:08X}",
                                                 "mnemonic": x.mnemonic,
                                                 "operands": x.op_str} for x in insns]})

    api_records = []
    for ordinal, name in TARGET_ORDINALS.items():
        address = exports.get(ordinal)
        if address is None:
            api_records.append({"ordinal": f"0x{ordinal:04X}", "name": name, "error": "export absent"})
            continue
        fn = containing(address)
        api_records.append({
            "ordinal": f"0x{ordinal:04X}", "name": name,
            "export_address": f"0x{address:08X}", "function": fn,
            "disassembly": window(address, fn["size"] if fn else 160)
        })

    table_entries = []
    for index in range(1, 17):
        address = TABLE_BASE + (index - 1) * 4
        offset = address - base
        if offset < 0 or offset + 4 > len(image):
            value = None
        else:
            value = int.from_bytes(image[offset:offset+4], "big")
        table_entries.append({
            "dispatch_index": index,
            "entry_address": f"0x{address:08X}",
            "value": f"0x{value:08X}" if value is not None else None,
            "function": containing(value) if value is not None else None
        })

    # Resolve both XML-related vtables. Disassemble resolved export addresses,
    # not the small ordinal values stored in the vtable.
    xml_vtables = {}
    for vtable_base, vtable_label in XML_RESPONSE_VTABLES.items():
        entries = []
        for index in range(16):
            address = vtable_base + index * 4
            offset = address - base
            value = int.from_bytes(image[offset:offset+4], "big") if 0 <= offset <= len(image)-4 else None
            match = None
            if value is not None and value in exports:
                resolved = exports[value]
                resolved_fn = containing(resolved)
                match = {
                    "ordinal": f"0x{value:04X}",
                    "address": f"0x{resolved:08X}",
                    "function": resolved_fn,
                    "disassembly": window(resolved, resolved_fn["size"] if resolved_fn else 192)
                }
            entries.append({
                "slot": index,
                "entry_address": f"0x{address:08X}",
                "value": f"0x{value:08X}" if value is not None else None,
                "function": containing(value) if value is not None else None,
                "xam_export_ordinal_match": match,
                "disassembly": window(value, (containing(value)["size"] if containing(value) else 192)) if value is not None and base <= value < base + len(image) else []
            })
        xml_vtables[f"0x{vtable_base:08X}"] = {"label": vtable_label, "entries": entries}
    xml_vtable_entries = xml_vtables["0x81600B1C"]["entries"]

    selected = next((x for x in table_entries if x["dispatch_index"] == DASHBOARD_WRAPPER_INDEX), None)
    helper_records = []
    for address, label in HELPERS.items():
        fn = containing(address)
        helper_records.append({
            "address": f"0x{address:08X}", "label": label, "function": fn,
            "disassembly": window(address, fn["size"] if fn else 192)
        })

    result = {
        "target": "Xbox 360 retail XAM 17559",
        "pirs_sha256": digest(pirs_raw),
        "xam_sha256": digest(raw),
        "xam_decoded_sha256": info["sha256"],
        "image_base": f"0x{base:08X}",
        "table_base": f"0x{TABLE_BASE:08X}",
        "dashboard_wrapper_dispatch_index": DASHBOARD_WRAPPER_INDEX,
        "dashboard_wrapper_selected_entry": selected,
        "dispatch_table_entries": table_entries,
        "xml_response_vtables": xml_vtables,
        "xml_response_vtable": "0x81600B1C",
        "xml_response_vtable_entries": xml_vtable_entries,
        "dispatch_table_xrefs": table_xrefs,
        "api_windows": api_records,
        "helper_windows": helper_records,
        "limitations": [
            "The table base and dashboard index are derived from the verified XAM and dashboard disassemblies; table entries are static pointers, not proof of runtime selection.",
            "Some exports have no PDATA record, so bounded windows are shown rather than claiming a full function boundary.",
            "The XML-related vtable entries are static image data; ordinal matches are disassembled at resolved export addresses, but virtual call sites and runtime object reachability must still be confirmed.",
            "No request or response is injected; no vulnerability is established by a dispatcher or function pointer alone."
        ]
    }
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
    lines = [
        "# Retail 17559 XAM network dispatch table trace", "",
        f"- XAM source SHA-256: {result['xam_sha256']}",
        f"- XAM decoded SHA-256: {result['xam_decoded_sha256']}",
        f"- XAM image base: {result['image_base']}",
        f"- Dispatch table base: {result['table_base']}",
        f"- Dashboard wrapper passes dispatch index: {DASHBOARD_WRAPPER_INDEX}",
        f"- Selected entry: {selected['value'] if selected else 'unresolved'}", "",
        "| Index | Entry address | Function pointer | PDATA function |",
        "|---:|---:|---:|---|"
    ]
    for item in table_entries:
        fn = item["function"]
        lines.append(f"| {item['dispatch_index']} | {item['entry_address']} | {item['value'] or '—'} | {fn['start'] if fn else 'not in PDATA'} |")
    lines += ["", "## Dispatch-table base references", ""]
    for xref in table_xrefs:
        lines.append(f"### {xref['function']} (size {xref['size']})")
        for ref in xref["references"]:
            lines.append(f"- {ref['address']} computes {ref['computed_address']}")
        lines.append("")
        lines.append("~~~asm")
        for ins in xref["disassembly"]:
            lines.append(f"{ins['address']}  {ins['mnemonic']:<8} {ins['operands']}")
        lines.append("~~~")
        lines.append("")
    for item in api_records:
        if not item.get("disassembly"): continue
        lines += ["", f"## {item['name']} ({item['ordinal']})",
                  f"- Export address: {item['export_address']}",
                  f"- PDATA function: {item['function']['start'] if item.get('function') else 'not in PDATA'}",
                  "", "~~~asm"]
        for ins in item["disassembly"]:
            lines.append(f"{ins['address']}  {ins['mnemonic']:<8} {ins['operands']}")
        lines.append("~~~")
    for vtable_address, vtable_data in xml_vtables.items():
        lines += ["", f"## {vtable_data['label']} ({vtable_address})", "",
                  "| Slot | Stored value | Resolved export | PDATA function |",
                  "|---:|---:|---:|---|"]
        for entry in vtable_data["entries"]:
            match = entry.get("xam_export_ordinal_match")
            fn = match.get("function") if match else None
            resolved_address = match["address"] if match else "—"
            fn_start = fn["start"] if fn else ("not in PDATA" if match else "—")
            lines.append(f"| {entry['slot']} | {entry['value'] or '—'} | {resolved_address} | {fn_start} |")
            if match:
                lines += ["", "~~~asm"]
                for ins in match["disassembly"]:
                    lines.append(f"{ins['address']}  {ins['mnemonic']:<8} {ins['operands']}")
                lines.append("~~~")
    for item in helper_records:
        if not item["disassembly"]: continue
        lines += ["", f"## {item['label']} ({item['address']})",
                  f"- PDATA function: {item['function']['start'] if item.get('function') else 'not in PDATA'}",
                  "", "~~~asm"]
        for ins in item["disassembly"]:
            lines.append(f"{ins['address']}  {ins['mnemonic']:<8} {ins['operands']}")
        lines.append("~~~")
    lines += ["", "## Limits", ""] + [f"- {x}" for x in result["limitations"]]
    args.output.with_suffix(".md").write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(json.dumps({"table_base": result["table_base"],
                      "selected_entry": selected,
                      "helpers": [{"address": x["address"], "function": x["function"]} for x in helper_records]}, indent=2))

if __name__ == "__main__":
    main()
