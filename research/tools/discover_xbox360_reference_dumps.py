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
    os.makedirs("research/discovery", exist_ok=True)
    with open("research/discovery/xbox360-reference-dumps.json", "w", encoding="utf-8") as f:
        json.dump({"generated_utc": datetime.now(timezone.utc).isoformat(), "queries": QUERIES, "results": results}, f, indent=2)
    with open("research/discovery/xbox360-reference-dumps.md", "w", encoding="utf-8") as f:
        f.write("\\n".join(lines) + "\\n")
    print("\\n".join(lines[:14]))

if __name__ == "__main__":
    main()
