#!/usr/bin/env python3
"""Fetch + parse GitHub Trending for 2026-07-14."""
import re
import json
import urllib.request

URL = "https://github.com/trending"

req = urllib.request.Request(URL, headers={
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
                  "(KHTML, like Gecko) Chrome/124.0 Safari/537.36",
    "Accept-Language": "en-US,en;q=0.9",
})
import time
html = None
last_err = None
for attempt in range(1, 6):
    try:
        html = urllib.request.urlopen(req, timeout=45).read().decode("utf-8", "replace")
        break
    except Exception as e:  # noqa
        last_err = e
        print(f"  attempt {attempt} failed: {e}")
        time.sleep(3)
if not html:
    raise SystemExit(f"FAILED to fetch after retries: {last_err}")
print("FETCHED", len(html), "bytes")

blocks = re.split(r'<article class="Box-row">', html)[1:]
print("BLOCKS", len(blocks))

repos = []
for b in blocks:
    # first real repo link in the block (h2 comes first, before any sponsor)
    m = None
    for cand in re.finditer(r'href="/([A-Za-z0-9._\-]+/[A-Za-z0-9._\-]+)"', b):
        nm = cand.group(1)
        if nm.startswith("sponsors/"):
            continue
        m = cand
        break
    if not m:
        continue
    full = m.group(1)
    url = "https://github.com/" + full
    dm = re.search(r'<p class="col-9 color-fg-muted[^"]*">\s*(.*?)\s*</p>', b, re.S)
    desc = re.sub(r"<.*?>", "", dm.group(1)).strip() if dm else ""
    lm = re.search(r'<span itemprop="programmingLanguage">([^<]+)</span>', b)
    lang = lm.group(1).strip() if lm else "Unknown"
    sm = re.search(r'/stargazers"[^>]*>.*?</svg>\s*([\d,]+)', b, re.S)
    total = int(sm.group(1).replace(",", "")) if sm else 0
    ym = re.search(r'([\d,]+)\s*stars today', b)
    today = int(ym.group(1).replace(",", "")) if ym else 0
    repos.append({
        "name": full, "url": url, "lang": lang,
        "total": total, "today": today, "desc": desc,
    })

print("PARSED", len(repos))
print(json.dumps(repos, ensure_ascii=False, indent=2))
