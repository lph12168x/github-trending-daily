#!/usr/bin/env python3
"""Generate GitHub Trending report for 2026-09-17.

Data fetched from https://github.com/trending via WebFetch (direct egress to
github.com is blocked in the sandbox). Three independent WebFetch passes
(default / since=daily / tail-focused) all returned an identical, consistent
set of 21 repos; numbers cross-validated (majority vote on total stars, the
"X stars today" values byte-identical across all three passes). No truncation
this time -- the tail-focused pass confirmed the page ends at affaan-m/ECC.
No politically-sensitive repos.  Reuses the polished light/dark HTML + MD +
index generation engine from gen_today_v26 by overriding its module globals.
"""

import re
from datetime import date

import gen_today_v26 as base
import nav_utils

TODAY_STR = "2026-09-17"
TODAY_FMT = "2026年09月17日"

# (name, url, lang, total_stars, today_stars, desc_zh)
REPOS = [
    ("alibaba/open-code-review", "https://github.com/alibaba/open-code-review", "Go", 32395, 3231,
     "阿里巴巴开源、经大规模实战验证的高效代码审查工具：确定性流水线 + LLM Agent 混合架构，行级精准评论，内置多语言规则集（NPE、线程安全、XSS、SQL 注入），兼容 OpenAI 与 Anthropic。"),
    ("cloudflare/security-audit-skill", "https://github.com/cloudflare/security-audit-skill", "JavaScript", 7633, 927,
     "Cloudflare 出品的编码智能体安全审计技能：多阶段安全审计流程，产出可被独立验证、机器可读的发现结果。"),
    ("JustVugg/colibri", "https://github.com/JustVugg/colibri", "C", 35132, 1546,
     "在你已有的硬件上运行前沿 MoE 模型——纯 C、零依赖、专家层从磁盘流式加载；引擎极小，模型极大。🐦"),
    ("abue-ammar/tinycast", "https://github.com/abue-ammar/tinycast", "Swift", 5700, 1179,
     "Tinycast——极小体积、纯原生的 macOS 启动器，同时提供热键与剪贴板历史。"),
    ("jamiepine/voicebox", "https://github.com/jamiepine/voicebox", "TypeScript", 54478, 417,
     "开源 AI 语音工作室：语音克隆、听写与创作，一站完成。"),
    ("Lakr233/vphone-cli", "https://github.com/Lakr233/vphone-cli", "Swift", 13413, 547,
     "基于 Apple Virtualization.framework 与 PCC 虚拟机基础设施，在 Apple Silicon Mac 上以命令行引导一台虚拟 iPhone：自动完成固件下载、启动链修补、DFU 恢复、自定义固件安装与首次启动。"),
    ("anthropics/knowledge-work-plugins", "https://github.com/anthropics/knowledge-work-plugins", "Python", 24332, 110,
     "Anthropic 开源插件库，主要面向知识工作者在 Claude Cowork 中使用。"),
    ("ever-co/ever-gauzy", "https://github.com/ever-co/ever-gauzy", "TypeScript", 7378, 778,
     "Ever® Gauzy™ 开源商业管理平台，集 ERP / CRM / HRM / ATS / PM 于一体（gauzy.co）。"),
    ("ankitects/anki", "https://github.com/ankitects/anki", "Rust", 30928, 58,
     "Anki：基于间隔重复算法的记忆卡片软件。"),
    ("NationalSecurityAgency/ghidra", "https://github.com/NationalSecurityAgency/ghidra", "Java", 77942, 1059,
     "美国国家安全局开源的软件逆向工程（SRE）框架。"),
    ("anthropics/claude-code", "https://github.com/anthropics/claude-code", "TypeScript", 145596, 165,
     "Claude Code：住在终端里的智能体编码工具，理解你的代码库，用自然语言指令执行例行任务、解释复杂代码、处理 git 工作流，让你写代码更快。"),
    ("roboflow/supervision", "https://github.com/roboflow/supervision", "Python", 50646, 260,
     "Roboflow 出品的可复用计算机视觉工具库。💜"),
    ("alphaXiv/OpenResearch", "https://github.com/alphaXiv/OpenResearch", "Rust", 4518, 1017,
     "把你的编码智能体变成研究智能体（Turn your coding agents into research agents）。"),
    ("supabase/supabase", "https://github.com/supabase/supabase", "TypeScript", 109807, 120,
     "Supabase：Postgres 开发平台，为构建 Web、移动与 AI 应用提供专属的 Postgres 数据库。"),
    ("rlaope/oh-my-hermes", "https://github.com/rlaope/oh-my-hermes", "Python", 2597, 80,
     "面向 Hermes Agent 的全能插件：编码智能、长期记忆系统，以及模型优化过的工作流包。"),
    ("Tencent/WeKnora", "https://github.com/Tencent/WeKnora", "Go", 25528, 1197,
     "腾讯开源的大模型知识平台：把原始文档变成可查询的 RAG、可自主推理的智能体，以及可自我维护的 Wiki。"),
    ("SnailSploit/Claude-Red", "https://github.com/SnailSploit/Claude-Red", "Python", 5833, 367,
     "面向 Claude 技能系统精选的进攻性安全技能库：每个技能都是结构化的 SKILL.md，为 Claude 注入针对特定攻击面的专家级方法论——从 SQL 注入到 shellcode，从 EDR 规避到漏洞利用开发。"),
    ("multimodal-art-projection/YuE", "https://github.com/multimodal-art-projection/YuE", "Python", 9431, 332,
     "YuE2：具备符号规划、零样本翻唱与智能体式音乐编辑能力的前沿音乐生成模型。"),
    ("addyosmani/agent-skills", "https://github.com/addyosmani/agent-skills", "JavaScript", 95556, 658,
     "面向 AI 编码智能体的生产级工程技能集。"),
    ("cline/cline", "https://github.com/cline/cline", "TypeScript", 68419, 112,
     "自主编码智能体，可作为 SDK、IDE 扩展或命令行助手使用。"),
    ("affaan-m/ECC", "https://github.com/affaan-m/ECC", "JavaScript", 260416, 1057,
     "智能体运行框架（harness）性能优化系统：为 Claude Code、Codex、Opencode、Cursor 等提供技能、本能、记忆、安全与研究优先的开发范式。"),
]

# Today's data-driven insight categories (keyword -> matched repos, computed at runtime).
CATS = {
    "开源 AI 代码审查": ["code review", "代码审查", "llm agent"],
    "编码智能体安全审计技能": ["security-audit", "安全审计"],
    "本地硬件 MoE 模型推理": ["colibri", "moe", "硬件"],
    "AI 语音工作室": ["voicebox", "语音工作室", "语音克隆"],
    "macOS 效率小工具": ["tinycast", "启动器", "剪贴板"],
    "虚拟 iPhone / 模拟器": ["vphone", "虚拟 iphone", "virtualization.framework"],
    "知识工作者插件": ["knowledge-work-plugins", "知识工作者"],
    "企业级商业管理平台": ["gauzy", "erp"],
    "间隔重复记忆工具": ["anki", "间隔重复"],
    "开源软件逆向工程": ["ghidra", "逆向工程"],
    "终端智能体编码工具": ["claude-code", "终端里的智能体"],
    "计算机视觉工具库": ["supervision", "计算机视觉"],
    "编码智能体 → 研究智能体": ["openresearch", "研究智能体"],
    "Postgres 后端平台": ["supabase", "postgres"],
    "智能体长期记忆 / 工作流": ["oh-my-hermes", "长期记忆"],
    "大模型知识平台 / RAG": ["weknora", "rag", "知识平台"],
    "进攻性安全技能库": ["claude-red", "进攻性安全"],
    "前沿音乐生成": ["yue", "音乐生成"],
    "AI 编码技能集": ["agent-skills", "技能集"],
    "自主编码智能体": ["cline", "自主编码"],
    "智能体运行框架优化": ["affaan-m/ecc", "harness"],
}

# Stricter AI matcher: latin keywords require ASCII-letter boundaries;
# CJK keywords stay as plain substring checks. Tuned for this run so that
# pure reverse-engineering / flashcard / VM tools (ghidra, anki, vphone-cli)
# are not miscounted as AI repos.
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
    ins = [f'<li><b>{top[0]} 领跑今日榜单</b>：单日新增 <b>+{top[4]:,}</b> Stars，以「{top[2]}」项目强势登顶今天的热度榜。</li>']

    lang_repos = [r[0].split("/")[-1] for r in repos if r[2] in top_langs]
    if len(top_langs) > 1:
        ins.append(f'<li><b>多语言并驾齐驱</b>：{"、".join(top_langs)} 各占据 {max_cnt} 个 Trending 席位，并列第一（{"、".join(lang_repos[:10])} 等）。</li>')
    else:
        ins.append(f'<li><b>{top_langs[0]} 最为活跃</b>：占据 {max_cnt}/{len(repos)} 个 Trending 席位（{"、".join(lang_repos[:10])} 等）。</li>')

    runner = repos[1]
    ins.append(f'<li><b>涨势第二、三名</b>：{runner[0]}（+{runner[4]:,}）与 {repos[2][0]}（+{repos[2][4]:,}）紧随其后，与榜首共同构成今日第一梯队。</li>')

    ai = sorted([r for r in repos if _ai_match(r)], key=lambda r: (r[4], r[3]), reverse=True)
    if len(ai) >= 2:
        names = "、".join(r[0].split("/")[-1] for r in ai[:10])
        ins.append(f'<li><b>AI / Agent 生态持续领跑</b>：{len(ai)}/{len(repos)} 个仓库与 AI / Agent 相关（{names} 等），覆盖开源 AI 代码审查、编码智能体安全审计技能、本地 MoE 模型推理、AI 语音工作室、知识工作者插件、终端智能体编码工具、编码智能体转研究智能体、智能体长期记忆与工作流、大模型知识平台 / RAG、进攻性安全技能库、前沿音乐生成、AI 编码技能集、自主编码智能体、智能体运行框架优化等多个方向。</li>')

    for label, kws in CATS.items():
        matched = [r for r in repos if any(k in (r[5] or "").lower() or k in r[0].lower() for k in kws)]
        if matched:
            names = "、".join(r[0].split("/")[-1] for r in matched)
            ins.append(f'<li><b>{label}</b>：{names} 上榜，成为今日看点。</li>')
    return ins


if __name__ == "__main__":
    # Override the v26 engine's module globals for today's run.
    base.TODAY = date(2026, 9, 17)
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
