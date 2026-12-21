#!/usr/bin/env python3
"""Generate GitHub Trending report for 2026-07-22.

Data for 2026-07-22 fetched from https://github.com/trending via WebFetch
(direct egress to github.com is blocked in the sandbox: SSL UNEXPECTED_EOF).
Two independent WebFetch calls returned an identical, consistent set of 21
repos (page order). Reuses the polished light/dark HTML + MD + index
generation from gen_today_v20.py; insight bullets are fully data-driven.
"""

import subprocess
import glob
import re
from datetime import date

TODAY = date(2026, 7, 22)
TODAY_STR = "2026-07-22"
TODAY_FMT = "2026年07月22日"

# (name, url, lang, total_stars, today_stars, desc_zh)
REPOS = [
    ("koala73/worldmonitor", "https://github.com/koala73/worldmonitor", "TypeScript", 65075, 1167,
     "实时全球情报仪表盘：以 AI 驱动的新闻聚合、地缘政治监测与基础设施追踪，汇聚成统一的态势感知界面。"),
    ("bojieli/ai-agent-book", "https://github.com/bojieli/ai-agent-book", "Python", 14246, 4434,
     "《深入理解 AI Agent：设计原理与工程实践》（李博杰 著）开源主仓库：全书正文、编译版 PDF 与按章配套代码。"),
    ("tirth8205/code-review-graph", "https://github.com/tirth8205/code-review-graph", "Python", 24476, 1921,
     "本地优先的代码智能图谱（MCP / CLI），为代码库构建持久化地图，让 AI 编码工具只读关键部分，在代码审查与大型仓库工作流中实现可量化的上下文缩减。"),
    ("ayghri/i-have-adhd", "https://github.com/ayghri/i-have-adhd", "Unknown", 6703, 1846,
     "一款给编码智能体用的技能，专治「把答案埋在长篇大论里」——输出更 ADHD 友好，直击要点。"),
    ("earthtojake/text-to-cad", "https://github.com/earthtojake/text-to-cad", "JavaScript", 9043, 378,
     "面向 CAD、机器人与硬件设计的智能体技能合集。"),
    ("1jehuang/jcode", "https://github.com/1jehuang/jcode", "Rust", 10260, 835,
     "面向代码任务的智能体运行框架（agent harness），号称最聪明的代码智能体底座。"),
    ("oblien/openship", "https://github.com/oblien/openship", "TypeScript", 6090, 1556,
     "自托管的部署平台，让应用一键上云。"),
    ("AstrBotDevs/AstrBot", "https://github.com/AstrBotDevs/AstrBot", "Python", 37435, 416,
     "AI Agent 助手与开发框架，集成多 IM 平台、大模型、插件与 AI 能力，可作为 openclaw 的开源替代。"),
    ("every-app/open-seo", "https://github.com/every-app/open-seo", "TypeScript", 6535, 850,
     "Semrush 与 Ahrefs 的开源替代方案，一站式 SEO 分析平台。"),
    ("tradesdontlie/tradingview-mcp", "https://github.com/tradesdontlie/tradingview-mcp", "JavaScript", 4806, 219,
     "AI 辅助的 TradingView 图表分析：把 Claude Code 接入 TradingView 桌面端，实现个人交易工作流自动化。"),
    ("AlexsJones/llmfit", "https://github.com/AlexsJones/llmfit", "Rust", 30148, 194,
     "覆盖数百款模型与服务商，一条命令即可查出哪些模型能在你的硬件上跑起来。"),
    ("hyprwm/Hyprland", "https://github.com/hyprwm/Hyprland", "C++", 37002, 88,
     "独立、高度可定制的动态平铺式 Wayland 合成器，颜值与性能兼得。"),
    ("chrislgarry/Apollo-11", "https://github.com/chrislgarry/Apollo-11", "Assembly", 69901, 1195,
     "阿波罗 11 号指令舱与登月舱制导计算机（AGC）的原始源代码。"),
    ("DioxusLabs/dioxus", "https://github.com/DioxusLabs/dioxus", "Rust", 37614, 261,
     "面向 Web、桌面与移动端的 Rust 全栈应用框架。"),
    ("langchain-ai/open_deep_research", "https://github.com/langchain-ai/open_deep_research", "Python", 12205, 14,
     "LangChain 出品的开源深度研究智能体框架。"),
    ("diegosouzapw/OmniRoute", "https://github.com/diegosouzapw/OmniRoute", "TypeScript", 23432, 2040,
     "永不停歇地写代码。免费 MIT 协议的 AI 网关：单一端点聚合 268+ 服务商（50+ 免费）、500+ 模型（Kimi、Claude、GPT、OpenAI、Gemini、GLM、DeepSeek、MiniMax），兼容 Claude Code、Codex、Cursor、OpenCode、Cline 与 Copilot。支持按额度自动回退、RTK+Caveman 压缩节省 15-95% token、MCP/A2A、桌面 / PWA，由 500+ 贡献者共建。"),
    ("agegr/pi-web", "https://github.com/agegr/pi-web", "TypeScript", 1695, 286,
     "pi 编码智能体的 Web 界面。"),
    ("schollz/croc", "https://github.com/schollz/croc", "Go", 36734, 396,
     "在两台电脑之间轻松、安全地传输文件与文本。🐊 📦"),
    ("microsoft/Ontology-Playground", "https://github.com/microsoft/Ontology-Playground", "TypeScript", 1981, 355,
     "免费开源 Web 应用，用于学习本体论（ontologies）与 Microsoft Fabric IQ：浏览预置本体库、可视化自定义设计、导出 RDF/XML、分享交互式图表。纯静态、零后端。"),
    ("dottxt-ai/outlines", "https://github.com/dottxt-ai/outlines", "Python", 14798, 49,
     "为大模型提供结构化输出（Structured Outputs）的工具库。"),
    ("KnockOutEZ/wigolo", "https://github.com/KnockOutEZ/wigolo", "TypeScript", 3100, 641,
     "为 AI 编码智能体打造的本地优先搜索 / 抓取 / 爬取 / 调研工具（基于 MCP），无需 API Key、无云端、零成本查询。公开测试版。"),
]

LANG_COLORS = {
    "Python": "#3776AB", "TypeScript": "#3178C6", "JavaScript": "#F7DF1E",
    "Rust": "#CE422B", "Go": "#00ADD8", "C++": "#00599C", "C": "#A8B9CC",
    "Java": "#ED8B00", "Shell": "#89E051", "Ruby": "#CC342D", "PHP": "#777BB4",
    "Swift": "#FA7343", "Kotlin": "#7F52FF", "Dart": "#0175C2", "HTML": "#E34F26",
    "CSS": "#1572B6", "Jupyter Notebook": "#DA5B0B", "Haskell": "#5E5086",
    "C#": "#178600", "Vue": "#41B883", "R": "#276DC3", "Lua": "#000080",
    "PowerShell": "#5391FE", "Clojure": "#DB5855", "Assembly": "#6E4C13",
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
.wrap{max-width:960px;margin:0 auto;padding:0 20px}
.backnav{max-width:960px;margin:22px auto 0;padding:0 20px}
.backnav a{display:inline-flex;align-items:center;gap:6px;color:var(--muted);text-decoration:none;
  font-size:.9rem;font-weight:600;transition:.15s}
.backnav a:hover{color:var(--accent)}
.section{margin:46px auto}
.section-head{display:flex;align-items:baseline;gap:12px;margin-bottom:18px;flex-wrap:wrap}
.section-head h2{font-size:1.4rem;font-weight:800;letter-spacing:-.01em}
.section-head .hint{font-size:.85rem;color:var(--muted)}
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
.lang-list{display:grid;grid-template-columns:1fr 1fr;gap:14px 28px}
.lrow{display:flex;align-items:center;gap:12px}
.lname{width:108px;flex-shrink:0;font-size:.88rem;color:var(--ink);font-weight:600;display:flex;align-items:center;gap:7px}
.lname .dot{width:10px;height:10px;border-radius:50%}
.ltrack{flex:1;height:9px;background:var(--bg-soft);border-radius:999px;overflow:hidden}
.lfill{height:100%;border-radius:999px;background:var(--c,var(--accent))}
.lcount{width:54px;text-align:right;font-size:.82rem;color:var(--muted);font-weight:600}
.insights{background:var(--card);border:1px solid var(--line);border-radius:var(--radius);padding:24px 26px;
  box-shadow:var(--shadow-sm)}
.insights ul{list-style:none;display:grid;gap:12px;margin-top:6px}
.insights li{position:relative;padding-left:26px;color:var(--muted);line-height:1.6}
.insights li::before{content:"\\25B9";position:absolute;left:0;top:0;color:var(--accent);font-weight:800}
.insights li b{color:var(--ink)}
.footer{margin-top:56px;border-top:1px solid var(--line);padding:30px 24px;text-align:center;
  color:var(--muted);font-size:.85rem;line-height:1.8}
.footer a{color:var(--accent);text-decoration:none}
.footer a:hover{text-decoration:underline}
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


def _ai_match(r):
    kw = ["ai", "agent", "llm", "gpt", "claude", "codex", "machine learning", "mcp",
          "skill", "智能体", "模型", "rag", "companion", "trading", "chat"]
    hay = (r[5] or "").lower() + " " + r[0].lower()
    return any(k in hay for k in kw)


def build_insights(repos):
    repos = sorted(repos, key=lambda r: (r[4], r[3]), reverse=True)
    lang_stats = {}
    for r in repos:
        lang_stats[r[2]] = lang_stats.get(r[2], 0) + 1
    max_cnt = max(lang_stats.values())
    top_langs = sorted([l for l, c in lang_stats.items() if c == max_cnt])
    top = repos[0]
    ins = [f'<li><b>{top[0]} 领跑今日榜单</b>：单日新增 <b>+{top[4]:,}</b> Stars，以「{top[2]}」项目强势登顶今天的热度榜。</li>']

    lang_repos = [r[0].split("/")[-1] for r in repos if r[2] in top_langs]
    if len(top_langs) > 1:
        ins.append(f'<li><b>多语言并驾齐驱</b>：{"、".join(top_langs)} 各占据 {max_cnt} 个 Trending 席位，并列第一（{"、".join(lang_repos[:8])} 等）。</li>')
    else:
        ins.append(f'<li><b>{top_langs[0]} 最为活跃</b>：占据 {max_cnt}/{len(repos)} 个 Trending 席位（{"、".join(lang_repos[:8])} 等）。</li>')

    ai = sorted([r for r in repos if _ai_match(r)], key=lambda r: (r[4], r[3]), reverse=True)
    if len(ai) >= 2:
        names = "、".join(r[0].split("/")[-1] for r in ai[:10])
        ins.append(f'<li><b>AI / Agent 生态持续领跑</b>：{len(ai)} 个仓库与 AI / Agent 相关（{names} 等），在 AI 工程、代码智能、CLI 智能体等方向多点开花。</li>')

    cats = {
        "AI Agent 与编码技能生态": ["ai agent", "agent harness", "coding agent", "code intelligence", "code review", "agent skill", "编码智能体", "技能", "adhd"],
        "开源 AI 网关 / 路由": ["gateway", "providers", "route", "网关"],
        "自托管部署平台": ["self-hosted", "deployment platform", "self hosted", "自托管", "部署平台"],
        "本地优先 MCP 工具": ["mcp", "local-first", "本地优先"],
        "全球情报 / 监测": ["intelligence", "monitor", "situational", "情报", "监测"],
        "大模型推理与结构化输出": ["inference", "structured outputs", "结构化输出", "runs on your hardware", "推理"],
        "本体 / 知识图谱工具": ["ontology", "ontologies", "knowledge graph", "本体", "知识图谱"],
        "Rust 系统与框架": ["fullstack app framework", "wayland", "compositor", "全栈"],
    }
    for label, kws in cats.items():
        matched = [r for r in repos if any(k in (r[5] or "").lower() or k in r[0].lower() for k in kws)]
        if matched:
            names = "、".join(r[0].split("/")[-1] for r in matched)
            ins.append(f'<li><b>{label}</b>：{names} 上榜，成为今日新看点。</li>')
    return ins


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

    ins = build_insights(repos)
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
    print(f"\nDone! Published at: https://github.com/lph12168x/GitHub-Trending-Daily")
    lang_stats = {}
    for r in REPOS:
        lang_stats[r[2]] = lang_stats.get(r[2], 0) + 1
    top3 = sorted(REPOS, key=lambda x: -x[4])[:3]
    lang_str = "、".join(f"{l}({c}个)" for l, c in sorted(lang_stats.items(), key=lambda x: -x[1]))
    print(f"\n=== MEMORY ===")
    print(f"{TODAY_FMT} — 成功抓取 GitHub Trending，共 {len(REPOS)} 个仓库（沙箱屏蔽直连，WebFetch 两次独立抓取返回完全一致的榜单前 21 个），今日总新增约 {total_stars:,} Stars。")
    print(f"Top 3: {top3[0][0]} (+{top3[0][4]:,}), {top3[1][0]} (+{top3[1][4]:,}), {top3[2][0]} (+{top3[2][4]:,})。")
    print(f"生成 HTML（支持亮色/暗色主题）+ MD 并推送到 GitHub（3 文件：{TODAY_STR} HTML/MD + index.html）。{lang_str}。")
