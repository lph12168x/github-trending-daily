#!/usr/bin/env python3
"""Generate GitHub Trending report for 2026-09-08.

Data fetched from https://github.com/trending via WebFetch (direct egress to
github.com is blocked in the sandbox). Three independent WebFetch passes each
truncated at ruvnet/ruflo, returning an identical, consistent set of 14 repos;
no politically-sensitive repos present. Reuses the polished light/dark HTML +
MD + index generation engine from gen_today_v26 by overriding its module globals.
A Zig language color is added for lightpanda-io/browser.
"""

import re
from datetime import date

import gen_today_v26 as base
import nav_utils

TODAY_STR = "2026-09-08"
TODAY_FMT = "2026年09月08日"

# (name, url, lang, total_stars, today_stars, desc_zh)
REPOS = [
    ("affaan-m/ECC", "https://github.com/affaan-m/ECC", "JavaScript", 252849, 1897,
     "智能体 harness 性能优化系统 ECC：为 Claude Code / Codex / Opencode / Cursor 等提供技能、直觉、记忆、安全与研究优先开发范式。"),
    ("microsoft/markitdown", "https://github.com/microsoft/markitdown", "Python", 180238, 886,
     "微软出品的文档转换工具：将文件与 Office 文档（PDF、Word、PPT、Excel 等）一键转为 Markdown。"),
    ("coreyhaines31/marketingskills", "https://github.com/coreyhaines31/marketingskills", "JavaScript", 48133, 580,
     "面向 Claude Code 与 AI 智能体的营销技能包 marketingskills：覆盖 CRO、文案、SEO、分析与增长工程。"),
    ("The-Swarm-Corporation/AutoHedge", "https://github.com/The-Swarm-Corporation/AutoHedge", "Python", 5259, 517,
     "AutoHedge：几分钟搭建你的自主对冲基金，借助群体智能与 AI 智能体自动化市场分析、风险管理与交易执行。"),
    ("BraveOPotato/FckSignups", "https://github.com/BraveOPotato/FckSignups", "TypeScript", 3823, 501,
     "FckSignups：一份开源、纯浏览器、无需注册即可用的工具清单。"),
    ("heygen-com/hyperframes", "https://github.com/heygen-com/hyperframes", "TypeScript", 45946, 474,
     "hyperframes：用 HTML 写页面、直接渲染视频，为 AI 智能体而生。"),
    ("ruvnet/ruflo", "https://github.com/ruvnet/ruflo", "TypeScript", 71395, 394,
     "ruflo：首创的智能体元 harness（agent meta-harness），可部署多智能体集群、编排自主工作流、构建对话式 AI 系统，内置自适应记忆、自学习智能与 RAG，原生支持 Claude Code / Codex / Hermes。"),
    ("openai/skills", "https://github.com/openai/skills", "Python", 26036, 351,
     "OpenAI 官方为 Codex 推出的技能目录 skills，汇集可复用的智能体技能。"),
    ("MoonTechLab/LunaTV", "https://github.com/MoonTechLab/LunaTV", "TypeScript", 9716, 197,
     "LunaTV：采用 CC BY-NC-SA 协议、禁止商业化的电视串流项目（衍生项目须保留原地址并以相同协议开源）。"),
    ("bytedance/deer-flow", "https://github.com/bytedance/deer-flow", "Python", 81855, 195,
     "字节跳动开源的长程 SuperAgent harness：可研究、编码与创作，借助沙箱、记忆、工具、技能、子智能体与消息网关处理分钟到小时级的任务。"),
    ("pascalorg/editor", "https://github.com/pascalorg/editor", "TypeScript", 22333, 168,
     "pascalorg/editor：创建并分享 3D 建筑项目的编辑器。"),
    ("jo-inc/camofox-browser", "https://github.com/jo-inc/camofox-browser", "JavaScript", 9705, 135,
     "camofox-browser：为 AI 智能体打造的隐身无头浏览器——绕过 Cloudflare、机器人检测与反爬，可直接替换 Puppeteer / Playwright。"),
    ("mksglu/context-mode", "https://github.com/mksglu/context-mode", "TypeScript", 20834, 96,
     "context-mode：面向 AI 编码智能体的上下文窗口优化——沙箱化工具输出（减少 98%）、持久化会话记忆，并通过 MCP + hooks 在 17 个平台间强制路由。"),
    ("lightpanda-io/browser", "https://github.com/lightpanda-io/browser", "Zig", 34853, 58,
     "Lightpanda：专为 AI 与自动化设计的无头浏览器，用 Zig 编写，极致轻量。"),
]

# Today's data-driven insight categories (keyword -> matched repos, computed at runtime).
CATS = {
    "AI / 编码 Agent 技能与 harness 生态": ["skill", "skills", "agent", "agents", "harness", "meta-harness",
                                          "claude", "codex", "hermes", "ecc", "context-mode", "ruflo", "deer-flow"],
    "AI 无头浏览器 / 反爬": ["camofox", "lightpanda", "headless browser", "bot detection", "anti-scraping"],
    "字节跳动 SuperAgent harness": ["deer-flow", "bytedance"],
    "AI 营销技能包": ["marketingskills", "marketing skills", "cro"],
    "自主对冲基金 / 群体智能": ["autohedge", "swarm", "hedge fund"],
    "免注册开源工具清单": ["fcksignups", "no-signups"],
    "3D 建筑编辑器": ["pascalorg", "editor", "3D 建筑"],
    "电视串流聚合": ["lunatv", "串流", "stream"],
    "文档转 Markdown 工具": ["markitdown", "markdown 工具", "文档转换"],
    "AI 视频渲染（HTML→video）": ["hyperframes", "render video", "写页面"],
}

# Stricter AI matcher: latin keywords require ASCII-letter boundaries;
# CJK keywords stay as plain substring checks (consistent with v32/v39-v54).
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
        ins.append(f'<li><b>AI / Agent 生态持续领跑</b>：{len(ai)}/{len(repos)} 个仓库与 AI / Agent 相关（{names} 等），覆盖编码技能框架与 harness、AI 无头浏览器、SuperAgent、营销技能、自主对冲基金、文档与视频渲染等多个方向。</li>')

    for label, kws in CATS.items():
        matched = [r for r in repos if any(k in (r[5] or "").lower() or k in r[0].lower() for k in kws)]
        if matched:
            names = "、".join(r[0].split("/")[-1] for r in matched)
            ins.append(f'<li><b>{label}</b>：{names} 上榜，成为今日看点。</li>')
    return ins


if __name__ == "__main__":
    # Override the v26 engine's module globals for today's run.
    base.TODAY = date(2026, 9, 8)
    base.TODAY_STR = TODAY_STR
    base.TODAY_FMT = TODAY_FMT
    base.REPOS = REPOS
    base.LANG_COLORS["Zig"] = "#EC915C"  # ensure Zig language chip is colored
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
