#!/usr/bin/env python3
"""Generate GitHub Trending report for 2026-07-03 from WebFetch data."""

from datetime import date
import json

TODAY = date(2026, 7, 3)
TODAY_STR = TODAY.isoformat()
TODAY_FMT = "2026年07月03日"

# Data from WebFetch
REPOS = [
    {"name": "usestrix/strix", "desc": "开源 AI 渗透测试工具，用于发现和修复应用安全漏洞。", "lang": "Python", "total": 32278, "today": 2137, "url": "https://github.com/usestrix/strix"},
    {"name": "JuliusBrussee/caveman", "desc": "🪨 为什么用很多 token？原始人说话方式减少 65% token 消耗 —— Claude Code 技能。", "lang": "JavaScript", "total": 80995, "today": 926, "url": "https://github.com/JuliusBrussee/caveman"},
    {"name": "msitarzewski/agency-agents", "desc": "触手可及的完整 AI 机构 —— 从前端魔法师到 Reddit 社区忍者，从创意注入者到现实检查者。每个 Agent 都是专注领域的专家。", "lang": "Shell", "total": 125521, "today": 3032, "url": "https://github.com/msitarzewski/agency-agents"},
    {"name": "hasaneyldrm/exercises-dataset", "desc": "包含 433 个健身动作的完整数据集，每个条目包含名称、分类、目标肌群、所需设备、动作说明、缩略图和动画视频。", "lang": "HTML", "total": 9280, "today": 938, "url": "https://github.com/hasaneyldrm/exercises-dataset"},
    {"name": "santifer/career-ops", "desc": "基于 Claude Code 构建的 AI 驱动求职系统，支持 14 种技能模式、Go 语言仪表盘、PDF 生成和批量处理。", "lang": "JavaScript", "total": 57851, "today": 372, "url": "https://github.com/santifer/career-ops"},
    {"name": "obra/superpowers", "desc": "Agent 技能框架和软件开发方法论，真正有效。", "lang": "Shell", "total": 244461, "today": 897, "url": "https://github.com/obra/superpowers"},
    {"name": "ChromeDevTools/chrome-devtools-mcp", "desc": "面向编程 Agent 的 Chrome 开发者工具。", "lang": "TypeScript", "total": 45095, "today": 104, "url": "https://github.com/ChromeDevTools/chrome-devtools-mcp"},
    {"name": "browser-use/video-use", "desc": "用编程 Agent 编辑视频。", "lang": "Python", "total": 13808, "today": 554, "url": "https://github.com/browser-use/video-use"},
    {"name": "actions/checkout", "desc": "用于检出代码仓库的 GitHub Action。", "lang": "TypeScript", "total": 8166, "today": 26, "url": "https://github.com/actions/checkout"},
    {"name": "affaan-m/ECC", "desc": "Agent harness 性能优化系统，为 Claude Code、Codex、Opencode、Cursor 等工具提供技能、本能、记忆、安全和研究优先开发支持。", "lang": "JavaScript", "total": 225201, "today": 486, "url": "https://github.com/affaan-m/ECC"},
    {"name": "HKUDS/Vibe-Trading", "desc": "Vibe-Trading：你的个人交易 Agent。", "lang": "Python", "total": 17358, "today": 939, "url": "https://github.com/HKUDS/Vibe-Trading"},
    {"name": "agentskills/agentskills", "desc": "Agent 技能规范和文档。", "lang": "Python", "total": 21626, "today": 86, "url": "https://github.com/agentskills/agentskills"},
    {"name": "openai/codex-plugin-cc", "desc": "在 Claude Code 中使用 Codex 进行代码审查或任务委派。", "lang": "JavaScript", "total": 22642, "today": 352, "url": "https://github.com/openai/codex-plugin-cc"},
    {"name": "langflow-ai/langflow", "desc": "用于构建和部署 AI 驱动的 Agent 和工作流的强大工具。", "lang": "Python", "total": 150752, "today": 117, "url": "https://github.com/langflow-ai/langflow"},
    {"name": "pytorch/pytorch", "desc": "支持强 GPU 加速的 Python 张量和动态神经网络框架。", "lang": "Python", "total": 101239, "today": 65, "url": "https://github.com/pytorch/pytorch"},
    {"name": "harvard-edge/cs249r_book", "desc": "机器学习系统相关书籍。", "lang": "Python", "total": 25599, "today": 68, "url": "https://github.com/harvard-edge/cs249r_book"},
    {"name": "ryanmcdermott/clean-code-javascript", "desc": "适配 JavaScript 的《代码整洁之道》概念指南。", "lang": "JavaScript", "total": 94572, "today": 27, "url": "https://github.com/ryanmcdermott/clean-code-javascript"},
]

LANG_COLORS = {
    "Python": "#3776AB", "TypeScript": "#3178C6", "JavaScript": "#F7DF1E",
    "Swift": "#FA7343", "Go": "#00ADD8", "Rust": "#CE422B",
    "C++": "#00599C", "C": "#A8B9CC", "Java": "#ED8B00",
    "Dart": "#0175C2", "Kotlin": "#7F52FF", "HTML": "#E34F26",
    "Shell": "#89E051", "Ruby": "#CC342D", "PHP": "#777BB4",
    "Jupyter Notebook": "#DA5B0B", "Haskell": "#5E5086",
}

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
.theme-toggle:hover { background: rgba(255,255,255,0.25); }
.summary { max-width: 900px; margin: 32px auto 0; padding: 20px 24px; background: var(--bg-card); border: 1px solid var(--border); border-radius: 12px; display: flex; gap: 32px; flex-wrap: wrap; justify-content: center; box-shadow: var(--shadow); }
.summary-item { text-align: center; }
.summary-num { font-size: 1.8rem; font-weight: 700; color: var(--accent); }
.summary-label { font-size: 0.85rem; color: var(--text-secondary); margin-top: 2px; }
.container { max-width: 900px; margin: 32px auto; padding: 0 24px; }
.repo-card { display: flex; gap: 16px; padding: 20px; background: var(--bg-card); border: 1px solid var(--border); border-radius: 12px; margin-bottom: 12px; box-shadow: var(--shadow); transition: transform 0.15s; }
.repo-card:hover { transform: translateY(-2px); }
.repo-rank { flex-shrink: 0; width: 40px; height: 40px; display: flex; align-items: center; justify-content: center; background: var(--rank-bg); border: 1px solid var(--border); border-radius: 10px; font-weight: 700; font-size: 0.95rem; color: var(--text-secondary); }
.repo-card:nth-child(1) .repo-rank { background: #ffd70022; border-color: #ffd70044; color: #ffd700; }
.repo-card:nth-child(2) .repo-rank { background: #c0c0c022; border-color: #c0c0c044; color: #c0c0c0; }
.repo-card:nth-child(3) .repo-rank { background: #cd7f3222; border-color: #cd7f3244; color: #cd7f32; }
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
.stats-section { max-width: 900px; margin: 0 auto 32px; padding: 0 24px; }
.stats-section h2 { font-size: 1.3rem; font-weight: 700; margin-bottom: 16px; color: var(--text); border-bottom: 1px solid var(--border); padding-bottom: 8px; }
.lang-grid { display: flex; flex-wrap: wrap; gap: 10px; }
.lang-badge { display: flex; align-items: center; gap: 6px; background: var(--bg-card); border: 1px solid var(--border); padding: 6px 14px; border-radius: 20px; font-size: 0.85rem; color: var(--text-secondary); box-shadow: var(--shadow); }
.lang-badge .dot { width: 10px; height: 10px; border-radius: 50%; }
.lang-badge strong { color: var(--text); }
.insight-box { max-width: 900px; margin: 0 auto 32px; padding: 20px 24px; background: var(--bg-card); border: 1px solid var(--border); border-radius: 12px; box-shadow: var(--shadow); }
.insight-box h2 { font-size: 1.2rem; font-weight: 700; margin-bottom: 12px; color: var(--text); }
.insight-box ul { margin-left: 20px; }
.insight-box li { margin-bottom: 8px; color: var(--text-secondary); line-height: 1.5; }
.insight-box li strong { color: var(--text); }
.back-nav { max-width: 900px; margin: 0 auto 20px; padding: 0 24px; }
.back-nav a { color: var(--accent); text-decoration: none; font-size: 0.9rem; font-weight: 600; }
.back-nav a:hover { text-decoration: underline; }
.footer { text-align: center; padding: 32px 24px; color: var(--text-secondary); font-size: 0.85rem; border-top: 1px solid var(--border); margin-top: 32px; }
.footer a { color: var(--accent); text-decoration: none; }
@media (max-width: 600px) { .repo-card { flex-direction: column; gap: 8px; } .header h1 { font-size: 1.5rem; } .summary { gap: 16px; } }"""

def gen_html(repos, d):
    today = d.isoformat()
    today_fmt = d.strftime("%Y年%m月%d日")
    total_stars = sum(r["today"] for r in repos)

    lang_stats = {}
    for r in repos:
        lang_stats[r["lang"]] = lang_stats.get(r["lang"], 0) + 1

    china_count = 0
    for r in repos:
        name_lower = r["name"].lower()
        if any(c in name_lower for c in ["tencent", "alibaba", "baidu", "bytedance", "huawei", "xiaomi", "netease", "hku"]):
            china_count += 1

    cards = ""
    for i, r in enumerate(repos, 1):
        lc = LANG_COLORS.get(r["lang"], "#888")
        cards += """
        <div class="repo-card">
            <div class="repo-rank">{}</div>
            <div class="repo-body">
                <div class="repo-header">
                    <a class="repo-name" href="{}" target="_blank">{}</a>
                    <span class="stars-today">+{} &#11088; today</span>
                </div>
                <p class="repo-desc">{}</p>
                <div class="repo-meta">
                    <span class="lang-dot" style="background:{}"></span>
                    <span>{}</span>
                    <span class="meta-sep">&middot;</span>
                    <span>&#11088; {}</span>
                    <span class="meta-sep">&middot;</span>
                    <span class="today-stars">&#128200; +{} today</span>
                </div>
            </div>
        </div>""".format(i, r["url"], r["name"], r["today"], r["desc"], lc, r["lang"], r["total"], r["today"])

    lang_items = ""
    for lang, count in sorted(lang_stats.items(), key=lambda x: -x[1]):
        lc = LANG_COLORS.get(lang, "#888")
        lang_items += '<div class="lang-badge"><span class="dot" style="background:{}"></span> <strong>{}</strong> {} repos</div>\n'.format(lc, lang, count)

    insights = gen_insights(repos, lang_stats)

    html = """<!DOCTYPE html>
<html lang="zh-CN">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>GitHub Trending {} &middot; 每日简报</title>
<style>{}</style>
</head>
<body>
<header class="header">
    <button class="theme-toggle" onclick="toggleTheme()" id="themeBtn">&#127769; Dark</button>
    <h1>&#128299; GitHub Trending 每日简报</h1>
    <p class="subtitle">{} &middot; {} repos &middot; +{} stars today</p>
</header>
<div class="back-nav" style="padding-top:24px"><a href="index.html">&larr; 返回日报列表</a></div>
<div class="summary">
    <div class="summary-item"><div class="summary-num">{}</div><div class="summary-label">Trending 仓库</div></div>
    <div class="summary-item"><div class="summary-num">+{}</div><div class="summary-label">今日新增 Stars</div></div>
    <div class="summary-item"><div class="summary-num">{}</div><div class="summary-label">中国项目</div></div>
    <div class="summary-item"><div class="summary-num">{}</div><div class="summary-label">编程语言</div></div>
</div>

<div class="container">{}
</div>

<div class="stats-section">
    <h2>&#128200; 编程语言分布</h2>
    <div class="lang-grid">
{}
    </div>
</div>

<div class="insight-box">
    <h2>&#128161; 今日看点</h2>
    <ul>
{}
    </ul>
</div>

<div class="footer">
    &#128299; GitHub Trending Daily &middot; 数据来源 <a href="https://github.com/trending" target="_blank">GitHub Trending</a> &middot; 自动生成于 {} CST<br>
    由 <a href="https://github.com/lph12168x" target="_blank">@lph12168x</a> 维护 &middot; <a href="index.html">日报列表</a>
</div>

<script>
(function(){
    var t = localStorage.getItem('gh-trending-theme');
    if (t === 'dark') document.documentElement.setAttribute('data-theme','dark');
})();
function toggleTheme(){
    var isDark = document.documentElement.getAttribute('data-theme') === 'dark';
    if (isDark) {
        document.documentElement.removeAttribute('data-theme');
        localStorage.setItem('gh-trending-theme','light');
        document.getElementById('themeBtn').innerHTML = '&#127769; Dark';
    } else {
        document.documentElement.setAttribute('data-theme','dark');
        localStorage.setItem('gh-trending-theme','dark');
        document.getElementById('themeBtn').innerHTML = '&#9728;&#65039; Light';
    }
}
</script>
</body>
</html>""".format(
        today_fmt, make_css(),
        today_fmt, len(repos), total_stars,
        len(repos), total_stars, china_count, len(lang_stats),
        cards, lang_items, insights,
        today_fmt
    )
    return html

def gen_insights(repos, lang_stats):
    items = []
    if repos:
        top = repos[0]
        desc_short = top["desc"][:60] + "..." if len(top["desc"]) > 60 else top["desc"]
        items.append('<li><strong>{} 领跑今日榜单</strong>：以 +{} Stars 领跑，{}</li>'.format(top["name"], top["today"], desc_short))

    if lang_stats:
        top_lang = max(lang_stats.items(), key=lambda x: x[1])
        pct = int(top_lang[1] / len(repos) * 100)
        items.append('<li><strong>{} 最为活跃</strong>：占据 {} 个 Trending 席位，占比 {}%。</li>'.format(top_lang[0], top_lang[1], pct))

    ai_count = sum(1 for r in repos if any(kw in r["desc"].lower() for kw in ["ai", "agent", "llm", "gpt", "claude"]))
    if ai_count > 0:
        items.append('<li><strong>AI 赛道持续火热</strong>：{} 个仓库与 AI/LLM 相关，AI 基础设施和应用层创新仍在爆发期。</li>'.format(ai_count))

    sec_count = sum(1 for r in repos if any(kw in r["desc"].lower() for kw in ["security", "vulnerability", "penetration", "hack"]))
    if sec_count > 0:
        items.append('<li><strong>安全工具受关注</strong>：{} 个安全相关仓库上榜，AI 安全赛道正在崛起。</li>'.format(sec_count))

    return "\n".join(items)

def gen_md(repos, d):
    today = d.isoformat()
    today_fmt = d.strftime("%Y年%m月%d日")
    total_stars = sum(r["today"] for r in repos)
    lines = [
        "# GitHub Trending 每日简报 · {}".format(today_fmt),
        "",
        "> 数据来源：[GitHub Trending](https://github.com/trending) · 生成时间：{}".format(today),
        "> 共 {} 个热门仓库，今日新增 {} Stars".format(len(repos), total_stars),
        "",
        "---",
        "",
    ]
    for i, r in enumerate(repos, 1):
        lines.append("## #{} [{}]({})".format(i, r['name'], r['url']))
        lines.append("")
        lines.append("> {}".format(r['desc']))
        lines.append("")
        lines.append("- **语言**：{}".format(r['lang']))
        lines.append("- **总 Stars**：{}".format(r['total']))
        lines.append("- **今日新增**：+{} ⭐".format(r['today']))
        lines.append("")
    return "\n".join(lines)

def update_index_html(html_file, today_str):
    """Update index.html with link to today's report."""
    try:
        with open(html_file, "r", encoding="utf-8") as f:
            content = f.read()

        # Add today's link to the list
        today_fmt = date(2026, 7, 3).strftime("%Y年%m月%d日")
        new_link = '<li><a href="github-trending-{}.html">{}</a></li>'.format(today_str, today_fmt)

        # Insert before </ul>
        if "</ul>" in content:
            content = content.replace("</ul>", new_link + "\n    </ul>", 1)

        with open(html_file, "w", encoding="utf-8") as f:
            f.write(content)
        print("Updated index.html")
    except FileNotFoundError:
        print("index.html not found, creating new one...")
        create_index_html(html_file, today_str)

def create_index_html(html_file, today_str):
    """Create index.html if it doesn't exist."""
    today_fmt = date(2026, 7, 3).strftime("%Y年%m月%d日")
    html = """<!DOCTYPE html>
<html lang="zh-CN">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>GitHub Trending 每日简报归档</title>
<style>
*, *::before, *::after {{ box-sizing: border-box; margin:0; padding:0; }}
:root {{
    --bg: #f6f8fa; --bg-card: #ffffff; --text: #1f2328; --text-secondary: #656d76;
    --border: #d0d7de; --accent: #0969da;
}}
[data-theme="dark"] {{
    --bg: #0d1117; --bg-card: #161b22; --text: #e6edf3; --text-secondary: #8b949e;
    --border: #30363d; --accent: #58a6ff;
}}
body {{ font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", "Noto Sans SC", Helvetica, Arial, sans-serif; background: var(--bg); color: var(--text); line-height: 1.6; }}
.container {{ max-width: 900px; margin: 0 auto; padding: 48px 24px; }}
h1 {{ font-size: 2rem; font-weight: 700; margin-bottom: 24px; }}
ul {{ list-style: none; padding: 0; }}
li {{ padding: 12px 16px; background: var(--bg-card); border: 1px solid var(--border); border-radius: 8px; margin-bottom: 8px; }}
a {{ color: var(--accent); text-decoration: none; }}
a:hover {{ text-decoration: underline; }}
</style>
</head>
<body>
<div class="container">
    <h1>&#128299; GitHub Trending 每日简报归档</h1>
    <ul>
        <li><a href="github-trending-{}.html">{}</a></li>
    </ul>
</div>
</body>
</html>""".format(today_str, today_fmt)
    with open(html_file, "w", encoding="utf-8") as f:
        f.write(html)
    print("Created index.html")

if __name__ == "__main__":
    print("Generating GitHub Trending report for {}...".format(TODAY_STR))

    html = gen_html(REPOS, TODAY)
    md = gen_md(REPOS, TODAY)

    html_path = "github-trending-{}.html".format(TODAY_STR)
    md_path = "github-trending-{}.md".format(TODAY_STR)

    with open(html_path, "w", encoding="utf-8") as f:
        f.write(html)
    with open(md_path, "w", encoding="utf-8") as f:
        f.write(md)

    print("Generated: {}".format(html_path))
    print("Generated: {}".format(md_path))

    # Update index.html
    update_index_html("index.html", TODAY_STR)

    total_stars = sum(r["today"] for r in REPOS)
    print("\nSummary: {} repos, +{} stars today".format(len(REPOS), total_stars))
    print("Top 3:")
    for i, r in enumerate(REPOS[:3], 1):
        print("  #{} {} (+{} stars)".format(i, r['name'], r['today']))
