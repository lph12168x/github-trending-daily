#!/usr/bin/env python3
"""Generate GitHub Trending report for 2026-08-05.

Data fetched from https://github.com/trending via WebFetch (direct egress to
github.com is blocked in the sandbox again). Two independent WebFetch calls
returned an identical, consistent set of 18 repos. Reuses the polished
light/dark HTML + MD + index generation engine from gen_today_v26 by
overriding its module globals.
"""

import glob
import re
from datetime import date

import gen_today_v26 as base
import nav_utils

TODAY_STR = "2026-08-05"
TODAY_FMT = "2026年08月05日"

# (name, url, lang, total_stars, today_stars, desc_zh)
REPOS = [
    ("firecrawl/pdf-inspector", "https://github.com/firecrawl/pdf-inspector", "Rust", 10027, 2540,
     "Firecrawl 出品的高性能 Rust PDF 库：智能识别扫描件与文本型 PDF，完成分类与文本提取，为智能路由决策提供依据。"),
    ("zhaoxuya520/reverse-skill", "https://github.com/zhaoxuya520/reverse-skill", "PowerShell", 17891, 2297,
     "逆向工程 / 授权渗透测试 / 安全研究技能路由包：AI 自动路由 + 按需自举工具链 + 自动进化经验库，支持 Claude Code、Kiro、Cursor、Cline 等编码 AI 客户端。"),
    ("lyogavin/airllm", "https://github.com/lyogavin/airllm", "Jupyter Notebook", 28386, 1711,
     "AirLLM：仅用单张 4GB 显存的 GPU 即可完成 70B 大模型推理。"),
    ("TencentCloud/TencentDB-Agent-Memory", "https://github.com/TencentCloud/TencentDB-Agent-Memory", "TypeScript", 13614, 1111,
     "腾讯云团队级 AI 智能体记忆中枢：把对话、文档与代码沉淀为对话记忆、技能、LLM-Wiki、代码图谱四类可复用记忆资产，跨智能体与框架进行治理、共享与装配。"),
    ("esengine/DeepSeek-Reasonix", "https://github.com/esengine/DeepSeek-Reasonix", "Go", 30783, 922,
     "DeepSeek 原生的终端 AI 编码智能体，围绕前缀缓存（prefix-cache）稳定性设计，可长期常驻运行。"),
    ("microsoft/generative-ai-for-beginners", "https://github.com/microsoft/generative-ai-for-beginners", "Jupyter Notebook", 116262, 783,
     "21 节课，带你从零开始用生成式 AI 构建应用。"),
    ("obra/superpowers", "https://github.com/obra/superpowers", "Shell", 266488, 653,
     "一套真正可用的智能体技能框架与软件开发方法论。"),
    ("usekaneo/kaneo", "https://github.com/usekaneo/kaneo", "TypeScript", 7298, 559,
     "🎯 只保留你需要的功能：开源项目管理工具，为你所用而不是与你作对。"),
    ("livekit/agents", "https://github.com/livekit/agents", "Python", 12412, 432,
     "构建实时语音 AI 智能体的框架 🤖🎙️📹。"),
    ("browser-use/video-use", "https://github.com/browser-use/video-use", "Python", 19336, 320,
     "用编码智能体来剪辑视频。"),
    ("uber/ADR", "https://github.com/uber/ADR", "Python", 682, 148,
     "Uber 已内部落地的企业级 AI 智能体防护方案：通过可观测性、安全基准测试与威胁检测保障智能体运行安全。"),
    ("tailwindlabs/tailwindcss", "https://github.com/tailwindlabs/tailwindcss", "TypeScript", 96475, 52,
     "原子化优先的 CSS 框架，助力快速构建用户界面。"),
    ("EveryInc/compound-engineering-plugin", "https://github.com/EveryInc/compound-engineering-plugin", "TypeScript", 23871, 40,
     "Compound Engineering 官方插件，支持 Claude Code、Codex、Cursor 等主流 AI 编码工具。"),
    ("denoland/deno", "https://github.com/denoland/deno", "Rust", 108061, 31,
     "面向 JavaScript 与 TypeScript 的现代化运行时。"),
    ("angular/angular", "https://github.com/angular/angular", "TypeScript", 100829, 13,
     "谷歌出品的前端框架，让你自信地交付 Web 应用 🚀。"),
    ("cypress-io/cypress", "https://github.com/cypress-io/cypress", "TypeScript", 50791, 11,
     "快速、易用且可靠的测试框架，适用于任何在浏览器中运行的应用。"),
    ("webpack/webpack", "https://github.com/webpack/webpack", "JavaScript", 65930, 10,
     "JavaScript 生态的经典模块打包器：把大量模块打包为少量产物，支持代码分割按需加载，并通过 loader 处理 CommonJS、AMD、ES6、CSS、图片、JSON 等各类资源。"),
    ("gabime/spdlog", "https://github.com/gabime/spdlog", "C++", 29374, 10,
     "极快的 C++ 日志库。"),
]

# Today's data-driven insight categories.
CATS = {
    "PDF 智能处理": ["pdf"],
    "安全逆向与渗透技能": ["逆向工程", "渗透测试"],
    "大模型本地推理": ["70b", "4gb"],
    "智能体记忆中枢": ["记忆中枢"],
    "智能体安全与治理": ["威胁检测", "安全基准"],
    "智能体技能框架与插件": ["技能框架", "compound"],
    "生成式 AI 课程": ["21 节课", "生成式 ai"],
    "DeepSeek 本地生态": ["deepseek"],
    "语音 AI 与实时智能体": ["语音"],
    "AI 视频编辑": ["剪辑视频"],
    "开源项目管理": ["项目管理"],
    "经典前端与基础设施回归": ["打包器", "运行时", "css 框架", "浏览器中运行", "日志库", "web 应用"],
}


# Stricter AI matcher: the base version uses bare substring matching, so latin
# keywords like "ai" leak into unrelated names (e.g. "tailwindlabs" contains
# "ai"). Latin keywords now require ASCII-letter boundaries; CJK keywords stay
# as plain substring checks (no word boundaries in Chinese).
_LATIN_KW = ["ai", "agent", "llm", "gpt", "claude", "codex", "copilot",
             "machine learning", "mcp", "skill", "rag", "chat"]
_CJK_KW = ["智能体", "大模型", "模型", "情报", "监测"]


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
        ins.append(f'<li><b>AI / Agent 生态持续领跑</b>：{len(ai)}/{len(repos)} 个仓库与 AI / Agent 相关（{names} 等），在安全技能、本地推理、智能体记忆、智能体安全、语音与视频智能体、生成式 AI 教育等方向多点开花。</li>')

    for label, kws in CATS.items():
        matched = [r for r in repos if any(k in (r[5] or "").lower() or k in r[0].lower() for k in kws)]
        if matched:
            names = "、".join(r[0].split("/")[-1] for r in matched)
            ins.append(f'<li><b>{label}</b>：{names} 上榜，成为今日看点。</li>')
    return ins


if __name__ == "__main__":
    # Override the v26 engine's module globals for today's run.
    base.TODAY = date(2026, 8, 5)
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
