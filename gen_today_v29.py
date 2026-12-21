#!/usr/bin/env python3
"""Generate GitHub Trending report for 2026-07-31.

Data fetched from https://github.com/trending via WebFetch (direct egress to
github.com is blocked in the sandbox: SSL UNEXPECTED_EOF). Two independent
WebFetch calls returned an identical, consistent set of 14 repos. Reuses the
polished light/dark HTML + MD + index generation engine from gen_today_v26 by
overriding its module globals (TODAY, REPOS, insight categories).
"""

import glob
from datetime import date

import gen_today_v26 as base
import nav_utils

TODAY_STR = "2026-07-31"
TODAY_FMT = "2026年07月31日"

# (name, url, lang, total_stars, today_stars, desc_zh)
REPOS = [
    ("different-ai/openwork", "https://github.com/different-ai/openwork", "TypeScript", 18623, 916,
     "Claude Cowork 的开源替代品（基于 opencode 驱动）。"),
    ("affaan-m/ECC", "https://github.com/affaan-m/ECC", "JavaScript", 236164, 810,
     "智能体运行框架（agent harness）性能优化系统：为 Claude Code、Codex、Opencode、Cursor 等提供技能、直觉、记忆、安全与研究优先的开发方式。"),
    ("paperswithbacktest/awesome-systematic-trading", "https://github.com/paperswithbacktest/awesome-systematic-trading", "Python", 10955, 628,
     "系统化交易（量化交易）精选资源大全：库、包、策略、书籍、博客与教程一网打尽。"),
    ("huggingface/speech-to-speech", "https://github.com/huggingface/speech-to-speech", "Python", 8632, 627,
     "使用开源模型在本地构建语音智能体（voice agents）。"),
    ("pascalorg/editor", "https://github.com/pascalorg/editor", "TypeScript", 20050, 617,
     "创建并分享 3D 建筑设计项目的开源编辑器。"),
    ("mvanhorn/last30days-skill", "https://github.com/mvanhorn/last30days-skill", "Python", 55472, 377,
     "AI 智能体研究技能：跨 Reddit、X、YouTube、HN、Polymarket 与全网调研任意话题，并综合生成有据可依的总结。"),
    ("agavra/tuicr", "https://github.com/agavra/tuicr", "Rust", 1810, 232,
     "支持 Vim 键位绑定的代码审查终端工具（TUI）。"),
    ("microsoft/AI-For-Beginners", "https://github.com/microsoft/AI-For-Beginners", "Jupyter Notebook", 53779, 115,
     "12 周 24 节课，人人都能学的 AI 入门课程。"),
    ("ChromeDevTools/chrome-devtools-mcp", "https://github.com/ChromeDevTools/chrome-devtools-mcp", "TypeScript", 48001, 73,
     "面向编码智能体（coding agents）的 Chrome DevTools 工具。"),
    ("microsoft/PowerToys", "https://github.com/microsoft/PowerToys", "C", 137069, 68,
     "微软 PowerToys：一组提升 Windows 生产力与个性化的实用小工具集合。"),
    ("jenkinsci/jenkins", "https://github.com/jenkinsci/jenkins", "Java", 26272, 53,
     "Jenkins 自动化服务器。"),
    ("ansible/ansible", "https://github.com/ansible/ansible", "Python", 69850, 20,
     "Ansible：极简的 IT 自动化平台，用接近自然语言的方式完成部署、网络配置与云管理。"),
    ("WhiskeySockets/Baileys", "https://github.com/WhiskeySockets/Baileys", "JavaScript", 10416, 12,
     "基于 Socket 的 TS/JavaScript 版 WhatsApp Web API。"),
    ("dotnet/aspnetcore", "https://github.com/dotnet/aspnetcore", "C#", 38277, 5,
     "ASP.NET Core：跨平台的 .NET Web 应用框架，可在 Windows、macOS、Linux 上构建现代云端应用。"),
]

# Today's data-driven insight categories (override stale ones).
CATS = {
    "Claude Cowork 开源替代 / 协作办公": ["cowork", "openwork"],
    "智能体运行框架": ["agent harness", "智能体运行框架", "harness"],
    "量化交易资源": ["量化交易", "系统化交易", "systematic-trading"],
    "AI 语音智能体": ["语音智能体", "voice agents", "speech-to-speech"],
    "3D 建筑设计": ["3d 建筑", "建筑设计"],
    "AI 研究技能": ["研究技能", "调研任意话题", "researches any topic"],
    "代码审查 TUI": ["代码审查", "code review", "tui"],
    "面向编码智能体的浏览器工具": ["coding agents", "chrome devtools", "mcp"],
    "WhatsApp 客户端 API": ["whatsapp"],
    "微软系开源项目": ["microsoft", "ai-for-beginners", "powertoys"],
    "经典基础设施回归": ["ansible", "jenkins 自动化", ".net web 应用", "asp.net"],
}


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

    ai = sorted([r for r in repos if base._ai_match(r)], key=lambda r: (r[4], r[3]), reverse=True)
    if len(ai) >= 2:
        names = "、".join(r[0].split("/")[-1] for r in ai[:10])
        ins.append(f'<li><b>AI / Agent 生态持续领跑</b>：{len(ai)} 个仓库与 AI / Agent 相关（{names} 等），在语音智能体、协作办公、研究技能、智能体框架、编码工具等方向多点开花。</li>')

    for label, kws in CATS.items():
        matched = [r for r in repos if any(k in (r[5] or "").lower() or k in r[0].lower() for k in kws)]
        if matched:
            names = "、".join(r[0].split("/")[-1] for r in matched)
            ins.append(f'<li><b>{label}</b>：{names} 上榜，成为今日看点。</li>')
    return ins


if __name__ == "__main__":
    # Override the v26 engine's module globals for today's run.
    base.TODAY = date(2026, 7, 31)
    base.TODAY_STR = TODAY_STR
    base.TODAY_FMT = TODAY_FMT
    base.REPOS = REPOS
    base.build_insights = build_insights  # gen_html looks this up in base's namespace

    print(f"Generating GitHub Trending report for {TODAY_FMT}...")
    html = base.gen_html(REPOS)
    md = base.gen_md(REPOS)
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
        repos = base.parse_generic_for_index(open(fname, encoding="utf-8").read())
        if repos:
            days.append((ds, repos))
    days.sort(key=lambda x: x[0], reverse=True)
    index = base.render_index(days)
    with open("index.html", "w", encoding="utf-8") as f:
        f.write(index)
    print(f"Updated:  index.html ({len(days)} issues)")

    nav_utils.inject_nav()

    total_stars = sum(r[4] for r in REPOS)
    print(f"\nSummary: {len(REPOS)} repos, +{total_stars:,} stars today")
    print("Top 3 by today stars:")
    for i, r in enumerate(sorted(REPOS, key=lambda x: -x[4])[:3], 1):
        print(f"  #{i} {r[0]} (+{r[4]:,} stars)")

    print("\nPushing to GitHub...")
    base.git_push([html_path, md_path, "index.html"])
    print("\nDone! Published at: https://github.com/lph12168x/GitHub-Trending-Daily")
