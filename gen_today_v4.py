#!/usr/bin/env python3
"""Generate GitHub Trending report for 2026-07-05 from fetched data."""

from datetime import date
import subprocess
import glob
import os

TODAY = date(2026, 7, 5)
TODAY_STR = "2026-07-05"
TODAY_FMT = "2026年07月05日"

# Data fetched from GitHub Trending on 2026-07-05
REPOS = [
    ("usestrix/strix", "Python", 36056, 1904, "https://github.com/usestrix/strix", "开源 AI 渗透测试工具，用于发现和修复应用安全漏洞。"),
    ("JuliusBrussee/caveman", "JavaScript", 83977, 1089, "https://github.com/JuliusBrussee/caveman", "原始人说话风格 Claude Code 技能，减少 65% token 消耗。"),
    ("mattpocock/skills", "Shell", 156562, 973, "https://github.com/mattpocock/skills", "面向真实工程师的技能集，直接来自作者的 .claude 目录。"),
    ("alibaba/page-agent", "TypeScript", 23118, 742, "https://github.com/alibaba/page-agent", "页面内 GUI 智能体，通过自然语言控制 Web 界面。"),
    ("Zackriya-Solutions/meetily", "Rust", 15284, 718, "https://github.com/Zackriya-Solutions/meetily", "隐私优先的 AI 会议助手，100% 本地处理，支持 macOS 和 Windows。"),
    ("openai/codex-plugin-cc", "JavaScript", 24444, 718, "https://github.com/openai/codex-plugin-cc", "在 Claude Code 中调用 Codex 进行代码审查或任务派发。"),
    ("ogulcancelik/herdr", "Rust", 11446, 707, "https://github.com/ogulcancelik/herdr", "运行在终端中的智能体多路复用器。"),
    ("asgeirtj/system_prompts_leaks", "JavaScript", 48925, 471, "https://github.com/asgeirtj/system_prompts_leaks", "提取自 Anthropic、OpenAI、Google 等多家厂商的 AI 系统提示词。"),
    ("harvard-edge/cs249r_book", "Python", 26568, 443, "https://github.com/harvard-edge/cs249r_book", "机器学习系统相关书籍。"),
    ("rommapp/romm", "Python", 10208, 398, "https://github.com/rommapp/romm", "美观、强大的自托管游戏 ROM 管理器和播放器。"),
    ("agentskills/agentskills", "Python", 22341, 351, "https://github.com/agentskills/agentskills", "Agent Skills 的规范和文档。"),
    ("ChromeDevTools/chrome-devtools-mcp", "TypeScript", 45780, 304, "https://github.com/ChromeDevTools/chrome-devtools-mcp", "面向编程智能体的 Chrome 开发者工具。"),
    ("immich-app/immich", "TypeScript", 105632, 201, "https://github.com/immich-app/immich", "高性能自托管照片和视频管理解决方案。"),
    ("chthollyphile/folia-major", "TypeScript", 988, 175, "https://github.com/chthollyphile/folia-major", "专注于绚丽歌词动画效果的本地音乐/Navidrome/第三方网易云播放器。"),
    ("alirezarezvani/claude-skills", "Python", 20163, 136, "https://github.com/alirezarezvani/claude-skills", "337 个 Claude Code 相关技能、智能体技能、插件，支持 10+ 编码智能体。"),
    ("crynta/terax-ai", "TypeScript", 8058, 62, "https://github.com/crynta/terax-ai", "轻量级（7MB）、终端优先的 AI 原生开发工作区。"),
    ("dotnet/skills", "C#", 3806, 59, "https://github.com/dotnet/skills", "辅助 AI 编码智能体处理 .NET 和 C# 相关任务的技能仓库。"),
    ("CoplayDev/unity-mcp", "C#", 11600, 69, "https://github.com/CoplayDev/unity-mcp", "Unity MCP，AI 助手与 Unity 编辑器的桥梁，可管理资源、控制场景、编辑脚本。"),
]

LANG_COLORS = {
    "Python": "#3776AB", "TypeScript": "#3178C6", "JavaScript": "#F7DF1E",
    "Rust": "#CE422B", "Shell": "#89E051", "C#": "#178600",
}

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
body{font-family:-apple-system,BlinkMacSystemFont,'Segoe UI','Noto Sans SC',Helvetica,Arial,sans-serif;background:var(--bg);color:var(--text);line-height:1.6;transition:background .3s,color .3s}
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
"""

def gen_html():
    total_stars = sum(r[3] for r in REPOS)
    lang_stats = {}
    for r in REPOS:
        lang_stats[r[1]] = lang_stats.get(r[1], 0) + 1

    cards_lines = []
    for i, (name, lang, total, today, url, desc) in enumerate(REPOS, 1):
        lc = LANG_COLORS.get(lang, "#888")
        card = (
            f'  <div class="repo-card">\n'
            f'    <div class="repo-rank">#{i}</div>\n'
            f'    <div class="repo-body">\n'
            f'      <div class="repo-header">\n'
            f'        <a class="repo-name" href="{url}" target="_blank">{name}</a>\n'
            f'        <span class="stars-today">+{today:,} ⭐ today</span>\n'
            f'      </div>\n'
            f'      <p class="repo-desc">{desc}</p>\n'
            f'      <div class="repo-meta">\n'
            f'        <span class="lang-dot" style="background:{lc}"></span>\n'
            f'        <span>{lang}</span>\n'
            f'        <span class="meta-sep">·</span>\n'
            f'        <span>⭐ {total:,}</span>\n'
            f'        <span class="meta-sep">·</span>\n'
            f'        <span class="today-stars">📈 +{today:,} today</span>\n'
            f'      </div>\n'
            f'    </div>\n'
            f'  </div>'
        )
        cards_lines.append(card)
    cards_html = "\n".join(cards_lines)

    lang_items = []
    for lang, cnt in sorted(lang_stats.items(), key=lambda x: -x[1]):
        lc = LANG_COLORS.get(lang, "#888")
        lang_items.append(
            f'    <div class="lang-badge">'
            f'<span class="dot" style="background:{lc}"></span>'
            f' <strong>{lang}</strong> {cnt} 个'
            f'</div>'
        )
    lang_html = "\n".join(lang_items)

    top = REPOS[0]
    top_lang = max(lang_stats.items(), key=lambda x: x[1])
    ai_count = sum(1 for r in REPOS if any(kw in r[5].lower() for kw in ["ai", "agent", "llm", "claude", "codex"]))
    sec_count = sum(1 for r in REPOS if any(kw in r[5].lower() for kw in ["security", "vulnerability", "penetration", "penetration", "hack", "exploit"]))

    insights = []
    insights.append(
        f'<li><strong>{top[0]} 领跑今日榜单</strong>：'
        f'今日新增 <strong>+{top[3]:,}</strong> Stars，{top[5][:50]}…'
        f'</li>'
    )
    insights.append(
        f'<li><strong>{top_lang[0]} 最为活跃</strong>：'
        f'占据 {top_lang[1]} 个 Trending 席位，占比 {int(top_lang[1]/len(REPOS)*100)}%。</li>'
    )
    if ai_count > 0:
        insights.append(
            f'<li><strong>AI 赛道持续火热</strong>：'
            f'{ai_count} 个仓库与 AI/Agent 相关，AI 渗透测试、Agent 技能框架多点开花。</li>'
        )
    if sec_count > 0:
        insights.append(
            f'<li><strong>安全工具受关注</strong>：'
            f'{sec_count} 个安全相关仓库上榜，AI 驱动的安全工具成为新趋势。</li>'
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
        f'    <p class="subtitle">{TODAY_FMT} · {len(REPOS)} 个仓库 · 今日新增 +{total_stars:,} Stars</p>\n'
        f'  </header>\n'
        f'  <div class="back-nav"><a href="index.html">← 返回日报列表</a></div>\n'
        f'  <div class="summary">\n'
        f'    <div class="summary-item"><div class="summary-num">{len(REPOS)}</div><div class="summary-label">Trending 仓库</div></div>\n'
        f'    <div class="summary-item"><div class="summary-num">+{total_stars:,}</div><div class="summary-label">今日新增 Stars</div></div>\n'
        f'    <div class="summary-item"><div class="summary-num">{len(lang_stats)}</div><div class="summary-label">编程语言</div></div>\n'
        f'  </div>\n'
        f'  <div class="container">\n{cards_html}\n  </div>\n'
        f'  <div class="stats-section">\n'
        f'    <h2>📊 编程语言分布</h2>\n'
        f'    <div class="lang-grid">\n{lang_html}\n'
        f'    </div>\n'
        f'  </div>\n'
        f'  <div class="insight-box">\n'
        f'    <h2>💡 今日看点</h2>\n'
        f'    <ul>\n{insights_html}\n'
        f'    </ul>\n'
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

def gen_index():
    existing = sorted(glob.glob("github-trending-*.html"), reverse=True)
    items = []
    for fname in existing:
        if fname == "index.html":
            continue
        date_str = fname.replace("github-trending-", "").replace(".html", "")
        try:
            from datetime import date as d
            dt = d.fromisoformat(date_str)
            fmt = dt.strftime("%Y年%m月%d日")
        except ValueError:
            fmt = date_str
        items.append(f'        <li><a href="{fname}">{fmt} 日报</a></li>')
    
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
        f'{" ".join(items)}\n'
        f'      </ul>\n'
        f'    </div>\n'
        f'  </div>\n'
        f'  <div class="footer">\n'
        f'    🔗 数据来源 <a href="https://github.com/trending" target="_blank">GitHub Trending</a> · '
        f'    <a href="https://github.com/lph12168x/GitHub-Trending-Daily" target="_blank">GitHub 仓库</a>\n'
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

def git_push(files):
    for f in files:
        subprocess.run(["git", "add", f], check=False)
    msg = f"chore: daily trending report {TODAY_STR}"
    r = subprocess.run(["git", "commit", "-m", msg], capture_output=True, text=True)
    if r.returncode != 0:
        print(f"[git] Nothing to commit:\n{r.stdout}\n{r.stderr}")
        return False
    p = subprocess.run(
        ["git", "-c", "credential.helper=manager", "push", "origin", "main"],
        capture_output=True, text=True
    )
    if p.returncode == 0:
        print("[git] Push succeeded!")
        return True
    else:
        print(f"[git] Push failed:\n{p.stdout}\n{p.stderr}")
        return False

if __name__ == "__main__":
    print(f"Generating GitHub Trending report for {TODAY_FMT}...")

    html = gen_html()
    md = gen_md()
    index = gen_index()

    html_path = f"github-trending-{TODAY_STR}.html"
    md_path = f"github-trending-{TODAY_STR}.md"

    with open(html_path, "w", encoding="utf-8") as f:
        f.write(html)
    with open(md_path, "w", encoding="utf-8") as f:
        f.write(md)
    with open("index.html", "w", encoding="utf-8") as f:
        f.write(index)

    print(f"Generated: {html_path}")
    print(f"Generated: {md_path}")
    print(f"Updated:  index.html")

    total_stars = sum(r[3] for r in REPOS)
    print(f"\nSummary: {len(REPOS)} repos, +{total_stars:,} stars today")
    print("Top 3:")
    for i, r in enumerate(REPOS[:3], 1):
        print(f"  #{i} {r[0]} (+{r[3]:,} stars)")

    print("\nPushing to GitHub...")
    ok = git_push([html_path, md_path, "index.html"])
    if ok:
        print(f"\n✅ Done! Published at: https://github.com/lph12168x/GitHub-Trending-Daily")
    else:
        print(f"\n⚠️ Generated but push failed.")

    # Print memory summary
    lang_stats = {}
    for r in REPOS:
        lang_stats[r[1]] = lang_stats.get(r[1], 0) + 1
    print(f"\n=== MEMORY ===")
    print(f"{TODAY_FMT} — 成功抓取 GitHub Trending，共 {len(REPOS)} 个仓库，今日总新增约 {total_stars:,} Stars。")
    print(f"Top 3: {REPOS[0][0]} (+{REPOS[0][3]:,}), {REPOS[1][0]} (+{REPOS[1][3]:,}), {REPOS[2][0]} (+{REPOS[2][3]:,})。")
    lang_str = "、".join(f"{l}({c}个)" for l, c in sorted(lang_stats.items(), key=lambda x:-x[1]))
    print(f"生成 HTML+MD 并推送到 GitHub（3 文件：{TODAY_STR} HTML/MD + index.html）。{lang_str}。")
