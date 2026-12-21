#!/usr/bin/env python3
"""Generate GitHub Trending report for 2026-09-11.

Data fetched from https://github.com/trending via WebFetch (direct egress to
github.com is blocked in the sandbox). Three independent WebFetch passes
(detailed / tail / ultra-compact prompts) all returned an identical, consistent
set of 16 repos; the markdown stage deterministically truncates at
vastsa/PI-Desktop, a known WebFetch limit. No politically-sensitive repos present.
Reuses the polished light/dark HTML + MD + index generation engine from
gen_today_v26 by overriding its module globals.
"""

import re
from datetime import date

import gen_today_v26 as base
import nav_utils

TODAY_STR = "2026-09-11"
TODAY_FMT = "2026年09月11日"

# (name, url, lang, total_stars, today_stars, desc_zh)
REPOS = [
    ("ayghri/i-have-adhd", "https://github.com/ayghri/i-have-adhd", "Python", 38441, 3882,
     "一个阻止编码智能体把答案埋没在长篇输出里的技能，输出对 ADHD 友好、重点突出。"),
    ("bilawalsidhu/gods-eye-view", "https://github.com/bilawalsidhu/gods-eye-view", "JavaScript", 24412, 5067,
     "浏览器里的间谍卫星模拟器，但数据是真实的：在写实 3D 地球上呈现开源空间情报。"),
    ("obra/superpowers", "https://github.com/obra/superpowers", "Shell", 284721, 732,
     "superpowers：一套真正可用的智能体技能框架与软件开发方法论。"),
    ("alsk1992/CloddsBot", "https://github.com/alsk1992/CloddsBot", "TypeScript", 1684, 277,
     "开源 AI 交易智能体，自主运行于 1000+ 市场（Polymarket、Kalshi、Binance、Hyperliquid、Solana DEX、5 条 EVM 链），自托管、机器对机器支付协议。"),
    ("Tencent/teamai-cli", "https://github.com/Tencent/teamai-cli", "TypeScript", 3825, 841,
     "腾讯开源的团队 AI 原生 CLI：让每一个团队都快速 AI Native 化。"),
    ("AlexsJones/llmfit", "https://github.com/AlexsJones/llmfit", "Rust", 35757, 258,
     "一条命令为你找出能在本地硬件跑起来的模型与提供商，覆盖数百种模型与供应商。"),
    ("liquidslr/system-design-notes", "https://github.com/liquidslr/system-design-notes", "—", 18809, 900,
     "《System Design Interview》一书的学习笔记（整理与导读）。"),
    ("cathrynlavery/diagram-design", "https://github.com/cathrynlavery/diagram-design", "HTML", 37785, 1294,
     "为 Claude Code、Codex 与 Pi 准备的 38 种编辑型图表类型，纯 HTML + SVG 实现，无阴影、拒绝 Mermaid 式套话。"),
    ("freestylefly/awesome-gpt-image-2", "https://github.com/freestylefly/awesome-gpt-image-2", "JavaScript", 30877, 962,
     "Prompt as Code｜GPT-Image-2/2.5 工业级提示词引擎与案例库，530+ 案例、20+ 套工业级模板，并提炼出 Skills。"),
    ("armory3d/armorpaint", "https://github.com/armory3d/armorpaint", "C", 4429, 72,
     "ArmorPaint：开源 3D 纹理绘制工具，隶属图形创作工具链。"),
    ("diegosouzapw/OmniRoute", "https://github.com/diegosouzapw/OmniRoute", "TypeScript", 64264, 626,
     "免费 MIT 协议 AI 网关：一个端点接入 352 家提供商（150+ 免费）、1200+ 模型，配额感知自动回退、Token 压缩 15–95%，兼容 Claude Code/Codex/Cursor/OpenCode/Cline/Copilot。"),
    ("JustVugg/colibri", "https://github.com/JustVugg/colibri", "C", 27480, 98,
     "在你已有的硬件上运行前沿 MoE 模型——纯 C、零依赖、专家层从磁盘流式加载，引擎极小、模型极大。"),
    ("THU-MAIC/OpenMAIC", "https://github.com/THU-MAIC/OpenMAIC", "TypeScript", 35351, 5631,
     "OpenMAIC：清华开源的多智能体互动课堂，一键获得沉浸式多智能体学习体验。"),
    ("nashsu/llm_wiki", "https://github.com/nashsu/llm_wiki", "TypeScript", 18141, 142,
     "跨平台桌面应用，把你的文档自动转化为有组织、互相关联的知识库（LLM 增量构建并维护持久化 Wiki，而非传统 RAG）。"),
    ("vercel-labs/skills", "https://github.com/vercel-labs/skills", "TypeScript", 31166, 122,
     "Vercel 开源的智能体技能工具：npx skills，一键安装与管理 Agent Skills。"),
    ("vastsa/PI-Desktop", "https://github.com/vastsa/PI-Desktop", "TypeScript", 2323, 624,
     "本地优先的 AI 编码智能体桌面端：Electron + Rust 宿主机核心 + pi Agent Harness + 可安装插件。"),
]

# Today's data-driven insight categories (keyword -> matched repos, computed at runtime).
CATS = {
    "浏览器间谍卫星 / 空间情报": ["gods-eye-view", "spy satellite", "spatial intelligence", "空间情报"],
    "AI 编码智能体技能框架与方法论": ["superpowers", "agentic skills", "skills framework",
                              "i-have-adhd", "adhd", "burying the answer", "方法论"],
    "AI 交易智能体": ["cloddsbot", "trading agent", "ai trading", "交易智能体"],
    "腾讯团队 AI 原生 CLI": ["teamai", "team ai native", "ai native"],
    "本地硬件模型运行 / 适配": ["llmfit", "colibri", "models & providers", "moE", "本地硬件", "硬件跑"],
    "系统设计面试笔记": ["system-design-notes", "system design", "系统设计"],
    "Claude 编辑型图表规范": ["diagram-design", "diagram", "图表", "mermaid"],
    "GPT-Image 提示词工程": ["gpt-image", "提示词引擎", "prompt as code"],
    "3D 纹理绘制工具": ["armorpaint", "3d 纹理", "graphics creation"],
    "免费 AI 网关 / 多模型聚合": ["omniroute", "ai gateway", "gateway", "多模型", "352 providers"],
    "多智能体互动课堂": ["openmaic", "multi-agent", "多智能体", "互动课堂"],
    "LLM 自动知识库 / Wiki": ["llm_wiki", "知识库", "wiki", "rag"],
    "Vercel 智能体技能工具": ["vercel-labs/skills", "npx skills", "agent skills"],
    "本地优先 AI 智能体桌面端": ["pi-desktop", "local-first", "agent desktop", "本地优先"],
}

# Stricter AI matcher: latin keywords require ASCII-letter boundaries;
# CJK keywords stay as plain substring checks (consistent with v32/v39-v57).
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
        ins.append(f'<li><b>AI / Agent 生态持续领跑</b>：{len(ai)}/{len(repos)} 个仓库与 AI / Agent 相关（{names} 等），覆盖清华多智能体互动课堂、腾讯团队 AI 原生 CLI、Vercel 智能体技能工具、免费 AI 网关、AI 交易智能体、AI 编码技能框架、本地硬件模型运行、LLM 自动知识库等多个方向。</li>')

    for label, kws in CATS.items():
        matched = [r for r in repos if any(k in (r[5] or "").lower() or k in r[0].lower() for k in kws)]
        if matched:
            names = "、".join(r[0].split("/")[-1] for r in matched)
            ins.append(f'<li><b>{label}</b>：{names} 上榜，成为今日看点。</li>')
    return ins


if __name__ == "__main__":
    # Override the v26 engine's module globals for today's run.
    base.TODAY = date(2026, 9, 11)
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
