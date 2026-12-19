#!/usr/bin/env python3
"""Map retail 17559 dashboard calls into DNS, XML-download and XHTTP imports."""
import argparse
import hashlib
import json
import sys
from pathlib import Path
from capstone import Cs, CS_ARCH_PPC, CS_MODE_32, CS_MODE_BIG_ENDIAN

DASH_SHA = "3ad8f38d070eaf63cadac0697e3e8802c565cbfd0825a485347c5d718014f927"
NETWORK_IMPORTS = {
    0x0041: "NetDll_XNetConnect",
    0x0043: "NetDll_XNetDnsLookup",
    0x0044: "NetDll_XNetDnsRelease",
    0x0055: "NetDll_XNetDnsReverseLookup",
    0x0056: "NetDll_XNetDnsReverseRelease",
    0x0097: "NetDll_XmlDownloadStart",
    0x0098: "NetDll_XmlDownloadContinue",
    0x0099: "NetDll_XmlDownloadStop",
    0x009A: "NetDll_XmlDownloadGetParseTime",
    0x009B: "NetDll_XmlDownloadGetReceivedDataSize",
    0x00C9: "NetDll_XHttpStartup",
    0x00CA: "NetDll_XHttpShutdown",
    0x00CB: "NetDll_XHttpOpen",
    0x00CC: "NetDll_XHttpCloseHandle",
    0x00CD: "NetDll_XHttpConnect",
    0x00CE: "NetDll_XHttpSetStatusCallback",
    0x00CF: "NetDll_XHttpOpenRequest",
    0x00D0: "NetDll_XHttpOpenRequestUsingMemory",
    0x00D1: "NetDll_XHttpSendRequest",
    0x00D2: "NetDll_XHttpReceiveResponse",
    0x00D3: "NetDll_XHttpQueryHeaders",
    0x00D4: "NetDll_XHttpReadData",
    0x00D5: "NetDll_XHttpWriteData",
    0x00D6: "NetDll_XHttpQueryOption",
    0x00D7: "NetDll_XHttpSetOption",
    0x00D8: "NetDll_XHttpDoWork",
    0x00D9: "NetDll_XHttpSetCredentials",
    0x00DA: "NetDll_XHttpQueryAuthSchemes",
    0x00DB: "NetDll_XHttpCrackUrlW",
    0x00DC: "NetDll_XHttpCrackUrl",
    0x00DD: "NetDll_XHttpCreateUrl",
    0x00DE: "NetDll_XHttpCreateUrlW",
}

def sha(data):
    return hashlib.sha256(data).hexdigest()

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--upstream", type=Path, required=True)
    ap.add_argument("--lzx", type=Path, required=True)
    ap.add_argument("--output", type=Path, required=True)
    args = ap.parse_args()
    sys.path.insert(0, str(args.upstream / "tools"))
    from decode_image import decode
    from analyze_decoded import pe_info, imports, direct_calls
    from xex import parse as parse_xex

    path = args.upstream / "originals/x360/Xbox360-Metro-V2-17559/dashboard-archive/dash.xex"
    raw = path.read_bytes()
    if sha(raw) != DASH_SHA:
        raise SystemExit("retail dashboard source SHA-256 mismatch")
    image, info = decode(raw, args.lzx)
    base = info["image_base"]
    if base != 0x92000000:
        raise SystemExit(f"unexpected dashboard image base: {base:08X}")
    meta = parse_xex(raw)
    pe = pe_info(image, base)
    functions = pe.pop("functions")
    imports_list = imports(image, base, meta)
    calls = list(direct_calls(image, base, functions, imports_list))
    function_starts = [f[0] for f in functions]

    def containing(address):
        lo, hi = 0, len(function_starts)
        while lo < hi:
            mid = (lo + hi) // 2
            if function_starts[mid] <= address: lo = mid + 1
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
    for ordinal, name in NETWORK_IMPORTS.items():
        rows = [r for r in imports_list if r["library"] == "xam.xex" and int(r["ordinal"], 16) == ordinal]
        if not rows:
            continue
        row = rows[0]
        sites = []
        for caller, site, target, kind, library, imported_ordinal in calls:
            if library == "xam.xex" and imported_ordinal == f"{ordinal:04X}":
                fn = containing(int(caller, 16))
                snippet = []
                if fn:
                    start = int(fn["start"], 16)
                    size = fn["size"]
                    code = image[start - base:start - base + size]
                    insns = list(md.disasm(code, start))
                    idx = next((i for i, ins in enumerate(insns) if ins.address == int(site, 16)), None)
                    if idx is not None:
                        for ins in insns[max(0, idx - 12):min(len(insns), idx + 13)]:
                            snippet.append({"address": f"0x{ins.address:08X}",
                                            "mnemonic": ins.mnemonic, "operands": ins.op_str})
                sites.append({"caller": f"0x{int(caller, 16):08X}", "call_site": f"0x{int(site, 16):08X}",
                              "thunk": f"0x{int(target, 16):08X}", "kind": kind,
                              "caller_function": fn, "disassembly_context": snippet})
        records.append({"ordinal": f"0x{ordinal:04X}", "name": name,
                        "value_slots": [f"0x{x:08X}" for x in row["value_slots"]],
                        "thunk_slots": [f"0x{x:08X}" for x in row["thunk_slots"]],
                        "direct_call_sites": sites})
    result = {
        "target": "Xbox 360 retail dashboard 17559",
        "dashboard_source_sha256": sha(raw),
        "dashboard_decoded_sha256": info["sha256"],
        "image_base": f"0x{base:08X}",
        "pdata_functions": len(functions),
        "method": "verified retail XEX decode, XAM import ordinal mapping, PDATA containing-function lookup, direct PPC branch-and-link scan, bounded caller disassembly",
        "imports": records,
        "limitations": [
            "Only statically encoded direct branch-and-link calls to import thunks are counted; indirect dispatch, callbacks, and dynamically resolved APIs may be missed.",
            "An imported API or call site is not itself a vulnerability.",
            "This is static analysis; no DNS response is injected and no console behavior is tested."
        ]
    }
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
    lines = ["# Retail 17559 dashboard network import trace", "",
             f"- Source SHA-256: `{result['dashboard_source_sha256']}`",
             f"- Decoded SHA-256: `{result['dashboard_decoded_sha256']}`",
             f"- PDATA functions: {len(functions)}", "",
             "| Import | Ordinal | Direct calls | Thunk slots |",
             "|---|---:|---:|---:|"]
    for item in records:
        lines.append(f"| {item['name']} | `{item['ordinal']}` | {len(item['direct_call_sites'])} | {', '.join(item['thunk_slots']) or '—'} |")
    for item in records:
        if not item["direct_call_sites"]: continue
        lines += ["", f"## {item['name']} ({item['ordinal']})", ""]
        for site in item["direct_call_sites"]:
            fn = site["caller_function"]
            lines.append(f"- Caller `{site['caller']}`, function `{fn['start'] if fn else 'unknown'}`, call `{site['call_site']}`.")
            lines.append("")
            lines.append("```asm")
            for ins in site["disassembly_context"]:
                lines.append(f"{ins['address']}  {ins['mnemonic']:<8} {ins['operands']}")
            lines.append("```")
            lines.append("")
    lines += ["## Limits", ""] + [f"- {x}" for x in result["limitations"]]
    report = args.output.with_suffix(".md")
    report.write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(json.dumps({"json": str(args.output), "markdown": str(report),
                      "imports_with_calls": [{"name": x["name"], "count": len(x["direct_call_sites"])} for x in records]}, indent=2))

if __name__ == "__main__":
    main()
