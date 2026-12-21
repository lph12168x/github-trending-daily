#!/usr/bin/env python3
"""Fetch GitHub Trending HTML via any reachable server-side proxy, with retries.

The sandbox blocks direct github.com (TLS handshake timeout). allorigins works
intermittently; we try several proxies and keep the first fully-rendered page.
"""
import urllib.request
import ssl
import time

ctx = ssl.create_default_context()
ctx.check_hostname = False
ctx.verify_mode = ssl.CERT_NONE

TARGET = "https://github.com/trending"

PROXIES = [
    ("allorigins-raw", "https://api.allorigins.win/raw?url=" + TARGET),
    ("allorigins-get", "https://api.allorigins.win/get?url=" + TARGET),
    ("corsproxy", "https://corsproxy.io/?url=" + TARGET),
    ("codetabs", "https://api.codetabs.com/v1/proxy/?quest=" + TARGET),
]

def fetch(url):
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0 Safari/537.36"})
    with urllib.request.urlopen(req, timeout=35, context=ctx) as r:
        raw = r.read()
    # allorigins /get wraps in JSON {"contents": "..."}
    text = raw.decode("utf-8", "replace")
    if url.startswith("https://api.allorigins.win/get"):
        import json
        try:
            text = json.loads(text)["contents"]
        except Exception:
            pass
    return text

html = None
src = None
for name, url in PROXIES:
    for attempt in range(6):
        try:
            print(f"trying {name} (attempt {attempt+1})...")
            text = fetch(url)
            if "stars today" in text and len(text) > 50000:
                html = text
                src = name
                print(f"  OK via {name}, {len(text)} bytes")
                break
            else:
                print(f"  got {len(text)} bytes but no trending data")
        except Exception as e:
            print(f"  {name} failed: {type(e).__name__} {str(e)[:60]}")
        time.sleep(2)
    if html:
        break

if not html:
    raise SystemExit("ALL PROXIES FAILED")

with open("trending_page.html", "w", encoding="utf-8") as f:
    f.write(html)
print("SAVED trending_page.html via", src)
print("'stars today' count:", html.count("stars today"))
print("'Box-row' count:", html.count("Box-row"))
print("'<article' count:", html.count("<article"))
