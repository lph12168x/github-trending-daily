#!/usr/bin/env python3
"""Generate GitHub Trending report for 2026-07-04."""

from datetime import date

TODAY = date(2026, 7, 4)
TODAY_STR = "2026-07-04"
TODAY_FMT = "2026年07月04日"

REPOS = [
    ("usestrix/strix", "Python", 34673, 2803, "https://github.com/usestrix/strix", "开源 AI 渗透测试工具，用于发现和修复应用安全漏洞。"),
    ("JuliusBrussee/caveman", "JavaScript", 82957, 2863, "https://github.com/JuliusBrussee/caveman", "为什么用很多 token？原始人说话方式减少 65% token 消耗 —— Claude Code 技能。"),
    ("obra/superpowers", "Shell", 245542, 1209, "https://github.com/obra/superpowers", "Agent 技能框架和软件开发方法论，真正有效。"),
    ("msitarzewski/agency-agents", "Shell", 126508, 1208, "https://github.com/msitarzewski/agency-agents", "触手可及的完整 AI 机构 —— 从前端魔法师到 Reddit 社区忍者，每个 Agent 都是专注领域的专家。"),
    ("harvard-edge/cs249r_book", "Python", 26175, 793, "https://github.com/harvard-edge/cs249r_book", "机器学习系统相关书籍。"),
    ("facebook/astryx", "TypeScript", 4666, 885, "https://github.com/facebook/astryx", "完全可定制、支持 Agent 接入的开源设计系统。"),
    ("ogulcancelik/herdr", "Rust", 10803, 478, "https://github.com/ogulcancelik/herdr", "活在终端里的 Agent 多路复用器。"),
    ("ChromeDevTools/chrome-devtools-mcp", "TypeScript", 45501, 405, "https://github.com/ChromeDevTools/chrome-devtools-mcp", "面向编程 Agent 的 Chrome 开发者工具。"),
    ("agentskills/agentskills", "Python", 22003, 406, "https://github.com/agentskills/agentskills", "Agent 技能规范和文档。"),
    ("openai/codex-plugin-cc", "JavaScript", 23236, 634, "https://github.com/openai/codex-plugin-cc", "在 Claude Code 中使用 Codex 进行代码审查或任务委派。"),
    ("rommapp/romm", "Python", 9817, 239, "https://github.com/rommapp/romm", "美观、强大的自托管 ROM 管理器和播放器。"),
    ("anthropics/claude-code", "Python", 135848, 221, "https://github.com/anthropics/claude-code", "Claude Code 终端 AI 编程工具，理解代码库，通过自然语言加速开发。"),
    ("pytorch/pytorch", "Python", 101435, 293, "https://github.com/pytorch/pytorch", "支持强 GPU 加速的 Python 张量和动态神经网络框架。"),
    ("supabase/supabase", "TypeScript", 105485, 169, "https://github.com/supabase/supabase", "Postgres 开发平台，为 Web、移动和 AI 应用提供专属数据库。"),
    ("actions/checkout", "TypeScript", 8266, 129, "https://github.com/actions/checkout", "用于检出代码仓库的 GitHub Action。"),
    ("elastic/elasticsearch", "Java", 77340, 91, "https://github.com/elastic/elasticsearch", "免费开源、分布式 RESTful 搜索引擎。"),
    ("ansible/ansible", "Python", 69210, 65, "https://github.com/ansible/ansible", "极简 IT 自动化平台，从代码部署到网络配置再到云管理，用接近自然语言的方式自动化一切。"),
    ("TencentCloud/CubeSandbox", "Rust", 7176, 60, "https://github.com/TencentCloud/CubeSandbox", "面向 AI Agent 的即时、并发、安全、轻量级沙箱。"),
    ("apache/maven", "Java", 5229, 58, "https://github.com/apache/maven", "Apache Maven 核心引擎。"),
]

LANG_COLORS = {
    "Python": "#3776AB", "TypeScript": "#3178C6", "JavaScript": "#F7DF1E",
    "Java": "#ED8B00", "Shell": "#89E051", "Rust": "#CE422B",
    "HTML": "#E34F26",
}

CSS = """*, *::before, *::after { box-sizing: border-box; margin:0; padding:0; }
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
.theme-toggle { position: absolute; top: 20px; right: 24px; background: rgba(255,255,255,0.15); border:1px solid rgba(255,255,255,0.25); color: #fff; padding: 8px 16px; border-radius: 8px; cursor: pointer; font-size: 0.9rem; }
.theme-toggle:hover { background: rgba(255,255,255,0.25); }
.summary { max-width: 900px; margin: 32px auto 0; padding: 20px 24px; background: var(--bg-card); border:1px solid var(--border); border-radius: 12px; display: flex; gap: 32px; flex-wrap: wrap; justify-content: center; box-shadow: var(--shadow); }
.summary-item { text-align: center; }
.summary-num { font-size: 1.8rem; font-weight: 700; color: var(--accent); }
.summary-label { font-size: 0.85rem; color: var(--text-secondary); margin-top: 2px; }
.container { max-width: 900px; margin: 32px auto; padding: 0 24px; }
.repo-card { display: flex; gap: 16px; padding: 20px; background: var(--bg-card); border:1px solid var(--border); border-radius: 12px; margin-bottom: 12px; box-shadow: var(--shadow); transition: transform 0.15s; }
.repo-card:hover { transform: translateY(-2px); }
.repo-rank { flex-shrink: 0; width: 40px; height: 40px; display: flex; align-items: center; justify-content: center; background: var(--rank-bg); border:1px solid var(--border); border-radius: 10px; font-weight: 700; font-size: 0.95rem; color: var(--text-secondary); }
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
.lang-badge { display: flex; align-items: center; gap: 6px; background: var(--bg-card); border:1px solid var(--border); padding: 6px 14px; border-radius: 20px; font-size: 0.85rem; color: var(--text-secondary); box-shadow: var(--shadow); }
.lang-badge .dot { width: 10px; height: 10px; border-radius: 50%; }
.lang-badge strong { color: var(--text); }
.insight-box { max-width: 900px; margin: 0 auto 32px; padding: 20px 24px; background: var(--bg-card); border:1px solid var(--border); border-radius: 12px; box-shadow: var(--shadow); }
.insight-box h2 { font-size: 1.2rem; font-weight: 700; margin-bottom: 12px; color: var(--text); }
.insight-box ul { margin-left: 20px; }
.insight-box li { margin-bottom: 8px; color: var(--text-secondary); line-height: 1.5; }
.insight-box li strong { color: var(--text); }
.back-nav { max-width: 900px; margin: 0 auto 20px; padding: 0 24px; }
.back-nav a { color: var(--accent); text-decoration: none; font-size: 0.9rem; font-weight: 600; }
.back-nav a:hover { text-decoration: underline; }
.footer { text-align: center; padding: 32px 24px; color: var(--text-secondary); font-size: 0.85rem; border-top:1px solid var(--border); margin-top: 32px; }
.footer a { color: var(--accent); text-decoration: none; }"""

def gen_html():
    total_stars = sum(r[3] for r in REPOS)
    lang_stats = {}
    for r in REPOS:
        lang_stats[r[1]] = lang_stats.get(r[1], 0) + 1

    cards_lines = []
    for i, (name, lang, total, today, url, desc) in enumerate(REPOS, 1):
        lc = LANG_COLORS.get(lang, "#888")
        card = (f'        <div class="repo-card">\n'
                f'            <div class="repo-rank">#{i}</div>\n'
                f'            <div class="repo-body">\n'
                f'                <div class="repo-header">\n'
                f'                    <a class="repo-name" href="{url}" target="_blank">{name}</a>\n'
                f'                    <span class="stars-today">+{today:,} &#11088; today</span>\n'
                f'                </div>\n'
                f'                <p class="repo-desc">{desc}</p>\n'
                f'                <div class="repo-meta">\n'
                f'                    <span class="lang-dot" style="background:{lc}"></span>\n'
                f'                    <span>{lang}</span>\n'
                f'                    <span class="meta-sep">&middot;</span>\n'
                f'                    <span>&#11088; {total:,}</span>\n'
                f'                    <span class="meta-sep">&middot;</span>\n'
                f'                    <span class="today-stars">&#128200; +{today:,} today</span>\n'
                f'                </div>\n'
                f'            </div>\n'
                f'        </div>')
        cards_lines.append(card)

    cards_html = "\n".join(cards_lines)

    lang_items = []
    for lang, count in sorted(lang_stats.items(), key=lambda x: -x[1]):
        lc = LANG_COLORS.get(lang, "#888")
        lang_items.append(f'<div class="lang-badge"><span class="dot" style="background:{lc}"></span> <strong>{lang}</strong> {count} repos</div>')
    lang_html = "\n".join(lang_items)

    top = REPOS[0]
    top_lang = max(lang_stats.items(), key=lambda x: x[1])
    ai_count = sum(1 for r in REPOS if any(kw in r[5].lower() for kw in ["ai", "agent", "llm"]))
    sec_count = sum(1 for r in REPOS if any(kw in r[5].lower() for kw in ["security", "vulnerability", "penetration", "penetration"]))

    insights_lines = []
    insights_lines.append(f'<li><strong>{top[0]} 领跑今日榜单</strong>：以 +{top[3]:,} Stars 领跑，{top[5][:50]}...</li>')
    insights_lines.append(f'<li><strong>{top_lang[0]} 最为活跃</strong>：占据 {top_lang[1]} 个 Trending 席位，占比 {int(top_lang[1]/len(REPOS)*100)}%。</li>')
    if ai_count > 0:
        insights_lines.append(f'<li><strong>AI 赛道持续火热</strong>：{ai_count} 个仓库与 AI/Agent 相关，AI 渗透测试、Agent 技能框架多点开花。</li>')
    if sec_count > 0:
        insights_lines.append(f'<li><strong>安全工具受关注</strong>：{sec_count} 个安全相关仓库上榜，AI 驱动的安全扫描成为新趋势。</li>')
    insights_html = "\n".join(insights_lines)

    # Count China projects (rough heuristic: check if desc or name contains Chinese chars or known China orgs)
    china_count = sum(1 for r in REPOS if any(c in r[0] for c in ["Tencent", "Baidu", "Alibaba", "Huawei", "ByteDance", "China"]))

    html = (f'<!DOCTYPE html>\n'
             f'<html lang="zh-CN">\n'
             f'<head>\n'
             f'<meta charset="UTF-8">\n'
             f'<meta name="viewport" content="width=device-width, initial-scale=1.0">\n'
             f'<title>GitHub Trending {TODAY_FMT} · 每日简报</title>\n'
             f'<style>{CSS}</style>\n'
             f'</head>\n'
             f'<body>\n'
             f'<header class="header">\n'
             f'    <button class="theme-toggle" onclick="toggleTheme()" id="themeBtn">&#127769; Dark</button>\n'
             f'    <h1>&#128299; GitHub Trending 每日简报</h1>\n'
             f'    <p class="subtitle">{TODAY_FMT} · {len(REPOS)} repos · +{total_stars:,} stars today</p>\n'
             f'</header>\n'
             f'<div class="back-nav" style="padding-top:24px"><a href="index.html">&larr; 返回日报列表</a></div>\n'
             f'<div class="summary">\n'
             f'    <div class="summary-item"><div class="summary-num">{len(REPOS)}</div><div class="summary-label">Trending 仓库</div></div>\n'
             f'    <div class="summary-item"><div class="summary-num">+{total_stars:,}</div><div class="summary-label">今日新增 Stars</div></div>\n'
             f'    <div class="summary-item"><div class="summary-num">{china_count}</div><div class="summary-label">中国项目</div></div>\n'
             f'    <div class="summary-item"><div class="summary-num">{len(lang_stats)}</div><div class="summary-label">编程语言</div></div>\n'
             f'</div>\n'
             f'\n'
             f'<div class="container">\n{cards_html}\n</div>\n'
             f'\n'
             f'<div class="stats-section">\n'
             f'    <h2>&#128200; 编程语言分布</h2>\n'
             f'    <div class="lang-grid">\n{lang_html}\n    </div>\n'
             f'</div>\n'
             f'\n'
             f'<div class="insight-box">\n'
             f'    <h2>&#128161; 今日看点</h2>\n'
             f'    <ul>\n{insights_html}\n    </ul>\n'
             f'</div>\n'
             f'\n'
             f'<div class="footer">\n'
             f'    &#128299; GitHub Trending Daily · 数据来源 <a href="https://github.com/trending" target="_blank">GitHub Trending</a> · 自动生成于 {TODAY_FMT} CST<br>\n'
             f'    由 <a href="https://github.com/lph12168x" target="_blank">@lph12168x</a> 维护 · <a href="index.html">日报列表</a>\n'
             f'</div>\n'
             f'\n'
             f'<script>\n'
             f'(function(){{\n'
             f'    var t = localStorage.getItem("gh-trending-theme");\n'
             f'    if (t === "dark") document.documentElement.setAttribute("data-theme","dark");\n'
             f'}})();\n'
             f'function toggleTheme(){{\n'
             f'    var isDark = document.documentElement.getAttribute("data-theme") === "dark";\n'
             f'    if (isDark) {{\n'
             f'        document.documentElement.removeAttribute("data-theme");\n'
             f'        localStorage.setItem("gh-trending-theme","light");\n'
             f'        document.getElementById("themeBtn").innerHTML = "&#127769; Dark";\n'
             f'    }} else {{\n'
             f'        document.documentElement.setAttribute("data-theme","dark");\n'
             f'        localStorage.setItem("gh-trending-theme","dark");\n'
             f'        document.getElementById("themeBtn").innerHTML = "&#9728;&#65039; Light";\n'
             f'    }}\n'
             f'}}\n'
             f'</script>\n'
             f'</body>\n'
             f'</html>')

    return html

def gen_md():
    total_stars = sum(r[3] for r in REPOS)
    lines = [
        f"# GitHub Trending 每日简报 · {TODAY_FMT}",
        "",
        f"> 数据来源：[GitHub Trending](https://github.com/trending) · 生成时间：{TODAY_STR}",
        f"> 共 {len(REPOS)} 个热门仓库，今日新增 {total_stars:,} Stars",
        "",
        "---",
        "",
    ]
    for i, (name, lang, total, today, url, desc) in enumerate(REPOS, 1):
        lines.append(f"## #{i} [{name}]({url})")
        lines.append("")
        lines.append(f"> {desc}")
        lines.append("")
        lines.append(f"- **语言**：{lang}")
        lines.append(f"- **总 Stars**：{total:,}")
        lines.append(f"- **今日新增**：+{today:,} ⭐")
        lines.append("")
    return "\n".join(lines)

if __name__ == "__main__":
    print(f"Generating GitHub Trending report for {TODAY_STR}...")

    html = gen_html()
    md = gen_md()

    html_path = f"github-trending-{TODAY_STR}.html"
    md_path = f"github-trending-{TODAY_STR}.md"

    with open(html_path, "w", encoding="utf-8") as f:
        f.write(html)
    with open(md_path, "w", encoding="utf-8") as f:
        f.write(md)

    print(f"Generated: {html_path}")
    print(f"Generated: {md_path}")

    total_stars = sum(r[3] for r in REPOS)
    print(f"\nSummary: {len(REPOS)} repos, +{total_stars:,} stars today")
    print("Top 3:")
    for i, r in enumerate(REPOS[:3], 1):
        print(f"  #{i} {r[0]} (+{r[3]:,} stars)")
