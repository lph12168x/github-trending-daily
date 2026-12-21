#!/usr/bin/env python3
"""Generate GitHub Trending daily report for 2026-07-01."""

from datetime import date

TODAY = date(2026, 7, 1)
TODAY_STR = TODAY.isoformat()

REPOS = [
    {"name": "msitarzewski/agency-agents", "desc": "A complete AI agency at your fingertips - From frontend wizards to Reddit community ninjas, from whimsy injectors to reality checkers. Each agent is a specialized expert with personality, processes, and proven deliverables.", "lang": "Shell", "total": 120886, "today": 1791, "url": "https://github.com/msitarzewski/agency-agents"},
    {"name": "simplex-chat/simplex-chat", "desc": "SimpleX - the first messaging network operating without user identifiers of any kind - 100% private by design! iOS, Android and desktop apps.", "lang": "Haskell", "total": 17334, "today": 1235, "url": "https://github.com/simplex-chat/simplex-chat"},
    {"name": "xbtlin/ai-berkshire", "desc": "AI 时代的伯克希尔：基于 Claude Code / Codex 的价值投资研究框架。巴菲特·芒格·段永平·李录四大师方法论 + 多Agent并行研究。", "lang": "Python", "total": 7486, "today": 969, "url": "https://github.com/xbtlin/ai-berkshire"},
    {"name": "obra/superpowers", "desc": "An agentic skills framework & software development methodology that works.", "lang": "Shell", "total": 242492, "today": 890, "url": "https://github.com/obra/superpowers"},
    {"name": "browser-use/video-use", "desc": "Edit videos with coding agents", "lang": "Python", "total": 12595, "today": 721, "url": "https://github.com/browser-use/video-use"},
    {"name": "HKUDS/Vibe-Trading", "desc": "Vibe-Trading: Your Personal Trading Agent", "lang": "Python", "total": 15792, "today": 721, "url": "https://github.com/HKUDS/Vibe-Trading"},
    {"name": "ripienaar/free-for-dev", "desc": "A list of SaaS, PaaS and IaaS offerings that have free tiers of interest to devops and infradev", "lang": "HTML", "total": 127318, "today": 742, "url": "https://github.com/ripienaar/free-for-dev"},
    {"name": "hasaneyldrm/exercises-dataset", "desc": "A comprehensive dataset of 433 fitness exercises. Each entry includes name, category, target muscle group, equipment, instructions, thumbnail image, and animation video.", "lang": "HTML", "total": 6632, "today": 1343, "url": "https://github.com/hasaneyldrm/exercises-dataset"},
    {"name": "altic-dev/FluidVoice", "desc": "Fastest and only macOS Dictation app with on-device STT and custom trained AI enhancement model - Local Wispr Flow alternative. Windows, iOS and Linux coming soon.", "lang": "Swift", "total": 4929, "today": 588, "url": "https://github.com/altic-dev/FluidVoice"},
    {"name": "ogulcancelik/herdr", "desc": "Agent multiplexer that lives in your terminal.", "lang": "Rust", "total": 9013, "today": 486, "url": "https://github.com/ogulcancelik/herdr"},
    {"name": "usestrix/strix", "desc": "Open-source AI penetration testing tool to find and fix your app's vulnerabilities.", "lang": "Python", "total": 28124, "today": 515, "url": "https://github.com/usestrix/strix"},
    {"name": "google/agents-cli", "desc": "The CLI and skills that turn any coding assistant into an expert at creating, evaluating, and deploying AI agents on Google Cloud.", "lang": "Python", "total": 4192, "today": 445, "url": "https://github.com/google/agents-cli"},
    {"name": "diegosouzapw/OmniRoute", "desc": "Never stop coding. Free AI gateway: one endpoint, 231+ providers (50+ free), connect Claude Code, Codex, Cursor, Cline & Copilot to FREE Claude/GPT/Gemini. RTK+Caveman stacked compression saves 15-95% tokens, smart auto-fallback, MCP/A2A, multimodal APIs, Desktop/PWA.", "lang": "TypeScript", "total": 8520, "today": 387, "url": "https://github.com/diegosouzapw/OmniRoute"},
    {"name": "facebook/astryx", "desc": "An open source design system that's fully customizable and agent ready", "lang": "TypeScript", "total": 1779, "today": 364, "url": "https://github.com/facebook/astryx"},
    {"name": "CoreBunch/Instatic", "desc": "Instatic is a modern self-hosted visual CMS - get it running in 1 minute", "lang": "TypeScript", "total": 1529, "today": 351, "url": "https://github.com/CoreBunch/Instatic"},
    {"name": "roboflow/supervision", "desc": "We write your reusable computer vision tools.", "lang": "Python", "total": 45909, "today": 309, "url": "https://github.com/roboflow/supervision"},
    {"name": "microsoft/AI-For-Beginners", "desc": "12 Weeks, 24 Lessons, AI for All!", "lang": "Jupyter Notebook", "total": 49365, "today": 252, "url": "https://github.com/microsoft/AI-For-Beginners"},
    {"name": "Robbyant/lingbot-map", "desc": "A feed-forward 3D foundation model for reconstructing scenes from streaming data", "lang": "Python", "total": 8871, "today": 189, "url": "https://github.com/Robbyant/lingbot-map"},
    {"name": "Mebus/cupp", "desc": "Common User Passwords Profiler (CUPP)", "lang": "Python", "total": 6100, "today": 32, "url": "https://github.com/Mebus/cupp"},
]

LANG_COLORS = {
    "Python": "#3776AB", "TypeScript": "#3178C6", "JavaScript": "#F7DF1E",
    "Swift": "#FA7343", "Go": "#00ADD8", "Rust": "#CE422B",
    "C++": "#00599C", "C": "#A8B9CC", "Java": "#ED8B00",
    "Dart": "#0175C2", "Kotlin": "#7F52FF", "HTML": "#E34F26",
    "Shell": "#89E051", "Ruby": "#CC342D", "PHP": "#777BB4",
    "Jupyter Notebook": "#DA5B0B", "Haskell": "#5E5086",
}

def fmt_num(n):
    return f"{n/1000:.1f}k" if n >= 1000 else str(n)

def make_css():
    return """*, *::before, *::after { box-sizing: border-box; margin:0; padding:0; }
:root {
    --bg: #f6f8fa; --bg-card: #ffffff; --text: #1f2328; --text-secondary: #656d76;
    --border: #d0d7de; --accent: #0969da; --accent-light: #ddf4ff;
    --star-color: #e67700; --rank-bg: #f6f8fa; --shadow: 0 1px 3px rgba(0,0,0,0.08);
}
[data-theme="dark"] {
    --bg: #0d1117; --bg-card: #161b22; --text: #e6edf3; --text-secondary: #8b949e;
    --border: #30363d; --accent: #58a6ff; --accent-light: #0c2d6b;
    --star-color: #f0883e; --rank-bg: #0d1117; --shadow: 0 1px 3px rgba(0,0,0,0.3);
}
body { font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", "Noto Sans SC", Helvetica, Arial, sans-serif; background: var(--bg); color: var(--text); line-height: 1.6; transition: background 0.3s, color 0.3s; }
.header { background: linear-gradient(135deg, #0d1117 0%, #161b22 50%, #0d1117 100%); color: #fff; padding: 48px 24px 36px; text-align: center; position: relative; }
.header h1 { font-size: 2rem; font-weight: 700; margin-bottom: 8px; }
.header .subtitle { color: rgba(255,255,255,0.7); font-size: 1rem; }
.theme-toggle { position: absolute; top: 20px; right: 24px; background: rgba(255,255,255,0.15); border: 1px solid rgba(255,255,255,0.25); color: #fff; padding: 8px 16px; border-radius: 8px; cursor: pointer; font-size: 0.9rem; }
.summary { max-width: 900px; margin: 32px auto 0; padding: 20px 24px; background: var(--bg-card); border: 1px solid var(--border); border-radius: 12px; display: flex; gap: 32px; flex-wrap: wrap; justify-content: center; box-shadow: var(--shadow); }
.summary-item { text-align: center; }
.summary-num { font-size: 1.8rem; font-weight: 700; color: var(--accent); }
.summary-label { font-size: 0.85rem; color: var(--text-secondary); margin-top: 2px; }
.container { max-width: 900px; margin: 32px auto; padding: 0 24px; }
.repo-card { display: flex; gap: 16px; padding: 20px; background: var(--bg-card); border: 1px solid var(--border); border-radius: 12px; margin-bottom: 12px; box-shadow: var(--shadow); transition: transform 0.15s; }
.repo-card:hover { transform: translateY(-2px); }
.repo-rank { flex-shrink: 0; width: 40px; height: 40px; display: flex; align-items: center; justify-content: center; background: var(--rank-bg); border: 1px solid var(--border); border-radius: 10px; font-weight: 700; font-size: 0.95rem; color: var(--text-secondary); }
.repo-body { flex: 1; min-width: 0; }
.repo-header { display: flex; align-items: center; gap: 12px; flex-wrap: wrap; margin-bottom: 6px; }
.repo-name { font-size: 1.1rem; font-weight: 600; color: var(--accent); text-decoration: none; }
.repo-name:hover { text-decoration: underline; }
.stars-today { font-size: 0.8rem; background: var(--accent-light); color: var(--accent); padding: 2px 10px; border-radius: 20px; font-weight: 600; white-space: nowrap; }
.repo-desc { font-size: 0.9rem; color: var(--text-secondary); margin-bottom: 10px; line-height: 1.5; }
.repo-meta { display: flex; align-items: center; gap: 6px; font-size: 0.85rem; color: var(--text-secondary); flex-wrap: wrap; }
.lang-dot { width: 12px; height: 12px; border-radius: 50%; display: inline-block; flex-shrink: 0; }
.meta-sep { color: var(--border); }
.today-stars { color: var(--star-color); font-weight: 600; }
.footer { text-align: center; padding: 32px 24px; color: var(--text-secondary); font-size: 0.85rem; border-top: 1px solid var(--border); margin-top: 32px; }
.footer a { color: var(--accent); text-decoration: none; }"""

def gen_html(repos, d):
    today = d.isoformat()
    today_fmt = d.strftime("%Y年%m月%d日")
    total_stars = sum(r["today"] for r in repos)

    lang_stats = {}
    for r in repos:
        lang_stats[r["lang"]] = lang_stats.get(r["lang"], 0) + 1
    lang_top = sorted(lang_stats.items(), key=lambda x: -x[1])[:5]
    lang_stats_str = " &middot; ".join(f"{l} {c}" for l, c in lang_top)

    cards = ""
    for i, r in enumerate(repos, 1):
        lc = LANG_COLORS.get(r["lang"], "#888")
        badge = f'<span class="stars-today">+{r["today"]:,} &#11088; today</span>' if r["today"] > 0 else ""
        cards += f'''
        <div class="repo-card">
            <div class="repo-rank">#{i}</div>
            <div class="repo-body">
                <div class="repo-header">
                    <a class="repo-name" href="{r["url"]}" target="_blank">{r["name"]}</a>
                    {badge}
                </div>
                <p class="repo-desc">{r["desc"]}</p>
                <div class="repo-meta">
                    <span class="lang-dot" style="background:{lc}"></span>
                    <span>{r["lang"]}</span>
                    <span class="meta-sep">&middot;</span>
                    <span>&#11088; {r["total"]:,}</span>
                    <span class="meta-sep">&middot;</span>
                    <span class="today-stars">&#128200; +{r["today"]:,} today</span>
                </div>
            </div>
        </div>'''

    html = f'''<!DOCTYPE html>
<html lang="zh-CN">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>GitHub Trending {today_fmt} &middot; 每日简报</title>
<style>{make_css()}</style>
</head>
<body>
<header class="header">
    <button class="theme-toggle" onclick="toggleTheme()" id="themeBtn">&#127769; Dark</button>
    <h1>&#128299; GitHub Trending 每日简报</h1>
    <p class="subtitle">{today_fmt} &middot; {len(repos)} repos &middot; +{total_stars:,} stars today</p>
</header>
<div class="summary">
    <div class="summary-item"><div class="summary-num">{len(repos)}</div><div class="summary-label">Repositories</div></div>
    <div class="summary-item"><div class="summary-num">{total_stars:,}</div><div class="summary-label">Stars Today</div></div>
    <div class="summary-item"><div class="summary-num">{len(lang_stats)}</div><div class="summary-label">Languages</div></div>
    <div class="summary-item"><div class="summary-num" style="font-size:0.9rem;color:var(--text-secondary)">{lang_stats_str}</div><div class="summary-label">Top Languages</div></div>
</div>
<div class="container">{cards}
</div>
<footer class="footer">
    <p>Source: <a href="https://github.com/trending" target="_blank">GitHub Trending</a> &middot; {today} &middot; <a href="index.html">&#8592; Archive</a></p>
</footer>
<script>
function toggleTheme() {{
    const body = document.body;
    const btn = document.getElementById('themeBtn');
    const current = body.getAttribute('data-theme');
    if (current === 'dark') {{ body.removeAttribute('data-theme'); btn.innerHTML = '&#127769; Dark'; localStorage.setItem('theme', 'light'); }}
    else {{ body.setAttribute('data-theme', 'dark'); btn.innerHTML = '&#9728;&#65039; Light'; localStorage.setItem('theme', 'dark'); }}
}}
(function() {{
    const saved = localStorage.getItem('theme');
    if (saved === 'dark') {{ document.body.setAttribute('data-theme', 'dark'); document.getElementById('themeBtn').innerHTML = '&#9728;&#65039; Light'; }}
}})();
</script>
</body>
</html>'''
    return html

def gen_md(repos, d):
    today = d.isoformat()
    today_fmt = d.strftime("%Y年%m月%d日")
    total_stars = sum(r["today"] for r in repos)
    lines = [
        f"# GitHub Trending 每日简报 · {today_fmt}",
        "",
        f"> 数据来源：[GitHub Trending](https://github.com/trending) · 生成时间：{today}",
        f"> 共 {len(repos)} 个热门仓库，今日新增 {total_stars:,} Stars",
        "",
        "---",
        "",
    ]
    for i, r in enumerate(repos, 1):
        lines.append(f"## #{i} [{r['name']}]({r['url']})")
        lines.append("")
        lines.append(f"> {r['desc']}")
        lines.append("")
        lines.append(f"- **语言**：{r['lang']}")
        lines.append(f"- **总 Stars**：{r['total']:,}")
        lines.append(f"- **今日新增**：+{r['today']:,} ⭐")
        lines.append("")
    return "\n".join(lines)

if __name__ == "__main__":
    html = gen_html(REPOS, TODAY)
    md = gen_md(REPOS, TODAY)
    html_path = f"github-trending-{TODAY_STR}.html"
    md_path = f"github-trending-{TODAY_STR}.md"
    with open(html_path, "w", encoding="utf-8") as f:
        f.write(html)
    with open(md_path, "w", encoding="utf-8") as f:
        f.write(md)
    print(f"Generated: {html_path}")
    print(f"Generated: {md_path}")
    total_stars = sum(r["today"] for r in REPOS)
    print(f"Summary: {len(REPOS)} repos, +{total_stars:,} stars today")
    print("Top 3:")
    for i, r in enumerate(REPOS[:3], 1):
        print(f"  #{i} {r['name']} (+{r['today']:,} stars)")
