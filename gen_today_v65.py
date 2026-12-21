#!/usr/bin/env python3
"""Generate GitHub Trending report for 2026-09-21.

Data source: https://github.com/trending. This run the sandbox could reach
github.com directly via curl (TLS egress worked this time), so the raw HTML was
downloaded and parsed with a real DOM-ish regex parser instead of relying on
WebFetch's markdown conversion. Three independent WebFetch passes (default /
since=daily / tail-focused) returned the exact same 13 repos, and the curl HTML
is a complete document (ends with </html>) containing exactly 13 Box-row
articles -- so 13 is the true page count today, not a truncation artifact.
Star counts were cross-checked between curl HTML and WebFetch and agree.
No politically-sensitive repos.
Reuses the polished light/dark HTML + MD + index generation engine from
gen_today_v26 by overriding its module globals.
"""

import re
from datetime import date

import gen_today_v26 as base
import nav_utils

TODAY_STR = "2026-09-21"
TODAY_FMT = "2026年09月21日"

# (name, url, lang, total_stars, today_stars, desc_zh)
REPOS = [
    ("affaan-m/ECC", "https://github.com/affaan-m/ECC", "JavaScript", 263914, 826,
     "智能体 harness（运行框架）性能优化系统：为 Claude Code、Codex、Opencode、Cursor 等提供技能、本能、记忆、安全与研究优先的开发范式。"),
    ("BuilderIO/agent-native", "https://github.com/BuilderIO/agent-native", "TypeScript", 5352, 98,
     "用于构建智能体应用（agentic apps）的开发框架。"),
    ("cloudflare/security-audit-skill", "https://github.com/cloudflare/security-audit-skill", "JavaScript", 18215, 2428,
     "Cloudflare 出品的编码智能体技能：多阶段安全审计流程，产出可被独立验证、机器可读的发现结果。"),
    ("trycua/cua", "https://github.com/trycua/cua", "HTML", 25270, 1018,
     "计算机操作（Computer-Use）智能体开源基础设施 2.0：跨操作系统设备队列驱动、统一控制接口，以及用于训练 / 评测 / 数据生成的基准套件。"),
    ("anthropics/financial-services", "https://github.com/anthropics/financial-services", "Python", 35458, 260,
     "Claude for Financial Services：面向金融服务场景（投资银行、股票研究、私募股权与财富管理）的参考智能体、技能与数据连接器，可作为 Claude Cowork 插件或经 Managed Agents API 部署。"),
    ("paperless-ngx/paperless-ngx", "https://github.com/paperless-ngx/paperless-ngx", "Python", 45640, 57,
     "社区驱动的增强版文档管理系统：扫描、索引并归档你的全部文档。"),
    ("anthropics/claude-code", "https://github.com/anthropics/claude-code", "TypeScript", 147221, 419,
     "Claude Code：住在终端里的智能体编码工具，理解你的代码库，用自然语言指令执行例行任务、解释复杂代码、处理 git 工作流，让你写代码更快。"),
    ("mihail911/modern-software-dev-assignments", "https://github.com/mihail911/modern-software-dev-assignments", "Python", 4622, 172,
     "斯坦福大学 CS146S《现代软件开发》（2026/2025 秋季）课程作业仓库。"),
    ("higgsfield-ai/higgsfield", "https://github.com/higgsfield-ai/higgsfield", "Jupyter Notebook", 5450, 465,
     "容错、高可扩展的 GPU 编排与机器学习框架，面向数十亿至数万亿参数的大模型训练。"),
    ("Open-Dev-Society/OpenStock", "https://github.com/Open-Dev-Society/OpenStock", "TypeScript", 16968, 755,
     "开源版行情平台替代品：实时报价、个性化提醒与公司深度洞察，永久免费、公开构建。"),
    ("coder/coder", "https://github.com/coder/coder", "Go", 16126, 379,
     "为开发者及其 AI 智能体提供安全、可自助开通的云端开发环境。"),
    ("vercel-labs/json-render", "https://github.com/vercel-labs/json-render", "TypeScript", 17472, 291,
     "生成式 UI（Generative UI）框架：用 JSON 描述界面，由模型实时生成渲染结果。"),
    ("addyosmani/agent-skills", "https://github.com/addyosmani/agent-skills", "JavaScript", 97793, 736,
     "面向 AI 编码智能体的生产级软件工程技能集。"),
]

# Today's data-driven insight categories (keyword -> matched repos, computed at runtime).
CATS = {
    "智能体 harness 性能优化": ["ecc", "harness"],
    "智能体应用开发框架": ["agent-native", "agentic apps"],
    "编码智能体安全审计技能": ["security-audit", "安全审计"],
    "计算机操作 / Computer-Use 智能体": ["computer-use", "computer use", "cua"],
    "金融服务垂直智能体": ["financial-services", "金融服务"],
    "自托管文档管理系统": ["paperless", "文档管理系统"],
    "终端智能体编码工具": ["claude-code", "终端里的智能体"],
    "高校课程作业仓库": ["cs146s", "课程作业"],
    "GPU 编排 / 大模型训练框架": ["higgsfield", "gpu 编排"],
    "开源行情 / 投资平台": ["openstock", "行情"],
    "开发者安全环境": ["coder/coder", "云端开发环境"],
    "生成式 UI 框架": ["json-render", "生成式 ui"],
    "AI 编码工程技能集": ["agent-skills", "技能集"],
}

# Stricter AI matcher: latin keywords require ASCII-letter boundaries;
# CJK keywords stay as plain substring checks. Tuned so that pure
# document-management / course-material / finance-tool repos
# (paperless-ngx, modern-software-dev-assignments, OpenStock) are not miscounted.
_LATIN_KW = ["ai", "agent", "llm", "gpt", "claude", "codex", "machine learning", "mcp",
             "skill", "skills", "rag", "model", "voice", "research", "decompiler",
             "generative ui"]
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
        ins = [f'<li><b>{top[0]} 今日涨星最快、同时位居榜单首位</b>：单日新增 <b>+{top[4]:,}</b> Stars，为本轮唯一突破两千的项目。</li>']
    else:
        ins = [f'<li><b>{top[0]} 今日涨星最快</b>：单日新增 <b>+{top[4]:,}</b> Stars，是本轮唯一突破两千的项目；GitHub 原始榜单首位为 {rank1[0]}（+{rank1[4]:,}）。本报告统一按「今日新增 Star」重新排序。</li>']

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
        ins.append(f'<li><b>AI / Agent 生态持续领跑</b>：{len(ai)}/{len(repos)} 个仓库与 AI / Agent 相关（{names} 等），覆盖智能体运行框架性能优化、编码智能体安全审计技能、计算机操作（Computer-Use）智能体基础设施、金融服务垂直智能体、终端智能体编码工具、GPU 编排与大模型训练框架、生成式 UI、AI 编码工程技能集等多个方向。</li>')

    for label, kws in CATS.items():
        matched = [r for r in repos if any(k in (r[5] or "").lower() or k in r[0].lower() for k in kws)]
        if matched:
            names = "、".join(r[0].split("/")[-1] for r in matched)
            ins.append(f'<li><b>{label}</b>：{names} 上榜，成为今日看点。</li>')
    return ins


if __name__ == "__main__":
    # Override the v26 engine's module globals for today's run.
    base.TODAY = date(2026, 9, 21)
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
