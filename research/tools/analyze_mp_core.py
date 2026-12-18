#!/usr/bin/env python3
"""Analyze the pinned retail 17559 Dash.MP.Core.xex network/parser surface."""
import argparse
import csv
import hashlib
import json
import re
import sys
from pathlib import Path

DASH_SHA = "3ad8f38d070eaf63cadac0697e3e8802c565cbfd0825a485347c5d718014f927"
MP_SHA = "b47f40d0e53fdb887b8a289c95e955fd81e2165354453a1becb129ec75829631"
MP_IMAGE_SHA = "3d94b453651177ed66a7e3a1dc9df1cffb7716c327333552f4583ba6566c4257"
MP_BASE = 0x9EBF0000

def sha(data):
    return hashlib.sha256(data).hexdigest()

def write_tsv(path, headers, rows):
    with path.open("w", newline="", encoding="utf-8") as f:
        w = csv.writer(f, delimiter="\t", lineterminator="\n")
        w.writerow(headers)
        w.writerows(rows)

def parse_export_table(path):
    pattern = re.compile(r"XE_EXPORT\(\s*(xam|xboxkrnl)\s*,\s*0x([0-9A-Fa-f]+)\s*,\s*([^,\s]+)")
    out = {}
    for line in path.read_text(encoding="utf-8", errors="replace").splitlines():
        m = pattern.search(line)
        if m:
            out[(m.group(1) + ".xex", f"{int(m.group(2),16):04X}")] = m.group(3)
    return out

def ascii_strings(data, base, minlen=4):
    out=[]
    i=0
    while i < len(data):
        if 32 <= data[i] < 127:
            j=i+1
            while j < len(data) and 32 <= data[j] < 127:
                j+=1
            if j-i >= minlen:
                out.append((base+i, data[i:j].decode("ascii",errors="replace"), "ascii"))
            i=j
        else:
            i+=1
    return out

def utf16be_strings(data, base, minlen=4):
    out=[]
    i=0
    if len(data)%2: data=data[:-1]
    while i+1 < len(data):
        ch=(data[i]<<8)|data[i+1]
        if 32 <= ch < 127:
            j=i
            chars=[]
            while j+1 < len(data):
                c=(data[j]<<8)|data[j+1]
                if not 32 <= c < 127: break
                chars.append(chr(c)); j+=2
            if len(chars)>=minlen:
                out.append((base+i,"".join(chars),"utf16be"))
                i=j
            else:
                i+=2
        else:
            i+=2
    return out

def main():
    p=argparse.ArgumentParser()
    p.add_argument("--upstream",type=Path,required=True)
    p.add_argument("--lzx",type=Path,required=True)
    p.add_argument("--kernel-table",type=Path,required=True)
    p.add_argument("--xam-table",type=Path,required=True)
    p.add_argument("--output",type=Path,required=True)
    a=p.parse_args()

    sys.path.insert(0,str(a.upstream/"tools"))
    from decode_image import decode
    from analyze_decoded import pe_info, imports, direct_calls, ordinal_exports
    from xex import parse as parse_xex

    dash_path=a.upstream/"originals/x360/Xbox360-Metro-V2-17559/dashboard-archive/dash.xex"
    mp_path=a.upstream/"originals/x360/Xbox360-Metro-V2-17559/live/system-online/CDB0C5E353DE33EB87479C8770756D70F1B525E6/Dash.MP.Core.xex"
    dash_raw=dash_path.read_bytes()
    mp_raw=mp_path.read_bytes()
    if sha(dash_raw)!=DASH_SHA: raise SystemExit("dashboard source hash mismatch")
    if sha(mp_raw)!=MP_SHA: raise SystemExit("MP.Core source hash mismatch")

    dash_image,dash_meta=decode(dash_raw,a.lzx)
    mp_image,mp_meta=decode(mp_raw,a.lzx)
    if mp_meta["image_base"]!=MP_BASE or mp_meta["sha256"]!=MP_IMAGE_SHA:
        raise SystemExit("MP.Core decoded identity mismatch")
    if len(mp_image)!=716800: raise SystemExit("MP.Core decoded size mismatch")
    dash_exports=dict(ordinal_exports(dash_image,dash_meta["image_base"],dash_raw))
    if not dash_exports: raise SystemExit("dashboard export table missing")

    mp_xex=parse_xex(mp_raw)
    mp_imports=imports(mp_image,MP_BASE,mp_xex)
    pe=pe_info(mp_image,MP_BASE)
    functions=pe.pop("functions")
    if len(functions)!=1174: raise SystemExit("MP.Core PDATA count mismatch")

    names=parse_export_table(a.kernel_table)
    names.update(parse_export_table(a.xam_table))
    resolved=[]
    for row in mp_imports:
        key=(row["library"],row["ordinal"])
        name=names.get(key)
        target=""
        if row["library"]=="dash.xex":
            target=f"0x{dash_exports.get(int(row['ordinal'],16),0):08X}" if int(row["ordinal"],16) in dash_exports else "unresolved"
            name="dashboard_export"
        resolved.append((row["library"],row["ordinal"],name or "unknown",target,
                         ",".join(f"0x{x:08X}" for x in row["value_slots"]),
                         ",".join(f"0x{x:08X}" for x in row["thunk_slots"])))

    call_rows=[]
    net_rows=[]
    for caller,site,target,kind,lib,ordinal in direct_calls(mp_image,MP_BASE,functions,mp_imports):
        if kind!="import": continue
        key=(lib,ordinal)
        name=names.get(key)
        target_addr=""
        if lib=="dash.xex" and int(ordinal,16) in dash_exports:
            target_addr=f"0x{dash_exports[int(ordinal,16)]:08X}"
        call_rows.append((lib,ordinal,name or "unknown",caller,site,target,target_addr))
        if name and re.search(r"Http|Xml|Dns|Socket|Internet|Url|Content|Catalog|Marketplace|NetDll",name,re.I):
            net_rows.append((lib,ordinal,name,caller,site,target,target_addr))

    all_strings=ascii_strings(mp_image,MP_BASE)+utf16be_strings(mp_image,MP_BASE)
    terms=re.compile(r"marketplace|catalog|findgames|atom|xml|xhttp|http|product|offer|title|feed|response|download|query|page|content",re.I)
    matched=[(f"0x{addr:08X}",kind,s) for addr,s,kind in all_strings if terms.search(s)]
    # Preserve a bounded, deterministic list for review.
    matched=sorted(set(matched),key=lambda x:(int(x[0],16),x[1],x[2]))[:1200]

    out=a.output
    out.mkdir(parents=True,exist_ok=True)
    write_tsv(out/"mp-core-imports.tsv",["library","ordinal","name","dashboard_target","value_slots","thunk_slots"],resolved)
    write_tsv(out/"mp-core-import-calls.tsv",["library","ordinal","name","caller","call_site","thunk","dashboard_target"],call_rows)
    write_tsv(out/"mp-core-network-import-calls.tsv",["library","ordinal","name","caller","call_site","thunk","dashboard_target"],net_rows)
    write_tsv(out/"mp-core-string-matches.tsv",["address","encoding","string"],matched)
    write_tsv(out/"mp-core-functions.tsv",["address","size","packed"],((f"0x{s:08X}",z,f"0x{pk:08X}") for s,z,pk in functions))

    summary={
        "target":"retail Xbox 360 dashboard 17559 Dash.MP.Core.xex",
        "source_sha256":sha(mp_raw),
        "decoded_sha256":sha(mp_image),
        "image_base":f"0x{MP_BASE:08X}",
        "image_size":len(mp_image),
        "entry_point":f"0x{pe['entry_point']:08X}",
        "pdata_functions":len(functions),
        "imports_by_library":{},
        "resolved_import_names":sum(1 for x in resolved if x[2]!="unknown" and x[2]!="dashboard_export"),
        "direct_import_call_sites":len(call_rows),
        "network_named_import_call_sites":len(net_rows),
        "matched_strings":len(matched),
        "network_imports":[{"library":x[0],"ordinal":x[1],"name":x[2],"caller":x[3],"call_site":x[4],"thunk":x[5],"dashboard_target":x[6]} for x in net_rows],
        "matched_strings_preview":[{"address":x[0],"encoding":x[1],"string":x[2]} for x in matched[:120]],
        "limits":[
            "Direct call scan covers PPC branch-and-link calls to import thunks inside PDATA functions; indirect calls and runtime-resolved dispatch are not covered.",
            "XAM and xboxkrnl names come from pinned Xenia export tables; dashboard imports are mapped to addresses but remain unnamed.",
            "String hits are static data only and do not prove that a string is used in the live Marketplace request path.",
            "No retail console requests or responses are modified or tested."
        ]
    }
    for row in resolved:
        summary["imports_by_library"][row[0]]=summary["imports_by_library"].get(row[0],0)+1
    (out/"mp-core-analysis.json").write_text(json.dumps(summary,indent=2)+"\n",encoding="utf-8")

    md=[
        "# 62 — Retail 17559 Marketplace core import and string census","",
        f"- Source SHA-256: `{summary['source_sha256']}`",
        f"- Decoded SHA-256: `{summary['decoded_sha256']}`",
        f"- Image base: `0x{MP_BASE:08X}`",
        f"- Image size: {len(mp_image):,} bytes",
        f"- Entry point: `0x{pe['entry_point']:08X}`",
        f"- PDATA functions: {len(functions):,}",
        f"- Direct import call sites: {len(call_rows):,}",
        f"- Network-named import call sites: {len(net_rows):,}",
        f"- Matched static strings: {len(matched):,}",
        "",
        "## Imports by library","",
        "| Library | Imports |","|---|---:|"
    ]
    for lib,count in sorted(summary["imports_by_library"].items()):
        md.append(f"| `{lib}` | {count} |")
    md += ["","## Network-related named import calls","","| Library | Ordinal | Name | Caller | Call site |","|---|---:|---|---:|---:|"]
    for x in net_rows:
        md.append(f"| `{x[0]}` | `0x{x[1]}` | `{x[2]}` | `0x{x[3]}` | `0x{x[4]}` |")
    md += ["","## Static string matches",""]
    for addr,encoding,s in matched[:120]:
        md.append(f"- `{addr}` ({encoding}): `{s[:220]}`")
    md += ["","## Limits",""]+[f"- {x}" for x in summary["limits"]]
    (out/"mp-core-analysis.md").write_text("\n".join(md)+"\n",encoding="utf-8")
    print(json.dumps(summary,indent=2))

if __name__=="__main__":
    main()
