#!/usr/bin/env python3
"""Disassemble the three dashboard export targets resolved in report 59."""
import argparse
import hashlib
import json
import sys
from pathlib import Path

from capstone import Cs, CS_ARCH_PPC, CS_MODE_32, CS_MODE_BIG_ENDIAN

DASH_SHA = "3ad8f38d070eaf63cadac0697e3e8802c565cbfd0825a485347c5d718014f927"
IMAGE_SHA = "06a8446849184331dc1b513a894c08ad3f160dcec8473f70cdcae9f54b7c86f9"
BASE = 0x92000000
TARGETS = {
    0x928F1F40: "ordinal_0x2C84",
    0x92908658: "ordinal_0x2CAE",
    0x9290D3F8: "ordinal_0x2CCF",
    0x929084E8: "ordinal_0x2CAE_tail_target",
    0x9293A5FC: "ordinal_0x2C84_log_helper",
}

def sha(data):
    return hashlib.sha256(data).hexdigest()

def main():
    p = argparse.ArgumentParser()
    p.add_argument("--upstream", type=Path, required=True)
    p.add_argument("--lzx", type=Path, required=True)
    p.add_argument("--output", type=Path, required=True)
    p.add_argument("--before", type=int, default=12, help="instructions before each target")
    p.add_argument("--after", type=int, default=36, help="instructions from each target")
    a = p.parse_args()

    sys.path.insert(0, str(a.upstream / "tools"))
    from decode_image import decode

    dash_path = a.upstream / "originals/x360/Xbox360-Metro-V2-17559/dashboard-archive/dash.xex"
    raw = dash_path.read_bytes()
    if sha(raw) != DASH_SHA:
        raise SystemExit("dashboard source SHA-256 mismatch")
    image, meta = decode(raw, a.lzx)
    if meta["image_base"] != BASE or meta["sha256"] != IMAGE_SHA:
        raise SystemExit("dashboard decoded image identity mismatch")

    md = Cs(CS_ARCH_PPC, CS_MODE_32 | CS_MODE_BIG_ENDIAN)
    md.detail = True
    md.skipdata = True  # preserve alignment across Xenon/VMX128 words Capstone does not decode
    records = []
    for target, label in TARGETS.items():
        offset = target - BASE
        if offset < 0 or offset + 4 >= len(image):
            raise SystemExit(f"target outside decoded image: {target:08X}")
        start = max(0, offset - a.before * 4)
        end = min(len(image), offset + a.after * 4)
        start -= start % 4
        code = image[start:end]
        address = BASE + start
        instructions = []
        for insn in md.disasm(code, address):
            instructions.append({
                "address": f"0x{insn.address:08X}",
                "bytes": insn.bytes.hex().upper(),
                "mnemonic": insn.mnemonic,
                "operands": insn.op_str,
                "at_target": insn.address == target
            })
        records.append({
            "label": label,
            "target": f"0x{target:08X}",
            "window_start": f"0x{BASE+start:08X}",
            "instructions": instructions
        })

    result = {
        "target": "retail Xbox 360 dashboard 17559",
        "dashboard_source_sha256": sha(raw),
        "dashboard_decoded_sha256": sha(image),
        "image_base": f"0x{BASE:08X}",
        "decoder": "Capstone PowerPC 32-bit big-endian",
        "targets": records,
        "limitations": [
            "Disassembly windows are local instruction context, not proven function boundaries.",
            "PPC control-flow and indirect-call analysis is not complete.",
            "Instruction semantics must be traced through callers and data references before assigning API names."
        ]
    }
 
    # The import mapper found all three calls in one ContentExplorer startup function.
    ce_path = a.upstream / "originals/x360/Xbox360-Metro-V2-17559/live/system-online/5FDB7661E8A27DA7B4B053174ED8898D0669F749/Dash.MP.ContentExplorer.lex"
    ce_raw = ce_path.read_bytes()
    if sha(ce_raw) != "6ef972c81031f2b557bf9510afeaddc42145bc29b9a0eeddefd980ca52d51ea1":
        raise SystemExit("ContentExplorer source SHA-256 mismatch")
    ce_image, ce_meta = decode(ce_raw, a.lzx)
    if ce_meta["image_base"] != 0x9B100000 or ce_meta["sha256"] != "ffb64d56258c99317a836459b0c4438c408c5ee6c1ceb4e85c1f8c8174b1fa1f":
        raise SystemExit("ContentExplorer decoded image identity mismatch")
    ce_target = 0x9B102050
    ce_offset = ce_target - ce_meta["image_base"]
    ce_start = max(0, ce_offset - 8 * 4)
    ce_end = min(len(ce_image), ce_offset + 100 * 4)
    ce_instructions = []
    for insn in md.disasm(ce_image[ce_start:ce_end], ce_meta["image_base"] + ce_start):
        ce_instructions.append({
            "address": f"0x{insn.address:08X}",
            "bytes": insn.bytes.hex().upper(),
            "mnemonic": insn.mnemonic,
            "operands": insn.op_str,
            "at_entry": insn.address == ce_target
        })

    # Extract strings referenced by the three dashboard functions' immediate addresses.
    strings = []
    for address in (0x92135170, 0x9214C9D0, 0x9214D82C):
        off = address - BASE
        raw_window = image[off:off+96]
        ascii_text = "".join(chr(b) if 32 <= b < 127 else "." for b in raw_window)
        try:
            utf16_text = raw_window.decode("utf-16-be", errors="ignore").split("\\x00", 1)[0]
        except Exception:
            utf16_text = ""
        strings.append({"address": f"0x{address:08X}", "ascii_preview": ascii_text,
                        "utf16be_preview": utf16_text})

    ce_strings = []
    for address in (0x9B1004D0, 0x9B100520, 0x9B100540, 0x9B100548, 0x9B107344):
        off = address - ce_meta["image_base"]
        raw_window = ce_image[off:off+128]
        ascii_text = "".join(chr(b) if 32 <= b < 127 else "." for b in raw_window)
        try:
            utf16_text = raw_window.decode("utf-16-be", errors="ignore").split("\\x00", 1)[0]
        except Exception:
            utf16_text = ""
        ce_strings.append({"address": f"0x{address:08X}", "ascii_preview": ascii_text,
                           "utf16be_preview": utf16_text})

    result["contentexplorer"] = {
        "source_sha256": sha(ce_raw),
        "decoded_sha256": sha(ce_image),
        "image_base": f"0x{ce_meta['image_base']:08X}",
        "startup_caller": f"0x{ce_target:08X}",
        "startup_caller_window": ce_instructions
    }
    result["dashboard_referenced_data"] = strings
    result["contentexplorer_referenced_data"] = ce_strings
    a.output.parent.mkdir(parents=True, exist_ok=True)
    a.output.write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
    mdout = ["# 60 — Disassembly of the three resolved dashboard imports", "",
             "The dashboard XEX and decoded image hashes are checked before disassembly.",
             "Decoder: Capstone PowerPC 32-bit big-endian. Windows are context only; they do not establish function boundaries.", ""]
    for rec in records:
        mdout += [f"## {rec['label']} — {rec['target']}", "",
                  "```asm"]
        for insn in rec["instructions"]:
            marker = "  ; <— import target" if insn["at_target"] else ""
            mdout.append(f"{insn['address']}  {insn['bytes']:<8}  {insn['mnemonic']:<10} {insn['operands']}{marker}")
        mdout += ["```", ""]
    mdout += ["## ContentExplorer caller", "",
              "The three imports are called from one ContentExplorer function at `0x9B102050`. This is its local startup-path disassembly; exact function boundaries are not inferred here.", "",
              "```asm"]
    for insn in result["contentexplorer"]["startup_caller_window"]:
        marker = "  ; <— caller entry" if insn["at_entry"] else ""
        mdout.append(f"{insn['address']}  {insn['bytes']:<8}  {insn['mnemonic']:<10} {insn['operands']}{marker}")
    mdout += ["```", "", "## Data references", ""]
    for item in result["dashboard_referenced_data"]:
        mdout.append(f"- `{item['address']}`: ASCII `{item['ascii_preview']}`; UTF-16BE `{item['utf16be_preview']}`.")
    mdout += ["", "## ContentExplorer referenced data", ""]
    for item in result["contentexplorer_referenced_data"]:
        mdout.append(f"- `{item['address']}`: ASCII `{item['ascii_preview']}`; UTF-16BE `{item['utf16be_preview']}`.")
    mdout += ["", "## Limits", ""] + [f"- {x}" for x in result["limitations"]]
    a.output.with_suffix(".md").write_text("\n".join(mdout) + "\n", encoding="utf-8")
    print(json.dumps({"json": str(a.output), "markdown": str(a.output.with_suffix(".md")),
                      "targets": records}, indent=2))

if __name__ == "__main__":
    main()
