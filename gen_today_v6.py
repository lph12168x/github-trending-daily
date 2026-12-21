#!/usr/bin/env python3
"""Generate GitHub Trending report for 2026-07-07 from fetched data.

Data fetched live from https://github.com/trending on 2026-07-07 via WebFetch
(the sandbox blocks direct urllib/curl egress, so the page was retrieved through
the host fetch path and transcribed here). Reuses the proven HTML/MD/index
generation + GCM git-push logic from fetch_and_gen.py.
"""

import subprocess
import glob
from datetime import date

TODAY = date(2026, 7, 7)
TODAY_STR = "2026-07-07"
TODAY_FMT = "2026年07月07日"

# (name, lang, total_stars, today_stars, url, desc_zh)
REPOS = [
    ("asgeirtj/system_prompts_leaks", "JavaScript", 51529, 1378, "https://github.com/asgeirtj/system_prompts_leaks",
     "提取自 Anthropic、OpenAI、Google、xAI 以及 Cursor、Copilot、VS Code、Perplexity 等产品的系统提示词，定期更新。涵盖 Claude Fable 5、Opus 4.8、Claude Code、Claude Design、ChatGPT 5.5、Codex、Gemini 3.5、Grok 等。"),
    ("addyosmani/agent-skills", "Shell", 70815, 1112, "https://github.com/addyosmani/agent-skills",
     "面向 AI 编码代理的生产级工程技能集合。"),
    ("Zackriya-Solutions/meetily", "Rust", 19384, 2494, "https://github.com/Zackriya-Solutions/meetily",
     "隐私优先的 AI 会议助手，基于 Rust 实现 4 倍速 Parakeet/Whisper 实时转录、说话人分离与 Ollama 总结，100% 本地处理无需云端。macOS & Windows 上排名第一的自托管开源会议记录工具。"),
    ("ruvnet/RuView", "Rust", 77519, 470, "https://github.com/ruvnet/RuView",
     "将普通 WiFi 信号转化为实时空间智能、生命体征监测与 presence 检测，全程无需任何视频画面。"),
    ("Leonxlnx/taste-skill", "JavaScript", 58933, 1458, "https://github.com/Leonxlnx/taste-skill",
     "为 AI 赋予审美能力，避免生成无聊、千篇一律的平庸内容。"),
    ("alirezarezvani/claude-skills", "Python", 21151, 610, "https://github.com/alirezarezvani/claude-skills",
     "包含 345 个 Claude Code 技能、代理技能与插件（30+ 代理、70+ 自定义命令、330+ 技能），支持 Claude Code、Codex、Gemini CLI、Cursor 等 10+ 编码代理。"),
    ("openai/codex-plugin-cc", "JavaScript", 26279, 906, "https://github.com/openai/codex-plugin-cc",
     "允许在 Claude Code 中使用 Codex 进行代码审查或任务委派。"),
    ("mvanhorn/last30days-skill", "Python", 49752, 458, "https://github.com/mvanhorn/last30days-skill",
     "AI 代理技能，跨 Reddit、X、YouTube、HN、Polymarket 与全网研究任意主题，并综合生成有依据的结论。"),
    ("ogulcancelik/herdr", "Rust", 12868, 779, "https://github.com/ogulcancelik/herdr",
     "运行在终端中的代理多路复用器（agent multiplexer）。"),
    ("bradautomates/claude-video", "Python", 4235, 427, "https://github.com/bradautomates/claude-video",
     "赋予 Claude 观看任意视频的能力：/watch 可下载、抽帧、转写并将全部内容交给 Claude 处理。"),
    ("karakeep-app/karakeep", "TypeScript", 26893, 199, "https://github.com/karakeep-app/karakeep",
     "可自托管的「万物收藏」应用（链接、笔记、图片），支持基于 AI 的自动标签与全文搜索。"),
    ("firecrawl/firecrawl", "TypeScript", 146255, 867, "https://github.com/firecrawl/firecrawl",
     "大规模搜索、抓取并与网页交互的 API。🔥"),
    ("steipete/CodexBar", "Swift", 16735, 598, "https://github.com/steipete/CodexBar",
     "无需登录即可展示 OpenAI Codex 与 Claude Code 的使用统计。"),
    ("alibaba/zvec", "C++", 13505, 382, "https://github.com/alibaba/zvec",
     "轻量、极速、进程内向量数据库。"),
    ("sindresorhus/awesome", "Unknown", 482285, 345, "https://github.com/sindresorhus/awesome",
     "😎 关于各种有趣主题的精选列表合集。"),
    ("gastownhall/gastown", "Go", 16692, 291, "https://github.com/gastownhall/gastown",
     "Gas Town —— 多代理工作区管理器。"),
]

LANG_COLORS = {
    "Python": "#3776AB", "TypeScript": "#3178C6", "JavaScript": "#F7DF1E",
    "Rust": "#CE422B", "Go": "#00ADD8", "C++": "#00599C", "C": "#A8B9CC",
    "Java": "#ED8B00", "Shell": "#89E051", "Ruby": "#CC342D", "PHP": "#777BB4",
    "Swift": "#FA7343", "Kotlin": "#7F52FF", "Dart": "#0175C2", "HTML": "#E34F26",
    "CSS": "#1572B6", "Jupyter Notebook": "#DA5B0B", "Haskell": "#5E5086",
    "C#": "#178600", "Unknown": "#888888",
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


def gen_html():
    total_stars = sum(r[3] for r in REPOS)
    lang_stats = {}
    for r in REPOS:
        lang_stats[r[1]] = lang_stats.get(r[1], 0) + 1

    cards_lines = []
    for i, (name, lang, total, today, url, desc) in enumerate(REPOS, 1):
        lc = LANG_COLORS.get(lang, "#888")
        card = (
            f'<div class="repo-card">\n'
            f'  <div class="repo-rank">#{i}</div>\n'
            f'  <div class="repo-body">\n'
            f'    <div class="repo-header">\n'
            f'      <a class="repo-name" href="{url}" target="_blank">{name}</a>\n'
            f'      <span class="stars-today">+{today:,} ⭐ today</span>\n'
            f'    </div>\n'
            f'    <p class="repo-desc">{desc}</p>\n'
            f'    <div class="repo-meta">\n'
            f'      <span class="lang-dot" style="background:{lc}"></span>\n'
            f'      <span>{lang}</span>\n'
            f'      <span class="meta-sep">·</span>\n'
            f'      <span>⭐ {total:,}</span>\n'
            f'      <span class="meta-sep">·</span>\n'
            f'      <span class="today-stars">📈 +{today:,} today</span>\n'
            f'    </div>\n'
            f'  </div>\n'
            f'</div>'
        )
        cards_lines.append(card)
    cards_html = "\n".join(cards_lines)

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

    top = REPOS[0]
    # Handle language-tie for the "most active" insight
    max_cnt = max(lang_stats.values())
    top_langs = [l for l, c in lang_stats.items() if c == max_cnt]
    ai_count = sum(
        1 for r in REPOS
        if any(kw in (r[5] or "").lower() for kw in ["ai", "agent", "llm", "gpt", "claude", "codex", "machine learning", "ml"])
    )
    sec_count = sum(
        1 for r in REPOS
        if any(kw in (r[5] or "").lower() for kw in ["security", "vulnerability", "penetration", "exploit", "hack"])
    )
    china_count = sum(
        1 for r in REPOS
        if any(org in r[0].lower() for org in ["alibaba", "tencent", "baidu", "huawei", "bytedance", "ant-", "dingtalk"])
    )
    rust_count = lang_stats.get("Rust", 0)

    insights = []
    insights.append(
        f'<li><strong>{top[0]} 领跑今日榜单</strong>：'
        f'今日新增 <strong>+{top[3]:,}</strong> Stars，{top[5][:60]}…'
        f'</li>'
    )
    if len(top_langs) > 1:
        insights.append(
            f'<li><strong>多语言并驾齐驱</strong>：'
            f'{ "、".join(top_langs) } 各占据 {max_cnt} 个 Trending 席位，并列第一。</li>'
        )
    else:
        insights.append(
            f'<li><strong>{top_langs[0]} 最为活跃</strong>：'
            f'占据 {max_cnt} 个 Trending 席位，占比 {int(max_cnt/len(REPOS)*100)}%。</li>'
        )
    if ai_count > 0:
        insights.append(
            f'<li><strong>AI 赛道持续火热</strong>：'
            f'{ai_count} 个仓库与 AI/Agent 相关，Claude Code 技能生态、AI 会议助手、Agent 框架多点开花。</li>'
        )
    if rust_count > 0:
        insights.append(
            f'<li><strong>Rust 表现抢眼</strong>：'
            f'{rust_count} 个 Rust 项目上榜（meetily / RuView / herdr），端侧高性能工具持续受追捧。</li>'
        )
    if china_count > 0:
        insights.append(
            f'<li><strong>中国项目表现亮眼</strong>：'
            f'{china_count} 个来自中国团队/开发者的项目上榜（alibaba/zvec）。</li>'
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
    count = len(items)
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
        f'    <p class="subtitle">日报归档 · {count} 期</p>\n'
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
    html_path = f"github-trending-{TODAY_STR}.html"
    md_path = f"github-trending-{TODAY_STR}.md"
    with open(html_path, "w", encoding="utf-8") as f:
        f.write(html)
    with open(md_path, "w", encoding="utf-8") as f:
        f.write(md)
    # IMPORTANT: generate index AFTER the daily HTML is written to disk,
    # so the glob picks up today's report.
    index = gen_index()
    with open("index.html", "w", encoding="utf-8") as f:
        f.write(index)
    print(f"Generated: {html_path}")
    print(f"Generated: {md_path}")
    print(f"Updated:  index.html")

    total_stars = sum(r[3] for r in REPOS)
    print(f"\nSummary: {len(REPOS)} repos, +{total_stars:,} stars today")
    print("Top 3 by today stars:")
    for i, r in enumerate(sorted(REPOS, key=lambda x: -x[3])[:3], 1):
        print(f"  #{i} {r[0]} (+{r[3]:,} stars)")

    print("\nPushing to GitHub...")
    ok = git_push([html_path, md_path, "index.html"])
    if ok:
        print(f"\nDone! Published at: https://github.com/lph12168x/GitHub-Trending-Daily")
    else:
        print(f"\nGenerated but push failed.")

    lang_stats = {}
    for r in REPOS:
        lang_stats[r[1]] = lang_stats.get(r[1], 0) + 1
    print(f"\n=== MEMORY ===")
    top3 = sorted(REPOS, key=lambda x: -x[3])[:3]
    print(f"{TODAY_FMT} — 成功抓取 GitHub Trending，共 {len(REPOS)} 个仓库，今日总新增约 {total_stars:,} Stars。")
    print(f"Top 3: {top3[0][0]} (+{top3[0][3]:,}), {top3[1][0]} (+{top3[1][3]:,}), {top3[2][0]} (+{top3[2][3]:,})。")
    lang_str = "、".join(f"{l}({c}个)" for l, c in sorted(lang_stats.items(), key=lambda x: -x[1]))
    print(f"生成 HTML+MD 并推送到 GitHub（3 文件：{TODAY_STR} HTML/MD + index.html）。{lang_str}。")
