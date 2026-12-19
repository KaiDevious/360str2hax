#!/usr/bin/env python3
"""Trace retail 17559 XAM DNS, XML-download and XHTTP export implementations."""
import argparse
import hashlib
import json
import sys
from pathlib import Path
from capstone import Cs, CS_ARCH_PPC, CS_MODE_32, CS_MODE_BIG_ENDIAN

PIRS_SHA = "8119312192ad3ac41345336c6302a97bc471af2ab6689f04ffe92e9e07bc7c45"
XAM_SHA = "78b3dbd8ae866f4258f5444205486ea9f8451afaa30f469c875dcf345f828467"
EXPORTS = {
    0x0043: "NetDll_XNetDnsLookup",
    0x0044: "NetDll_XNetDnsRelease",
    0x0097: "NetDll_XmlDownloadStart",
    0x0098: "NetDll_XmlDownloadContinue",
    0x0099: "NetDll_XmlDownloadStop",
    0x009A: "NetDll_XmlDownloadGetParseTime",
    0x009B: "NetDll_XmlDownloadGetReceivedDataSize",
    0x00D0: "NetDll_XHttpOpenRequestUsingMemory",
    0x00D1: "NetDll_XHttpSendRequest",
    0x00D2: "NetDll_XHttpReceiveResponse",
    0x00D3: "NetDll_XHttpQueryHeaders",
    0x00D4: "NetDll_XHttpReadData",
    0x00DB: "NetDll_XHttpCrackUrlW",
    0x00DC: "NetDll_XHttpCrackUrl",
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
    from analyze_decoded import pe_info, imports, direct_calls, ordinal_exports
    from pirs import parse as parse_pirs
    from xex import parse as parse_xex

    pirs_path = args.upstream / "originals/x360/Xbox360-Metro-V2-17559/SystemUpdate_17559_USB/$SystemUpdate/su20076000_00000000"
    pirs_raw = pirs_path.read_bytes()
    if digest(pirs_raw) != PIRS_SHA:
        raise SystemExit("pinned 17559 PIRS source SHA-256 mismatch")
    members = parse_pirs(pirs_raw)
    if "$flash_xam.xex" not in members:
        raise SystemExit("17559 PIRS does not contain $flash_xam.xex")
    raw = members["$flash_xam.xex"]["payload"]
    if digest(raw) != XAM_SHA:
        raise SystemExit("pinned retail XAM source SHA-256 mismatch")

    image, info = decode(raw, args.lzx)
    base = info["image_base"]
    if base != 0x815F0000:
        raise SystemExit(f"unexpected XAM preferred image base: {base:08X}")
    meta = parse_xex(raw)
    pe = pe_info(image, base)
    functions = pe.pop("functions")
    import_rows = imports(image, base, meta)
    calls = list(direct_calls(image, base, functions, import_rows))
    exports = dict(ordinal_exports(image, base, raw))
    starts = [f[0] for f in functions]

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

    md = Cs(CS_ARCH_PPC, CS_MODE_32 | CS_MODE_BIG_ENDIAN)
    md.detail = False
    records = []
    for ordinal, name in EXPORTS.items():
        address = exports.get(ordinal)
        if address is None:
            records.append({"ordinal": f"0x{ordinal:04X}", "name": name,
                            "export_address": None, "error": "ordinal absent"})
            continue
        fn = containing(address)
        if not fn:
            records.append({"ordinal": f"0x{ordinal:04X}", "name": name,
                            "export_address": f"0x{address:08X}",
                            "error": "export target outside PDATA"})
            continue
        start = int(fn["start"], 16)
        code = image[start - base:start - base + fn["size"]]
        insns = list(md.disasm(code, start))
        disassembly = [{"address": f"0x{ins.address:08X}", "mnemonic": ins.mnemonic,
                        "operands": ins.op_str} for ins in insns]
        direct = []
        for caller, site, target, kind, library, imported_ordinal in calls:
            if int(caller, 16) != start:
                continue
            direct.append({"call_site": f"0x{int(site,16):08X}",
                           "target": f"0x{int(target,16):08X}", "kind": kind,
                           "library": library or None, "ordinal": imported_ordinal or None})
        records.append({"ordinal": f"0x{ordinal:04X}", "name": name,
                        "export_address": f"0x{address:08X}", "function": fn,
                        "disassembly": disassembly, "direct_calls": direct})

    result = {
        "target": "Xbox 360 retail XAM 17559",
        "pirs_source_sha256": digest(pirs_raw),
        "xam_source_sha256": digest(raw),
        "xam_decoded_sha256": info["sha256"],
        "image_base": f"0x{base:08X}",
        "pdata_functions": len(functions),
        "method": "verified signed 17559 system-update PIRS extraction, verified XAM XEX decode, ordinal export resolution, PDATA disassembly, direct PPC call-site scan",
        "exports": records,
        "limitations": [
            "Direct call scanning misses indirect calls, callbacks, and dynamically dispatched work.",
            "The API export implementation is not necessarily the full parser or transport implementation; helper chains may need further tracing.",
            "No network response is supplied and no console behavior is tested."
        ]
    }
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
    lines = [
        "# Retail 17559 XAM DNS / XML / XHTTP export trace", "",
        f"- PIRS source SHA-256: {result['pirs_source_sha256']}",
        f"- XAM source SHA-256: {result['xam_source_sha256']}",
        f"- XAM decoded SHA-256: {result['xam_decoded_sha256']}",
        f"- PDATA functions: {len(functions)}", "",
        "| Export | Ordinal | Address | Function | Direct calls |",
        "|---|---:|---:|---:|---:|"
    ]
    for item in records:
        fn = item.get("function")
        lines.append(f"| {item['name']} | {item['ordinal']} | {item.get('export_address') or '—'} | {fn['start'] if fn else '—'} | {len(item.get('direct_calls', []))} |")
    for item in records:
        if not item.get("disassembly"): continue
        lines += ["", f"## {item['name']} ({item['ordinal']})", "",
                  f"- Export address: {item['export_address']}",
                  f"- Containing function: {item['function']['start']} (size {item['function']['size']}, offset {item['function']['offset']})",
                  "", "~~~asm"]
        for ins in item["disassembly"]:
            lines.append(f"{ins['address']}  {ins['mnemonic']:<8} {ins['operands']}")
        lines += ["~~~", "", "Direct calls:"]
        if item["direct_calls"]:
            for call in item["direct_calls"]:
                lines.append(f"- {call['call_site']} → {call['target']} ({call['kind']}, {call['library'] or 'internal'} {call['ordinal'] or ''})")
        else:
            lines.append("- No direct calls recorded.")
    lines += ["", "## Limits", ""] + [f"- {x}" for x in result["limitations"]]
    args.output.with_suffix(".md").write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(json.dumps({"xam_decoded_sha256": info["sha256"],
                      "exports": [{"name": x["name"], "address": x.get("export_address"),
                                   "function": (x.get("function") or {}).get("start"),
                                   "direct_calls": len(x.get("direct_calls", []))}
                                  for x in records]}, indent=2))

if __name__ == "__main__":
    main()
