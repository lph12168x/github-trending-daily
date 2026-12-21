#!/usr/bin/env python3
"""Generate GitHub Trending daily report."""

from datetime import date

REPOS = [
    {"name": "calesthio/OpenMontage", "desc": "World's first open-source, agentic video production system. 12 pipelines, 52 tools, 500+ agent skills.", "lang": "Python", "total": 19555, "today": 3719, "url": "https://github.com/calesthio/OpenMontage"},
    {"name": "ZhuLinsen/daily_stock_analysis", "desc": "LLM驱动的多市场股票智能分析系统：多源行情、实时新闻、决策看板与自动推送，支持零成本定时运行。", "lang": "Python", "total": 48579, "today": 1468, "url": "https://github.com/ZhuLinsen/daily_stock_analysis"},
    {"name": "apple/container", "desc": "A tool for creating and running Linux containers using lightweight virtual machines on a Mac. Written in Swift, optimized for Apple silicon.", "lang": "Swift", "total": 42279, "today": 1838, "url": "https://github.com/apple/container"},
    {"name": "interviewstreet/hiring-agent", "desc": "AI agent to evaluate and score resumes.", "lang": "Python", "total": 2220, "today": 203, "url": "https://github.com/interviewstreet/hiring-agent"},
    {"name": "JCodesMore/ai-website-cloner-template", "desc": "Clone any website with one command using AI coding agents", "lang": "TypeScript", "total": 19363, "today": 692, "url": "https://github.com/JCodesMore/ai-website-cloner-template"},
    {"name": "revfactory/harness", "desc": "A meta-skill that designs domain-specific agent teams, defines specialized agents, and generates the skills they use.", "lang": "HTML", "total": 7757, "today": 277, "url": "https://github.com/revfactory/harness"},
    {"name": "flutter/flutter", "desc": "Flutter makes it easy and fast to build beautiful apps for mobile and beyond", "lang": "Dart", "total": 177348, "today": 73, "url": "https://github.com/flutter/flutter"},
    {"name": "andreknieriem/headunit-revived", "desc": "Headunit App for displaying Android Auto", "lang": "Kotlin", "total": 1429, "today": 41, "url": "https://github.com/andreknieriem/headunit-revived"},
    {"name": "stablyai/orca", "desc": "Orca is the ADE for working with a fleet of parallel agents. Run any coding agent with your own subscription.", "lang": "TypeScript", "total": 6830, "today": 331, "url": "https://github.com/stablyai/orca"},
    {"name": "google-labs-code/design.md", "desc": "A format specification for describing a visual identity to coding agents. DESIGN.md gives agents a persistent, structured understanding of a design system.", "lang": "TypeScript", "total": 17387, "today": 619, "url": "https://github.com/google-labs-code/design.md"},
    {"name": "Flowseal/zapret-discord-youtube", "desc": "Batchfile scripts to bypass internet restrictions for Discord and YouTube", "lang": "Batchfile", "total": 30029, "today": 61, "url": "https://github.com/Flowseal/zapret-discord-youtube"},
    {"name": "kunchenguid/no-mistakes", "desc": "git push no-mistakes - A tool for mistake-free git workflows", "lang": "Go", "total": 2172, "today": 110, "url": "https://github.com/kunchenguid/no-mistakes"},
    {"name": "NousResearch/hermes-agent", "desc": "The agent that grows with you", "lang": "Python", "total": 202104, "today": 1178, "url": "https://github.com/NousResearch/hermes-agent"},
]

LANG_COLORS = {
    "Python": "#3776AB", "TypeScript": "#3178C6", "Swift": "#FA7343",
    "Dart": "#0175C2", "Kotlin": "#7F52FF", "Go": "#00ADD8",
    "HTML": "#E34F26", "Batchfile": "#C1F12E",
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
body { font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Helvetica, Arial, sans-serif; background: var(--bg); color: var(--text); line-height: 1.6; transition: background 0.3s, color 0.3s; }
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
.footer a { color: var(--accent); text-decoration: none; }
"""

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
        badge = f'<span class="stars-today">+{r["today"]} &#11088; today</span>' if r["today"] > 0 else ""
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
                    <span class="lang-name">{r["lang"]}</span>
                    <span class="meta-sep">&middot;</span>
                    <span class="total-stars">&#11088; {fmt_num(r["total"])}</span>
                    <span class="meta-sep">&middot;</span>
                    <span class="today-stars">&#128200; +{r["today"]} today</span>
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
        lines.append(f"- **今日新增**：+{r['today']} ⭐")
        lines.append("")
    return "\n".join(lines)

if __name__ == "__main__":
    d = date(2026, 6, 25)
    today_str = d.isoformat()
    html = gen_html(REPOS, d)
    md = gen_md(REPOS, d)
    with open(f"github-trending-{today_str}.html", "w", encoding="utf-8") as f:
        f.write(html)
    with open(f"github-trending-{today_str}.md", "w", encoding="utf-8") as f:
        f.write(md)
    print(f"Done: github-trending-{today_str}.html, github-trending-{today_str}.md")
