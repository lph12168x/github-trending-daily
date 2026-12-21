#!/usr/bin/env python3
"""Generate GitHub Trending report for 2026-07-29.

Data fetched from https://github.com/trending via WebFetch (direct egress to
github.com is blocked in the sandbox: SSL UNEXPECTED_EOF). Two independent
WebFetch calls returned an identical, consistent set of 12 repos (WebFetch
output hard-limit truncates the page). Reuses the polished light/dark HTML +
MD + index generation engine from gen_today_v26 by overriding its module
globals (TODAY, REPOS, insight categories) — avoids duplicating ~500 lines.
"""

import glob
from datetime import date

import gen_today_v26 as base
import nav_utils

TODAY_STR = "2026-07-29"
TODAY_FMT = "2026年07月29日"

# (name, url, lang, total_stars, today_stars, desc_zh)
REPOS = [
    ("bradautomates/claude-video", "https://github.com/bradautomates/claude-video", "Python", 11982, 989,
     "让 Claude 拥有「看视频」的能力：/watch 一键下载、抽帧、转录字幕，并把这一切交给 Claude 理解。"),
    ("moeru-ai/airi", "https://github.com/moeru-ai/airi", "TypeScript", 44701, 796,
     "自托管、完全属于你的 Grok Companion：装载灵魂的容器，赛博生命体，目标直指 Neuro-sama 的高度。支持实时语音聊天、玩 Minecraft 与 Factorio，覆盖 Web / macOS / Windows。"),
    ("opengeos/GeoLibre", "https://github.com/opengeos/GeoLibre", "TypeScript", 3319, 743,
     "轻量级云原生 GIS 平台，用于可视化、探索与分析地理空间数据，可运行在浏览器、桌面、移动端及 Jupyter Notebook 中。"),
    ("affaan-m/ECC", "https://github.com/affaan-m/ECC", "JavaScript", 234705, 692,
     "智能体运行框架（agent harness）性能优化系统：为 Claude Code、Codex、Opencode、Cursor 等提供技能、直觉、记忆、安全与研究优先的开发方式。"),
    ("yorukot/superfile", "https://github.com/yorukot/superfile", "Go", 21407, 660,
     "颜值颇高的现代化终端文件管理器。"),
    ("pascalorg/editor", "https://github.com/pascalorg/editor", "TypeScript", 18584, 415,
     "创建并分享 3D 建筑设计项目的开源编辑器。"),
    ("paperswithbacktest/awesome-systematic-trading", "https://github.com/paperswithbacktest/awesome-systematic-trading", "Python", 9493, 402,
     "系统化交易（量化交易）精选资源大全：库、包、策略、书籍、博客与教程一网打尽。"),
    ("virgiliojr94/book-to-skill", "https://github.com/virgiliojr94/book-to-skill", "Python", 11182, 366,
     "把任意技术书籍 PDF 变成 Claude Code 技能——边工作边学习、随时引用、即刻可用。"),
    ("jenkinsci/jenkins", "https://github.com/jenkinsci/jenkins", "Java", 26047, 180,
     "Jenkins 自动化服务器。"),
    ("huggingface/speech-to-speech", "https://github.com/huggingface/speech-to-speech", "Python", 7143, 177,
     "使用开源模型构建本地语音智能体（voice agents）。"),
    ("andrewyng/aisuite", "https://github.com/andrewyng/aisuite", "Python", 15654, 92,
     "吴恩达团队出品：面向多家生成式 AI 提供商的简单统一接口。"),
    ("microsoft/agent-governance-toolkit", "https://github.com/microsoft/agent-governance-toolkit", "Python", 5137, 17,
     "微软 AI Agent 治理工具包：策略执行、零信任身份、执行沙箱与可靠性工程，全面覆盖 OWASP Agentic Top 10。"),
]

# Today's data-driven insight categories (override v26's stale ones).
CATS = {
    "AI 视频理解": ["看视频", "抽帧"],
    "AI 虚拟伴侣": ["companion", "灵魂的容器", "waifu"],
    "云原生 GIS 平台": ["gis", "地理空间"],
    "智能体运行框架优化": ["agent harness", "智能体运行框架"],
    "Agent 治理与安全": ["治理工具包", "零信任", "owasp"],
    "书籍转 AI 技能": ["技术书籍 pdf", "book-to-skill"],
    "本地语音智能体": ["语音智能体", "speech-to-speech"],
    "统一 AI 接口": ["统一接口", "aisuite"],
    "量化交易资源": ["量化交易", "系统化交易", "systematic-trading"],
    "3D 建筑设计": ["3d 建筑", "建筑设计"],
    "终端效率工具": ["终端文件管理器", "文件管理器"],
    "经典基础设施回归": ["jenkins 自动化"],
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
        ins.append(f'<li><b>AI / Agent 生态持续领跑</b>：{len(ai)} 个仓库与 AI / Agent 相关（{names} 等），在视频理解、虚拟伴侣、智能体框架优化、Agent 治理、语音智能体、统一 AI 接口等方向多点开花。</li>')

    for label, kws in CATS.items():
        matched = [r for r in repos if any(k in (r[5] or "").lower() or k in r[0].lower() for k in kws)]
        if matched:
            names = "、".join(r[0].split("/")[-1] for r in matched)
            ins.append(f'<li><b>{label}</b>：{names} 上榜，成为今日看点。</li>')
    return ins


if __name__ == "__main__":
    # Override the v26 engine's module globals for today's run.
    base.TODAY = date(2026, 7, 29)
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
