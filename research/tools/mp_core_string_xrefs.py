#!/usr/bin/env python3
"""Cross-reference Marketplace strings in pinned retail 17559 Dash.MP.Core.xex.

Static-only: scans decoded PPC instructions for lis/addis + addi/ori address
construction and scans aligned image words for pointers into identified strings.
It does not emulate code or infer runtime request behavior.
"""
import argparse, bisect, csv, hashlib, json, re, sys
from pathlib import Path
from capstone import Cs, CS_ARCH_PPC, CS_MODE_32, CS_MODE_BIG_ENDIAN

SOURCE_SHA = "b47f40d0e53fdb887b8a289c95e955fd81e2165354453a1becb129ec75829631"
IMAGE_SHA = "3d94b453651177ed66a7e3a1dc9df1cffb7716c327333552f4583ba6566c4257"
BASE = 0x9EBF0000
SIZE = 716800
TERMS = re.compile(r"marketplacecatalog|catalog/catalog|findgames|findgameoffers|httpget|httppost|queryresult|catalog|marketplace|response|xml|http", re.I)

def sha(b): return hashlib.sha256(b).hexdigest()
def s16(x): return x - 0x10000 if x & 0x8000 else x
def write_tsv(p, header, rows):
    with p.open("w", newline="", encoding="utf-8") as f:
        w=csv.writer(f, delimiter="\t", lineterminator="\n"); w.writerow(header); w.writerows(rows)

def main():
    ap=argparse.ArgumentParser()
    ap.add_argument("--upstream",type=Path,required=True)
    ap.add_argument("--lzx",type=Path,required=True)
    ap.add_argument("--output",type=Path,required=True)
    a=ap.parse_args()
    sys.path.insert(0,str(a.upstream/"tools"))
    from decode_image import decode
    from analyze_decoded import pe_info
    src=a.upstream/"originals/x360/Xbox360-Metro-V2-17559/live/system-online/CDB0C5E353DE33EB87479C8770756D70F1B525E6/Dash.MP.Core.xex"
    raw=src.read_bytes()
    if sha(raw)!=SOURCE_SHA: raise SystemExit("MP.Core source SHA-256 mismatch")
    image,meta=decode(raw,a.lzx)
    if meta["image_base"]!=BASE or meta["sha256"]!=IMAGE_SHA or len(image)!=SIZE:
        raise SystemExit("MP.Core decoded identity mismatch")

    # Resolve imported dashboard ordinals against the exact retail 17559
    # dashboard export directory. These are import ordinals, not guessed APIs.
    from analyze_decoded import ordinal_exports, pe_info
    from xex import parse as parse_xex
    dash_path=a.upstream/"originals/x360/Xbox360-Metro-V2-17559/dashboard-archive/dash.xex"
    dash_raw=dash_path.read_bytes()
    DASH_SHA="3ad8f38d070eaf63cadac0697e3e8802c565cbfd0825a485347c5d718014f927"
    if sha(dash_raw)!=DASH_SHA:
        raise SystemExit("dashboard source SHA-256 mismatch")
    dash_image,dash_meta=decode(dash_raw,a.lzx)
    if dash_meta["image_base"]!=0x92000000 or dash_meta["sha256"]!="06a8446849184331dc1b513a894c08ad3f160dcec8473f70cdcae9f54b7c86f9":
        raise SystemExit("dashboard decoded identity mismatch")
    dash_exports=dict(ordinal_exports(dash_image,dash_meta["image_base"],dash_raw))
    dash_pe=pe_info(dash_image,dash_meta["image_base"])
    dash_funcs=dash_pe.pop("functions")
    requested_imports={
        0x9EC48938:0x2C87, 0x9EC48688:0x2C28,
        0x9EC48678:0x2C51, 0x9EC48978:0x2C32,
        # Additional imports used by the xParseXml-adjacent wrapper at 0x9EC19DC0.
        0x9EC48558:0x2C56, 0x9EC48748:0x2C6A, 0x9EC48638:0x2C88
    }
    dash_function_starts=[f[0] for f in dash_funcs]
    resolved=[]
    for stub,ordinal in requested_imports.items():
        if ordinal not in dash_exports:
            raise SystemExit(f"dashboard export ordinal 0x{ordinal:04X} missing")
        target=dash_exports[ordinal]
        idx=bisect.bisect_right(dash_function_starts,target)-1
        containing=None
        if idx>=0:
            fs,fz,fp=dash_funcs[idx]
            if fs<=target<fs+fz:
                containing={"start":f"0x{fs:08X}","size":fz,"offset":target-fs}
        resolved.append({"mp_core_import_stub":f"0x{stub:08X}",
          "dashboard_ordinal":f"0x{ordinal:04X}","dashboard_target":f"0x{target:08X}",
          "containing_pdata_function":containing})
    (a.output/"mp-core-dashboard-imports.json").write_text(json.dumps({
      "dashboard_source_sha256":sha(dash_raw),"dashboard_decoded_sha256":dash_meta["sha256"],
      "dashboard_image_base":f"0x{dash_meta['image_base']:08X}","imports":resolved},indent=2)+"\n",encoding="utf-8")
    pe=pe_info(image,BASE); funcs=pe.pop("functions")
    md=Cs(CS_ARCH_PPC,CS_MODE_32|CS_MODE_BIG_ENDIAN); md.detail=True; md.skipdata=True

    strings=[]
    i=0
    while i<len(image):
        if 32<=image[i]<127:
            j=i+1
            while j<len(image) and 32<=image[j]<127: j+=1
            if j-i>=4:
                st=image[i:j].decode("ascii","replace")
                if TERMS.search(st): strings.append({"address":BASE+i,"text":st[:512]})
            i=j
        else: i+=1
    strings.sort(key=lambda x:x["address"])
    by_addr={x["address"]:x["text"] for x in strings}
    # Direct references: reconstruct common PowerPC high/low address pairs.
    xrefs=[]
    disasm_cache={}
    for start,size,packed in funcs:
        off=start-BASE
        if off<0 or off+size>len(image): continue
        ins=list(md.disasm(image[off:off+size],start))
        disasm_cache[start]=ins
        for k,insn in enumerate(ins):
            if insn.mnemonic not in ("lis","addis"): continue
            m=re.match(r"r(\d+),\s*(?:r\d+,\s*)?(-?0x[0-9a-fA-F]+|-?\d+)",insn.op_str)
            if not m: continue
            reg=int(m.group(1)); hi=int(m.group(2),0)&0xffff
            # lis/addis immediate is shifted by 16. Search nearby addi/ori using same register.
            for nxt in ins[k+1:k+5]:
                if nxt.mnemonic not in ("addi","addis","ori"): continue
                nums=re.findall(r"(?:r\d+|-?0x[0-9a-fA-F]+|-?\d+)",nxt.op_str)
                if len(nums)<3 or nums[0]!=f"r{reg}" or nums[1]!=f"r{reg}": continue
                try: lo=int(nums[2],0)&0xffff
                except ValueError: continue
                target=((hi<<16)+(s16(lo) if nxt.mnemonic=="addi" else lo))&0xffffffff
                if target in by_addr:
                    xrefs.append({"kind":"hi_lo_instruction_pair","string_address":target,
                                  "string":by_addr[target],"function":start,"instruction":insn.address,
                                  "completion_instruction":nxt.address,"mnemonic_pair":insn.mnemonic+"/"+nxt.mnemonic})
    # Aligned data pointer references to exact string starts and interior bytes.
    pointer_rows=[]
    string_ranges=[]
    for x in strings:
        string_ranges.append((x["address"],x["address"]+len(x["text"])+1,x["address"],x["text"]))
    range_starts=[x[0] for x in string_ranges]
    for off in range(0,len(image)-3,4):
        val=int.from_bytes(image[off:off+4],"big")
        idx=bisect.bisect_right(range_starts,val)-1
        if idx>=0:
            lo,hi,sa,st=string_ranges[idx]
            if lo<=val<hi:
                pointer_rows.append((f"0x{BASE+off:08X}",f"0x{val:08X}",f"0x{sa:08X}",st[:180]))
    # Emit neighboring words around string-pointer hits to expose table structure.
    function_starts={start for start,size,packed in funcs}
    string_start_set=set(by_addr)
    pointer_context=[]
    seen_context=set()
    for row in pointer_rows:
        loc=int(row[0],16)
        for delta in range(-16,20,4):
            addr=loc+delta
            if addr<BASE or addr+4>BASE+len(image) or addr in seen_context: continue
            seen_context.add(addr)
            val=int.from_bytes(image[addr-BASE:addr-BASE+4],"big")
            if val in function_starts: kind="pdata_function_start"
            elif val in string_start_set: kind="string_start"
            elif BASE<=val<BASE+len(image): kind="image_address"
            else: kind="scalar_or_external"
            pointer_context.append((f"0x{addr:08X}",f"{delta:+d}",f"0x{val:08X}",kind,by_addr.get(val,"")))
    pointer_context.sort(key=lambda x:int(x[0],16))
    # Treat function pointers adjacent to candidate string pointers as leads;
    # export their full disassembly and direct callers without inferring semantics.
    candidate_starts=set()
    for row in pointer_context:
        if row[3]=="pdata_function_start": candidate_starts.add(int(row[2],16))
    # Explicit follow-up targets from the prior report: inspect the helper called
    # by the xParseXml-adjacent candidate and its nearby parser-related helpers.
    followup_targets={
        0x9EC19D28,0x9EC1A7A0,0x9EC01590,0x9EC019B8,
        0x9EC1A510,0x9EC19ED8,0x9EC1A1F0,0x9EC1A648,
        0x9EC1C938,0x9EC1D310,0x9EC1A450,0x9EC1A9D8,
        0x9EC1AA80,0x9EC1C858,0x9EC1D1F0,0x9EC1C528,
        0x9EC44538,0x9EC48848,0x9EC489E8,
        0x9EC0A6F0,0x9EC0A880,0x9EC48938,0x9EC48688,
        0x9EC48678,0x9EC48978
    }
    candidate_starts.update(fn for fn,size,packed in funcs if fn in followup_targets)
    callers={fn:[] for fn in candidate_starts}
    for caller,insns in disasm_cache.items():
        for insn in insns:
            if insn.mnemonic in ("bl","b"):
                m=re.match(r"0x([0-9a-fA-F]+)",insn.op_str)
                if m:
                    target=int(m.group(1),16)
                    if target in callers:
                        callers[target].append({"caller":f"0x{caller:08X}","instruction":f"0x{insn.address:08X}","mnemonic":insn.mnemonic})
    # Some helper call targets are interior addresses rather than PDATA starts.
    # Disassemble a bounded window at each address and search all decoded branches
    # so these routines are not silently omitted from the report.
    helper_targets={0x9EC48938,0x9EC48688,0x9EC48678,0x9EC48978}
    address_windows=[]
    for target in sorted(helper_targets):
        off=target-BASE
        if 0<=off<len(image):
            window=list(md.disasm(image[off:min(off+0x100,len(image))],target))
            address_windows.append({"address":f"0x{target:08X}",
              "containing_pdata":next((f"0x{s:08X}" for s,z,p in funcs if s<=target<s+z),None),
              "branch_callers":[{"caller":f"0x{s:08X}","instruction":f"0x{i.address:08X}","mnemonic":i.mnemonic}
                for s,insns in disasm_cache.items() for i in insns
                if i.mnemonic in ("bl","b") and re.match(r"0x([0-9a-fA-F]+)",i.op_str)
                and int(re.match(r"0x([0-9a-fA-F]+)",i.op_str).group(1),16)==target],
              "disassembly":[{"address":f"0x{i.address:08X}","bytes":i.bytes.hex().upper(),"mnemonic":i.mnemonic,"operands":i.op_str} for i in window]})
    (a.output/"mp-core-helper-address-windows.json").write_text(json.dumps(address_windows,indent=2)+"\\n",encoding="utf-8")
    # Trace the four imported dashboard routines and enumerate their MP.Core callers.
    dashboard_traces=[]
    dashboard_internal_targets=set()
    for item in resolved:
        stub=int(item["mp_core_import_stub"],16)
        target=int(item["dashboard_target"],16)
        fn_idx=bisect.bisect_right(dash_function_starts,target)-1
        fn=None
        if fn_idx>=0:
            candidate=dash_funcs[fn_idx]
            if candidate[0]<=target<candidate[0]+candidate[1]:
                fn=candidate
        if fn is None:
            # Some exported dashboard ordinals resolve into executable image
            # regions omitted from the PDATA table. Preserve the exact target
            # and inspect a bounded window instead of treating that as fatal.
            start=target
            off=start-dash_meta["image_base"]
            if off<0 or off>=len(dash_image):
                raise SystemExit(f"resolved dashboard target outside image: {target:08X}")
            size=min(128,len(dash_image)-off)
            packed=None
            target_mode="bounded_window_no_pdata"
        else:
            start,size,packed=fn
            off=start-dash_meta["image_base"]
            target_mode="pdata_function"
        ins=list(md.disasm(dash_image[off:off+size],start))
        for i in ins:
            if i.mnemonic=="bl":
                m=re.match(r"0x([0-9a-fA-F]+)",i.op_str)
                if m: dashboard_internal_targets.add(int(m.group(1),16))
        mp_callers=[]
        for caller,insns in disasm_cache.items():
            for i in insns:
                if i.mnemonic in ("bl","b"):
                    m=re.match(r"0x([0-9a-fA-F]+)",i.op_str)
                    if m and int(m.group(1),16)==stub:
                        mp_callers.append({"caller":f"0x{caller:08X}","instruction":f"0x{i.address:08X}"})
        dashboard_traces.append({**item,"dashboard_target_mode":target_mode,"dashboard_function_start":f"0x{start:08X}","dashboard_function_offset":target-start,"dashboard_function_disassembly":[
          {"address":f"0x{i.address:08X}","bytes":i.bytes.hex().upper(),"mnemonic":i.mnemonic,"operands":i.op_str} for i in ins],
          "mp_core_direct_callers":mp_callers})
    dashboard_internal=[]
    for target in sorted(dashboard_internal_targets):
        idx=bisect.bisect_right(dash_function_starts,target)-1
        if idx<0: continue
        fs,fz,fp=dash_funcs[idx]
        if not (fs<=target<fs+fz): continue
        off=fs-dash_meta["image_base"]
        ins=list(md.disasm(dash_image[off:off+fz],fs))
        dashboard_internal.append({"target":f"0x{target:08X}","containing_function":f"0x{fs:08X}",
          "function_size":fz,"target_offset":target-fs,
          "disassembly":[{"address":f"0x{i.address:08X}","bytes":i.bytes.hex().upper(),"mnemonic":i.mnemonic,"operands":i.op_str} for i in ins]})
    second_targets=set()
    for entry in dashboard_internal:
        for insn in entry["disassembly"]:
            if insn["mnemonic"]=="bl":
                m=re.match(r"0x([0-9a-fA-F]+)",insn["operands"])
                if m: second_targets.add(int(m.group(1),16))
    second_internal=[]
    for target in sorted(second_targets):
        idx=bisect.bisect_right(dash_function_starts,target)-1
        if idx<0: continue
        fs,fz,fp=dash_funcs[idx]
        if not (fs<=target<fs+fz): continue
        off=fs-dash_meta["image_base"]
        ins=list(md.disasm(dash_image[off:off+fz],fs))
        second_internal.append({"target":f"0x{target:08X}","containing_function":f"0x{fs:08X}",
          "function_size":fz,"target_offset":target-fs,
          "disassembly":[{"address":f"0x{i.address:08X}","bytes":i.bytes.hex().upper(),"mnemonic":i.mnemonic,"operands":i.op_str} for i in ins]})
    (a.output/"mp-core-dashboard-internal-callees.json").write_text(
      json.dumps(dashboard_internal,indent=2)+"\n",encoding="utf-8")
    (a.output/"mp-core-dashboard-second-level-callees.json").write_text(
      json.dumps(second_internal,indent=2)+"\n",encoding="utf-8")
    (a.output/"mp-core-dashboard-import-trace.json").write_text(
      json.dumps(dashboard_traces,indent=2)+"\n",encoding="utf-8")
    candidate_functions=[]
    for fn in sorted(candidate_starts):
        candidate_functions.append({"function":f"0x{fn:08X}",
          "size":next(z for s,z,p in funcs if s==fn),
          "pointer_contexts":[{"word_address":r[0],"offset":r[1],"value":r[2],"classification":r[3],"string":r[4]} for r in pointer_context if r[3]=="pdata_function_start" and int(r[2],16)==fn],
          "direct_callers":callers[fn],
          "disassembly":[{"address":f"0x{i.address:08X}","bytes":i.bytes.hex().upper(),"mnemonic":i.mnemonic,"operands":i.op_str} for i in disasm_cache[fn]]})
    # Deduplicate xrefs and make function disassembly excerpts for matched functions.
    uniq={}
    for x in xrefs: uniq[(x["function"],x["instruction"],x["string_address"])]=x
    xrefs=list(uniq.values())
    xrefs.sort(key=lambda x:(x["function"],x["instruction"]))
    refs_by_func={}
    for x in xrefs: refs_by_func.setdefault(x["function"],[]).append(x)
    a.output.mkdir(parents=True,exist_ok=True)
    write_tsv(a.output/"mp-core-string-xrefs.tsv",
      ["kind","string_address","function","instruction","completion_instruction","mnemonic_pair","string"],
      [(x["kind"],f"0x{x['string_address']:08X}",f"0x{x['function']:08X}",f"0x{x['instruction']:08X}",f"0x{x['completion_instruction']:08X}",x["mnemonic_pair"],x["string"]) for x in xrefs])
    write_tsv(a.output/"mp-core-string-pointers.tsv",
      ["pointer_location","pointer_value","string_address","string"],
      pointer_rows)
    write_tsv(a.output/"mp-core-pointer-context.tsv",
      ["word_address","offset_from_string_pointer","value","classification","string"],
      pointer_context)
    (a.output/"mp-core-xref-functions.json").write_text(json.dumps([
      {"function":f"0x{fn:08X}","size":next(z for s,z,p in funcs if s==fn),
       "references":refs,
       "disassembly":[{"address":f"0x{i.address:08X}","bytes":i.bytes.hex().upper(),"mnemonic":i.mnemonic,"operands":i.op_str}
         for i in disasm_cache[fn]]}
      for fn,refs in sorted(refs_by_func.items())],indent=2)+"\n",encoding="utf-8")
    summary={"source_sha256":sha(raw),"decoded_sha256":sha(image),"functions":len(funcs),
      "matched_strings":len(strings),"instruction_pair_xrefs":len(xrefs),
      "functions_with_xrefs":len(refs_by_func),"aligned_pointer_hits":len(pointer_rows),
      "important_strings":[{"address":f"0x{x['address']:08X}","string":x["text"]} for x in strings if re.search(r"marketplacecatalog|Catalog/Catalog|FindGames|FindGameOffers|HttpGet|HttpPost|QueryResult",x["text"],re.I)],
      "limits":["The scan recognizes only common lis/addis followed by addi/ori sequences within four decoded instructions; other compiler sequences and register copies can be missed.",
       "Aligned pointer scan finds data words that numerically point into string bytes; it does not prove the pointer is read as a string.",
       "A static code reference does not prove the function executes in Marketplace browsing or identifies a live network endpoint.",
       "No HTTP response buffers, parser calls, or vulnerability are established by this pass."]}
    (a.output/"mp-core-pointer-functions.json").write_text(json.dumps(candidate_functions,indent=2)+"\n",encoding="utf-8")
    (a.output/"mp-core-xref-summary.json").write_text(json.dumps(summary,indent=2)+"\n",encoding="utf-8")
    md=["# 63 — MP.Core Marketplace string cross-references","",
      f"- Verified source SHA-256: `{summary['source_sha256']}`",
      f"- Verified decoded SHA-256: `{summary['decoded_sha256']}`",
      f"- PDATA functions scanned: {len(funcs)}",
      f"- Candidate strings: {len(strings)}",
      f"- Instruction-pair references: {len(xrefs)}",
      f"- Functions with references: {len(refs_by_func)}",
      f"- Aligned pointer hits: {len(pointer_rows)}","",
      "## Important string references",""]
    for x in summary["important_strings"]: md.append(f"- `{x['address']}`: `{x['string']}`")
    md += ["","## Referencing functions",""]
    for fn,refs in sorted(refs_by_func.items()):
        md.append(f"### Function `0x{fn:08X}`")
        for x in refs: md.append(f"- `0x{x['instruction']:08X}`: references `0x{x['string_address']:08X}` ({x['string']}) via {x['mnemonic_pair']}.")
        md.append("")
    md += ["## Limits",""]+[f"- {x}" for x in summary["limits"]]
    md += ["","This is a candidate static cross-reference report. It is not a complete PPC data-flow analysis or a runtime request/parser trace."]
    (a.output/"mp-core-xref-report.md").write_text("\n".join(md)+"\n",encoding="utf-8")
    print(json.dumps(summary,indent=2))
if __name__=="__main__": main()
