#!/usr/bin/env python3
"""Fetch GitHub Trending and generate HTML+MD reports.
Supports light/dark theme, updates index.html, pushes to GitHub.
"""

import re
import json
import subprocess
import sys
from datetime import date
from urllib.request import urlopen, Request
from html.parser import HTMLParser

# ─── Config ───────────────────────────────────────────────────────────────
TODAY = date.today()
TODAY_STR = TODAY.isoformat()          # 2026-07-05
TODAY_FMT = TODAY.strftime("%Y年%m月%d日")  # 2026年07月05日

HEADERS = {
    "User-Agent": (
        "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
        "AppleWebKit/537.36 (KHTML, like Gecko) "
        "Chrome/126.0.0.0 Safari/537.36"
    ),
    "Accept": "text/html,application/xhtml+xml",
    "Accept-Language": "en-US,en;q=0.9",
}

LANG_COLORS = {
    "Python":       "#3776AB",
    "TypeScript":   "#3178C6",
    "JavaScript":   "#F7DF1E",
    "Rust":         "#CE422B",
    "Go":           "#00ADD8",
    "C++":          "#00599C",
    "C":            "#A8B9CC",
    "Java":         "#ED8B00",
    "Shell":        "#89E051",
    "Ruby":         "#CC342D",
    "PHP":          "#777BB4",
    "Swift":        "#FA7343",
    "Kotlin":      "#7F52FF",
    "Dart":         "#0175C2",
    "HTML":         "#E34F26",
    "CSS":          "#1572B6",
    "Jupyter Notebook": "#DA5B0B",
    "Haskell":      "#5E5086",
    "C#":           "#178600",
    "OCaml":        "#EC6813",
    "Zig":          "#FF6F00",
    "Lua":          "#000080",
    "Clojure":     "#5881D8",
}

# ─── Fetcher ──────────────────────────────────────────────────────────────
def fetch_html():
    url = "https://github.com/trending"
    req = Request(url, headers=HEADERS)
    with urlopen(req, timeout=30) as resp:
        return resp.read().decode("utf-8", errors="replace")


def parse_trending(html):
    """Parse GitHub Trending HTML with regex (stdlib only)."""
    repos = []

    # Split by <article> tags — each repo is in an <article>
    # GitHub's trending page wraps each repo in <article class="Box-row">
    articles = re.split(r'<article[^>]*>', html)

    for block in articles[1:]:   # skip text before first <article>
        try:
            # --- repo name ---
            m = re.search(r'<h2[^>]*>.*?<a\s+href="/( [^"?]+ )"', block, re.DOTALL | re.VERBOSE)
            if not m:
                continue
            name = m.group(1).strip()
            if "/" not in name:
                continue

            # --- description ---
            # GitHub uses <p class="col-9 color-fg-muted"> for the description
            desc = ""
            dm = re.search(
                r'<p[^>]*class="[^"]*col-9[^"]*"[^>]*>(.*?)</p>',
                block, re.DOTALL
            )
            if dm:
                # Remove HTML tags and clean up
                desc = re.sub(r'<[^>]+>', '', dm.group(1))
                desc = desc.strip().replace("\n", " ").replace("  ", " ")

            # --- language ---
            lang = "Unknown"
            lm = re.search(
                r'<span[^>]*itemprop="programmingLanguage"[^>]*>(.*?)</span>',
                block, re.DOTALL
            )
            if lm:
                lang = lm.group(1).strip()

            # --- total stars ---
            total = 0
            # Look for stargazers link: /stargazers" … > NNN
            sm = re.search(
                r'/stargazers"[^>]*>\s*([\d,]+)\s*</a>',
                block, re.DOTALL
            )
            if sm:
                try:
                    total = int(sm.group(1).replace(",", ""))
                except ValueError:
                    pass

            # Also try the newer GitHub structure
            if total == 0:
                sm2 = re.search(
                    r'stargazers">\s*<svg[^>]*/>\s*([\d,]+)',
                    block, re.DOTALL
                )
                if sm2:
                    try:
                        total = int(sm2.group(1).replace(",", ""))
                    except ValueError:
                        pass

            # --- today stars ---
            today = 0
            # Pattern: "N stars today" or "Nk stars today"
            tm = re.search(
                r'([\d,.]+)\s*([kK]?)\s+stars?\s+today',
                block, re.IGNORECASE
            )
            if tm:
                num_str = tm.group(1).replace(",", "").replace(".", "")
                try:
                    num = float(tm.group(1).replace(",", ""))
                    if tm.group(2).lower() == "k":
                        num *= 1000
                    today = int(num)
                except ValueError:
                    pass

            # Also try: look for the today-stars element
            if today == 0:
                tm2 = re.search(
                    r'today[^<]*</span>\s*([\d,]+)',
                    block, re.DOTALL | re.IGNORECASE
                )
                if tm2:
                    try:
                        today = int(tm2.group(1).replace(",", ""))
                    except ValueError:
                        pass

            repos.append({
                "name":   name,
                "url":    f"https://github.com/{name}",
                "desc":   desc,
                "lang":   lang,
                "total":  total,
                "today":  today,
            })
        except Exception as e:
            print(f"[warn] Failed to parse a repo block: {e}", file=sys.stderr)
            continue

    return repos


# ─── HTML Generator ───────────────────────────────────────────────────────
CSS = """*,*::before,*::after{box-sizing:border-box;margin:0;padding:0}
:root{
  --bg:#f6f8fa;--bg-card:#fff;--text:#1f2328;--text-secondary:#656d76;
  --border:#d0d7de;--accent:#0969da;--accent-light:#ddf4ff;
  --star:#e67700;--rank-bg:#f6f8fa;--shadow:0 1px 3px rgba(0,0,0,.08);
  --gold:#ffd700;--silver:#c0c0c0;--bronze:#cd7f32;
}
[data-theme="dark"]{
  --bg:#0d1117;--bg-card:#161b22;--text:#e6edf3;--text-secondary:#8b949e;
  --border:#30363d;--accent:#58a6ff;--accent-light:#0c2d6b;
  --star:#f0883e;--rank-bg:#0d1117;--shadow:0 1px 3px rgba(0,0,0,.3);
}
body{font-family:-apple-system,BlinkMacSystemFont,'Segoe UI','Noto Sans SC',Helvetica,Arial,sans-serif;background:var(--bg);color:var(--text);line-height:1.6;transition:background .3s,color .3s;min-height:100vh}
.header{background:linear-gradient(135deg,#0d1117 0%,#161b22 50%,#0d1117 100%);color:#fff;padding:48px 24px 36px;text-align:center;position:relative}
.header h1{font-size:2rem;font-weight:700;margin-bottom:8px}
.header .subtitle{color:rgba(255,255,255,.7);font-size:1rem}
.theme-toggle{position:absolute;top:20px;right:24px;background:rgba(255,255,255,.15);border:1px solid rgba(255,255,255,.25);color:#fff;padding:8px 16px;border-radius:8px;cursor:pointer;font-size:.9rem;transition:background .2s}
.theme-toggle:hover{background:rgba(255,255,255,.25)}
.back-nav{max-width:900px;margin:24px auto 0;padding:0 24px}
.back-nav a{color:var(--accent);text-decoration:none;font-size:.9rem;font-weight:600}
.back-nav a:hover{text-decoration:underline}
.summary{max-width:900px;margin:20px auto 0;padding:20px 24px;background:var(--bg-card);border:1px solid var(--border);border-radius:12px;display:flex;gap:32px;flex-wrap:wrap;justify-content:center;box-shadow:var(--shadow)}
.summary-item{text-align:center}
.summary-num{font-size:1.8rem;font-weight:700;color:var(--accent)}
.summary-label{font-size:.85rem;color:var(--text-secondary);margin-top:2px}
.container{max-width:900px;margin:32px auto;padding:0 24px}
.repo-card{display:flex;gap:16px;padding:20px;background:var(--bg-card);border:1px solid var(--border);border-radius:12px;margin-bottom:12px;box-shadow:var(--shadow);transition:transform .15s,border-color .2s}
.repo-card:hover{transform:translateY(-2px);border-color:var(--accent)}
.repo-rank{flex-shrink:0;width:44px;height:44px;display:flex;align-items:center;justify-content:center;background:var(--rank-bg);border:2px solid var(--border);border-radius:10px;font-weight:700;font-size:1rem;color:var(--text-secondary)}
.repo-card:nth-child(1) .repo-rank{border-color:var(--gold);color:var(--gold);background:rgba(255,215,0,.1)}
.repo-card:nth-child(2) .repo-rank{border-color:var(--silver);color:var(--silver);background:rgba(192,192,192,.1)}
.repo-card:nth-child(3) .repo-rank{border-color:var(--bronze);color:var(--bronze);background:rgba(205,127,50,.1)}
.repo-body{flex:1;min-width:0}
.repo-header{display:flex;align-items:center;gap:12px;flex-wrap:wrap;margin-bottom:6px}
.repo-name{font-size:1.1rem;font-weight:600;color:var(--accent);text-decoration:none}
.repo-name:hover{text-decoration:underline}
.stars-today{font-size:.8rem;background:var(--accent-light);color:var(--accent);padding:3px 12px;border-radius:20px;font-weight:600;white-space:nowrap}
.repo-desc{font-size:.9rem;color:var(--text-secondary);margin-bottom:10px;line-height:1.55}
.repo-meta{display:flex;align-items:center;gap:6px;font-size:.85rem;color:var(--text-secondary);flex-wrap:wrap}
.lang-dot{width:12px;height:12px;border-radius:50%;display:inline-block;flex-shrink:0}
.meta-sep{color:var(--border)}
.today-stars{color:var(--star);font-weight:600}
.stats-section{max-width:900px;margin:0 auto 32px;padding:0 24px}
.stats-section h2{font-size:1.3rem;font-weight:700;margin-bottom:16px;color:var(--text);border-bottom:1px solid var(--border);padding-bottom:8px}
.lang-grid{display:flex;flex-wrap:wrap;gap:10px}
.lang-badge{display:flex;align-items:center;gap:6px;background:var(--bg-card);border:1px solid var(--border);padding:6px 14px;border-radius:20px;font-size:.85rem;color:var(--text-secondary);box-shadow:var(--shadow)}
.lang-badge .dot{width:10px;height:10px;border-radius:50%}
.lang-badge strong{color:var(--text)}
.insight-box{max-width:900px;margin:0 auto 32px;padding:20px 24px;background:var(--bg-card);border:1px solid var(--border);border-radius:12px;box-shadow:var(--shadow)}
.insight-box h2{font-size:1.2rem;font-weight:700;margin-bottom:12px;color:var(--text)}
.insight-box ul{margin-left:20px}
.insight-box li{margin-bottom:8px;color:var(--text-secondary);line-height:1.5}
.insight-box li strong{color:var(--text)}
.footer{text-align:center;padding:32px 24px;color:var(--text-secondary);font-size:.85rem;border-top:1px solid var(--border);margin-top:32px}
.footer a{color:var(--accent);text-decoration:none}
.footer a:hover{text-decoration:underline}
@media(max-width:600px){
  .header h1{font-size:1.4rem}
  .summary{gap:16px}
  .summary-num{font-size:1.3rem}
  .repo-card{flex-direction:column;gap:10px}
  .repo-rank{width:36px;height:36px;font-size:.85rem}
}"""

def gen_html(repos):
    total_stars = sum(r["today"] for r in repos)
    lang_stats = {}
    for r in repos:
        lang_stats[r["lang"]] = lang_stats.get(r["lang"], 0) + 1

    # --- cards ---
    cards_lines = []
    for i, r in enumerate(repos, 1):
        lc = LANG_COLORS.get(r["lang"], "#888")
        card = (
            f'<div class="repo-card">\n'
            f'  <div class="repo-rank">#{i}</div>\n'
            f'  <div class="repo-body">\n'
            f'    <div class="repo-header">\n'
            f'      <a class="repo-name" href="{r["url"]}" target="_blank">{r["name"]}</a>\n'
            f'      <span class="stars-today">+{r["today"]:,} ⭐ today</span>\n'
            f'    </div>\n'
            f'    <p class="repo-desc">{r["desc"]}</p>\n'
            f'    <div class="repo-meta">\n'
            f'      <span class="lang-dot" style="background:{lc}"></span>\n'
            f'      <span>{r["lang"]}</span>\n'
            f'      <span class="meta-sep">·</span>\n'
            f'      <span>⭐ {r["total"]:,}</span>\n'
            f'      <span class="meta-sep">·</span>\n'
            f'      <span class="today-stars">📈 +{r["today"]:,} today</span>\n'
            f'    </div>\n'
            f'  </div>\n'
            f'</div>'
        )
        cards_lines.append(card)
    cards_html = "\n".join(cards_lines)

    # --- lang badges ---
    lang_items = []
    for lang, cnt in sorted(lang_stats.items(), key=lambda x: -x[1]):
        lc = LANG_COLORS.get(lang, "#888")
        lang_items.append(
            f'<div class="lang-badge">'
            f'<span class="dot" style="background:{lc}"></span>'
            f' <strong>{lang}</strong> {cnt} 个'
            f'</div>'
        )
    lang_html = "\n".join(lang_items)

    # --- insights ---
    top = repos[0]
    top_lang = max(lang_stats.items(), key=lambda x: x[1])
    ai_count = sum(
        1 for r in repos
        if any(kw in (r["desc"] or "").lower() for kw in ["ai", "agent", "llm", "gpt", "claude", "machine learning", "ml"])
    )
    sec_count = sum(
        1 for r in repos
        if any(kw in (r["desc"] or "").lower() for kw in ["security", "vulnerability", "penetration", "exploit", "hack"])
    )
    china_count = sum(
        1 for r in repos
        if any(org in r["name"].lower() for org in ["alibaba", "tencent", "baidu", "huawei", "bytedance", "ant-", "dingtalk"])
    )

    insights = []
    insights.append(
        f'<li><strong>{top["name"]} 领跑今日榜单</strong>：'
        f'今日新增 <strong>+{top["today"]:,}</strong> Stars，{top["desc"][:60]}…'
        f'</li>'
    )
    insights.append(
        f'<li><strong>{top_lang[0]} 最为活跃</strong>：'
        f'占据 {top_lang[1]} 个 Trending 席位，占比 {int(top_lang[1]/len(repos)*100)}%。</li>'
    )
    if ai_count > 0:
        insights.append(
            f'<li><strong>AI 赛道持续火热</strong>：'
            f'{ai_count} 个仓库与 AI/Agent 相关，AI 编程工具、Agent 框架多点开花。</li>'
        )
    if sec_count > 0:
        insights.append(
            f'<li><strong>安全工具受关注</strong>：'
            f'{sec_count} 个安全相关仓库上榜，AI 驱动的安全工具成为新趋势。</li>'
        )
    if china_count > 0:
        insights.append(
            f'<li><strong>中国项目表现亮眼</strong>：'
            f'{china_count} 个来自中国团队/开发者的项目上榜。</li>'
        )
    insights_html = "\n".join(insights)

    html = (
        f'<!DOCTYPE html>\n'
        f'<html lang="zh-CN">\n'
        f'<head>\n'
        f'  <meta charset="UTF-8">\n'
        f'  <meta name="viewport" content="width=device-width, initial-scale=1.0">\n'
        f'  <title>GitHub Trending {TODAY_FMT} · 每日简报</title>\n'
        f'  <style>{CSS}</style>\n'
        f'</head>\n'
        f'<body>\n'
        f'  <header class="header">\n'
        f'    <button class="theme-toggle" onclick="toggleTheme()" id="themeBtn">🌙 Dark</button>\n'
        f'    <h1>🔍 GitHub Trending 每日简报</h1>\n'
        f'    <p class="subtitle">{TODAY_FMT} · {len(repos)} 个仓库 · 今日新增 +{total_stars:,} Stars</p>\n'
        f'  </header>\n'
        f'  <div class="back-nav"><a href="index.html">← 返回日报列表</a></div>\n'
        f'  <div class="summary">\n'
        f'    <div class="summary-item"><div class="summary-num">{len(repos)}</div><div class="summary-label">Trending 仓库</div></div>\n'
        f'    <div class="summary-item"><div class="summary-num">+{total_stars:,}</div><div class="summary-label">今日新增 Stars</div></div>\n'
        f'    <div class="summary-item"><div class="summary-num">{len(lang_stats)}</div><div class="summary-label">编程语言</div></div>\n'
        f'    <div class="summary-item"><div class="summary-num">{china_count}</div><div class="summary-label">中国项目</div></div>\n'
        f'  </div>\n'
        f'  <div class="container">\n{cards_html}\n  </div>\n'
        f'  <div class="stats-section">\n'
        f'    <h2>📊 编程语言分布</h2>\n'
        f'    <div class="lang-grid">\n{lang_html}\n    </div>\n'
        f'  </div>\n'
        f'  <div class="insight-box">\n'
        f'    <h2>💡 今日看点</h2>\n'
        f'    <ul>\n{insights_html}\n    </ul>\n'
        f'  </div>\n'
        f'  <div class="footer">\n'
        f'    🔗 数据来源 <a href="https://github.com/trending" target="_blank">GitHub Trending</a> · '
        f'自动生成于 {TODAY_FMT} CST<br>\n'
        f'    由 <a href="https://github.com/lph12168x" target="_blank">@lph12168x</a> 维护 · '
        f'<a href="index.html">日报列表</a>\n'
        f'  </div>\n'
        f'  <script>\n'
        f'    (function(){{\n'
        f'      var t = localStorage.getItem("gh-trending-theme");\n'
        f'      if (t === "dark") {{\n'
        f'        document.documentElement.setAttribute("data-theme","dark");\n'
        f'        document.getElementById("themeBtn").innerHTML = "☀️ Light";\n'
        f'      }}\n'
        f'    }})();\n'
        f'    function toggleTheme(){{\n'
        f'      var isDark = document.documentElement.getAttribute("data-theme") === "dark";\n'
        f'      if (isDark) {{\n'
        f'        document.documentElement.removeAttribute("data-theme");\n'
        f'        localStorage.setItem("gh-trending-theme","light");\n'
        f'        document.getElementById("themeBtn").innerHTML = "🌙 Dark";\n'
        f'      }} else {{\n'
        f'        document.documentElement.setAttribute("data-theme","dark");\n'
        f'        localStorage.setItem("gh-trending-theme","dark");\n'
        f'        document.getElementById("themeBtn").innerHTML = "☀️ Light";\n'
        f'      }}\n'
        f'    }}\n'
        f'  </script>\n'
        f'</body>\n'
        f'</html>'
    )
    return html


# ─── Markdown Generator ─────────────────────────────────────────────────
def gen_md(repos):
    total_stars = sum(r["today"] for r in repos)
    lines = [
        f"# GitHub Trending 每日简报 · {TODAY_FMT}",
        "",
        f"> 数据来源：[GitHub Trending](https://github.com/trending) · 生成时间：{TODAY_STR}",
        f"> 共 {len(repos)} 个热门仓库，今日新增 {total_stars:,} Stars",
        "",
        "---",
        "",
    ]
    for i, r in enumerate(repos, 1):
        lines.append(f"## #{i} [{r['name']}]({r['url']})")
        lines.append("")
        lines.append(f"> {r['desc'] or '暂无描述'}")
        lines.append("")
        lines.append(f"- **语言**：{r['lang']}")
        lines.append(f"- **总 Stars**：{r['total']:,}")
        lines.append(f"- **今日新增**：+{r['today']:,} ⭐")
        lines.append("")
    return "\n".join(lines)


# ─── index.html Generator ────────────────────────────────────────────────
def gen_index(existing_htmls):
    """Generate index.html that lists all daily reports."""
    items = []
    for fname in sorted(existing_htmls, reverse=True):
        # fname: github-trending-2026-07-05.html
        date_str = fname.replace("github-trending-", "").replace(".html", "")
        try:
            d = date.fromisoformat(date_str)
            fmt = d.strftime("%Y年%m月%d日")
        except ValueError:
            fmt = date_str
        items.append(f'<li><a href="{fname}">{fmt} 日报</a></li>')

    html = (
        f'<!DOCTYPE html>\n'
        f'<html lang="zh-CN">\n'
        f'<head>\n'
        f'  <meta charset="UTF-8">\n'
        f'  <meta name="viewport" content="width=device-width, initial-scale=1.0">\n'
        f'  <title>GitHub Trending 每日简报 · 归档</title>\n'
        f'  <style>{CSS}</style>\n'
        f'</head>\n'
        f'<body>\n'
        f'  <header class="header">\n'
        f'    <button class="theme-toggle" onclick="toggleTheme()" id="themeBtn">🌙 Dark</button>\n'
        f'    <h1>🔍 GitHub Trending 每日简报</h1>\n'
        f'    <p class="subtitle">日报归档 · {len(items)} 期</p>\n'
        f'  </header>\n'
        f'  <div class="container">\n'
        f'    <div class="insight-box">\n'
        f'      <h2>📅 日报列表</h2>\n'
        f'      <ul style="list-style:none;padding:0">\n'
        f'        {" ".join(items)}\n'
        f'      </ul>\n'
        f'    </div>\n'
        f'  </div>\n'
        f'  <div class="footer">\n'
        f'    🔗 数据来源 <a href="https://github.com/trending" target="_blank">GitHub Trending</a> · '
        f'<a href="https://github.com/lph12168x/GitHub-Trending-Daily" target="_blank">GitHub 仓库</a>\n'
        f'  </div>\n'
        f'  <script>\n'
        f'    (function(){{\n'
        f'      var t = localStorage.getItem("gh-trending-theme");\n'
        f'      if (t === "dark") {{\n'
        f'        document.documentElement.setAttribute("data-theme","dark");\n'
        f'        document.getElementById("themeBtn").innerHTML = "☀️ Light";\n'
        f'      }}\n'
        f'    }})();\n'
        f'    function toggleTheme(){{\n'
        f'      var isDark = document.documentElement.getAttribute("data-theme") === "dark";\n'
        f'      if (isDark) {{\n'
        f'        document.documentElement.removeAttribute("data-theme");\n'
        f'        localStorage.setItem("gh-trending-theme","light");\n'
        f'        document.getElementById("themeBtn").innerHTML = "🌙 Dark";\n'
        f'      }} else {{\n'
        f'        document.documentElement.setAttribute("data-theme","dark");\n'
        f'        localStorage.setItem("gh-trending-theme","dark");\n'
        f'        document.getElementById("themeBtn").innerHTML = "☀️ Light";\n'
        f'      }}\n'
        f'    }}\n'
        f'  </script>\n'
        f'</body>\n'
        f'</html>'
    )
    return html


# ─── Git Push ────────────────────────────────────────────────────────────
def git_push(files):
    """Push files to GitHub using GCM OAuth (git -c credential.helper=manager)."""
    # git add
    for f in files:
        subprocess.run(["git", "add", f], check=False)

    # git commit
    msg = f"chore: daily trending report {TODAY_STR}"
    result = subprocess.run(
        ["git", "commit", "-m", msg],
        capture_output=True, text=True
    )
    if result.returncode != 0:
        # Nothing to commit
        print(f"[git] Nothing to commit or error:\n{result.stdout}\n{result.stderr}")
        return False

    # git push with GCM
    push_result = subprocess.run(
        ["git", "-c", "credential.helper=manager", "push", "origin", "main"],
        capture_output=True, text=True
    )
    if push_result.returncode == 0:
        print(f"[git] Push succeeded!")
        return True
    else:
        print(f"[git] Push failed:\n{push_result.stdout}\n{push_result.stderr}")
        return False


# ─── Main ─────────────────────────────────────────────────────────────────
def main():
    print(f"[{TODAY_STR}] Fetching GitHub Trending...")

    html_text = fetch_html()
    repos = parse_trending(html_text)

    if not repos:
        print("ERROR: No repositories parsed! Trying fallback...")
        # Fallback: save HTML for debugging
        with open("debug_trending.html", "w", encoding="utf-8") as f:
            f.write(html_text)
        print("Saved debug_trending.html for inspection.")
        sys.exit(1)

    print(f"Parsed {len(repos)} repositories:")
    for i, r in enumerate(repos[:5], 1):
        print(f"  #{i} {r['name']:35s} +{r['today']:>6,} stars  ({r['lang']})")
    print(f"  ...")

    total_stars = sum(r["today"] for r in repos)
    print(f"\nTotal stars today: +{total_stars:,}")

    # Generate HTML
    html_content = gen_html(repos)
    html_path = f"github-trending-{TODAY_STR}.html"
    with open(html_path, "w", encoding="utf-8") as f:
        f.write(html_content)
    print(f"Generated: {html_path}")

    # Generate MD
    md_content = gen_md(repos)
    md_path = f"github-trending-{TODAY_STR}.md"
    with open(md_path, "w", encoding="utf-8") as f:
        f.write(md_content)
    print(f"Generated: {md_path}")

    # Update index.html
    import glob
    existing = sorted(glob.glob("github-trending-*.html"))
    index_content = gen_index([f for f in existing if f != "index.html"])
    with open("index.html", "w", encoding="utf-8") as f:
        f.write(index_content)
    print(f"Updated: index.html ({len(existing)} reports)")

    # Git push
    print("\nPushing to GitHub...")
    files_to_push = [html_path, md_path, "index.html"]
    ok = git_push(files_to_push)

    if ok:
        print(f"\n✅ All done! Report published at:")
        print(f"   https://github.com/lph12168x/GitHub-Trending-Daily/blob/main/{html_path}")
    else:
        print(f"\n⚠️ Files generated but push failed. Please push manually.")

    # Print summary for memory
    print(f"\n=== SUMMARY FOR MEMORY ===")
    print(f"Date: {TODAY_FMT}")
    print(f"Repos: {len(repos)}")
    print(f"Total stars today: +{total_stars:,}")
    print(f"Top 3:")
    for i, r in enumerate(repos[:3], 1):
        print(f"  #{i} {r['name']} (+{r['today']:,})")
    lang_stats = {}
    for r in repos:
        lang_stats[r["lang"]] = lang_stats.get(r["lang"], 0) + 1
    print(f"Lang distribution: {dict(sorted(lang_stats.items(), key=lambda x:-x[1]))}")


if __name__ == "__main__":
    main()
