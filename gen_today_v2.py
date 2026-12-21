#!/usr/bin/env python3
"""Generate GitHub Trending report for 2026-07-03."""

from datetime import date

TODAY = date(2026, 7, 3)
TODAY_STR = "2026-07-03"
TODAY_FMT = "2026年07月03日"

REPOS = [
    ("usestrix/strix", "Python", 32278, 2137, "https://github.com/usestrix/strix", "开源 AI 渗透测试工具，用于发现和修复应用安全漏洞。"),
    ("JuliusBrussee/caveman", "JavaScript", 80995, 926, "https://github.com/JuliusBrussee/caveman", "为什么用很多 token？原始人说话方式减少 65% token 消耗 —— Claude Code 技能。"),
    ("msitarzewski/agency-agents", "Shell", 125521, 3032, "https://github.com/msitarzewski/agency-agents", "触手可及的完整 AI 机构 —— 从前端魔法师到 Reddit 社区忍者，每个 Agent 都是专注领域的专家。"),
    ("hasaneyldrm/exercises-dataset", "HTML", 9280, 938, "https://github.com/hasaneyldrm/exercises-dataset", "包含 433 个健身动作的完整数据集，每个条目包含名称、分类、目标肌群、所需设备、动作说明。"),
    ("santifer/career-ops", "JavaScript", 57851, 372, "https://github.com/santifer/career-ops", "基于 Claude Code 构建的 AI 驱动求职系统，支持 14 种技能模式。"),
    ("obra/superpowers", "Shell", 244461, 897, "https://github.com/obra/superpowers", "Agent 技能框架和软件开发方法论，真正有效。"),
    ("ChromeDevTools/chrome-devtools-mcp", "TypeScript", 45095, 104, "https://github.com/ChromeDevTools/chrome-devtools-mcp", "面向编程 Agent 的 Chrome 开发者工具。"),
    ("browser-use/video-use", "Python", 13808, 554, "https://github.com/browser-use/video-use", "用编程 Agent 编辑视频。"),
    ("actions/checkout", "TypeScript", 8166, 26, "https://github.com/actions/checkout", "用于检出代码仓库的 GitHub Action。"),
    ("affaan-m/ECC", "JavaScript", 225201, 486, "https://github.com/affaan-m/ECC", "Agent harness 性能优化系统，为 Claude Code、Codex 等提供技能支持。"),
    ("HKUDS/Vibe-Trading", "Python", 17358, 939, "https://github.com/HKUDS/Vibe-Trading", "Vibe-Trading：你的个人交易 Agent。"),
    ("agentskills/agentskills", "Python", 21626, 86, "https://github.com/agentskills/agentskills", "Agent 技能规范和文档。"),
    ("openai/codex-plugin-cc", "JavaScript", 22642, 352, "https://github.com/openai/codex-plugin-cc", "在 Claude Code 中使用 Codex 进行代码审查或任务委派。"),
    ("langflow-ai/langflow", "Python", 150752, 117, "https://github.com/langflow-ai/langflow", "用于构建和部署 AI 驱动的 Agent 和工作流的强大工具。"),
    ("pytorch/pytorch", "Python", 101239, 65, "https://github.com/pytorch/pytorch", "支持强 GPU 加速的 Python 张量和动态神经网络框架。"),
    ("harvard-edge/cs249r_book", "Python", 25599, 68, "https://github.com/harvard-edge/cs249r_book", "机器学习系统相关书籍。"),
    ("ryanmcdermott/clean-code-javascript", "JavaScript", 94572, 27, "https://github.com/ryanmcdermott/clean-code-javascript", "适配 JavaScript 的《代码整洁之道》概念指南。"),
]

LANG_COLORS = {
    "Python": "#3776AB", "TypeScript": "#3178C6", "JavaScript": "#F7DF1E",
    "HTML": "#E34F26", "Shell": "#89E051",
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
.footer a { color: var(--accent); text-decoration: none; }"""

def gen_html():
    total_stars = sum(r[3] for r in REPOS)
    lang_stats = {}
    for r in REPOS:
        lang_stats[r[1]] = lang_stats.get(r[1], 0) + 1

    cards_lines = []
    for i, (name, lang, total, today, url, desc) in enumerate(REPOS, 1):
        lc = LANG_COLORS.get(lang, "#888")
        card = ('        <div class="repo-card">\n'
                '            <div class="repo-rank">#' + str(i) + '</div>\n'
                '            <div class="repo-body">\n'
                '                <div class="repo-header">\n'
                '                    <a class="repo-name" href="' + url + '" target="_blank">' + name + '</a>\n'
                '                    <span class="stars-today">+' + str(today) + ' &#11088; today</span>\n'
                '                </div>\n'
                '                <p class="repo-desc">' + desc + '</p>\n'
                '                <div class="repo-meta">\n'
                '                    <span class="lang-dot" style="background:' + lc + '"></span>\n'
                '                    <span>' + lang + '</span>\n'
                '                    <span class="meta-sep">&middot;</span>\n'
                '                    <span>&#11088; ' + str(total) + '</span>\n'
                '                    <span class="meta-sep">&middot;</span>\n'
                '                    <span class="today-stars">&#128200; +' + str(today) + ' today</span>\n'
                '                </div>\n'
                '            </div>\n'
                '        </div>')
        cards_lines.append(card)

    cards_html = "\n".join(cards_lines)

    lang_items = []
    for lang, count in sorted(lang_stats.items(), key=lambda x: -x[1]):
        lc = LANG_COLORS.get(lang, "#888")
        lang_items.append('<div class="lang-badge"><span class="dot" style="background:' + lc + '"></span> <strong>' + lang + '</strong> ' + str(count) + ' repos</div>')
    lang_html = "\n".join(lang_items)

    top = REPOS[0]
    top_lang = max(lang_stats.items(), key=lambda x: x[1])
    ai_count = sum(1 for r in REPOS if any(kw in r[5].lower() for kw in ["ai", "agent", "llm"]))
    sec_count = sum(1 for r in REPOS if any(kw in r[5].lower() for kw in ["security", "vulnerability", "penetration", "hack"]))

    insights_lines = []
    insights_lines.append('<li><strong>' + top[0] + ' 领跑今日榜单</strong>：以 +' + str(top[3]) + ' Stars 领跑，' + top[5][:50] + '...</li>')
    insights_lines.append('<li><strong>' + top_lang[0] + ' 最为活跃</strong>：占据 ' + str(top_lang[1]) + ' 个 Trending 席位，占比 ' + str(int(top_lang[1]/len(REPOS)*100)) + '%。</li>')
    if ai_count > 0:
        insights_lines.append('<li><strong>AI 赛道持续火热</strong>：' + str(ai_count) + ' 个仓库与 AI/LLM 相关。</li>')
    if sec_count > 0:
        insights_lines.append('<li><strong>安全工具受关注</strong>：' + str(sec_count) + ' 个安全相关仓库上榜。</li>')
    insights_html = "\n".join(insights_lines)

    html = ('<!DOCTYPE html>\n'
             '<html lang="zh-CN">\n'
             '<head>\n'
             '<meta charset="UTF-8">\n'
             '<meta name="viewport" content="width=device-width, initial-scale=1.0">\n'
             '<title>GitHub Trending ' + TODAY_FMT + ' &middot; 每日简报</title>\n'
             '<style>' + CSS + '</style>\n'
             '</head>\n'
             '<body>\n'
             '<header class="header">\n'
             '    <button class="theme-toggle" onclick="toggleTheme()" id="themeBtn">&#127769; Dark</button>\n'
             '    <h1>&#128299; GitHub Trending 每日简报</h1>\n'
             '    <p class="subtitle">' + TODAY_FMT + ' &middot; ' + str(len(REPOS)) + ' repos &middot; +' + str(total_stars) + ' stars today</p>\n'
             '</header>\n'
             '<div class="back-nav" style="padding-top:24px"><a href="index.html">&larr; 返回日报列表</a></div>\n'
             '<div class="summary">\n'
             '    <div class="summary-item"><div class="summary-num">' + str(len(REPOS)) + '</div><div class="summary-label">Trending 仓库</div></div>\n'
             '    <div class="summary-item"><div class="summary-num">+' + str(total_stars) + '</div><div class="summary-label">今日新增 Stars</div></div>\n'
             '    <div class="summary-item"><div class="summary-num">0</div><div class="summary-label">中国项目</div></div>\n'
             '    <div class="summary-item"><div class="summary-num">' + str(len(lang_stats)) + '</div><div class="summary-label">编程语言</div></div>\n'
             '</div>\n'
             '\n'
             '<div class="container">\n' + cards_html + '\n</div>\n'
             '\n'
             '<div class="stats-section">\n'
             '    <h2>&#128200; 编程语言分布</h2>\n'
             '    <div class="lang-grid">\n' + lang_html + '\n    </div>\n'
             '</div>\n'
             '\n'
             '<div class="insight-box">\n'
             '    <h2>&#128161; 今日看点</h2>\n'
             '    <ul>\n' + insights_html + '\n    </ul>\n'
             '</div>\n'
             '\n'
             '<div class="footer">\n'
             '    &#128299; GitHub Trending Daily &middot; 数据来源 <a href="https://github.com/trending" target="_blank">GitHub Trending</a> &middot; 自动生成于 ' + TODAY_FMT + ' CST<br>\n'
             '    由 <a href="https://github.com/lph12168x" target="_blank">@lph12168x</a> 维护 &middot; <a href="index.html">日报列表</a>\n'
             '</div>\n'
             '\n'
             '<script>\n'
             '(function(){\n'
             '    var t = localStorage.getItem("gh-trending-theme");\n'
             '    if (t === "dark") document.documentElement.setAttribute("data-theme","dark");\n'
             '})();\n'
             'function toggleTheme(){\n'
             '    var isDark = document.documentElement.getAttribute("data-theme") === "dark";\n'
             '    if (isDark) {\n'
             '        document.documentElement.removeAttribute("data-theme");\n'
             '        localStorage.setItem("gh-trending-theme","light");\n'
             '        document.getElementById("themeBtn").innerHTML = "&#127769; Dark";\n'
             '    } else {\n'
             '        document.documentElement.setAttribute("data-theme","dark");\n'
             '        localStorage.setItem("gh-trending-theme","dark");\n'
             '        document.getElementById("themeBtn").innerHTML = "&#9728;&#65039; Light";\n'
             '    }\n'
             '}\n'
             '</script>\n'
             '</body>\n'
             '</html>')

    return html

def gen_md():
    total_stars = sum(r[3] for r in REPOS)
    lines = [
        "# GitHub Trending 每日简报 · " + TODAY_FMT,
        "",
        "> 数据来源：[GitHub Trending](https://github.com/trending) · 生成时间：" + TODAY_STR,
        "> 共 " + str(len(REPOS)) + " 个热门仓库，今日新增 " + str(total_stars) + " Stars",
        "",
        "---",
        "",
    ]
    for i, (name, lang, total, today, url, desc) in enumerate(REPOS, 1):
        lines.append("## #" + str(i) + " [" + name + "](" + url + ")")
        lines.append("")
        lines.append("> " + desc)
        lines.append("")
        lines.append("- **语言**：" + lang)
        lines.append("- **总 Stars**：" + str(total))
        lines.append("- **今日新增**：+" + str(today) + " ⭐")
        lines.append("")
    return "\n".join(lines)

if __name__ == "__main__":
    print("Generating GitHub Trending report for " + TODAY_STR + "...")

    html = gen_html()
    md = gen_md()

    html_path = "github-trending-" + TODAY_STR + ".html"
    md_path = "github-trending-" + TODAY_STR + ".md"

    with open(html_path, "w", encoding="utf-8") as f:
        f.write(html)
    with open(md_path, "w", encoding="utf-8") as f:
        f.write(md)

    print("Generated: " + html_path)
    print("Generated: " + md_path)

    total_stars = sum(r[3] for r in REPOS)
    print("\nSummary: " + str(len(REPOS)) + " repos, +" + str(total_stars) + " stars today")
    print("Top 3:")
    for i, r in enumerate(REPOS[:3], 1):
        print("  #" + str(i) + " " + r[0] + " (+" + str(r[3]) + " stars)")
