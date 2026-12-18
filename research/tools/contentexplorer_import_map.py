#!/usr/bin/env python3
"""Resolve the three retail 17559 ContentExplorer imports against dash.xex."""
import argparse
import bisect
import hashlib
import json
import sys
from pathlib import Path

DASH_SHA = "3ad8f38d070eaf63cadac0697e3e8802c565cbfd0825a485347c5d718014f927"
CE_SOURCE_SHA = "6ef972c81031f2b557bf9510afeaddc42145bc29b9a0eeddefd980ca52d51ea1"
CE_IMAGE_SHA = "ffb64d56258c99317a836459b0c4438c408c5ee6c1ceb4e85c1f8c8174b1fa1f"
CE_BASE = 0x9B100000
ORDINALS = (0x2C84, 0x2CAE, 0x2CCF)

def sha(data):
    return hashlib.sha256(data).hexdigest()

def main():
    p = argparse.ArgumentParser()
    p.add_argument("--upstream", type=Path, required=True)
    p.add_argument("--lzx", type=Path, required=True)
    p.add_argument("--output", type=Path, required=True)
    a = p.parse_args()
    tools = a.upstream / "tools"
    sys.path.insert(0, str(tools))
    from decode_image import decode
    from analyze_decoded import ordinal_exports, pe_info, imports, direct_calls
    from xex import parse as parse_xex

    dash_path = a.upstream / "originals/x360/Xbox360-Metro-V2-17559/dashboard-archive/dash.xex"
    ce_path = a.upstream / "originals/x360/Xbox360-Metro-V2-17559/live/system-online/5FDB7661E8A27DA7B4B053174ED8898D0669F749/Dash.MP.ContentExplorer.lex"
    dash_raw = dash_path.read_bytes()
    ce_raw = ce_path.read_bytes()
    if sha(dash_raw) != DASH_SHA:
        raise SystemExit("dashboard source SHA-256 mismatch")
    if sha(ce_raw) != CE_SOURCE_SHA:
        raise SystemExit("ContentExplorer source SHA-256 mismatch")

    dash_image, dash_info = decode(dash_raw, a.lzx)
    ce_image, ce_info = decode(ce_raw, a.lzx)
    if dash_info["image_base"] != 0x92000000:
        raise SystemExit("unexpected dashboard image base")
    if ce_info["image_base"] != CE_BASE or ce_info["sha256"] != CE_IMAGE_SHA:
        raise SystemExit("ContentExplorer decoded image identity mismatch")

    dash_base = dash_info["image_base"]
    ce_base = ce_info["image_base"]
    dash_meta = parse_xex(dash_raw)
    ce_meta = parse_xex(ce_raw)
    exports = dict(ordinal_exports(dash_image, dash_base, dash_raw))
    dash_pe = pe_info(dash_image, dash_base)
    ce_pe = pe_info(ce_image, ce_base)
    ce_functions = ce_pe.pop("functions")
    ce_imports = imports(ce_image, ce_base, ce_meta)

    function_starts = [f[0] for f in ce_functions]
    def containing_function(address):
        i = bisect.bisect_right(function_starts, address) - 1
        if i >= 0:
            start, size, packed = ce_functions[i]
            if start <= address < start + size:
                return {"start": f"0x{start:08X}", "size": size,
                        "offset": address - start, "packed": f"0x{packed:08X}"}
        return None

    targets = {}
    for ordinal in ORDINALS:
        if ordinal not in exports:
            raise SystemExit(f"dashboard export ordinal {ordinal:04X} missing")
        address = exports[ordinal]
        targets[ordinal] = address

    import_rows = {}
    for row in ce_imports:
        if row["library"] == "dash.xex" and int(row["ordinal"], 16) in ORDINALS:
            import_rows[int(row["ordinal"], 16)] = row
    if set(import_rows) != set(ORDINALS):
        raise SystemExit("ContentExplorer import table does not contain all three expected dashboard imports")

    calls = list(direct_calls(ce_image, ce_base, ce_functions, ce_imports))
    records = []
    for ordinal in ORDINALS:
        row = import_rows[ordinal]
        thunk_slots = sorted(row["thunk_slots"])
        target = targets[ordinal]
        section = next((s["name"] for s in dash_pe["sections"]
                        if dash_base + s["rva"] <= target < dash_base + s["rva"] + s["loaded_bytes"]), None)
        ce_sites = []
        for caller, site, branch_target, kind, library, imported_ordinal in calls:
            if library == "dash.xex" and imported_ordinal == f"{ordinal:04X}":
                ce_sites.append({"caller": f"0x{caller}", "call_site": f"0x{site}",
                                 "thunk_target": f"0x{branch_target}", "kind": kind})
        records.append({
            "ordinal": f"0x{ordinal:04X}",
            "dashboard_export_address": f"0x{target:08X}",
            "dashboard_export_section": section,
            "dashboard_export_function": containing_function(target),
            "contentexplorer_value_slots": [f"0x{x:08X}" for x in sorted(row["value_slots"])],
            "contentexplorer_thunk_slots": [f"0x{x:08X}" for x in thunk_slots],
            "direct_call_sites": ce_sites,
        })

    result = {
        "target": "retail Xbox 360 dashboard 17559",
        "method": "static XEX decode with page-run verification; ordinal export resolution; PDATA and direct PPC branch-and-link call-site scan",
        "dashboard_source_sha256": sha(dash_raw),
        "dashboard_decoded_sha256": dash_info["sha256"],
        "dashboard_image_base": f"0x{dash_base:08X}",
        "contentexplorer_source_sha256": sha(ce_raw),
        "contentexplorer_decoded_sha256": ce_info["sha256"],
        "contentexplorer_image_base": f"0x{ce_base:08X}",
        "contentexplorer_pdata_functions": len(ce_functions),
        "imports": records,
        "limitations": [
            "Direct-call scanning finds statically encoded PPC branch-and-link calls to import thunks; indirect calls and runtime-only dispatch are not covered.",
            "Resolved export addresses identify dashboard targets, but names require symbol evidence or further disassembly.",
            "This is static analysis only; it does not test or modify the retail console."
        ]
    }
    a.output.parent.mkdir(parents=True, exist_ok=True)
    a.output.write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
    md = [
        "# 59 — ContentExplorer dashboard imports resolved against retail 17559",
        "",
        "**Method:** verified XEX decode, dashboard ordinal-export resolution, ContentExplorer PDATA function map, and direct PPC branch-and-link call-site scan.",
        "",
        f"- Dashboard source SHA-256: `{result['dashboard_source_sha256']}`",
        f"- Dashboard decoded SHA-256: `{result['dashboard_decoded_sha256']}`",
        f"- ContentExplorer source SHA-256: `{result['contentexplorer_source_sha256']}`",
        f"- ContentExplorer decoded SHA-256: `{result['contentexplorer_decoded_sha256']}`",
        f"- ContentExplorer PDATA functions: {result['contentexplorer_pdata_functions']}",
        "",
        "| Dashboard ordinal | Dashboard target | Section | Containing function | ContentExplorer direct call sites |",
        "|---|---:|---|---|---:|",
    ]
    for item in records:
        fn = item["dashboard_export_function"]
        fn_text = fn["start"] if fn else "not in PDATA"
        md.append(f"| `{item['ordinal']}` | `{item['dashboard_export_address']}` | {item['dashboard_export_section']} | {fn_text} | {len(item['direct_call_sites'])} |")
    md += ["", "## Call-site details", ""]
    for item in records:
        md += [f"### {item['ordinal']} → {item['dashboard_export_address']}", ""]
        if item["direct_call_sites"]:
            for site in item["direct_call_sites"]:
                md.append(f"- Caller `{site['caller']}`, call instruction `{site['call_site']}`, thunk `{site['thunk_target']}`.")
        else:
            md.append("- No direct branch-and-link call site found in the decoded PDATA function ranges.")
        md.append("")
    md += ["## Limits", ""] + [f"- {x}" for x in result["limitations"]]
    md += ["", "This report resolves the import targets but does not by itself establish their semantic names or prove that they parse Marketplace XML."]
    report = a.output.with_suffix(".md")
    report.write_text("\n".join(md) + "\n", encoding="utf-8")
    print(json.dumps({"json": str(a.output), "markdown": str(report), "imports": records}, indent=2))

if __name__ == "__main__":
    main()
