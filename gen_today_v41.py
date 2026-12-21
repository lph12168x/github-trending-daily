#!/usr/bin/env python3
"""Generate GitHub Trending report for 2026-08-19.

Direct egress to github.com is blocked in the sandbox, so Trending data is
fetched via WebFetch (two independent passes returned identical lists of 13
repositories in the same order, confirming completeness). Reuses the polished
light/dark HTML + MD + index generation engine from gen_today_v26 by
overriding its module globals.
"""

import glob
import re
from datetime import date

import gen_today_v26 as base
import nav_utils

TODAY_STR = "2026-08-19"
TODAY_FMT = "2026年08月19日"

# (name, url, lang, total_stars, today_stars, desc_zh)
REPOS = [
    ("harry0703/MoneyPrinterTurbo", "https://github.com/harry0703/MoneyPrinterTurbo", "Python", 108533, 2304,
     "利用 AI 大模型和自动化工作流，根据主题或关键词一键生成高清短视频，是 AI 视频创作方向持续走热的代表项目。"),
    ("public-apis/public-apis", "https://github.com/public-apis/public-apis", "Python", 464561, 1005,
     "免费 API 集合清单：汇总大量可公开调用的免费接口，是开发者常备的参考资源，今日重回榜单前列。"),
    ("mukul975/Anthropic-Cybersecurity-Skills", "https://github.com/mukul975/Anthropic-Cybersecurity-Skills", "Python", 29193, 730,
     "817 个面向 AI 智能体的结构化网络安全技能，映射到 MITRE ATT&CK、NIST CSF 2.0 等 6 大框架，兼容 Claude Code、Copilot、Codex、Cursor、Gemini CLI 等 20+ 平台。"),
    ("akitaonrails/ai-memory", "https://github.com/akitaonrails/ai-memory", "Rust", 2724, 648,
     "为 AI 编码 CLI 提供长期记忆方案，并支持不同智能体厂商之间的上下文交接（handoff）。"),
    ("bojieli/ai-agent-book", "https://github.com/bojieli/ai-agent-book", "Python", 39111, 543,
     "《深入理解 AI Agent：设计原理与工程实践》（李博杰 著）开源主仓库：全书正文、编译版 PDF 与按章配套代码。"),
    ("genlayerlabs/genlayer-project-boilerplate", "https://github.com/genlayerlabs/genlayer-project-boilerplate", "TypeScript", 15942, 535,
     "GenLayer 意图驱动区块链的项目脚手架（按仓库名归类；页面描述暂缺）。"),
    ("agalwood/Motrix", "https://github.com/agalwood/Motrix", "TypeScript", 53663, 609,
     "全功能下载管理器：支持 HTTP、FTP、BitTorrent、Magnet 等多种协议，界面美观、跨平台易用。"),
    ("chaitanyagiri/munder-difflin", "https://github.com/chaitanyagiri/munder-difflin", "TypeScript", 2032, 306,
     "本地多智能体编排框架（local multi-agent harness）：在本地运行多个 AI 智能体协作完成任务。"),
    ("basecamp/omarchy", "https://github.com/basecamp/omarchy", "Shell", 26425, 356,
     "美观、现代且「有主见」的 Linux 桌面配置方案（Basecamp 出品）。"),
    ("jundot/omlx", "https://github.com/jundot/omlx", "Python", 19395, 370,
     "面向 Apple Silicon 的 LLM 推理服务器，支持连续批处理与 SSD 缓存，通过 macOS 菜单栏管理。"),
    ("volcengine/OpenViking", "https://github.com/volcengine/OpenViking", "Python", 29376, 213,
     "面向 AI 智能体的自演化上下文数据库：统一管理智能体记忆、知识 RAG 与技能（火山引擎开源）。"),
    ("OpenCut-app/OpenCut", "https://github.com/OpenCut-app/OpenCut", "TypeScript", 84780, 192,
     "开源剪映（CapCut）替代品：免费、跨平台的视频剪辑工具。"),
    ("NawfalMotii79/PLFM_RADAR", "https://github.com/NawfalMotii79/PLFM_RADAR", "PLSQL", 24300, 192,
     "开源低成本 10.5 GHz PLFM 相控阵雷达系统。"),
]

# Today's data-driven insight categories (keyword -> matched repos, computed at runtime).
CATS = {
    "AI 短视频生成": ["ai 大模型", "短视频", "video", "short video", "money printer", "自动化工作流"],
    "本地多智能体工具": ["multi-agent", "multi agent", "agent harness", "harness", "munder"],
    "智能体记忆与知识库": ["long term memory", "agent memory", "knowledge rag", "handoff", "ai-memory", "openviking", "rag"],
    "AI 网络安全技能库": ["cybersecurity skills", "mitre", "security skill", "anthropic-cybersecurity", "网络安全"],
    "免费 API 合集": ["free apis", "public-apis", "api"],
    "现代 Linux 配置": ["linux", "omarchy"],
    "全功能下载管理器": ["download manager", "motrix"],
    "开源相控阵雷达系统": ["radar", "phased array", "plfm"],
    "LLM 推理服务": ["llm inference", "inference server", "apple silicon", "omlx", "llm"],
    "AI Agent 开源书": ["ai agent", "深入理解", "agent book", "ai-agent-book", "设计原理"],
    "Web3 意图区块链脚手架": ["genlayer", "boilerplate", "blockchain", "intent"],
    "开源剪映替代": ["capcut", "open-source capcut", "opencut"],
}


# Stricter AI matcher: latin keywords require ASCII-letter boundaries;
# CJK keywords stay as plain substring checks (consistent with v32/v39/v40).
_LATIN_KW = ["ai", "agent", "llm", "gpt", "claude", "codex", "copilot",
             "machine learning", "mcp", "skill", "rag", "chat"]
_CJK_KW = ["智能体", "大模型", "模型", "视觉", "智能", "情报", "监测"]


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
        themes = "、".join(list(CATS.keys())[:6])
        ins.append(f'<li><b>AI / Agent 生态持续领跑</b>：{len(ai)}/{len(repos)} 个仓库与 AI / Agent 相关（{names} 等），覆盖{themes}等多个方向。</li>')

    for label, kws in CATS.items():
        matched = [r for r in repos if any(k in (r[5] or "").lower() or k in r[0].lower() for k in kws)]
        if matched:
            names = "、".join(r[0].split("/")[-1] for r in matched)
            ins.append(f'<li><b>{label}</b>：{names} 上榜，成为今日看点。</li>')
    return ins


if __name__ == "__main__":
    # Override the v26 engine's module globals for today's run.
    base.TODAY = date(2026, 8, 19)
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
