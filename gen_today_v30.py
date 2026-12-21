#!/usr/bin/env python3
"""Generate GitHub Trending report for 2026-08-03.

Data fetched from https://github.com/trending via WebFetch (direct egress to
github.com is blocked in the sandbox: WinError 10054, connection forcibly
closed on all 3 urllib retries). Two independent WebFetch calls returned an
identical, consistent set of 15 repos. Reuses the polished light/dark HTML +
MD + index generation engine from gen_today_v26 by overriding its module
globals (TODAY, REPOS, insight categories).

New this run: added Crystal + Markdown to LANG_COLORS (first appearance).
"""

import glob
from datetime import date

import gen_today_v26 as base
import nav_utils

TODAY_STR = "2026-08-03"
TODAY_FMT = "2026年08月03日"

# Languages appearing for the first time -> official GitHub linguist colors.
base.LANG_COLORS.setdefault("Crystal", "#000100")
base.LANG_COLORS.setdefault("Markdown", "#083FA1")

# (name, url, lang, total_stars, today_stars, desc_zh)
REPOS = [
    ("microsoft/AI-For-Beginners", "https://github.com/microsoft/AI-For-Beginners", "Jupyter Notebook", 59335, 2629,
     "微软官方 AI 入门课程：12 周 24 节课，人人都能学的人工智能公开课。"),
    ("zhaoxuya520/reverse-skill", "https://github.com/zhaoxuya520/reverse-skill", "PowerShell", 13821, 1141,
     "逆向工程 / 授权渗透测试 / 安全研究技能路由包：AI 自动路由 + 按需自举工具链 + 自动进化经验库，支持 Claude Code、Kiro、Cursor、Cline 等编码 AI 客户端。"),
    ("lyogavin/airllm", "https://github.com/lyogavin/airllm", "Jupyter Notebook", 25802, 819,
     "AirLLM：仅用单张 4GB 显存的 GPU 即可完成 70B 大模型推理。"),
    ("codecrafters-io/build-your-own-x", "https://github.com/codecrafters-io/build-your-own-x", "Markdown", 535021, 674,
     "从零开始亲手重建你最喜爱的技术，在造轮子中精通编程。"),
    ("Panniantong/Agent-Reach", "https://github.com/Panniantong/Agent-Reach", "Python", 64852, 659,
     "给你的 AI 智能体一双看遍全网的眼睛：一个 CLI 即可读取与搜索 Twitter、Reddit、YouTube、GitHub、B 站、小红书，零 API 费用。"),
    ("TencentCloud/TencentDB-Agent-Memory", "https://github.com/TencentCloud/TencentDB-Agent-Memory", "TypeScript", 11191, 602,
     "腾讯云团队级 AI 智能体记忆中枢：把对话、文档与代码沉淀为对话记忆、技能、LLM-Wiki、代码图谱四类可复用记忆资产，跨智能体与框架进行治理、共享与装配。"),
    ("microsoft/generative-ai-for-beginners", "https://github.com/microsoft/generative-ai-for-beginners", "Jupyter Notebook", 114875, 588,
     "21 节课，带你从零开始用生成式 AI 构建应用。"),
    ("usekaneo/kaneo", "https://github.com/usekaneo/kaneo", "TypeScript", 6254, 496,
     "开源项目管理工具：只保留你需要的功能，为你所用而不是与你作对。"),
    ("esengine/DeepSeek-Reasonix", "https://github.com/esengine/DeepSeek-Reasonix", "Go", 29181, 333,
     "DeepSeek 原生的终端 AI 编码智能体，围绕前缀缓存（prefix-cache）稳定性设计，可长期常驻运行。"),
    ("iv-org/invidious", "https://github.com/iv-org/invidious", "Crystal", 22019, 305,
     "Invidious：YouTube 的开源替代前端，隐私优先、无广告无追踪。"),
    ("different-ai/openwork", "https://github.com/different-ai/openwork", "TypeScript", 20402, 280,
     "Claude Cowork 的开源替代品（由 opencode 驱动）。"),
    ("mvanhorn/last30days-skill", "https://github.com/mvanhorn/last30days-skill", "Python", 56922, 206,
     "AI 智能体研究技能：跨 Reddit、X、YouTube、HN、Polymarket 与全网调研任意话题，并综合生成有据可依的总结。"),
    ("NomaDamas/k-skill", "https://github.com/NomaDamas/k-skill", "JavaScript", 6909, 177,
     "为韩语用户打造的 AI 智能体技能合集，让智能体更懂韩国本地语境。"),
    ("antirez/ds4", "https://github.com/antirez/ds4", "C", 20051, 139,
     "Redis 作者 antirez 出品：DeepSeek 4 Flash 与 PRO 的本地大模型推理引擎，支持 Metal、CUDA 与 ROCm。"),
    ("HarbourMasters/Lighthouse", "https://github.com/HarbourMasters/Lighthouse", "C", 234, 65,
     "Harbour Masters 团队推出的《Banjo-Kazooie》（班卓熊大冒险）N64 原生跨平台移植版，支持 Windows / Linux / macOS。"),
]

# Today's data-driven insight categories.
CATS = {
    "AI 入门与生成式 AI 课程": ["ai 入门", "生成式 ai"],
    "安全逆向与渗透技能": ["逆向工程", "渗透测试", "安全研究"],
    "大模型本地推理": ["大模型推理", "推理引擎"],
    "智能体记忆与技能生态": ["记忆中枢", "技能合集", "研究技能", "技能路由"],
    "AI 编码智能体": ["编码智能体", "opencode", "cowork"],
    "全网数据采集智能体": ["看遍全网", "小红书"],
    "隐私优先开源前端": ["替代前端", "无广告无追踪"],
    "开源项目管理": ["项目管理"],
    "经典自学仓库": ["造轮子", "亲手重建"],
    "复古游戏移植": ["banjo", "移植版", "n64"],
}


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

    ai = sorted([r for r in repos if base._ai_match(r)], key=lambda r: (r[4], r[3]), reverse=True)
    if len(ai) >= 2:
        names = "、".join(r[0].split("/")[-1] for r in ai[:10])
        ins.append(f'<li><b>AI / Agent 生态持续领跑</b>：{len(ai)}/{len(repos)} 个仓库与 AI / Agent 相关（{names} 等），在 AI 教育、智能体记忆、安全技能、本地推理、编码智能体等方向多点开花。</li>')

    for label, kws in CATS.items():
        matched = [r for r in repos if any(k in (r[5] or "").lower() or k in r[0].lower() for k in kws)]
        if matched:
            names = "、".join(r[0].split("/")[-1] for r in matched)
            ins.append(f'<li><b>{label}</b>：{names} 上榜，成为今日看点。</li>')
    return ins


if __name__ == "__main__":
    # Override the v26 engine's module globals for today's run.
    base.TODAY = date(2026, 8, 3)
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
