#!/usr/bin/env python3
"""Generate GitHub Trending report for 2026-09-20.

Data fetched from https://github.com/trending via WebFetch (direct egress to
github.com is blocked in the sandbox). Three independent WebFetch passes
(default / since=daily / tail-focused) all returned a consistent set of 15
repos ending at yynxxxxx/Codex-X (deterministic markdown-stage truncation,
the known WebFetch limitation). "X stars today" values were consistent across
all passes. No politically-sensitive repos.
Reuses the polished light/dark HTML + MD + index generation engine from
gen_today_v26 by overriding its module globals.
"""

import re
from datetime import date

import gen_today_v26 as base
import nav_utils

TODAY_STR = "2026-09-20"
TODAY_FMT = "2026年09月20日"

# (name, url, lang, total_stars, today_stars, desc_zh)
REPOS = [
    ("cloudflare/security-audit-skill", "https://github.com/cloudflare/security-audit-skill", "JavaScript", 16637, 3155,
     "Cloudflare 出品的编码智能体技能：多阶段安全审计流程，产出可被独立验证、机器可读的发现结果。"),
    ("trycua/cua", "https://github.com/trycua/cua", "HTML", 24568, 859,
     "计算机操作（Computer-Use）智能体的开源基础设施：跨操作系统设备队列驱动、控制接口，以及用于训练 / 评测 / 数据生成的基准套件。"),
    ("addyosmani/agent-skills", "https://github.com/addyosmani/agent-skills", "JavaScript", 97135, 556,
     "面向 AI 编码智能体的生产级软件工程技能集。"),
    ("coder/coder", "https://github.com/coder/coder", "Go", 15669, 402,
     "为开发者及其 AI 智能体提供安全、可自助开通的云端开发环境。"),
    ("anthropics/claude-code", "https://github.com/anthropics/claude-code", "TypeScript", 146769, 483,
     "Claude Code：住在终端里的智能体编码工具，理解你的代码库，用自然语言指令执行例行任务、解释复杂代码、处理 git 工作流，让你写代码更快。"),
    ("Open-Dev-Society/OpenStock", "https://github.com/Open-Dev-Society/OpenStock", "TypeScript", 16185, 472,
     "开源版行情平台替代品：实时报价、个性化提醒与公司深度洞察，永久免费、公开构建。"),
    ("higgsfield-ai/higgsfield", "https://github.com/higgsfield-ai/higgsfield", "Jupyter Notebook", 5014, 196,
     "容错、高可扩展的 GPU 编排与机器学习框架，面向数十亿至数万亿参数的大模型训练。"),
    ("docling-project/docling", "https://github.com/docling-project/docling", "Python", 67159, 129,
     "让文档为生成式 AI 做好准备：把 PDF / Office 文档解析为结构化数据，并完成版面与表格识别。"),
    ("cloudflare/quiche", "https://github.com/cloudflare/quiche", "Rust", 12053, 31,
     "Cloudflare 出品的 QUIC 传输协议与 HTTP/3 的 Rust 实现。🥧"),
    ("asciimoo/hister", "https://github.com/asciimoo/hister", "Go", 5286, 420,
     "属于你自己的搜索引擎：在本地为浏览历史与书签建立私有索引并全文检索。"),
    ("ruanyf/weekly", "https://github.com/ruanyf/weekly", "Markdown", 103320, 98,
     "科技爱好者周刊，每周五发布。"),
    ("ZuodaoTech/everyone-can-use-english", "https://github.com/ZuodaoTech/everyone-can-use-english", "TypeScript", 37920, 48,
     "人人都能用英语：面向中文用户的开源英语学习项目。"),
    ("anthropics/knowledge-work-plugins", "https://github.com/anthropics/knowledge-work-plugins", "Python", 25166, 281,
     "Anthropic 开源插件库，主要面向知识工作者在 Claude Cowork 中使用。"),
    ("cactus-compute/needle", "https://github.com/cactus-compute/needle", "Python", 11656, 234,
     "面向微型设备的自动化基础模型：2-bit、仅 8–29 MB，可在手机、可穿戴、智能家居、机器人、汽车与单片机上完成工具调用、结构化抽取与嵌入。"),
    ("yynxxxxx/Codex-X", "https://github.com/yynxxxxx/Codex-X", "Rust", 3447, 32,
     "OpenAI Codex 桌面端 / CLI 的可视化管理工具：Provider / API 切换、会话同步、提示词注入、Skills / MCP 管理、TOML 配置可视化，跨平台。"),
]

# Today's data-driven insight categories (keyword -> matched repos, computed at runtime).
CATS = {
    "编码智能体安全审计技能": ["security-audit", "安全审计"],
    "计算机操作 / Computer-Use 智能体": ["computer-use", "computer use", "cua"],
    "AI 编码工程技能集": ["agent-skills", "技能集"],
    "开发者安全环境": ["coder/coder", "安全环境"],
    "终端智能体编码工具": ["claude-code", "终端里的智能体"],
    "开源行情 / 投资平台": ["openstock", "行情"],
    "GPU 编排 / 大模型训练框架": ["higgsfield", "gpu 编排"],
    "文档解析 / RAG 预处理": ["docling", "文档为生成式"],
    "QUIC / HTTP/3 网络协议": ["quiche", "quic"],
    "本地私有搜索引擎": ["hister", "搜索引擎"],
    "科技爱好者周刊": ["ruanyf/weekly", "科技爱好者周刊"],
    "开源英语学习工具": ["everyone-can-use-english", "英语学习"],
    "知识工作者插件": ["knowledge-work-plugins", "知识工作者"],
    "端侧微型模型 / 自动化基础模型": ["needle", "微型设备"],
    "Codex 可视化管理工具": ["codex-x", "codex"],
}

# Stricter AI matcher: latin keywords require ASCII-letter boundaries;
# CJK keywords stay as plain substring checks. Tuned so that pure
# finance / networking / search / weekly / language-learning tools
# (OpenStock, quiche, hister, ruanyf/weekly, everyone-can-use-english) are not miscounted.
_LATIN_KW = ["ai", "agent", "llm", "gpt", "claude", "codex", "machine learning", "mcp",
             "skill", "skills", "rag", "model", "voice", "research", "decompiler"]
_CJK_KW = ["智能体", "大模型", "模型", "智能", "语音"]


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
    rank1 = REPOS[0]
    if top[0] == rank1[0]:
        ins = [f'<li><b>{top[0]} 今日涨星最快、同时位居榜单首位</b>：单日新增 <b>+{top[4]:,}</b> Stars，为今日唯一突破三千的门面项目。</li>']
    else:
        ins = [f'<li><b>{top[0]} 今日涨星最快</b>：单日新增 <b>+{top[4]:,}</b> Stars 居首，榜单首位则为 {rank1[0]}（+{rank1[4]:,}）。</li>']

    lang_repos = [r[0].split("/")[-1] for r in repos if r[2] in top_langs]
    if len(top_langs) > 1:
        ins.append(f'<li><b>多语言并驾齐驱</b>：{"、".join(top_langs)} 各占据 {max_cnt} 个 Trending 席位，并列第一（{"、".join(lang_repos[:10])} 等）。</li>')
    else:
        ins.append(f'<li><b>{top_langs[0]} 最为活跃</b>：占据 {max_cnt}/{len(repos)} 个 Trending 席位（{"、".join(lang_repos[:10])} 等）。</li>')

    runner = repos[1]
    ins.append(f'<li><b>涨势第二、三名</b>：{runner[0]}（+{runner[4]:,}）与 {repos[2][0]}（+{repos[2][4]:,}）紧随其后，与涨星冠军共同构成今日第一梯队。</li>')

    ai = sorted([r for r in repos if _ai_match(r)], key=lambda r: (r[4], r[3]), reverse=True)
    if len(ai) >= 2:
        names = "、".join(r[0].split("/")[-1] for r in ai[:10])
        ins.append(f'<li><b>AI / Agent 生态持续领跑</b>：{len(ai)}/{len(repos)} 个仓库与 AI / Agent 相关（{names} 等），覆盖编码智能体安全审计技能、计算机操作智能体基础设施、AI 编码工程技能集、终端智能体编码工具、开发者安全环境、GPU 编排与大模型训练框架、文档解析与 RAG 预处理、知识工作者插件、端侧微型自动化模型、Codex 可视化管理工具等多个方向。</li>')

    for label, kws in CATS.items():
        matched = [r for r in repos if any(k in (r[5] or "").lower() or k in r[0].lower() for k in kws)]
        if matched:
            names = "、".join(r[0].split("/")[-1] for r in matched)
            ins.append(f'<li><b>{label}</b>：{names} 上榜，成为今日看点。</li>')
    return ins


if __name__ == "__main__":
    # Override the v26 engine's module globals for today's run.
    base.TODAY = date(2026, 9, 20)
    base.TODAY_STR = TODAY_STR
    base.TODAY_FMT = TODAY_FMT
    base.REPOS = REPOS
    base.LANG_COLORS.setdefault("Markdown", "#083FA1")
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
