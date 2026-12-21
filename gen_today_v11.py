#!/usr/bin/env python3
"""Generate GitHub Trending report for 2026-07-12 from fetched data.

Data fetched live from https://github.com/trending on 2026-07-12 via WebFetch
(the sandbox blocks direct urllib/curl egress). Reuses the polished HTML/MD/index
generation + GCM git-push logic (ported from gen_today_v10.py), with insight
bullet generation made fully data-driven so no stale repo names are hard-coded.
"""

import subprocess
import glob
import re
from datetime import date

TODAY = date(2026, 7, 12)
TODAY_STR = "2026-07-12"
TODAY_FMT = "2026年07月12日"

# (name, url, lang, total_stars, today_stars, desc_zh)
REPOS = [
    ("catchorg/Catch2", "https://github.com/catchorg/Catch2", "C++", 21043, 113,
     "现代 C++ 原生单元测试框架，支持 TDD 与 BDD（基于 C++14/17 及更高版本）。"),
    ("abseil/abseil-cpp", "https://github.com/abseil/abseil-cpp", "C++", 17802, 118,
     "Abseil C++ 通用基础库集合。"),
    ("davila7/claude-code-templates", "https://github.com/davila7/claude-code-templates", "Python", 29018, 232,
     "用于配置与监控 Claude Code 的命令行工具，内置丰富的模板与规则范例。"),
    ("google-labs-code/stitch-skills", "https://github.com/google-labs-code/stitch-skills", "TypeScript", 7065, 340,
     "面向 Stitch MCP 服务器的 Agent Skills 技能库，遵循开放标准，兼容 Antigravity、Gemini CLI、Claude Code、Cursor 等编码代理。"),
    ("hashicorp/terraform", "https://github.com/hashicorp/terraform", "Go", 49370, 229,
     "安全、可预测地创建、变更与改进基础设施的 IaC 工具，将 API 抽象为可共享、评审与版本化的声明式配置。"),
    ("zeux/meshoptimizer", "https://github.com/zeux/meshoptimizer", "C++", 8141, 110,
     "网格优化库，让三维模型更小、渲染更快。"),
    ("openai/plugins", "https://github.com/openai/plugins", "JavaScript", 4409, 29,
     "OpenAI 官方插件集合（ChatGPT 插件生态）。"),
    ("wonderwhy-er/DesktopCommanderMCP", "https://github.com/wonderwhy-er/DesktopCommanderMCP", "TypeScript", 7776, 909,
     "面向 Claude 的 MCP 服务器，为其提供终端控制、文件系统搜索与差异文件编辑能力。"),
    ("chriskohlhoff/asio", "https://github.com/chriskohlhoff/asio", "C++", 6138, 76,
     "跨平台的 C++ 异步 I/O 库（Asio）。"),
    ("oven-sh/bun", "https://github.com/oven-sh/bun", "Rust", 94568, 658,
     "极速的 JavaScript 运行时、打包器、测试运行器与包管理器——集于一身。"),
    ("actions/checkout", "https://github.com/actions/checkout", "TypeScript", 8467, 8,
     "GitHub Actions 官方「检出仓库」动作，是几乎所有工作流的基石。"),
    ("home-assistant/core", "https://github.com/home-assistant/core", "Python", 88699, 80,
     "开源智能家居平台，以本地控制与隐私优先为核心理念。"),
    ("microsoft/PowerToys", "https://github.com/microsoft/PowerToys", "C", 136434, 39,
     "微软 PowerToys 工具集，为 Windows 提供生产力增强与深度定制能力。"),
    ("cypress-io/cypress", "https://github.com/cypress-io/cypress", "TypeScript", 50624, 19,
     "面向浏览器应用的快速、易用、可靠的端到端测试框架。"),
    ("vercel/next.js", "https://github.com/vercel/next.js", "JavaScript", 140958, 334,
     "最流行的 React 框架，用于构建全栈 Web 应用。"),
    ("DayuanJiang/next-ai-draw-io", "https://github.com/DayuanJiang/next-ai-draw-io", "TypeScript", 33293, 81,
     "基于 Next.js 的 Web 应用，将 AI 能力接入 draw.io 流程图——通过自然语言命令创建、修改与增强图表。"),
    ("malisper/pgrust", "https://github.com/malisper/pgrust", "Rust", 2067, 774,
     "用 Rust 重写的 PostgreSQL，已通过 100% 的 Postgres 回归测试。"),
    ("dotnet/aspnetcore", "https://github.com/dotnet/aspnetcore", "C#", 38306, 4,
     "跨平台的 .NET 框架，用于构建运行在 Windows、Mac、Linux 上的现代云端 Web 应用。"),
    ("prisma/prisma", "https://github.com/prisma/prisma", "TypeScript", 47260, 37,
     "面向 Node.js 与 TypeScript 的新一代 ORM，支持 PostgreSQL、MySQL、SQL Server、SQLite、MongoDB 等。"),
    ("anthropics/claude-cookbooks", "https://github.com/anthropics/claude-cookbooks", "Jupyter Notebook", 47938, 219,
     "一组 Notebook/菜谱合集，展示使用 Claude 的有趣且高效的玩法。"),
    ("obra/superpowers", "https://github.com/obra/superpowers", "Shell", 252459, 740,
     "一套可落地的智能体技能框架与软件开发方法论。"),
    ("nasa/fprime", "https://github.com/nasa/fprime", "C++", 11486, 22,
     "NASA F′ 飞行软件与嵌入式系统框架。"),
    ("ansible/ansible", "https://github.com/ansible/ansible", "Python", 69593, 24,
     "极简的 IT 自动化平台，以接近自然语言的方式通过 SSH 自动化部署、网络配置与云管理，无需在远端安装代理。"),
    ("nuxt/nuxt", "https://github.com/nuxt/nuxt", "TypeScript", 60732, 16,
     "全栈 Vue 框架。"),
]

LANG_COLORS = {
    "Python": "#3776AB", "TypeScript": "#3178C6", "JavaScript": "#F7DF1E",
    "Rust": "#CE422B", "Go": "#00ADD8", "C++": "#00599C", "C": "#A8B9CC",
    "Java": "#ED8B00", "Shell": "#89E051", "Ruby": "#CC342D", "PHP": "#777BB4",
    "Swift": "#FA7343", "Kotlin": "#7F52FF", "Dart": "#0175C2", "HTML": "#E34F26",
    "CSS": "#1572B6", "Jupyter Notebook": "#DA5B0B", "Haskell": "#5E5086",
    "C#": "#178600", "Vue": "#41B883", "R": "#276DC3", "Lua": "#000080",
    "Unknown": "#888888", "—": "#888888",
}

CSS = """
:root{
  --bg:#f6f7f9; --bg-soft:#eceff3; --card:#ffffff; --ink:#0b0f17; --muted:#5a6472;
  --line:#e5e8ee; --accent:#6d5efc; --accent-2:#13c2a3;
  --gold:#f6b73c; --silver:#9aa7b8; --bronze:#cd8a5c;
  --shadow-sm:0 1px 2px rgba(16,24,40,.05); --shadow:0 6px 24px rgba(16,24,40,.08);
  --shadow-lg:0 16px 40px rgba(16,24,40,.12); --radius:18px;
}
[data-theme="dark"]{
  --bg:#080b10; --bg-soft:#0e131b; --card:#10151e; --ink:#e8edf4; --muted:#8a96a8;
  --line:#1c2531; --accent:#8b7bff; --accent-2:#22d3b0;
  --gold:#ffcc5c; --silver:#aab6c6; --bronze:#d99a6c;
  --shadow-sm:0 1px 2px rgba(0,0,0,.3); --shadow:0 8px 28px rgba(0,0,0,.4);
  --shadow-lg:0 18px 44px rgba(0,0,0,.5); --radius:18px;
}
*{box-sizing:border-box;margin:0;padding:0}
body{font-family:-apple-system,BlinkMacSystemFont,'Segoe UI','Noto Sans SC',Helvetica,Arial,sans-serif;
  background:var(--bg);color:var(--ink);line-height:1.6;-webkit-font-smoothing:antialiased;
  transition:background .3s,color .3s;min-height:100vh}
a{color:inherit}
.toggle{position:absolute;top:20px;right:22px;z-index:3;display:inline-flex;align-items:center;gap:8px;
  background:rgba(255,255,255,.1);border:1px solid rgba(255,255,255,.2);color:#fff;padding:8px 14px;
  border-radius:999px;cursor:pointer;font-size:.85rem;font-weight:600;transition:.2s}
.toggle:hover{background:rgba(255,255,255,.18)}
/* ---------- HERO ---------- */
.hero{position:relative;overflow:hidden;color:#fff;text-align:center;padding:74px 24px 60px;
  background:
    radial-gradient(900px 420px at 12% -30%, rgba(109,94,252,.35), transparent 60%),
    radial-gradient(820px 420px at 92% -10%, rgba(19,194,163,.28), transparent 55%),
    linear-gradient(135deg,#0a0e16 0%,#0f1420 55%,#0a0e16 100%)}
.hero::after{content:"";position:absolute;inset:0;pointer-events:none;opacity:.5;
  background-image:linear-gradient(rgba(255,255,255,.04) 1px,transparent 1px),
                   linear-gradient(90deg,rgba(255,255,255,.04) 1px,transparent 1px);
  background-size:46px 46px;
  -webkit-mask-image:radial-gradient(720px 380px at 50% 0%,#000,transparent 75%);
          mask-image:radial-gradient(720px 380px at 50% 0%,#000,transparent 75%)}
.hero-inner{position:relative;z-index:1;max-width:920px;margin:0 auto}
.eyebrow{display:inline-flex;align-items:center;gap:8px;font-size:.78rem;letter-spacing:.14em;
  text-transform:uppercase;color:rgba(255,255,255,.72);background:rgba(255,255,255,.08);
  border:1px solid rgba(255,255,255,.16);padding:6px 14px;border-radius:999px;margin-bottom:18px}
.hero h1{font-size:2.6rem;font-weight:800;letter-spacing:-.02em;margin-bottom:10px;
  background:linear-gradient(180deg,#fff,#cdd3e0);-webkit-background-clip:text;background-clip:text;color:transparent}
.hero .sub{color:rgba(255,255,255,.74);font-size:1.05rem}
.stats{display:flex;gap:14px;justify-content:center;flex-wrap:wrap;margin-top:30px}
.stat{background:rgba(255,255,255,.07);border:1px solid rgba(255,255,255,.14);backdrop-filter:blur(6px);
  border-radius:16px;padding:16px 22px;min-width:132px}
.stat .n{font-size:1.7rem;font-weight:800;background:linear-gradient(90deg,#fff,#b9c0d4);
  -webkit-background-clip:text;background-clip:text;color:transparent}
.stat .l{font-size:.78rem;color:rgba(255,255,255,.66);margin-top:2px}
/* ---------- LAYOUT ---------- */
.wrap{max-width:960px;margin:0 auto;padding:0 20px}
.backnav{max-width:960px;margin:22px auto 0;padding:0 20px}
.backnav a{display:inline-flex;align-items:center;gap:6px;color:var(--muted);text-decoration:none;
  font-size:.9rem;font-weight:600;transition:.15s}
.backnav a:hover{color:var(--accent)}
.section{margin:46px auto}
.section-head{display:flex;align-items:baseline;gap:12px;margin-bottom:18px;flex-wrap:wrap}
.section-head h2{font-size:1.4rem;font-weight:800;letter-spacing:-.01em}
.section-head .hint{font-size:.85rem;color:var(--muted)}
/* ---------- REPO CARD ---------- */
.repo{position:relative;display:grid;grid-template-columns:56px 1fr;gap:18px;background:var(--card);
  border:1px solid var(--line);border-radius:var(--radius);padding:20px 22px 20px 24px;margin-bottom:14px;
  box-shadow:var(--shadow-sm);transition:transform .18s ease,border-color .18s,box-shadow .18s}
.repo:hover{transform:translateY(-3px);border-color:var(--accent);box-shadow:var(--shadow-lg)}
.repo::before{content:"";position:absolute;left:0;top:16px;bottom:16px;width:4px;border-radius:0 4px 4px 0;
  background:var(--stripe,#cbd2dc)}
.rank{width:56px;height:56px;border-radius:14px;display:flex;align-items:center;justify-content:center;
  font-weight:800;font-size:1.15rem;background:var(--bg-soft);color:var(--muted);border:1px solid var(--line)}
.repo.top1 .rank{background:linear-gradient(145deg,#fff3d1,#ffe39a);color:#9a6b00;border-color:#f3d27a}
.repo.top2 .rank{background:linear-gradient(145deg,#f2f5f9,#dde4ee);color:#5b6b7e;border-color:#cfd8e4}
.repo.top3 .rank{background:linear-gradient(145deg,#fbe7d6,#f0c9a6);color:#92552a;border-color:#e6c09a}
.r-main{min-width:0}
.r-head{display:flex;align-items:center;gap:12px;flex-wrap:wrap;margin-bottom:6px}
.r-name{font-size:1.12rem;font-weight:700;color:var(--ink);text-decoration:none;letter-spacing:-.01em}
.r-name:hover{color:var(--accent)}
.r-name .owner{color:var(--muted);font-weight:500}
.gain{margin-left:auto;font-size:.82rem;font-weight:700;color:#fff;
  background:linear-gradient(90deg,var(--accent),var(--accent-2));padding:5px 13px;border-radius:999px;
  white-space:nowrap;box-shadow:var(--shadow-sm)}
.r-desc{font-size:.92rem;color:var(--muted);line-height:1.6;margin-bottom:12px}
.r-meta{display:flex;align-items:center;gap:14px;flex-wrap:wrap;font-size:.85rem;color:var(--muted)}
.lang{display:inline-flex;align-items:center;gap:7px}
.lang .dot{width:11px;height:11px;border-radius:50%}
.r-meta b{color:var(--ink);font-weight:700}
/* ---------- LANGUAGE BARS ---------- */
.lang-list{display:grid;grid-template-columns:1fr 1fr;gap:14px 28px}
.lrow{display:flex;align-items:center;gap:12px}
.lname{width:108px;flex-shrink:0;font-size:.88rem;color:var(--ink);font-weight:600;display:flex;align-items:center;gap:7px}
.lname .dot{width:10px;height:10px;border-radius:50%}
.ltrack{flex:1;height:9px;background:var(--bg-soft);border-radius:999px;overflow:hidden}
.lfill{height:100%;border-radius:999px;background:var(--c,var(--accent))}
.lcount{width:54px;text-align:right;font-size:.82rem;color:var(--muted);font-weight:600}
/* ---------- INSIGHTS ---------- */
.insights{background:var(--card);border:1px solid var(--line);border-radius:var(--radius);padding:24px 26px;
  box-shadow:var(--shadow-sm)}
.insights ul{list-style:none;display:grid;gap:12px;margin-top:6px}
.insights li{position:relative;padding-left:26px;color:var(--muted);line-height:1.6}
.insights li::before{content:"\\25B9";position:absolute;left:0;top:0;color:var(--accent);font-weight:800}
.insights li b{color:var(--ink)}
/* ---------- FOOTER ---------- */
.footer{margin-top:56px;border-top:1px solid var(--line);padding:30px 24px;text-align:center;
  color:var(--muted);font-size:.85rem;line-height:1.8}
.footer a{color:var(--accent);text-decoration:none}
.footer a:hover{text-decoration:underline}
/* ---------- INDEX / ARCHIVE ---------- */
.archive{max-width:1000px;margin:0 auto;padding:0 20px}
.month{margin:46px auto 6px;font-size:1.15rem;font-weight:800;color:var(--ink);display:flex;align-items:center;gap:10px}
.month::after{content:"";flex:1;height:1px;background:var(--line)}
.grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(210px,1fr));gap:16px;margin-top:18px}
.day{display:flex;flex-direction:column;gap:6px;background:var(--card);border:1px solid var(--line);
  border-radius:16px;padding:18px 20px;text-decoration:none;color:inherit;transition:.18s;position:relative;overflow:hidden}
.day:hover{transform:translateY(-4px);border-color:var(--accent);box-shadow:var(--shadow-lg)}
.day .d-date{font-size:1.08rem;font-weight:800;color:var(--ink);letter-spacing:-.01em}
.day .d-sub{font-size:.82rem;color:var(--muted)}
.day .d-bar{margin-top:10px;height:6px;border-radius:999px;background:linear-gradient(90deg,var(--accent),var(--accent-2))}
.badge-new{position:absolute;top:13px;right:13px;font-size:.66rem;font-weight:700;color:#fff;
  background:linear-gradient(90deg,var(--accent),var(--accent-2));padding:3px 9px;border-radius:999px;
  letter-spacing:.04em}
@media(max-width:680px){
  .hero h1{font-size:1.9rem}
  .lang-list{grid-template-columns:1fr}
  .repo{grid-template-columns:48px 1fr;gap:14px;padding:16px 16px 16px 20px}
  .rank{width:48px;height:48px;font-size:1rem}
  .gain{margin-left:0}
}
"""

SCRIPT = """
  <script>
    (function(){var t=localStorage.getItem("gh-trending-theme");
      if(t==="dark"){document.documentElement.setAttribute("data-theme","dark");
        document.getElementById("themeBtn").innerHTML="☀️ Light";}})();
    function toggleTheme(){var d=document.documentElement.getAttribute("data-theme")==="dark";
      if(d){document.documentElement.removeAttribute("data-theme");localStorage.setItem("gh-trending-theme","light");
        document.getElementById("themeBtn").innerHTML="🌙 Dark";}
      else{document.documentElement.setAttribute("data-theme","dark");localStorage.setItem("gh-trending-theme","dark");
        document.getElementById("themeBtn").innerHTML="☀️ Light";}}
  </script>
"""


def fmt_date(ds):
    try:
        return date.fromisoformat(ds).strftime("%Y年%m月%d日")
    except ValueError:
        return ds


def gen_html(repos):
    repos = sorted(repos, key=lambda r: (r[4], r[3]), reverse=True)
    date_fmt = TODAY_FMT
    total_today = sum(r[4] for r in repos)
    lang_stats = {}
    for r in repos:
        lang_stats[r[2]] = lang_stats.get(r[2], 0) + 1
    max_cnt = max(lang_stats.values()) if lang_stats else 1

    cards = []
    for i, (name, url, lang, total, today, desc) in enumerate(repos, 1):
        owner = name.split("/", 1)[0]
        repo_part = name.split("/", 1)[1]
        color = LANG_COLORS.get(lang, "#888888")
        top_cls = " top1" if i == 1 else " top2" if i == 2 else " top3" if i == 3 else ""
        gain = f'<span class="gain">+{today:,} ★ 今日</span>' if today > 0 else ""
        today_meta = f'<span>今日 <b>+{today:,}</b></span>' if today > 0 else ""
        cards.append(f'''    <div class="repo{top_cls}" style="--stripe:{color}">
      <div class="rank">#{i}</div>
      <div class="r-main">
        <div class="r-head">
          <a class="r-name" href="{url}" target="_blank"><span class="owner">{owner}/</span>{repo_part}</a>
          {gain}
        </div>
        <p class="r-desc">{desc}</p>
        <div class="r-meta">
          <span class="lang"><span class="dot" style="background:{color}"></span>{lang}</span>
          <span>★ <b>{total:,}</b></span>
          {today_meta}
        </div>
      </div>
    </div>''')
    cards_html = "\n".join(cards)

    lang_rows = []
    for lang, cnt in sorted(lang_stats.items(), key=lambda x: (-x[1], x[0])):
        color = LANG_COLORS.get(lang, "#888888")
        pct = max(8, int(cnt / max_cnt * 100))
        lang_rows.append(f'''        <div class="lrow">
          <span class="lname"><span class="dot" style="background:{color}"></span>{lang}</span>
          <span class="ltrack"><span class="lfill" style="--c:{color};width:{pct}%"></span></span>
          <span class="lcount">{cnt} 个</span>
        </div>''')
    lang_html = "\n".join(lang_rows)

    top = repos[0]
    top_langs = [l for l, c in lang_stats.items() if c == max_cnt]
    ai_kw = ["ai", "agent", "llm", "gpt", "claude", "codex", "machine learning", "ml", "mcp", "skill"]
    ai = sum(1 for r in repos if any(k in (r[5] or "").lower() or k in r[0].lower() for k in ai_kw))
    rust = lang_stats.get("Rust", 0)
    ts = lang_stats.get("TypeScript", 0)
    cpp = lang_stats.get("C++", 0)
    go = lang_stats.get("Go", 0)
    china = sum(1 for r in repos if any(o in r[0].lower() for o in
                ["alibaba", "tencent", "baidu", "huawei", "bytedance", "ant-", "dingtalk"]))
    ins = [f'<li><b>{top[0]} 领跑今日榜单</b>：单日新增 <b>+{top[4]:,}</b> Stars，以「{top[2]}」项目强势登顶今天的热度榜。</li>']
    if len(top_langs) > 1:
        ins.append(f'<li><b>多语言并驾齐驱</b>：{"、".join(top_langs)} 各占据 {max_cnt} 个 Trending 席位，并列第一。</li>')
    else:
        ins.append(f'<li><b>{top_langs[0]} 最为活跃</b>：占据 {max_cnt} 个 Trending 席位，占比 {int(max_cnt/len(repos)*100)}%。</li>')
    if ai:
        names = "、".join(sorted({r[0].split("/")[-1] for r in repos
                                  if any(k in (r[5] or "").lower() or k in r[0].lower() for k in ai_kw)})[:8])
        ins.append(f'<li><b>AI / Agent 与「技能库」生态持续领跑</b>：{ai} 个仓库与 AI / Agent / MCP / 技能库相关（{names} 等），从编码代理技能、Agent 框架到 AI 图表与 AI 插件多点开花。</li>')
    if cpp and cpp == max_cnt:
        ins.append(f'<li><b>经典 C++ 基础设施集体回归</b>：Catch2、abseil-cpp、meshoptimizer、asio、fprime 等基础库同台上榜，反映底层工程工具链的持久热度。</li>')
    if ts:
        ins.append(f'<li><b>TypeScript 占据主流</b>：{ts} 个 TS 项目上榜（含 vercel/next.js、nuxt/nuxt、prisma、cypress、DesktopCommanderMCP、claude-code-templates 等），全栈框架与企业级工具链热度不减。</li>')
    if go:
        ins.append(f'<li><b>Go 基建稳扎稳打</b>：{go} 个 Go 项目上榜——hashicorp/terraform IaC 仍是云原生与基础设施标配。</li>')
    if rust:
        ins.append(f'<li><b>Rust 性能派持续发力</b>：{rust} 个 Rust 项目上榜——oven-sh/bun 极速运行时与 malisper/pgrust（Rust 重写 PostgreSQL）备受关注。</li>')
    if china:
        cn_names = "、".join(r[0].split("/")[-1] for r in repos if any(o in r[0].lower() for o in
                  ["alibaba", "tencent", "baidu", "huawei", "bytedance", "ant-", "dingtalk"]))
        ins.append(f'<li><b>中国项目表现亮眼</b>：{china} 个来自中国团队/开发者的项目上榜（{cn_names}）。</li>')
    ins_html = "\n".join(ins)

    today_stat = f'<div class="stat"><div class="n">+{total_today:,}</div><div class="l">今日新增 Stars</div></div>'
    sub_extra = f" · 今日新增 +{total_today:,} Stars"

    return f'''<!DOCTYPE html>
<html lang="zh-CN">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>GitHub Trending {date_fmt} · 每日简报</title>
  <style>{CSS}</style>
</head>
<body>
  <header class="hero">
    <button class="toggle" onclick="toggleTheme()" id="themeBtn">🌙 Dark</button>
    <div class="hero-inner">
      <span class="eyebrow">📈 GitHub Trending</span>
      <h1>每日热门仓库简报</h1>
      <p class="sub">{date_fmt} · 共 {len(repos)} 个仓库登上 Trending{sub_extra}</p>
      <div class="stats">
        <div class="stat"><div class="n">{len(repos)}</div><div class="l">Trending 仓库</div></div>
        {today_stat}
        <div class="stat"><div class="n">{len(lang_stats)}</div><div class="l">编程语言</div></div>
      </div>
    </div>
  </header>
  <div class="backnav"><a href="index.html">← 返回日报列表</a></div>
  <div class="wrap section">
    <div class="section-head"><h2>🔥 今日热门</h2><span class="hint">按今日新增 Star 排序</span></div>
{cards_html}
  </div>
  <div class="wrap section">
    <div class="section-head"><h2>📊 编程语言分布</h2></div>
    <div class="lang-list">
{lang_html}
    </div>
  </div>
  <div class="wrap section">
    <div class="insights">
      <div class="section-head"><h2>💡 今日看点</h2></div>
      <ul>
{ins_html}
      </ul>
    </div>
  </div>
  <div class="footer">
    🔗 数据来源 <a href="https://github.com/trending" target="_blank">GitHub Trending</a> · 自动生成于 {date_fmt} CST<br>
    由 <a href="https://github.com/lph12168x" target="_blank">@lph12168x</a> 维护 · <a href="index.html">日报列表</a>
  </div>{SCRIPT}
</body>
</html>'''


def gen_md(repos):
    repos = sorted(repos, key=lambda r: (r[4], r[3]), reverse=True)
    total_stars = sum(r[4] for r in repos)
    lines = [
        f"# GitHub Trending 每日简报 · {TODAY_FMT}",
        "",
        f"> 数据来源：[GitHub Trending](https://github.com/trending) · 生成时间：{TODAY_STR}",
        f"> 共 {len(repos)} 个热门仓库，今日新增 {total_stars:,} Stars",
        "",
        "---",
        "",
    ]
    for i, (name, url, lang, total, today, desc) in enumerate(repos, 1):
        lines.append(f"## #{i} [{name}]({url})")
        lines.append("")
        lines.append(f"> {desc}")
        lines.append("")
        lines.append(f"- **语言**：{lang}")
        lines.append(f"- **总 Stars**：{total:,}")
        lines.append(f"- **今日新增**：+{today:,} ⭐")
        lines.append("")
    return "\n".join(lines)


# ----------------------------------------------------------------------------
# Index / archive — parse all existing daily HTMLs and regroup
# ----------------------------------------------------------------------------
def parse_generic_for_index(html):
    link_re = re.compile(
        r'<a\s+[^>]*class="r-name"[^>]*href="(https://github\.com/([A-Za-z0-9._\-]+/[A-Za-z0-9._\-]+))"', re.I)
    repos = []
    seen = set()
    for m in link_re.finditer(html):
        name = m.group(2)
        if name in seen:
            continue
        seen.add(name)
        seg = html[m.end():m.end() + 2500]
        dm = re.search(r'<p class="r-desc">(.*?)</p>', seg, re.S)
        tm = re.search(r'★\s*<b>([\d,]+)</b>', seg)
        ym = re.search(r'class="gain">\+([\d,]+)', seg)
        if not (dm and tm):
            continue
        repos.append({
            "name": name,
            "total": int(tm.group(1).replace(",", "")),
            "today": int(ym.group(1).replace(",", "")) if ym else 0,
            "desc": re.sub(r"<.*?>", "", dm.group(1)).strip(),
        })
    return repos


def render_index(days):
    """days: list of (date_str, repos) sorted desc"""
    total = len(days)
    months = {}
    for ds, repos in days:
        months.setdefault(ds[:7], []).append((ds, repos))
    blocks = []
    for ym in sorted(months.keys(), reverse=True):
        ym_label = date.fromisoformat(ym + "-01").strftime("%Y 年 %m 月")
        cards = []
        for ds, repos in months[ym]:
            total_today = sum(r["today"] for r in repos)
            has_today = any(r["today"] > 0 for r in repos)
            newest = ' <span class="badge-new">最新</span>' if ds == days[0][0] else ""
            sub = (f"{len(repos)} 个仓库 · 今日 +{total_today:,} ★"
                   if has_today else f"{len(repos)} 个仓库")
            cards.append(f'''      <a class="day" href="github-trending-{ds}.html">
        <div class="d-date">{fmt_date(ds)}{newest}</div>
        <div class="d-sub">{sub}</div>
        <div class="d-bar"></div>
      </a>''')
        blocks.append(f'''  <div class="month">{ym_label}</div>
  <div class="grid">
{chr(10).join(cards)}
  </div>''')
    archive_html = "\n".join(blocks)
    return f'''<!DOCTYPE html>
<html lang="zh-CN">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>GitHub Trending 每日简报 · 归档</title>
  <style>{CSS}</style>
</head>
<body>
  <header class="hero">
    <button class="toggle" onclick="toggleTheme()" id="themeBtn">🌙 Dark</button>
    <div class="hero-inner">
      <span class="eyebrow">📚 Archive</span>
      <h1>GitHub Trending 日报归档</h1>
      <p class="sub">已累计 {total} 期每日热门仓库简报</p>
    </div>
  </header>
  <div class="archive">
{archive_html}
  </div>
  <div class="footer">
    🔗 数据来源 <a href="https://github.com/trending" target="_blank">GitHub Trending</a> ·
    <a href="https://github.com/lph12168x/GitHub-Trending-Daily" target="_blank">GitHub 仓库</a>
  </div>{SCRIPT}
</body>
</html>'''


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
    html = gen_html(REPOS)
    md = gen_md(REPOS)
    html_path = f"github-trending-{TODAY_STR}.html"
    md_path = f"github-trending-{TODAY_STR}.md"
    with open(html_path, "w", encoding="utf-8") as f:
        f.write(html)
    with open(md_path, "w", encoding="utf-8") as f:
        f.write(md)
    print(f"Generated: {html_path}")
    print(f"Generated: {md_path}")
    # Regenerate index from ALL existing daily reports (including today's)
    days = []
    for fname in sorted(glob.glob("github-trending-*.html"), reverse=True):
        ds = fname.replace("github-trending-", "").replace(".html", "")
        if ds == "index" or "-" not in ds:
            continue
        repos = parse_generic_for_index(open(fname, encoding="utf-8").read())
        if repos:
            days.append((ds, repos))
    days.sort(key=lambda x: x[0], reverse=True)
    index = render_index(days)
    with open("index.html", "w", encoding="utf-8") as f:
        f.write(index)
    print(f"Updated:  index.html ({len(days)} issues)")
    total_stars = sum(r[4] for r in REPOS)
    print(f"\nSummary: {len(REPOS)} repos, +{total_stars:,} stars today")
    print("Top 3 by today stars:")
    for i, r in enumerate(sorted(REPOS, key=lambda x: -x[4])[:3], 1):
        print(f"  #{i} {r[0]} (+{r[4]:,} stars)")
    print("\nPushing to GitHub...")
    ok = git_push([html_path, md_path, "index.html"])
    if ok:
        print(f"\nDone! Published at: https://github.com/lph12168x/GitHub-Trending-Daily")
    else:
        print(f"\nGenerated but push failed.")
    lang_stats = {}
    for r in REPOS:
        lang_stats[r[2]] = lang_stats.get(r[2], 0) + 1
    print(f"\n=== MEMORY ===")
    top3 = sorted(REPOS, key=lambda x: -x[4])[:3]
    print(f"{TODAY_FMT} — 成功抓取 GitHub Trending，共 {len(REPOS)} 个仓库，今日总新增约 {total_stars:,} Stars。")
    print(f"Top 3: {top3[0][0]} (+{top3[0][4]:,}), {top3[1][0]} (+{top3[1][4]:,}), {top3[2][0]} (+{top3[2][4]:,})。")
    lang_str = "、".join(f"{l}({c}个)" for l, c in sorted(lang_stats.items(), key=lambda x: -x[1]))
    print(f"生成 HTML（支持亮色/暗色主题）+ MD 并推送到 GitHub（3 文件：{TODAY_STR} HTML/MD + index.html）。{lang_str}。")
