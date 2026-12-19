#!/usr/bin/env python3
"""Trace retail 17559 XAM XML-object vtables, direct callers and indirect dispatch sites."""
import argparse, hashlib, json, re, sys
from pathlib import Path
from capstone import Cs, CS_ARCH_PPC, CS_MODE_32, CS_MODE_BIG_ENDIAN

PIRS_SHA = "8119312192ad3ac41345336c6302a97bc471af2ab6689f04ffe92e9e07bc7c45"
XAM_SHA = "78b3dbd8ae866f4258f5444205486ea9f8451afaa30f469c875dcf345f828467"
VTABLES = {
    0x81600B1C: "XML response/download object",
    0x81600B38: "XML parser/stream object candidate",
    0x81600B78: "secondary XML response object",
}
FOCUS = {
    0x81777AF8, 0x81777B50, 0x81777B60, 0x81777C78, 0x81777ED0,
    0x81778008, 0x81778168, 0x817781C0, 0x81778210, 0x81778488,
    0x81778570, 0x81778658, 0x81778700, 0x81778768, 0x81778D68,
    0x81777A48, 0x81777C28, 0x81777AB0,
}

def sha(b): return hashlib.sha256(b).hexdigest()

def main():
    ap=argparse.ArgumentParser()
    ap.add_argument("--upstream",type=Path,required=True)
    ap.add_argument("--lzx",type=Path,required=True)
    ap.add_argument("--output",type=Path,required=True)
    a=ap.parse_args()
    sys.path.insert(0,str(a.upstream/"tools"))
    from decode_image import decode
    from analyze_decoded import pe_info
    from pirs import parse as parse_pirs
    p=(a.upstream/"originals/x360/Xbox360-Metro-V2-17559/SystemUpdate_17559_USB/$SystemUpdate/su20076000_00000000").read_bytes()
    if sha(p)!=PIRS_SHA: raise SystemExit("pinned PIRS hash mismatch")
    raw=parse_pirs(p)["$flash_xam.xex"]["payload"]
    if sha(raw)!=XAM_SHA: raise SystemExit("pinned XAM hash mismatch")
    image,info=decode(raw,a.lzx); base=info["image_base"]
    if base!=0x815F0000: raise SystemExit("unexpected XAM base")
    pe=pe_info(image,base); funcs=pe.pop("functions")
    starts=[f[0] for f in funcs]
    md=Cs(CS_ARCH_PPC,CS_MODE_32|CS_MODE_BIG_ENDIAN); md.detail=False
    def containing(addr):
        lo,hi=0,len(starts)
        while lo<hi:
            mid=(lo+hi)//2
            if starts[mid]<=addr: lo=mid+1
            else: hi=mid
        i=lo-1
        if i>=0:
            st,n,pk=funcs[i]
            if st<=addr<st+n:return {"start":f"0x{st:08X}","size":n}
        return None
    def asm(st,n):
        return [{"address":f"0x{x.address:08X}","mnemonic":x.mnemonic,"operands":x.op_str}
                for x in md.disasm(image[st-base:st-base+n],st)]
    decoded=[]
    for st,n,pk in funcs:
        ins=asm(st,n)
        decoded.append((st,n,ins))
    direct={f"0x{x:08X}":[] for x in FOCUS}
    vrefs={f"0x{x:08X}":[] for x in VTABLES}
    indirect=[]
    caller_bodies={}
    for st,n,ins in decoded:
        for i,x in enumerate(ins):
            if x["mnemonic"]=="bl":
                try: target=int(x["operands"],0)
                except: target=None
                if target in FOCUS:
                    direct[f"0x{target:08X}"].append({"caller":f"0x{st:08X}","callsite":x["address"],"function_size":n})
                    caller_bodies[f"0x{st:08X}"]={"size":n,"disassembly":ins}
        upper={}
        for x in ins:
            pz=[z.strip() for z in x["operands"].split(",")]
            try:
                if x["mnemonic"]=="lis" and len(pz)==2:
                    upper[pz[0]]=(int(pz[1],0)&0xffff)<<16
                elif x["mnemonic"] in ("addi","ori") and len(pz)==3 and pz[1] in upper:
                    imm=int(pz[2],0)
                    val=((upper[pz[1]]+imm) if x["mnemonic"]=="addi" else (upper[pz[1]]|imm))&0xffffffff
                    if val in VTABLES:
                        vrefs[f"0x{val:08X}"].append({"function":f"0x{st:08X}","instruction":x})
            except (ValueError,IndexError): pass
        # Identify indirect calls. For mtctr rN followed by bctrl, walk back to
        # the most recent lwz rN, offset(base), then see if base came from [object+0].
        for i,x in enumerate(ins):
            if x["mnemonic"]!="mtctr": continue
            reg=x["operands"].strip()
            if i+1>=len(ins) or ins[i+1]["mnemonic"]!="bctrl": continue
            load=None
            for j in range(i-1,max(-1,i-9),-1):
                y=ins[j]
                if y["mnemonic"]=="lwz" and y["operands"].startswith(reg+","):
                    load=(j,y); break
            if not load: continue
            m=re.match(r"(r\d+),\s*(-?0x[0-9a-fA-F]+|-?\d+)\((r\d+)\)",load[1]["operands"])
            if not m: continue
            off=int(m.group(2),0); base_reg=m.group(3)
            origin=None
            for j in range(load[0]-1,max(-1,load[0]-8),-1):
                y=ins[j]
                if y["mnemonic"]=="lwz" and re.match(rf"{base_reg},\s*0\(r\d+\)",y["operands"]):
                    origin=y; break
            kind="vtable-like" if off>=0 and off%4==0 and origin else "callback/indirect"
            indirect.append({
                "function":f"0x{st:08X}","function_size":n,
                "callsite":x["address"],"target_register":reg,
                "slot_offset":f"0x{off:X}","slot_index":off//4 if off>=0 and off%4==0 else None,
                "kind":kind,"function_pointer_load":load[1],
                "object_vptr_load":origin,
                "context":ins[max(0,i-7):min(len(ins),i+2)]
            })
    tables={}
    for vb,label in VTABLES.items():
        es=[]
        for k in range(24):
            ad=vb+k*4; off=ad-base
            val=int.from_bytes(image[off:off+4],"big") if 0<=off<=len(image)-4 else None
            es.append({"slot":k,"address":f"0x{ad:08X}","value":f"0x{val:08X}" if val is not None else None,
                       "function":containing(val) if val is not None else None})
        tables[f"0x{vb:08X}"]={"label":label,"entries":es}
    out={"target":"retail Xbox 360 XAM 17559","pirs_sha256":sha(p),"xam_sha256":sha(raw),
         "decoded_sha256":info["sha256"],"image_base":f"0x{base:08X}",
         "vtables":tables,"vtable_address_xrefs":vrefs,"direct_callers":direct,"direct_caller_bodies":caller_bodies,
         "indirect_calls":indirect,
         "limitations":["Indirect-call classification is heuristic and must be checked against full instruction context.",
                        "Static references do not prove runtime object reachability or a live network data flow.",
                        "No response injection or console modification was performed."]}
    a.output.parent.mkdir(parents=True,exist_ok=True)
    a.output.write_text(json.dumps(out,indent=2)+"\n")
    mdout=["# Retail 17559 XAM XML object callgraph scan","","Static scan of vtable address construction, direct callers and indirect call sites."]
    for vb,t in tables.items():
        mdout += ["",f"## {t['label']} ({vb})","","| Slot | Address | Value | PDATA function |","|---:|---:|---:|---|"]
        for e in t["entries"]:
            fn=e["function"]; mdout.append(f"| {e['slot']} | {e['address']} | {e['value']} | {fn['start'] if fn else '—'} |")
    mdout += ["","## Vtable address xrefs",""]
    for addr,refs in vrefs.items():
        mdout += [f"### {addr}"]
        mdout += [f"- {x['function']} at {x['instruction']['address']}: {x['instruction']['mnemonic']} {x['instruction']['operands']}" for x in refs]
    mdout += ["","## Direct callers",""]
    for addr,refs in direct.items():
        mdout += [f"### {addr}"]
        mdout += [f"- caller {x['caller']} at {x['callsite']} (function size {x['function_size']})" for x in refs]
    mdout += ["","## Direct caller disassembly",""]
    for addr,body in caller_bodies.items():
        mdout += [f"### {addr} (size {body['size']})","~~~asm"]
        mdout += [f"{z['address']} {z['mnemonic']:<8} {z['operands']}" for z in body["disassembly"]]
        mdout += ["~~~",""]
    mdout += ["","## Indirect calls",""]
    for x in indirect:
        mdout += [f"### {x['function']} at {x['callsite']} — {x['kind']}"]
        mdout += [f"- slot offset {x['slot_offset']}; slot index {x['slot_index']}; target register {x['target_register']}"]
        mdout += ["~~~asm"]+[f"{z['address']} {z['mnemonic']:<8} {z['operands']}" for z in x["context"]]+["~~~",""]
    mdout += ["## Limitations",""]+[f"- {x}" for x in out["limitations"]]
    a.output.with_suffix(".md").write_text("\n".join(mdout)+"\n")
    print(json.dumps({"vtables":list(tables),"vtable_xrefs":{k:len(v) for k,v in vrefs.items()},
                      "direct_callers":{k:len(v) for k,v in direct.items()},"indirect_call_count":len(indirect)},indent=2))
if __name__=="__main__":main()
