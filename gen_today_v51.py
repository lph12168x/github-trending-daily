#!/usr/bin/env python3
"""Generate GitHub Trending report for 2026-09-02.

Direct egress to github.com is blocked in the sandbox, so Trending data is
fetched via WebFetch. The WebFetch processor caps the converted page source at
~14 repositories (it consistently truncated at crawl4ai across multiple
passes), so this run covers the top 14 trending repositories of the day,
verified against the official github.com/trending page. Reuses the polished
light/dark HTML + MD + index generation engine from gen_today_v26 by
overriding its module globals.
"""

import re
from datetime import date

import gen_today_v26 as base
import nav_utils

TODAY_STR = "2026-09-02"
TODAY_FMT = "2026年09月02日"

# (name, url, lang, total_stars, today_stars, desc_zh)
REPOS = [
    ("Gitlawb/openclaude", "https://github.com/Gitlawb/openclaude", "TypeScript", 31341, 80,
     "开源 Claude 客户端 openclaude：随处可运行，调用任意模型与工具，是跨平台的 Claude Code 替代方案。"),
    ("Imbad0202/academic-research-skills", "https://github.com/Imbad0202/academic-research-skills", "Python", 44935, 193,
     "面向 Claude Code 的学术研究技能包 academic-research-skills：覆盖 research → write → review → revise → finalize 全流程。"),
    ("THU-MAIC/OpenMAIC", "https://github.com/THU-MAIC/OpenMAIC", "TypeScript", 29556, 3128,
     "开放式多智能体互动课堂 OpenMAIC（Open Multi-Agent Interactive Classroom）：一键获得沉浸式多智能体学习体验，多 AI 角色同台讲授与互动。"),
    ("iv-org/invidious", "https://github.com/iv-org/invidious", "Crystal", 23776, 577,
     "Invidious：YouTube 的隐私友好开源前端替代（invidious），无广告、可自托管。"),
    ("jingyaogong/minimind", "https://github.com/jingyaogong/minimind", "Python", 57123, 1005,
     "仅需 2 小时从零训练 64M 参数大语言模型 minimind，适合学习 LLM 训练全流程。"),
    ("3b1b/manim", "https://github.com/3b1b/manim", "Python", 92580, 86,
     "用于制作数学科普讲解视频的动画引擎 manim，由 3Blue1Brown 出品。"),
    ("firecrawl/pdf-inspector", "https://github.com/firecrawl/pdf-inspector", "Rust", 17960, 541,
     "高性能 Rust PDF 检测 / 分类 / 文本提取库 pdf-inspector：智能识别扫描件与原生文本 PDF 以实现路由决策。"),
    ("browser-use/video-use", "https://github.com/browser-use/video-use", "Python", 22975, 472,
     "用编程智能体（coding agents）编辑视频的 video-use，把剪辑流程代码化。"),
    ("K-Dense-AI/scientific-agent-skills", "https://github.com/K-Dense-AI/scientific-agent-skills", "Python", 41567, 912,
     "把任意 AI 智能体变成 AI 科学家 scientific-agent-skills：头号科研 Agent Skills 库，含 165 个即用技能（skills）+ 100+ 科学数据库，兼容 Cursor / Claude Code / Codex。"),
    ("handsomestWei/patent-disclosure-skill", "https://github.com/handsomestWei/patent-disclosure-skill", "Python", 6745, 501,
     "中国专利 .skill patent-disclosure-skill：专利点挖掘与交底书（发明 / 实用 / 外观）编写，解读专利、嗅探政策、辅助审查答复。"),
    ("VoltAgent/awesome-design-md", "https://github.com/VoltAgent/awesome-design-md", "Unknown", 112817, 323,
     "汇总各大品牌设计系统的 DESIGN.md 合集 awesome-design-md：放入项目即可让 coding agent 生成匹配 UI。"),
    ("averygan/reclip", "https://github.com/averygan/reclip", "HTML", 7689, 56,
     "轻量自托管媒体下载器 reclip：从几乎所有网站下载视频，带简洁 Web UI。"),
    ("affaan-m/ECC", "https://github.com/affaan-m/ECC", "JavaScript", 245780, 623,
     "智能体 harness 性能优化系统 ECC（agent harness performance optimization）：为 Claude Code / Codex / Opencode / Cursor 提供技能、直觉、记忆、安全与研究优先开发范式。"),
    ("unclecode/crawl4ai", "https://github.com/unclecode/crawl4ai", "Python", 80870, 145,
     "开源、对 LLM 友好的 Web 爬虫与抓取器 crawl4ai（LLM Friendly Web Crawler & Scraper）。"),
]

# Today's data-driven insight categories (keyword -> matched repos, computed at runtime).
CATS = {
    "Agent / 科研 / 学术 / 专利 技能生态": ["skill", "skills", "research", "academic", "patent", "scientific"],
    "多智能体互动课堂": ["openmaic", "多智能体"],
    "从零训练大模型": ["minimind", "64m"],
    "开源 Claude 客户端（随处运行）": ["openclaude"],
    "AI 视频 / 数学动画引擎": ["manim", "video-use", "video"],
    "AI 友好 Web 爬虫与抓取": ["crawl4ai", "crawler", "llm friendly"],
    "PDF 解析与智能路由": ["pdf", "pdf-inspector"],
    "YouTube 隐私前端替代": ["youtube", "invidious"],
    "智能体 harness 性能优化": ["harness", "ecc"],
    "设计系统 DESIGN.md 合集": ["design", "design-md", "awesome-design-md"],
    "自托管媒体下载器": ["download", "reclip"],
}


# Stricter AI matcher: latin keywords require ASCII-letter boundaries;
# CJK keywords stay as plain substring checks (consistent with v32/v39-v50).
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
        ins.append(f'<li><b>AI / Agent 生态持续领跑</b>：{len(ai)}/{len(repos)} 个仓库与 AI / Agent 相关（{names} 等），覆盖多智能体课堂、科研技能库、学术研究、模型训练、个人 AI 服务器等多个方向。</li>')

    for label, kws in CATS.items():
        matched = [r for r in repos if any(k in (r[5] or "").lower() or k in r[0].lower() for k in kws)]
        if matched:
            names = "、".join(r[0].split("/")[-1] for r in matched)
            ins.append(f'<li><b>{label}</b>：{names} 上榜，成为今日看点。</li>')
    return ins


if __name__ == "__main__":
    # Override the v26 engine's module globals for today's run.
    base.TODAY = date(2026, 9, 2)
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
