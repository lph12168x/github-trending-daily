#!/usr/bin/env python3
"""Generate GitHub Trending report for 2026-07-30.

Data fetched from https://github.com/trending via WebFetch (direct egress to
github.com is blocked in the sandbox: SSL UNEXPECTED_EOF). Two independent
WebFetch calls returned an identical, consistent set of 17 repos. Reuses the
polished light/dark HTML + MD + index generation engine from gen_today_v26 by
overriding its module globals (TODAY, REPOS, insight categories).
"""

import glob
from datetime import date

import gen_today_v26 as base
import nav_utils

TODAY_STR = "2026-07-30"
TODAY_FMT = "2026年07月30日"

# (name, url, lang, total_stars, today_stars, desc_zh)
REPOS = [
    ("virgiliojr94/book-to-skill", "https://github.com/virgiliojr94/book-to-skill", "Python", 12615, 1428,
     "把任意技术书籍 PDF 变成 Claude Code 技能——边工作边学习、随时引用、即刻可用。"),
    ("pascalorg/editor", "https://github.com/pascalorg/editor", "TypeScript", 19512, 1026,
     "创建并分享 3D 建筑设计项目的开源编辑器。"),
    ("paperswithbacktest/awesome-systematic-trading", "https://github.com/paperswithbacktest/awesome-systematic-trading", "Python", 10346, 950,
     "系统化交易（量化交易）精选资源大全：库、包、策略、书籍、博客与教程一网打尽。"),
    ("affaan-m/ECC", "https://github.com/affaan-m/ECC", "JavaScript", 235503, 860,
     "智能体运行框架（agent harness）性能优化系统：为 Claude Code、Codex、Opencode、Cursor 等提供技能、直觉、记忆、安全与研究优先的开发方式。"),
    ("huggingface/speech-to-speech", "https://github.com/huggingface/speech-to-speech", "Python", 7812, 837,
     "使用开源模型构建本地语音智能体（voice agents）。"),
    ("obra/superpowers", "https://github.com/obra/superpowers", "Shell", 263227, 686,
     "行之有效的智能体技能框架与软件开发方法论。"),
    ("moeru-ai/airi", "https://github.com/moeru-ai/airi", "TypeScript", 45343, 676,
     "自托管、完全属于你的 Grok Companion：装载灵魂的容器，赛博生命体，目标直指 Neuro-sama 的高度。支持实时语音聊天、玩 Minecraft 与 Factorio，覆盖 Web / macOS / Windows。"),
    ("opengeos/GeoLibre", "https://github.com/opengeos/GeoLibre", "TypeScript", 3985, 667,
     "轻量级云原生 GIS 平台，用于可视化、探索与分析地理空间数据，可运行在浏览器、桌面、移动端及 Jupyter Notebook 中。"),
    ("1jehuang/jcode", "https://github.com/1jehuang/jcode", "Rust", 13395, 652,
     "号称最省内存（RAM-efficient）的智能体运行框架（harness）。"),
    ("alibaba/open-code-review", "https://github.com/alibaba/open-code-review", "Go", 15938, 386,
     "阿里巴巴开源免费代码审查工具：确定性流水线 + LLM Agent 混合架构，精确到行级评论，内置微调规则集（NPE、线程安全、XSS、SQL 注入），兼容 OpenAI 与 Anthropic。"),
    ("microsoft/VibeVoice", "https://github.com/microsoft/VibeVoice", "Python", 51221, 332,
     "微软开源的前沿语音 AI（Frontier Voice AI）。"),
    ("MoonshotAI/FlashKDA", "https://github.com/MoonshotAI/FlashKDA", "Cuda", 967, 216,
     "月之暗面开源 FlashKDA：高性能 Kimi Delta Attention CUDA 内核。"),
    ("grokability/snipe-it", "https://github.com/grokability/snipe-it", "PHP", 14409, 197,
     "免费开源的 IT 资产 / 许可证管理系统。"),
    ("NanmiCoder/MediaCrawler", "https://github.com/NanmiCoder/MediaCrawler", "Python", 59046, 187,
     "小红书笔记、抖音视频、快手视频、B 站视频、微博帖子、百度贴吧、知乎问答文章及评论爬虫合集。"),
    ("deepfakes/faceswap", "https://github.com/deepfakes/faceswap", "Python", 56209, 135,
     "人人可用的 Deepfakes 换脸软件。"),
    ("different-ai/openwork", "https://github.com/different-ai/openwork", "TypeScript", 17827, 58,
     "Claude Cowork 的开源替代品（基于 opencode 驱动）。"),
    ("maderix/ANE", "https://github.com/maderix/ANE", "Objective-C", 7129, 13,
     "通过逆向工程的私有 API 在 Apple 神经引擎（ANE）上训练神经网络。"),
]

# Today's data-driven insight categories (override stale ones).
CATS = {
    "书籍转 AI 技能": ["技术书籍 pdf", "book-to-skill"],
    "3D 建筑设计": ["3d 建筑", "建筑设计"],
    "量化交易资源": ["量化交易", "系统化交易", "systematic-trading"],
    "智能体运行框架": ["agent harness", "智能体运行框架", "harness"],
    "语音 AI 双雄": ["语音智能体", "speech-to-speech", "语音 ai", "vibevoice"],
    "智能体技能框架": ["技能框架", "superpowers"],
    "AI 虚拟伴侣": ["companion", "灵魂的容器", "waifu"],
    "云原生 GIS 平台": ["gis", "地理空间"],
    "AI 代码审查": ["代码审查", "code-review"],
    "国产大模型内核": ["kimi delta attention", "flashkda"],
    "中文社媒数据采集": ["爬虫"],
    "IT 资产管理": ["it 资产", "许可证管理"],
    "端侧 AI 训练": ["神经引擎", "ane"],
    "开源协作办公": ["cowork", "openwork"],
    "经典 AI 项目回归": ["deepfakes", "换脸"],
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
        ins.append(f'<li><b>AI / Agent 生态持续领跑</b>：{len(ai)} 个仓库与 AI / Agent 相关（{names} 等），在书籍转技能、智能体框架、语音 AI、代码审查、虚拟伴侣等方向多点开花。</li>')

    for label, kws in CATS.items():
        matched = [r for r in repos if any(k in (r[5] or "").lower() or k in r[0].lower() for k in kws)]
        if matched:
            names = "、".join(r[0].split("/")[-1] for r in matched)
            ins.append(f'<li><b>{label}</b>：{names} 上榜，成为今日看点。</li>')
    return ins


if __name__ == "__main__":
    # Override the v26 engine's module globals for today's run.
    base.TODAY = date(2026, 7, 30)
    base.TODAY_STR = TODAY_STR
    base.TODAY_FMT = TODAY_FMT
    base.REPOS = REPOS
    base.build_insights = build_insights  # gen_html looks this up in base's namespace
    base.LANG_COLORS.setdefault("Cuda", "#3A4E3A")
    base.LANG_COLORS.setdefault("Objective-C", "#438EFF")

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
