#!/usr/bin/env python3
"""Generate GitHub Trending report for 2026-09-03.

Direct egress to github.com is blocked in the sandbox, so Trending data is
fetched via WebFetch. Two independent WebFetch passes returned an identical,
consistent set of 19 repos (the converted page source ends at
firecrawl/pdf-inspector). Reuses the polished light/dark HTML + MD + index
generation engine from gen_today_v26 by overriding its module globals.
"""

import re
from datetime import date

import gen_today_v26 as base
import nav_utils

TODAY_STR = "2026-09-03"
TODAY_FMT = "2026年09月03日"

# (name, url, lang, total_stars, today_stars, desc_zh)
REPOS = [
    ("fmtlib/fmt", "https://github.com/fmtlib/fmt", "C++", 24274, 14,
     "现代 C++ 格式化库，std::format 的灵感来源，类型安全、速度快、编译期检查。"),
    ("google-research/timesfm", "https://github.com/google-research/timesfm", "Python", 29833, 343,
     "Google Research 出品的时间序列基础模型 TimesFM，预训练后开箱即用，专注时间序列预测。"),
    ("DietrichGebert/ponytail", "https://github.com/DietrichGebert/ponytail", "JavaScript", 121612, 1354,
     "ponytail：让 AI 智能体像最懒的高级工程师一样思考——能不写代码就不写，少做多得。"),
    ("debpalash/VoiceStudio", "https://github.com/debpalash/VoiceStudio", "Python", 14776, 832,
     "开源、完全本地的 ElevenLabs 替代品 VoiceStudio：支持 646 种语言的语音克隆、声音设计、视频配音、听写、转写与有声书生成。"),
    ("sngyai/Sequoia-X", "https://github.com/sngyai/Sequoia-X", "Python", 6087, 63,
     "A 股自动选股系统 Sequoia-X：多种技术形态自动扫描，收盘后自动运行并推送飞书（中国开发者项目）。"),
    ("ChromeDevTools/chrome-devtools-mcp", "https://github.com/ChromeDevTools/chrome-devtools-mcp", "TypeScript", 50648, 148,
     "面向编程智能体的 Chrome DevTools MCP 服务，让编码 Agent 直接操控浏览器进行调试与自动化。"),
    ("NousResearch/hermes-agent", "https://github.com/NousResearch/hermes-agent", "Python", 240139, 533,
     "会随你一起成长的智能体 hermes-agent（NousResearch 出品），主打个性化与持续进化。"),
    ("superlinked/sie", "https://github.com/superlinked/sie", "Python", 3070, 60,
     "开源推理服务与生产级集群 sie，为你的智能体提供所需的全部模型，统一部署与编排。"),
    ("pacifio/atlas", "https://github.com/pacifio/atlas", "Rust", 2900, 888,
     "面向智能体的源代码管理 atlas：在同一个地方编排多个编码 Agent、追踪其改动并统一查询。"),
    ("zyronon/TypeWords", "https://github.com/zyronon/TypeWords", "Vue", 9318, 21,
     "打字练习学英语的小工具 TypeWords：一次敲击，一点进步，边练打字边背单词。"),
    ("Imbad0202/academic-research-skills", "https://github.com/Imbad0202/academic-research-skills", "Python", 45567, 799,
     "面向 Claude Code 的学术研究技能包 academic-research-skills：覆盖 research → write → review → revise → finalize 全流程。"),
    ("affaan-m/ECC", "https://github.com/affaan-m/ECC", "JavaScript", 246358, 516,
     "智能体 harness 性能优化系统 ECC：为 Claude Code / Codex / Opencode / Cursor 等提供技能、直觉、记忆、安全与研究优先开发范式。"),
    ("protocolbuffers/protobuf", "https://github.com/protocolbuffers/protobuf", "C++", 71938, 18,
     "Google 的数据交换格式 Protocol Buffers，跨语言、体积小、序列化高效的经典基础设施。"),
    ("vercel-labs/portless", "https://github.com/vercel-labs/portless", "TypeScript", 11779, 73,
     "portless：用稳定、可读的本地域名替代端口号，兼顾人类与智能体的本地开发体验。"),
    ("blader/humanizer", "https://github.com/blader/humanizer", "Python", 40422, 374,
     "智能体技能 humanizer：消除文本中 AI 生成的痕迹，让文风更自然、更像人写。"),
    ("JuliusBrussee/caveman", "https://github.com/JuliusBrussee/caveman", "Go", 102641, 238,
     "Claude Code 技能 caveman：用「穴居人」式极简表达削减 65% 的 token 消耗，省钱又高效。"),
    ("mattpocock/skills", "https://github.com/mattpocock/skills", "Shell", 245256, 1166,
     "真·工程师的技能合集 skills（来自 mattpocock 的 .agents 目录），开箱即用、覆盖日常工程场景。"),
    ("Gitlawb/openclaude", "https://github.com/Gitlawb/openclaude", "TypeScript", 31997, 775,
     "开源 Claude 客户端 openclaude：随处可运行，调用任意模型与工具，是跨平台的 Claude Code 替代方案。"),
    ("firecrawl/pdf-inspector", "https://github.com/firecrawl/pdf-inspector", "Rust", 18520, 586,
     "高性能 Rust PDF 检测 / 分类 / 文本提取库 pdf-inspector：智能识别扫描件与原生文本 PDF 以实现路由决策。"),
]

# Today's data-driven insight categories (keyword -> matched repos, computed at runtime).
CATS = {
    "AI / 编码 Agent 技能与基础设施生态": ["skill", "skills", "agent", "agents", "harness", "humanizer", "ponytail", "caveman", "hermes"],
    "多智能体编排与源码管理": ["atlas", "source control for agents", "sie", "inference server"],
    "开源 Claude / 编码客户端（随处运行）": ["openclaude"],
    "浏览器自动化调试（MCP）": ["chrome-devtools", "mcp", "coding agents"],
    "语音 / 音频生成": ["voice", "voicestudio", "voice cloning"],
    "时间序列基础模型": ["timesfm", "time series", "foundation model"],
    "A 股量化选股": ["a股", "选股", "sequoia"],
    "经典序列化基础设施": ["protobuf", "protocol buffers", "fmt", "formatting library"],
    "本地开发体验优化": ["portless", "named local urls"],
    "PDF 解析与智能路由": ["pdf", "pdf-inspector"],
    "打字学英语": ["typewords", "practice english"],
}


# Stricter AI matcher: latin keywords require ASCII-letter boundaries;
# CJK keywords stay as plain substring checks (consistent with v32/v39-v51).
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
        ins.append(f'<li><b>AI / Agent 生态持续领跑</b>：{len(ai)}/{len(repos)} 个仓库与 AI / Agent 相关（{names} 等），覆盖编码技能、多智能体编排、本地语音生成、时间序列基础模型、智能体 harness 优化等多个方向。</li>')

    for label, kws in CATS.items():
        matched = [r for r in repos if any(k in (r[5] or "").lower() or k in r[0].lower() for k in kws)]
        if matched:
            names = "、".join(r[0].split("/")[-1] for r in matched)
            ins.append(f'<li><b>{label}</b>：{names} 上榜，成为今日看点。</li>')
    return ins


if __name__ == "__main__":
    # Override the v26 engine's module globals for today's run.
    base.TODAY = date(2026, 9, 3)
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
