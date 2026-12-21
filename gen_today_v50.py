#!/usr/bin/env python3
"""Generate GitHub Trending report for 2026-09-01.

Direct egress to github.com is blocked in the sandbox, so Trending data is
fetched via WebFetch (two independent passes returned identical lists of 16
repositories in the same order and with the same per-day star counts,
confirming completeness). Reuses the polished light/dark HTML + MD + index
generation engine from gen_today_v26 by overriding its module globals.
"""

import re
from datetime import date

import gen_today_v26 as base
import nav_utils

TODAY_STR = "2026-09-01"
TODAY_FMT = "2026年09月01日"

# (name, url, lang, total_stars, today_stars, desc_zh)
REPOS = [
    ("THU-MAIC/OpenMAIC", "https://github.com/THU-MAIC/OpenMAIC", "TypeScript", 27199, 2824,
     "开放式多智能体互动课堂（Open Multi-Agent Interactive Classroom）：一键获得沉浸式的多智能体学习体验，让多个 AI 角色同台讲授与互动。"),
    ("tt-a1i/archify", "https://github.com/tt-a1i/archify", "JavaScript", 38880, 3991,
     "一个 Agent 技能：用自包含、可高清导出且带动效的 HTML 生成美观、可验证的架构图、工作流图、时序图、数据流图与生命周期图。"),
    ("K-Dense-AI/scientific-agent-skills", "https://github.com/K-Dense-AI/scientific-agent-skills", "Python", 40765, 1980,
     "把任意 AI 智能体变成 AI 科学家：面向科学的头号 Agent Skills 库，已被全球 19 万+ 科学家使用；含 165 个即用技能 + 100+ 科学数据库（生物 / 化学 / 医学 / 药物发现），兼容 Cursor、Claude Code、Codex、Pi、Antigravity 与开放的 Agent Skills 标准。"),
    ("k1tbyte/Wand-Enhancer", "https://github.com/k1tbyte/Wand-Enhancer", "C#", 23399, 582,
     "面向 Wand（WeMod）应用的高级 UX 与互操作性增强扩展。"),
    ("jingyaogong/minimind", "https://github.com/jingyaogong/minimind", "Python", 56160, 495,
     "仅需 2 小时即可从零训练一个 64M 参数的大语言模型。"),
    ("zhaoxuya520/reverse-skill", "https://github.com/zhaoxuya520/reverse-skill", "PowerShell", 33179, 1401,
     "逆向工程 / 授权渗透测试 / 安全研究技能路由包：AI 自动路由 + 按需自举工具链 + 自动进化经验库，支持 Claude Code、Kiro、Cursor、Cline 等代码 AI 客户端。"),
    ("every-app/open-seo", "https://github.com/every-app/open-seo", "TypeScript", 15779, 610,
     "Semrush 与 Ahrefs 的开源替代品：把付费 SEO 工具箱（关键词研究、竞品分析、站点审计）变成可自托管的开源方案。"),
    ("p-e-w/heretic", "https://github.com/p-e-w/heretic", "Python", 29671, 537,
     "全自动移除语言模型的内容审查机制：无需手工调参，自动定位并剥离模型内置的拒答方向。"),
    ("affaan-m/ECC", "https://github.com/affaan-m/ECC", "JavaScript", 245265, 512,
     "面向智能体 harness 的性能优化系统：为 Claude Code、Codex、Opencode、Cursor 等提供技能、直觉、记忆、安全与研究优先的开发范式。"),
    ("handsomestWei/patent-disclosure-skill", "https://github.com/handsomestWei/patent-disclosure-skill", "Python", 6253, 571,
     "中国专利 .skill：专利点挖掘与交底书（发明 / 实用新型 / 外观设计）编写，通俗解读专利、嗅探政策动向、辅助审查意见答复。"),
    ("majd/ipatool", "https://github.com/majd/ipatool", "Go", 10556, 373,
     "命令行工具：从 App Store 搜索并下载 iOS、iPadOS、tvOS 与 visionOS 的应用包（ipa 文件）。"),
    ("pollen-robotics/microduck_rl", "https://github.com/pollen-robotics/microduck_rl", "Python", 1154, 385,
     "Microduck 机器人的强化学习训练环境（基于 mjlab），面向具身智能的仿真与策略训练。"),
    ("firecrawl/pdf-inspector", "https://github.com/firecrawl/pdf-inspector", "Rust", 17386, 228,
     "用 Rust 编写的高性能 PDF 检测、分类与文本提取库：智能识别扫描件与原生文本 PDF，从而实现智能化的路由决策。"),
    ("checkstyle/checkstyle", "https://github.com/checkstyle/checkstyle", "Java", 9420, 198,
     "Checkstyle：帮助程序员写出符合编码规范的 Java 代码的开发工具，默认支持 Google Java Style Guide 与 Sun Code Conventions，且高度可配置。"),
    ("kaifcodec/user-scanner", "https://github.com/kaifcodec/user-scanner", "Python", 4270, 93,
     "二合一邮箱与用户名 OSINT 工具套件：仅凭一个邮箱或用户名即可深度抽取数据，覆盖 465+ 个持续维护的扫描渠道（175+ 邮箱 / 290+ 用户名），用于安全研究、事件调查与数字足迹追踪。"),
    ("Osmantic/ODS", "https://github.com/Osmantic/ODS", "Python", 5518, 77,
     "把你的 PC、Mac 或 Linux 主机变成一台 AI 服务器：LLM 推理、聊天界面、语音、智能体、工作流、RAG 与图像生成一应俱全。"),
]

# Today's data-driven insight categories (keyword -> matched repos, computed at runtime).
CATS = {
    "Agent 技能生态（架构图 / 科研 / 专利）": ["skill", "技能"],
    "多智能体互动课堂": ["多智能体互动课堂", "openmaic"],
    "从零训练大模型": ["从零训练", "minimind", "64m 参数"],
    "个人 AI 服务器一体化栈": ["ai 服务器", "ods", "图像生成"],
    "大模型去审查（Censorship Removal）": ["审查", "censorship", "heretic"],
    "智能体 harness 性能优化": ["harness", "ecc", "性能优化系统"],
    "逆向工程与安全研究": ["逆向", "渗透", "reverse-skill", "安全研究"],
    "OSINT 数字足迹侦查": ["osint", "user-scanner", "数字足迹"],
    "开源 SEO 工具（Semrush / Ahrefs 替代）": ["semrush", "ahrefs", "open-seo"],
    "PDF 文档解析与智能路由": ["pdf", "pdf-inspector"],
    "具身智能与强化学习训练环境": ["强化学习", "microduck"],
    "iOS 应用包获取工具": ["app store", "ipa 文件", "ipatool"],
    "游戏工具增强与互操作": ["wemod", "wand-enhancer"],
    "经典基础设施回归": ["coding standard", "checkstyle"],
}


# Stricter AI matcher: latin keywords require ASCII-letter boundaries;
# CJK keywords stay as plain substring checks (consistent with v32/v39-v49).
_LATIN_KW = ["ai", "agent", "llm", "gpt", "claude", "codex", "copilot",
             "machine learning", "mcp", "skill", "skills", "rag", "trading", "foundation"]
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
        ins.append(f'<li><b>AI / Agent 生态持续领跑</b>：{len(ai)}/{len(repos)} 个仓库与 AI / Agent 相关（{names} 等），覆盖多智能体课堂、架构图技能、科研技能库、模型去审查、个人 AI 服务器等多个方向。</li>')

    for label, kws in CATS.items():
        matched = [r for r in repos if any(k in (r[5] or "").lower() or k in r[0].lower() for k in kws)]
        if matched:
            names = "、".join(r[0].split("/")[-1] for r in matched)
            ins.append(f'<li><b>{label}</b>：{names} 上榜，成为今日看点。</li>')
    return ins


if __name__ == "__main__":
    # Override the v26 engine's module globals for today's run.
    base.TODAY = date(2026, 9, 1)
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
    import glob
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
