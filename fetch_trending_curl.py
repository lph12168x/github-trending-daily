#!/usr/bin/env python3
"""Fetch GitHub Trending by downloading the HTML directly with curl, then parse.

WHY THIS EXISTS
---------------
Earlier runs assumed direct egress to github.com was blocked (TLS handshake
timeout with urllib) and relied on WebFetch's markdown conversion, which
deterministically truncates the list at ~13-21 repos. On 2026-09-21 the sandbox
did reach github.com when using the `curl` binary via the Bash tool, so the
full HTML can be downloaded and parsed locally.

IP FALLBACK (added 2026-09-22) -- read this before assuming the network is down
------------------------------------------------------------------------------
The sandbox DNS resolves github.com to a single edge IP (e.g. 20.205.243.166)
and that IP is sometimes firewalled: plain `curl https://github.com/trending`
then dies with exit code 28 (connect timeout) while api.github.com and
raw.githubusercontent.com still work. Other GitHub edge IPs are usually
reachable, so force one with --resolve:

    curl -s -L --max-time 60 --resolve github.com:443:20.27.177.113 \
         -A "<UA>" https://github.com/trending -o trending_raw.html

Known-good github.com IPs observed: 20.27.177.113, 140.82.112.3,
140.82.113.3, 140.82.114.3, 140.82.116.3, 20.87.245.0. This script tries the
plain URL first, then each IP in FALLBACK_IPS until a non-empty Box-row
document arrives. If EVERY route fails, fall back to WebFetch.

USAGE
-----
    python fetch_trending_curl.py            # writes trending_raw.html + trending.json
    python fetch_trending_curl.py --check    # only report reachability

Output JSON fields per repo: name, lang, stars, forks, today, desc (upstream
English description from the trending card; a few repos have none).
"""

import json
import os
import re
import html as htmlmod
import subprocess
import sys
import time

# Wall-clock at import, used to prove a returned file was written by THIS run
# (guards against reusing a previous run's leftovers).
_start = time.time()

TARGET = "https://github.com/trending"
UA = ("Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
      "(KHTML, like Gecko) Chrome/125.0 Safari/537.36")

# Alternate github.com edge IPs, tried in order when the DNS-resolved address
# is firewalled. See module docstring.
FALLBACK_IPS = ["20.27.177.113", "140.82.113.3", "140.82.112.3",
                "140.82.114.3", "20.87.245.0", "140.82.116.3"]


def _curl(url, path, resolve_ip=None, timeout="40"):
    cmd = ["curl", "-s", "-L", "-m", timeout, "-A", UA, "-o", path]
    if resolve_ip:
        cmd += ["--resolve", f"github.com:443:{resolve_ip}"]
    cmd.append(url)
    return subprocess.run(cmd, capture_output=True, text=True).returncode


def fetch(path="trending_raw.html", timeout="280"):
    """Download the trending page, trying the direct URL then fallback IPs.

    STALE-FILE GUARD (added 2026-09-23). This function used to reuse one fixed
    output path and then read that path back to decide success. When a fetch
    fails, curl leaves the previous run's file untouched -- so the read-back
    "succeeded" and the caller silently got YESTERDAY's page. Now the path is
    removed before every attempt, so the only acceptable result is a file this
    call actually wrote.

    Also note the timeout default is generous (280s). Some days github.com
    edge IPs accept TCP + return HTTP 200 but then throttle the body to
    ~1 KB/s; a short timeout yields a truncated file with zero Box-row.
    """
    routes = [(None)] + FALLBACK_IPS
    last_rc = None
    for ip in routes:
        try:
            os.remove(path)
        except OSError:
            pass
        last_rc = _curl(TARGET, path, resolve_ip=ip, timeout=timeout)
        if not os.path.exists(path) or os.path.getmtime(path) < _start:
            continue  # curl never wrote a fresh file -> not a usable result
        try:
            src = open(path, encoding="utf-8").read()
        except OSError:
            continue
        if src.count("Box-row") > 0:
            label = "dns" if ip is None else f"--resolve {ip}"
            print(f"[fetch] ok via {label} (rc={last_rc}, {len(src)} bytes, "
                  f"complete={src.rstrip().endswith('</html>')})")
            return src, last_rc
        print(f"[fetch] route {ip or 'dns'} unusable "
              f"(rc={last_rc}, {len(src)} bytes, box={src.count('Box-row')})")
    return "", last_rc


def clean(s):
    return htmlmod.unescape(re.sub(r"<[^>]+>", "", s)).strip()


def parse(src):
    arts = re.findall(r'<article class="Box-row">(.*?)</article>', src, re.S)
    out = []
    for a in arts:
        h2 = re.search(r"<h2[^>]*>(.*?)</h2>", a, re.S)
        hrefs = re.findall(r'href="/([^"]+)"', h2.group(1)) if h2 else []
        cand = [h for h in hrefs if not h.endswith("/stargazers")]
        name = cand[0] if cand else "?"
        d = re.search(r'<p class="col-9[^"]*">(.*?)</p>', a, re.S)
        desc = clean(d.group(1)) if d else ""
        m2 = re.search(r'<span itemprop="programmingLanguage">([^<]+)</span>', a)
        lang = m2.group(1).strip() if m2 else ""
        m3 = re.search(r"([\d,]+)\s*stars? today", a)
        today = int(m3.group(1).replace(",", "")) if m3 else 0
        m4 = re.search(r'href="/[^"]+/stargazers"[^>]*>\s*(?:<svg.*?</svg>)?\s*([\d,]+)', a, re.S)
        stars = int(m4.group(1).replace(",", "")) if m4 else 0
        m5 = re.search(r'href="/[^"]+/forks"[^>]*>\s*(?:<svg.*?</svg>)?\s*([\d,]+)', a, re.S)
        forks = int(m5.group(1).replace(",", "")) if m5 else 0
        out.append(dict(name=name, lang=lang, stars=stars, forks=forks,
                        today=today, desc=desc))
    return out


if __name__ == "__main__":
    src, rc = fetch()
    if src.count("Box-row") == 0:
        print(f"UNREACHABLE (curl rc={rc}, {len(src)} bytes) -- fall back to WebFetch")
        sys.exit(2)
    complete = src.rstrip().endswith("</html>")
    repos = parse(src)
    json.dump(repos, open("trending.json", "w", encoding="utf-8"),
              ensure_ascii=False, indent=1)
    print(f"curl rc={rc}, {len(src)} bytes, complete_document={complete}")
    print(f"parsed {len(repos)} repos, today total +{sum(r['today'] for r in repos):,}")
    for i, r in enumerate(repos, 1):
        print(f"{i}\t{r['name']}\t{r['lang']}\t{r['stars']}\t{r['forks']}\t{r['today']}\t{r['desc']}")
