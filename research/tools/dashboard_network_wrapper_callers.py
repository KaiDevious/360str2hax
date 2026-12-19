#!/usr/bin/env python3
"""Trace dashboard callers of the XHttpOpenRequestUsingMemory forwarding wrapper."""
import argparse
import hashlib
import json
import sys
from pathlib import Path
from capstone import Cs, CS_ARCH_PPC, CS_MODE_32, CS_MODE_BIG_ENDIAN

DASH_SHA = "3ad8f38d070eaf63cadac0697e3e8802c565cbfd0825a485347c5d718014f927"
WRAPPER = 0x92247B60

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
    source_sha = hashlib.sha256(raw).hexdigest()
    if source_sha != DASH_SHA:
        raise SystemExit("retail dashboard source SHA-256 mismatch")
    image, info = decode(raw, args.lzx)
    base = info["image_base"]
    if base != 0x92000000:
        raise SystemExit("unexpected dashboard image base")
    meta = parse_xex(raw)
    pe = pe_info(image, base)
    functions = pe.pop("functions")
    import_rows = imports(image, base, meta)
    calls = list(direct_calls(image, base, functions, import_rows))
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

    def disasm_function(address, focus=None, radius=20):
        fn = containing(address)
        if not fn:
            return fn, []
        start = int(fn["start"], 16)
        code = image[start - base:start - base + fn["size"]]
        insns = list(md.disasm(code, start))
        if focus is not None:
            idx = next((i for i, ins in enumerate(insns) if ins.address == focus), None)
            if idx is not None:
                insns = insns[max(0, idx-radius):min(len(insns), idx+radius+1)]
        return fn, [{"address": f"0x{ins.address:08X}", "mnemonic": ins.mnemonic,
                     "operands": ins.op_str} for ins in insns]

    wrapper_fn, wrapper_disasm = disasm_function(WRAPPER)
    upstream = []
    for caller, site, target, kind, library, ordinal in calls:
        if int(target, 16) != WRAPPER:
            continue
        fn, snippet = disasm_function(int(caller, 16), int(site, 16), 24)
        upstream.append({"caller": f"0x{int(caller,16):08X}",
                         "call_site": f"0x{int(site,16):08X}",
                         "kind": kind, "function": fn, "disassembly": snippet})

    result = {
        "target": "retail Xbox 360 dashboard 17559",
        "dashboard_source_sha256": source_sha,
        "dashboard_decoded_sha256": info["sha256"],
        "image_base": f"0x{base:08X}",
        "wrapper_address": f"0x{WRAPPER:08X}",
        "wrapper_function": wrapper_fn,
        "wrapper_disassembly": wrapper_disasm,
        "upstream_direct_callers": upstream,
        "limitations": [
            "Only direct PPC branch-and-link callers are included; indirect calls, callback registration, and runtime dispatch may be missed.",
            "The wrapper's import target and callers do not prove that a response parser is reachable or vulnerable.",
            "Static analysis only; no console or network behavior is modified."
        ]
    }
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
    lines = [
        "# Retail 17559 XHTTP wrapper caller trace", "",
        f"- Dashboard source SHA-256: {source_sha}",
        f"- Dashboard decoded SHA-256: {info['sha256']}",
        f"- Wrapper: 0x{WRAPPER:08X}",
        f"- Direct callers: {len(upstream)}", "",
        "## Wrapper disassembly", "", "~~~asm"
    ]
    for ins in wrapper_disasm:
        lines.append(f"{ins['address']}  {ins['mnemonic']:<8} {ins['operands']}")
    lines += ["~~~", "", "## Upstream callers", ""]
    for item in upstream:
        lines += [f"### {item['caller']} at {item['call_site']}", "", "~~~asm"]
        for ins in item["disassembly"]:
            lines.append(f"{ins['address']}  {ins['mnemonic']:<8} {ins['operands']}")
        lines += ["~~~", ""]
    lines += ["## Limits", ""] + [f"- {x}" for x in result["limitations"]]
    args.output.with_suffix(".md").write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(json.dumps({"wrapper": result["wrapper_function"],
                      "callers": [{"caller": x["caller"], "site": x["call_site"]} for x in upstream]}, indent=2))

if __name__ == "__main__":
    main()
