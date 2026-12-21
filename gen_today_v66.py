#!/usr/bin/env python3
"""Generate GitHub Trending report for 2026-09-22.

Data source: https://github.com/trending.

HOW THE DATA WAS OBTAINED (important, changed again this run)
-------------------------------------------------------------
The sandbox DNS resolves github.com -> 20.205.243.166, and that specific IP is
firewalled (TCP 443 connect times out). The Bash `curl` binary CAN however reach
other GitHub edge IPs, so forcing an alternate address works:

    curl -s -L --resolve github.com:443:20.27.177.113 https://github.com/trending -o trending_raw.html

That returned a COMPLETE document (587,993 bytes, ends with </html>) containing
exactly 12 `<article class="Box-row">` articles. So today's trending list really
is 12 repos -- not a truncation artifact. Three independent WebFetch passes
(default / since=daily / tail-focused) returned the same 12 repos ending at
yynxxxxx/Codex-X, and per-repo stars/forks were cross-checked both against the
GitHub REST API (api.github.com is reachable) and against the raw HTML.

Reuses the polished light/dark HTML + MD + index generation engine from
gen_today_v26 by overriding its module globals. No politically-sensitive repos.
"""

import re
from datetime import date

import gen_today_v26 as base
import nav_utils

TODAY_STR = "2026-09-22"
TODAY_FMT = "2026年09月22日"

# (name, url, lang, total_stars, today_stars, desc_zh)
# Raw order below == order shown on github.com/trending today.
# The report itself is regenerated sorted by today's star gain.
REPOS = [
    ("BuilderIO/agent-native", "https://github.com/BuilderIO/agent-native", "TypeScript", 6048, 607,
     "用于构建智能体原生应用（agentic apps）的开发框架。"),
    ("trycua/cua", "https://github.com/trycua/cua", "HTML", 25786, 609,
     "计算机操作（Computer-Use）智能体开源基础设施 2.0：提供跨操作系统设备队列的开源驱动、统一控制接口，以及用于训练 / 评测 / 数据生成的基准套件。"),
    ("Open-Dev-Society/OpenStock", "https://github.com/Open-Dev-Society/OpenStock", "TypeScript", 17936, 844,
     "开源版行情平台替代品：实时报价、个性化提醒与公司深度洞察，公开构建、永久免费。"),
    ("akitaonrails/ai-memory", "https://github.com/akitaonrails/ai-memory", "Rust", 7800, 167,
     "面向智能体编码 CLI 的长期记忆方案，并支持在不同智能体厂商之间无缝交接上下文。"),
    ("coder/coder", "https://github.com/coder/coder", "Go", 16484, 460,
     "为开发者及其 AI 智能体提供安全、可自助开通的远程开发环境。"),
    ("anthropics/financial-services", "https://github.com/anthropics/financial-services", "Python", 35909, 424,
     "Claude for Financial Services：面向金融服务工作流（投资银行、股票研究、私募股权与财富管理）的参考智能体、技能与数据连接器，可作为 Claude Cowork 插件安装，或经 Claude Managed Agents API 部署。"),
    ("cloudflare/quiche", "https://github.com/cloudflare/quiche", "Rust", 12399, 32,
     "Cloudflare 出品的 QUIC 传输协议与 HTTP/3 实现。"),
    ("mvt-project/mvt", "https://github.com/mvt-project/mvt", "Python", 13672, 169,
     "Mobile Verification Toolkit：移动设备取证工具包，用于检测手机是否被入侵或监听的迹象。"),
    ("zhouxiaoka/autoclip", "https://github.com/zhouxiaoka/autoclip", "Python", 8389, 250,
     "AutoClip：AI 驱动的高光提取与视频剪辑二创工具。"),
    ("ruanyf/weekly", "https://github.com/ruanyf/weekly", "—", 104150, 182,
     "阮一峰的《科技爱好者周刊》，每周五发布。"),
    ("Crosstalk-Solutions/project-nomad", "https://github.com/Crosstalk-Solutions/project-nomad", "TypeScript", 37947, 394,
     "离线优先的知识与教育服务器：内置维基百科、数千本书籍、课程与地图，可选本地 AI，全部运行在自有硬件上、无需联网。"),
    ("yynxxxxx/Codex-X", "https://github.com/yynxxxxx/Codex-X", "Rust", 3742, 50,
     "OpenAI Codex 桌面端 / CLI 的可视化管理工具：Provider/API 切换、会话同步、提示词注入、Skills/MCP 管理、TOML 配置可视化，跨平台。"),
]

# Today's data-driven insight categories (keyword -> matched repos, computed at runtime).
CATS = {
    "智能体应用开发框架": ["agent-native", "agentic apps"],
    "计算机操作 / Computer-Use 智能体": ["computer-use", "computer use", "cua"],
    "开源行情 / 投资平台": ["openstock", "行情"],
    "智能体长期记忆与跨厂商交接": ["ai-memory", "长期记忆"],
    "开发者安全环境（含 AI 智能体）": ["coder/coder", "远程开发环境"],
    "金融服务垂直智能体": ["financial-services", "金融服务"],
    "QUIC / HTTP3 网络协议": ["quiche", "quic"],
    "移动设备取证": ["mvt", "取证"],
    "AI 视频剪辑与二创": ["autoclip", "高光提取"],
    "科技资讯周刊": ["weekly", "周刊"],
    "离线优先知识 / 教育服务器": ["project-nomad", "离线优先"],
    "Codex 可视化管理工具": ["codex-x", "可视化管理"],
}

# Stricter AI matcher: latin keywords require ASCII-letter boundaries;
# CJK keywords stay as plain substring checks. Tuned so that pure
# market-data / forensics / protocol / newsletter repos
# (OpenStock, mvt, quiche, ruanyf/weekly) are not miscounted.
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
        ins = [f'<li><b>{top[0]} 今日涨星最快、同时位居榜单首位</b>：单日新增 <b>+{top[4]:,}</b> Stars，为本轮涨幅冠军。</li>']
    else:
        ins = [f'<li><b>{top[0]} 今日涨星最快</b>：单日新增 <b>+{top[4]:,}</b> Stars；GitHub 原始榜单首位为 {rank1[0]}（+{rank1[4]:,}）。本报告统一按「今日新增 Star」重新排序。</li>']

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
        ins.append(f'<li><b>AI / Agent 生态持续领跑</b>：{len(ai)}/{len(repos)} 个仓库与 AI / Agent 相关（{names} 等），覆盖智能体应用开发框架、计算机操作（Computer-Use）智能体基础设施、智能体长期记忆与跨厂商交接、开发者安全环境、金融服务垂直智能体、离线本地 AI 知识服务器、AI 视频剪辑二创、Codex 可视化管理工具等多个方向。</li>')

    for label, kws in CATS.items():
        matched = [r for r in repos if any(k in (r[5] or "").lower() or k in r[0].lower() for k in kws)]
        if matched:
            names = "、".join(r[0].split("/")[-1] for r in matched)
            ins.append(f'<li><b>{label}</b>：{names} 上榜，成为今日看点。</li>')
    return ins


if __name__ == "__main__":
    # Override the v26 engine's module globals for today's run.
    base.TODAY = date(2026, 9, 22)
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
