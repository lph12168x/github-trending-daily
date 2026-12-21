#!/usr/bin/env python3
"""Generate GitHub Trending report for 2026-08-06.

Direct egress to github.com is blocked in the sandbox (SSL UNEXPECTED_EOF on
5 retries), so data was fetched via two independent WebFetch calls that
returned an identical, consistent set of 13 repos. Reuses the polished
light/dark HTML + MD + index generation engine from gen_today_v26 by
overriding its module globals.
"""

import glob
import re
from datetime import date

import gen_today_v26 as base
import nav_utils

TODAY_STR = "2026-08-06"
TODAY_FMT = "2026年08月06日"

# (name, url, lang, total_stars, today_stars, desc_zh)
REPOS = [
    ("TencentCloud/TencentDB-Agent-Memory", "https://github.com/TencentCloud/TencentDB-Agent-Memory", "TypeScript", 15085, 1892,
     "腾讯云团队级 AI 智能体记忆中枢：把对话、文档与代码沉淀为对话记忆、技能、LLM-Wiki、代码图谱四类可复用记忆资产，跨智能体与框架进行治理、共享与装配。"),
    ("firecrawl/pdf-inspector", "https://github.com/firecrawl/pdf-inspector", "Rust", 11483, 1582,
     "Firecrawl 出品的高性能 Rust PDF 库：智能识别扫描件与文本型 PDF，完成分类与文本提取，为智能路由决策提供依据。"),
    ("obra/superpowers", "https://github.com/obra/superpowers", "Shell", 267321, 931,
     "一套真正可用的智能体技能框架与软件开发方法论。"),
    ("cloudflare/computer", "https://github.com/cloudflare/computer", "TypeScript", 3008, 891,
     "Cloudflare 新作：给你的 AI 智能体配一台「计算机」👾 —— 云端沙箱环境，让智能体能够自主执行操作、运行代码与调用工具。"),
    ("lyogavin/airllm", "https://github.com/lyogavin/airllm", "Jupyter Notebook", 29102, 833,
     "AirLLM：仅用单张 4GB 显存的 GPU 即可完成 70B 大模型推理。"),
    ("esengine/DeepSeek-Reasonix", "https://github.com/esengine/DeepSeek-Reasonix", "Go", 31636, 747,
     "DeepSeek 原生的终端 AI 编码智能体，围绕前缀缓存（prefix-cache）稳定性设计，可长期常驻运行。"),
    ("tailwindlabs/tailwindcss", "https://github.com/tailwindlabs/tailwindcss", "TypeScript", 96865, 408,
     "原子化优先的 CSS 框架，助力快速构建用户界面。"),
    ("uber/ADR", "https://github.com/uber/ADR", "Python", 1048, 354,
     "Uber 已内部落地的企业级 AI 智能体防护方案：通过可观测性、安全基准测试与威胁检测保障智能体运行安全。"),
    ("huangruiteng/loopx", "https://github.com/huangruiteng/loopx", "Python", 2138, 326,
     "面向长时运行 AI 智能体团队的轻量级「循环工程」状态内核：与 Codex、Claude Code 等各类编码智能体的运行循环解耦，提供持久化目标、配额感知自动唤醒、可执行待办、证据日志与可验证的任务交接。"),
    ("donnemartin/system-design-primer", "https://github.com/donnemartin/system-design-primer", "Python", 361551, 303,
     "学习如何设计大规模系统，为系统设计面试做准备，内含 Anki 记忆卡片。"),
    ("addyosmani/agent-skills", "https://github.com/addyosmani/agent-skills", "JavaScript", 81995, 226,
     "面向 AI 编码智能体的生产级工程技能库。"),
    ("roboflow/supervision", "https://github.com/roboflow/supervision", "Python", 48929, 146,
     "我们替你写好可复用的计算机视觉工具 💜：检测、追踪、标注等常用 CV 组件开箱即用。"),
    ("vercel/next.js", "https://github.com/vercel/next.js", "JavaScript", 141557, 68,
     "React 框架，前端全栈开发的事实标准之一。"),
]

# Today's data-driven insight categories.
CATS = {
    "智能体记忆中枢": ["记忆中枢"],
    "智能体云端计算机": ["云端沙箱"],
    "智能体长循环状态内核": ["循环工程"],
    "智能体技能框架": ["技能框架", "技能库"],
    "智能体安全与治理": ["威胁检测", "安全基准"],
    "PDF 智能处理": ["pdf"],
    "大模型本地推理": ["70b", "4gb"],
    "DeepSeek 本地生态": ["deepseek"],
    "计算机视觉工具": ["计算机视觉"],
    "系统设计自学": ["系统设计"],
    "经典前端基础设施回归": ["css 框架", "react 框架"],
}


# Stricter AI matcher: the base version uses bare substring matching, so latin
# keywords like "ai" leak into unrelated names (e.g. "tailwindlabs" contains
# "ai"). Latin keywords require ASCII-letter boundaries; CJK keywords stay as
# plain substring checks (no word boundaries in Chinese).
_LATIN_KW = ["ai", "agent", "llm", "gpt", "claude", "codex", "copilot",
             "machine learning", "mcp", "skill", "rag", "chat"]
_CJK_KW = ["智能体", "大模型", "模型", "视觉", "情报", "监测"]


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
        ins.append(f'<li><b>AI / Agent 生态持续领跑</b>：{len(ai)}/{len(repos)} 个仓库与 AI / Agent 相关（{names} 等），在智能体记忆、云端执行环境、长循环编排、技能框架、安全治理与本地推理等方向多点开花。</li>')

    for label, kws in CATS.items():
        matched = [r for r in repos if any(k in (r[5] or "").lower() or k in r[0].lower() for k in kws)]
        if matched:
            names = "、".join(r[0].split("/")[-1] for r in matched)
            ins.append(f'<li><b>{label}</b>：{names} 上榜，成为今日看点。</li>')
    return ins


if __name__ == "__main__":
    # Override the v26 engine's module globals for today's run.
    base.TODAY = date(2026, 8, 6)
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
