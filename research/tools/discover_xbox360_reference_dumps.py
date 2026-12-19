#!/usr/bin/env python3
"""Discover public Xbox 360 reference-dump metadata; never downloads dump payloads."""
import json, os, re, time
from urllib.parse import urlencode, urlparse
from urllib.request import Request, urlopen
from datetime import datetime, timezone

QUERIES = [
    "Xbox 360 NAND dump",
    "Xbox 360 full flash dump",
    "Xbox 360 dashboard 17559",
    "Xbox 360 system update 17559",
    "Xbox 360 filesystem dump",
    "Xbox 360 17559 XAM XEX disassembly",
    "Xbox 360 17559 retail dashboard reverse engineering",
]
UA = "360str2hax-reference-discovery/1.0 (research metadata only)"

def get_json(url, token=None):
    headers = {"User-Agent": UA, "Accept": "application/vnd.github+json"}
    if token:
        headers["Authorization"] = "Bearer " + token
    req = Request(url, headers=headers)
    with urlopen(req, timeout=25) as response:
        return json.load(response)

def clean(value, limit=500):
    if isinstance(value, list):
        value = " ".join(map(str, value))
    value = re.sub(r"\\s+", " ", str(value or "")).strip()
    return value[:limit]

def main():
    token = os.environ.get("GITHUB_TOKEN")
    results = []
    seen = set()
    for query in QUERIES:
        params = urlencode({"q": query, "fl[]": ["identifier", "title", "description", "mediatype"], "rows": 12, "page": 1, "output": "json"}, doseq=True)
        # Internet Archive advancedsearch returns metadata only; no file payload is fetched.
        url = "https://archive.org/advancedsearch.php?" + params
        try:
            docs = get_json(url).get("response", {}).get("docs", [])
            for item in docs:
                ident = clean(item.get("identifier"), 180)
                if not ident or ("archive.org", ident) in seen:
                    continue
                seen.add(("archive.org", ident))
                results.append({"query": query, "site": "Internet Archive", "domain": "archive.org",
                    "title": clean(item.get("title"), 250), "identifier": ident,
                    "url": "https://archive.org/details/" + ident,
                    "description": clean(item.get("description")), "media_type": clean(item.get("mediatype"), 80),
                    "payload_downloaded": False})
        except Exception as exc:
            results.append({"query": query, "site": "Internet Archive", "error": clean(exc, 250)})

    for query in QUERIES:
        params = urlencode({"q": query, "per_page": 10, "sort": "updated"})
        url = "https://api.github.com/search/repositories?" + params
        try:
            docs = get_json(url, token).get("items", [])
            for item in docs:
                full = clean(item.get("full_name"), 180)
                key = ("github.com", full)
                if not full or key in seen:
                    continue
                seen.add(key)
                results.append({"query": query, "site": "GitHub", "domain": "github.com",
                    "title": clean(item.get("full_name"), 250), "url": clean(item.get("html_url"), 500),
                    "description": clean(item.get("description")), "stars": item.get("stargazers_count", 0),
                    "payload_downloaded": False})
        except Exception as exc:
            results.append({"query": query, "site": "GitHub", "error": clean(exc, 250)})
        time.sleep(1)

    # Expand selected Internet Archive entries into file inventories. This requests
    # metadata JSON only; no XEX, NAND, ZIP, or other payload is downloaded.
    archive_candidates = [
        r for r in results
        if r.get("identifier") and any(term in (r.get("title", "") + " " + r.get("description", "")).lower()
            for term in ("17559", "retail files pack", "system update", "nand dump", "flash dump"))
    ][:12]
    inventories = []
    for item in archive_candidates:
        ident = item["identifier"]
        try:
            meta = get_json("https://archive.org/metadata/" + ident)
            files = []
            for f in meta.get("files", []):
                name = clean(f.get("name"), 300)
                if not name:
                    continue
                low = name.lower()
                relevant = (low.endswith((".xex", ".xexp", ".xttp", ".bin", ".elf", ".map", ".ini", ".zip", ".7z", ".rar"))
                            or any(t in low for t in ("17559", "kernel", "xam", "dash", "flash", "nand", "systemupdate")))
                if relevant:
                    files.append({"name": name, "size": clean(f.get("size"), 40),
                                  "format": clean(f.get("format"), 80),
                                  "sha1": clean(f.get("sha1"), 80),
                                  "md5": clean(f.get("md5"), 80)})
            inventories.append({"identifier": ident, "url": item["url"], "metadata_ok": True,
                                "file_count": len(meta.get("files", [])), "relevant_files": files[:250]})
        except Exception as exc:
            inventories.append({"identifier": ident, "url": item["url"], "metadata_ok": False,
                                "error": clean(exc, 250), "relevant_files": []})
        time.sleep(0.2)

    sources = sorted({r.get("site") for r in results if r.get("title")})
    domains = sorted({r.get("domain") for r in results if r.get("title")})
    lines = [
        "# Xbox 360 reference dump discovery",
        "",
        f"Generated: {datetime.now(timezone.utc).isoformat()}",
        "",
        "## Summary",
        "",
        f"- Metadata matches: {sum(bool(r.get('title')) for r in results)}",
        f"- Websites found: {', '.join(sources) if sources else 'None'}",
        f"- Domains found: {', '.join(domains) if domains else 'None'}",
        "- Search scope: public metadata for NAND/flash dumps, dashboard 17559, system updates, and filesystem dumps.",
        "- Safety: this workflow does not download, unpack, execute, or redistribute dump payloads.",
        "- File inventory: selected Internet Archive entries are expanded using metadata JSON only; payload files are never downloaded.",
        "- Important: console-specific NAND images may contain unique keys and account/device secrets. Do not upload a personal NAND or KeyVault to this repository or a public workflow.",
        "",
        "## Results",
        ""
    ]
    for r in results:
        if not r.get("title"):
            lines.append(f"- Search error ({r.get('site')} / {r.get('query')}): {r.get('error')}")
            continue
        lines += [f"### {r['title']}", f"- Website: {r['site']} ({r.get('domain')})",
                  f"- Search query: {r['query']}", f"- URL: {r['url']}",
                  f"- Description: {r.get('description') or 'No description supplied'}"]
        if r.get("identifier"): lines.append(f"- Archive identifier: {r['identifier']}")
        if r.get("media_type"): lines.append(f"- Media type: {r['media_type']}")
        if r.get("stars") is not None: lines.append(f"- GitHub stars: {r['stars']}")
        lines.append("- Payload downloaded: no")
        lines.append("")
    lines += ["## Archive file inventories", ""]
    for inv in inventories:
        lines += [f"### {inv['identifier']}", f"- URL: {inv['url']}",
                  f"- Metadata retrieved: {'yes' if inv['metadata_ok'] else 'no'}",
                  f"- Archive file count: {inv.get('file_count', 'unknown')}"]
        if inv.get("error"):
            lines.append(f"- Error: {inv['error']}")
        for f in inv.get("relevant_files", []):
            detail = f"- {f['name']} (size={f.get('size') or 'unknown'}, format={f.get('format') or 'unknown'}"
            if f.get("sha1"): detail += f", sha1={f['sha1']}"
            detail += ")"
            lines.append(detail)
        lines.append("")
    os.makedirs("research/discovery", exist_ok=True)
    with open("research/discovery/xbox360-reference-dumps.json", "w", encoding="utf-8") as f:
        json.dump({"generated_utc": datetime.now(timezone.utc).isoformat(), "queries": QUERIES, "results": results, "archive_inventories": inventories}, f, indent=2)
    with open("research/discovery/xbox360-reference-dumps.md", "w", encoding="utf-8") as f:
        f.write("\n".join(lines) + "\n")
    print("\n".join(lines[:14]))

if __name__ == "__main__":
    main()
