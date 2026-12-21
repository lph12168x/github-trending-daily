#!/usr/bin/env python3
"""Generate GitHub Trending report for 2026-09-09.

Data fetched from https://github.com/trending via WebFetch (direct egress to
github.com is blocked in the sandbox). Two independent WebFetch passes returned
an identical, consistent set of 16 repos (markdown stage truncates at
openai/plugins, a known WebFetch limit). No politically-sensitive repos present.
Reuses the polished light/dark HTML + MD + index generation engine from
gen_today_v26 by overriding its module globals.
"""

import re
from datetime import date

import gen_today_v26 as base
import nav_utils

TODAY_STR = "2026-09-09"
TODAY_FMT = "2026年09月09日"

# (name, url, lang, total_stars, today_stars, desc_zh)
REPOS = [
    ("ayghri/i-have-adhd", "https://github.com/ayghri/i-have-adhd", "Python", 30437, 656,
     "一个阻止编码智能体把答案埋没在长篇输出里的技能，输出对 ADHD 友好、重点突出。"),
    ("cathrynlavery/diagram-design", "https://github.com/cathrynlavery/diagram-design", "HTML", 34795, 710,
     "为 Claude Code、Codex 与 Pi 准备的 38 种编辑型图表类型，纯 HTML + SVG 实现，无阴影、拒绝 Mermaid 式套话。"),
    ("openai/skills", "https://github.com/openai/skills", "Python", 26512, 490,
     "OpenAI 官方为 Codex 推出的技能目录，汇集可复用的智能体技能。"),
    ("affaan-m/ECC", "https://github.com/affaan-m/ECC", "JavaScript", 254299, 1427,
     "智能体 harness 性能优化系统 ECC：为 Claude Code / Codex / Opencode / Cursor 等提供技能、直觉、记忆、安全与研究优先开发范式。"),
    ("heygen-com/hyperframes", "https://github.com/heygen-com/hyperframes", "TypeScript", 47755, 2627,
     "hyperframes：用 HTML 写页面、直接渲染视频，为 AI 智能体而生。"),
    ("coreyhaines31/marketingskills", "https://github.com/coreyhaines31/marketingskills", "JavaScript", 48806, 666,
     "面向 Claude Code 与 AI 智能体的营销技能包：覆盖 CRO、文案、SEO、分析与增长工程。"),
    ("obra/superpowers", "https://github.com/obra/superpowers", "Shell", 283358, 452,
     "superpowers：一套真正可用的智能体技能框架与软件开发方法论。"),
    ("multica-ai/andrej-karpathy-skills", "https://github.com/multica-ai/andrej-karpathy-skills", "—", 211453, 333,
     "一份源自 Andrej Karpathy 对 LLM 编码陷阱观察的 CLAUDE.md 文件，用于改善 Claude Code 的编码行为。"),
    ("microsoft/markitdown", "https://github.com/microsoft/markitdown", "Python", 181674, 2047,
     "微软出品的文档转换工具：将文件与 Office 文档（PDF、Word、PPT、Excel 等）一键转为 Markdown。"),
    ("jo-inc/camofox-browser", "https://github.com/jo-inc/camofox-browser", "JavaScript", 10491, 871,
     "为 AI 智能体打造的隐身无头浏览器——绕过 Cloudflare、机器人检测与反爬，可直接替换 Puppeteer / Playwright。"),
    ("MoonTechLab/LunaTV", "https://github.com/MoonTechLab/LunaTV", "TypeScript", 10165, 505,
     "LunaTV：采用 CC BY-NC-SA 协议、禁止商业化的电视串流项目（衍生项目须保留原地址并以相同协议开源）。"),
    ("browser-use/browser-use", "https://github.com/browser-use/browser-use", "Python", 113497, 228,
     "browser-use：能操控浏览器的 AI 智能体。"),
    ("mksglu/context-mode", "https://github.com/mksglu/context-mode", "TypeScript", 21388, 651,
     "context-mode：面向 AI 编码智能体的上下文窗口优化——沙箱化工具输出（减少 98%）、持久化会话记忆，并通过 MCP + hooks 在 17 个平台间强制路由。"),
    ("The-Swarm-Corporation/AutoHedge", "https://github.com/The-Swarm-Corporation/AutoHedge", "Python", 5701, 494,
     "AutoHedge：几分钟搭建你的自主对冲基金，借助群体智能与 AI 智能体自动化市场分析、风险管理与交易执行。"),
    ("viarotel-org/escrcpy", "https://github.com/viarotel-org/escrcpy", "JavaScript", 11394, 178,
     "escrcpy：基于 scrcpy 的图形化工具，可视化显示并控制你的 Android 设备。"),
    ("openai/plugins", "https://github.com/openai/plugins", "JavaScript", 5793, 105,
     "OpenAI 官方插件（Plugins）集合。"),
]

# Today's data-driven insight categories (keyword -> matched repos, computed at runtime).
CATS = {
    "OpenAI 官方技能与插件生态": ["openai/skills", "openai/plugins", "openai"],
    "AI 无头浏览器 / 反爬": ["camofox", "headless browser", "无头浏览器", "反爬", "bot detection"],
    "AI 视频渲染（HTML→video）": ["hyperframes", "render video", "渲染视频", "写页面"],
    "自主对冲基金 / 群体智能": ["autohedge", "swarm", "对冲基金", "群体智能"],
    "文档转 Markdown 工具": ["markitdown", "markdown 工具", "文档转换", "转为 markdown"],
    "电视串流聚合（LunaTV）": ["lunatv", "串流", "电视"],
    "Android 设备投屏控制": ["escrcpy", "android device", "投屏", "scrcpy"],
    "编码智能体操控浏览器": ["browser-use", "use the browser", "操控浏览器"],
    "上下文窗口优化": ["context-mode", "context window", "上下文窗口"],
    "智能体技能框架与方法论": ["superpowers", "agentic skills framework", "skills framework",
                              "andrej-karpathy-skills", "claude.md", "方法论"],
    "AI 营销技能包": ["marketingskills", "marketing skills", "营销技能"],
    "ADHD 友好输出技能": ["i-have-adhd", "adhd", "burying the answer", "埋没"],
    "Claude 编辑型图表规范": ["diagram-design", "diagram", "图表", "mermaid"],
}

# Stricter AI matcher: latin keywords require ASCII-letter boundaries;
# CJK keywords stay as plain substring checks (consistent with v32/v39-v55).
_LATIN_KW = ["ai", "agent", "llm", "gpt", "claude", "codex", "machine learning", "mcp",
             "skill", "skills", "rag", "trading", "foundation", "harness"]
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
        ins.append(f'<li><b>AI / Agent 生态持续领跑</b>：{len(ai)}/{len(repos)} 个仓库与 AI / Agent 相关（{names} 等），覆盖 OpenAI 官方技能与插件、AI 无头浏览器、HTML→视频渲染、自主对冲基金、文档转 Markdown、编码智能体与上下文优化等多个方向。</li>')

    for label, kws in CATS.items():
        matched = [r for r in repos if any(k in (r[5] or "").lower() or k in r[0].lower() for k in kws)]
        if matched:
            names = "、".join(r[0].split("/")[-1] for r in matched)
            ins.append(f'<li><b>{label}</b>：{names} 上榜，成为今日看点。</li>')
    return ins


if __name__ == "__main__":
    # Override the v26 engine's module globals for today's run.
    base.TODAY = date(2026, 9, 9)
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

    import glob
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
