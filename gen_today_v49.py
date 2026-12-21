#!/usr/bin/env python3
"""Generate GitHub Trending report for 2026-08-31.

Direct egress to github.com is blocked in the sandbox, so Trending data is
fetched via WebFetch (two independent passes returned identical lists of 19
repositories in the same order and with the same per-day star counts,
confirming completeness). Reuses the polished light/dark HTML + MD + index
generation engine from gen_today_v26 by overriding its module globals.
"""

import re
from datetime import date

import gen_today_v26 as base
import nav_utils

TODAY_STR = "2026-08-31"
TODAY_FMT = "2026年08月31日"

# (name, url, lang, total_stars, today_stars, desc_zh)
REPOS = [
    ("tt-a1i/archify", "https://github.com/tt-a1i/archify", "JavaScript", 34628, 3722,
     "一个 Agent 技能：用自包含、可高清导出且带动效的 HTML 生成美观、可验证的架构图、工作流图、时序图、数据流图与生命周期图。"),
    ("THU-MAIC/OpenMAIC", "https://github.com/THU-MAIC/OpenMAIC", "TypeScript", 24042, 1370,
     "开放式多智能体互动课堂（Open Multi-Agent Interactive Classroom）：一键获得沉浸式的多智能体学习体验，让多个 AI 角色同台讲授与互动。"),
    ("K-Dense-AI/scientific-agent-skills", "https://github.com/K-Dense-AI/scientific-agent-skills", "Python", 39260, 1114,
     "把任意 AI 智能体变成 AI 科学家：面向科学的头号 Agent Skills 库，已被全球 19 万+ 科学家使用；含 165 个即用技能 + 100+ 科学数据库（生物 / 化学 / 医学 / 药物发现），兼容 Cursor、Claude Code、Codex、Pi、Antigravity 与开放的 Agent Skills 标准。"),
    ("tashfeenahmed/freellmapi", "https://github.com/tashfeenahmed/freellmapi", "TypeScript", 22785, 504,
     "免费大模型的统一网关：每月 74 亿 token、34 家免费 LLM 提供商、635 个免费模型端点，全部收敛到一个 /v1 端点，并支持任意 OpenAI 兼容端点；智能路由、自动故障转移、密钥加密。"),
    ("every-app/open-seo", "https://github.com/every-app/open-seo", "TypeScript", 15167, 469,
     "Semrush 与 Ahrefs 的开源替代品：把付费 SEO 工具箱（关键词研究、竞品分析、站点审计）变成可自托管的开源方案。"),
    ("p-e-w/heretic", "https://github.com/p-e-w/heretic", "Python", 29177, 369,
     "全自动移除语言模型的内容审查机制：无需手工调参，自动定位并剥离模型内置的拒答方向（censorship removal）。"),
    ("Lakr233/vphone-cli", "https://github.com/Lakr233/vphone-cli", "Swift", 9615, 361,
     "基于 Apple Virtualization.framework 与 PCC 研究用虚拟机基础设施，在 Apple Silicon Mac 上启动一台虚拟 iPhone：支持固件打补丁、DFU 越狱恢复（less / regular / dev / jb / exp 五种变体）、VNC 与 SSH 连接，并暴露控制 socket 供 AI 自动化驱动。"),
    ("mvanhorn/last30days-skill", "https://github.com/mvanhorn/last30days-skill", "Python", 60505, 230,
     "一个 AI 智能体技能：跨 Reddit、X、YouTube、Hacker News、Polymarket 与整个网页研究任意话题，再合成一份有依据、可溯源的摘要。"),
    ("unclecode/crawl4ai", "https://github.com/unclecode/crawl4ai", "Python", 80237, 221,
     "Crawl4AI：对大模型友好的开源网页爬虫与抓取器，专为把网页内容干净地喂给 LLM 而设计。"),
    ("NationalSecurityAgency/ghidra", "https://github.com/NationalSecurityAgency/ghidra", "Java", 73901, 198,
     "Ghidra：NSA 开源的软件逆向工程（SRE）框架，反汇编、反编译与二进制分析的全套工具箱。"),
    ("abhigyanpatwari/GitNexus", "https://github.com/abhigyanpatwari/GitNexus", "TypeScript", 46568, 182,
     "零服务器的代码智能引擎：完全在浏览器端运行的客户端知识图谱构建器——丢进一个 Git 仓库（GitHub / GitLab / Azure / 本地）或 ZIP，即可获得交互式知识图谱，并内置 Graph RAG 智能体用于代码探索。"),
    ("pollen-robotics/microduck_rl", "https://github.com/pollen-robotics/microduck_rl", "Python", 795, 168,
     "Microduck 机器人的强化学习训练环境（基于 mjlab），面向具身智能的仿真与策略训练。"),
    ("livekit/agents", "https://github.com/livekit/agents", "Python", 13757, 132,
     "构建实时语音 AI 智能体的开源框架，覆盖语音识别、推理到合成的低延迟全链路。"),
    ("corsairdev/corsair", "https://github.com/corsairdev/corsair", "TypeScript", 10953, 126,
     "把你的用户连接到他们的应用：面向 SaaS 产品的统一集成与连接层。"),
    ("checkstyle/checkstyle", "https://github.com/checkstyle/checkstyle", "Java", 9202, 115,
     "Checkstyle：帮助程序员写出符合编码规范的 Java 代码的开发工具，默认支持 Google Java Style Guide 与 Sun Code Conventions，且高度可配置。"),
    ("punkpeye/awesome-mcp-servers", "https://github.com/punkpeye/awesome-mcp-servers", "Unknown", 93323, 96,
     "MCP 服务器精选合集（A collection of MCP servers）。"),
    ("handsomestWei/patent-disclosure-skill", "https://github.com/handsomestWei/patent-disclosure-skill", "Python", 5654, 62,
     "中国专利 .skill：专利点挖掘与交底书（发明 / 实用新型 / 外观设计）编写，通俗解读专利、嗅探政策动向、辅助审查意见答复。"),
    ("majd/ipatool", "https://github.com/majd/ipatool", "Go", 10215, 58,
     "命令行工具：从 App Store 搜索并下载 iOS、iPadOS、tvOS 与 visionOS 的应用包（ipa 文件）。"),
    ("colinhacks/zod", "https://github.com/colinhacks/zod", "TypeScript", 43651, 31,
     "TypeScript 优先的 schema 校验库，带静态类型推导。"),
]

# Today's data-driven insight categories (keyword -> matched repos, computed at runtime).
CATS = {
    "Agent 技能生态（架构图 / 科研 / 情报调研）": ["skill", "技能"],
    "多智能体互动课堂": ["多智能体互动课堂", "openmaic"],
    "免费 LLM 统一网关": ["免费 llm", "freellmapi", "llm 提供商"],
    "大模型去审查（Censorship Removal）": ["审查", "censorship", "heretic"],
    "LLM 友好的网页爬虫与数据采集": ["爬虫", "crawl4ai"],
    "代码智能与知识图谱（Graph RAG）": ["知识图谱", "graph rag", "gitnexus"],
    "实时语音 AI 智能体框架": ["语音", "livekit"],
    "开源 SEO 工具（Semrush / Ahrefs 替代）": ["semrush", "ahrefs", "open-seo"],
    "具身智能与强化学习训练环境": ["强化学习", "microduck"],
    "iOS 虚拟化与安全逆向研究": ["虚拟 iphone", "virtualization.framework", "vphone", "逆向", "ghidra"],
    "iOS 应用包获取工具": ["app store", "ipa 文件", "ipatool"],
    "MCP 服务器合集": ["mcp server", "awesome-mcp"],
    "统一集成与连接层": ["连接到他们的应用", "corsair"],
    "经典基础设施回归": ["coding standard", "schema validation", "checkstyle", "zod"],
}


# Stricter AI matcher: latin keywords require ASCII-letter boundaries;
# CJK keywords stay as plain substring checks (consistent with v32/v39-v48).
_LATIN_KW = ["ai", "agent", "llm", "gpt", "claude", "codex", "copilot",
             "machine learning", "mcp", "skill", "skills", "rag", "trading", "foundation"]
_CJK_KW = ["智能体", "大模型", "模型", "视觉", "智能", "情报", "监测", "强化学习"]


def _ai_match(r):
    hay = (r[5] or "").lower() + " " + r[0].lower()
    if any(k in hay for k in _CJK_KW):
        return True
    return any(re.search(r"(?<![a-z])" + re.escape(k) + r"(?![a-z])", hay)
               for k in _LATIN_KW)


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
        ins.append(f'<li><b>AI / Agent 生态持续领跑</b>：{len(ai)}/{len(repos)} 个仓库与 AI / Agent 相关（{names} 等），覆盖 Agent 技能、多智能体课堂、免费 LLM 网关、代码知识图谱、语音智能体等多个方向。</li>')

    for label, kws in CATS.items():
        matched = [r for r in repos if any(k in (r[5] or "").lower() or k in r[0].lower() for k in kws)]
        if matched:
            names = "、".join(r[0].split("/")[-1] for r in matched)
            ins.append(f'<li><b>{label}</b>：{names} 上榜，成为今日看点。</li>')
    return ins


if __name__ == "__main__":
    # Override the v26 engine's module globals for today's run.
    base.TODAY = date(2026, 8, 31)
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
    import glob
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
