"""Generate GitHub Trending report for 2026-12-31 (v142).

Raw snapshot: 605,674 bytes (605,685 on disk with CRLF), complete </html>,
16 Box-row articles, +17,262 stars today across all 16. Independent WebFetch
since=daily view matched all 16 repos/order/today stars.

Content policy: exclude togg53192-cmd/jailbreaks (+1,164, jailbreak prompt
collection bypassing AI safety guardrails, per established 11-xx precedent).
All other 15 repos included, total +16,098. No politically sensitive or
VPN / proxy / access-circumvention service repositories.
AI whitelist is explicit: 12/15 (non-AI: physicsdolphin/nv-uefi-unlocker,
thisnick/agent-wechat, yushui2022/Moltskin-Browser).
"""
from datetime import date
import gen_today_v26 as base
import nav_utils

TODAY_STR = "2026-12-31"
TODAY_FMT = "2026年12月31日"
PREV_TOTAL = 12696
PREV_DATE = "12-30"

# (name, url, language, total stars, today stars, Chinese description)
REPOS = [
    ("cursor/plugins", "https://github.com/cursor/plugins", "TypeScript", 33044, 2574,
     "Cursor 官方插件规范与官方插件集合，定义编码智能体的插件接口与分发方式，把专属工作流、技能与工具扩展接入 Cursor；回归榜单（上次 12-06），今日涨星第一且同时位居 GitHub 原始榜单首位。"),
    ("0x0funky/agent-sprite-forge", "https://github.com/0x0funky/agent-sprite-forge", "Python", 15018, 2326,
     "面向智能体的技能集，可把一句需求转化为 2D 游戏美术素材（角色、动作、地图）乃至可在浏览器直接游玩的完整小游戏；连续第六日在榜，按今日新增列第 2，原始榜单第 2。"),
    ("BitterSecurity/Decepticon", "https://github.com/BitterSecurity/Decepticon", "Python", 32328, 2052,
     "面向授权红队演练的自主攻防智能体，覆盖侦察、利用、提权、横向移动与 C2 全链路，采用管理面与沙箱面双网络隔离，并要求事先取得目标系统所有者的书面授权；连续第三日在榜。"),
    ("mattpocock/skills", "https://github.com/mattpocock/skills", "Shell", 362626, 1689,
     "Matt Pocock 公开的 .agents 技能目录，收录面向真实工程场景的编码智能体技能与工作流规范；连续第二日在榜，以 362,626 星居今日 10 万+ 阵营首位。"),
    ("physicsdolphin/nv-uefi-unlocker", "https://github.com/physicsdolphin/nv-uefi-unlocker", "Rust", 6224, 1170,
     "面向 NVIDIA GPU 的 UEFI 预驱动解锁工具，经 SEC2 清理、FWSEC/WPR2 处理与签名 Booter 解锁 SS、ReBAR、GPC/TPC 等限制，覆盖 Windows、Linux 与 Hackintosh，已在 RTX 20/30/40 与 GTX 16 系列验证；新面孔，属硬件固件调校而非网络访问规避。"),
    ("pbakaus/impeccable", "https://github.com/pbakaus/impeccable", "Rust", 134170, 1065,
     "面向编码智能体的设计词汇与审查技能集，通过打磨、大胆取舍、批判复核与设计审计，避免「AI 味」粗糙界面被发布；连续第二日在榜。"),
    ("thisnick/agent-wechat", "https://github.com/thisnick/agent-wechat", "HTML", 5793, 1024,
     "基于官方微信 Linux 版实现的开源微信客户端替代，支持桌面端、wx 命令行、HTTP/WebSocket API 与 OpenClaw AI 智能体接入，无需运行官方微信或 RPA 点击；今日主语言标注为 HTML，连续第三日在榜。"),
    ("NousResearch/hermes-agent", "https://github.com/NousResearch/hermes-agent", "Python", 278329, 776,
     "Nous Research 开源的可随使用持续成长与记忆扩展的自主智能体，支持 Claude、Codex、OpenAI 等主流模型与工具链；连续第二日在榜。"),
    ("infiniflow/ragflow", "https://github.com/infiniflow/ragflow", "Go", 97300, 635,
     "面向智能体原生的检索增强生成（RAG）数据库，从文档解析与检索引擎演进为智能体上下文基础设施；连续第二日在榜，距 10 万星仅约 2,700。"),
    ("obra/superpowers", "https://github.com/obra/superpowers", "Shell", 346231, 541,
     "可落地的智能体技能框架与软件开发方法论，把成熟工程实践沉淀为可复用的智能体工作流；回归榜单（上次 12-18），以 346,231 星居今日高星阵营第二。"),
    ("yushui2022/Moltskin-Browser", "https://github.com/yushui2022/Moltskin-Browser", "Python", 2894, 520,
     "基于修改版 Chromium 的开源反指纹浏览器，提供独立配置、代理与本地运行环境供 AI 智能体（Claude、GPT/Codex、Antigravity & MCP）使用；沿用 12-28 README 核验结论，明确不提供 VPN 或网络规避服务，中性收录。"),
    ("firecrawl/firecrawl", "https://github.com/firecrawl/firecrawl", "TypeScript", 226571, 515,
     "面向智能体的网页知识基础设施，把网站内容转化为可供智能体调用的结构化数据，并连接其 Alexandria 知识库；回归榜单（上次 12-04）。"),
    ("OpenBMB/VoxCPM", "https://github.com/OpenBMB/VoxCPM", "Python", 46856, 495,
     "VoxCPM2 无分词器多语种语音合成与创意音色设计、高拟真声音克隆模型；回归榜单（上次 09-15）。"),
    ("opendatalab/MinerU", "https://github.com/opendatalab/MinerU", "Python", 89922, 403,
     "把 PDF、Office 等复杂文档转换为面向大模型的 Markdown/JSON，为智能体工作流提供结构化语料；回归榜单（上次 12-29）。"),
    ("coreyhaines31/marketingskills", "https://github.com/coreyhaines31/marketingskills", "JavaScript", 70070, 313,
     "面向 Claude Code 与 AI 智能体的营销技能集，覆盖转化优化、文案、SEO、数据分析与增长工程；回归榜单（上次 09-09）。"),
]
REPOS.sort(key=lambda r: r[4], reverse=True)
AI_NAMES = {r[0] for r in REPOS} - {
    "physicsdolphin/nv-uefi-unlocker",
    "thisnick/agent-wechat",
    "yushui2022/Moltskin-Browser",
}
NON_AI_REASON = {
    "physicsdolphin/nv-uefi-unlocker": "NVIDIA GPU UEFI 固件解锁工具，硬件调校本体、非 AI 产品",
    "thisnick/agent-wechat": "开源微信客户端本体，OpenClaw/AI 智能体为接入场景，按 dbx 先例不计 AI",
    "yushui2022/Moltskin-Browser": "反指纹浏览器本体，非 AI 产品（沿用 12-28 判定）",
}


def build_insights(repos):
    total = sum(r[4] for r in repos)
    top, second, third = repos[:3]
    diff = total - PREV_TOTAL
    if diff >= 0:
        trend = f"回升约 {round(diff / PREV_TOTAL * 100, 1)}%" if diff else "基本持平"
    else:
        trend = f"回落约 {round(abs(diff) / PREV_TOTAL * 100, 1)}%"
    trio = top[4] + second[4] + third[4]
    six = sum(r[4] for r in repos[:6])
    lang_stats = {}
    for r in repos:
        lang_stats[r[2]] = lang_stats.get(r[2], 0) + 1
    langs = "、".join(f"{k}（{v}）" for k, v in sorted(lang_stats.items(), key=lambda x: (-x[1], x[0])))
    ai_list = "、".join(r[0].split("/")[-1] for r in repos if r[0] in AI_NAMES)
    non_ai = "、".join(f"{r[0].split('/')[-1]}（{NON_AI_REASON[r[0]]}）" for r in repos if r[0] not in AI_NAMES)
    return [
        f'<li><b>cursor/plugins 涨星登顶，且同时位居 GitHub 原始榜单首位</b>：cursor/plugins（+{top[4]:,}）、agent-sprite-forge（+{second[4]:,}）与 Decepticon（+{third[4]:,}）分列今日新增前三位；原始榜单首位正是 cursor/plugins（+{top[4]:,}），第 2 为 agent-sprite-forge（+{second[4]:,}），第 3 为 mattpocock/skills（+{repos[3][4]:,}，按新增列第 4）。本轮「涨星最快 == 榜单首位」，其余名次仍与涨幅排序不同，本报告统一按今日新增 Star 降序呈现。</li>',
        f'<li><b>热度较上一期{trend}，刷新 12-23 以来新高</b>：收录 15 个仓库、合计新增 <b>+{total:,}</b> Stars，较 {PREV_DATE}（+{PREV_TOTAL:,} / 11 仓库）{trend}，席位增加 4 个。近期走势：12-25 +12,075 → 12-26 +10,905 → 12-27 +9,356 → 12-28 +9,501 → 12-29 +12,682 → 12-30 +12,696 → 今日 +{total:,}。另剔除的 togg53192-cmd/jailbreaks 为 +1,164，原始 16 仓合计 +17,262。</li>',
        f'<li><b>前三贡献 {round(trio / total * 100)}%、前六占 {round(six / total * 100)}%</b>：前三（cursor/plugins、agent-sprite-forge、Decepticon）合计 +{trio:,} Stars，前六再加 mattpocock/skills、nv-uefi-unlocker、impeccable 合计 +{six:,}，其余 {len(repos) - 6} 个项目合计 +{total - six:,}；尾仓 coreyhaines31/marketingskills 为 +{repos[-1][4]:,}，头尾差距约 {round(top[4] / repos[-1][4])} 倍，分布较昨日更均衡。</li>',
        f'<li><b>语言分布：{langs}</b>：Python 以 {lang_stats["Python"]} 席居首，TypeScript、Shell、Rust 各 2 席，HTML、Go、JavaScript 各 1 席；全部语言色已内置于引擎，无灰色回退。值得注意的是 thisnick/agent-wechat 的 GitHub 主语言由昨日 Rust 变为今日 HTML，按当日页面标注记录。</li>',
        f'<li><b>榜单换血：延续 7、新进 1、回归 7、掉榜 4</b>：相对 {PREV_DATE}，agent-sprite-forge、Decepticon、mattpocock/skills、impeccable、agent-wechat、hermes-agent、ragflow 延续在榜；唯一新面孔为 physicsdolphin/nv-uefi-unlocker；回归 cursor/plugins（12-06）、obra/superpowers（12-18）、Moltskin-Browser（12-29）、firecrawl（12-04）、OpenBMB/VoxCPM（09-15）、opendatalab/MinerU（12-29）、coreyhaines31/marketingskills（09-09）；Panniantong/Agent-Reach、Thysrael/Horizon、HeyPuter/everything、shinyobjectz/raea 退出。</li>',
        f'<li><b>AI / Agent 相关 {len(AI_NAMES)}/{len(repos)}（显式白名单）</b>：{ai_list}。非 AI 3 项为 {non_ai}。BitterSecurity/Decepticon 因「自主攻防智能体」本体定位计入 AI；infiniflow/ragflow、firecrawl、opendatalab/MinerU 均因面向智能体的上下文基础设施定位计入。</li>',
        f'<li><b>主题观察：官方插件规范入场，技能矩阵继续扩张</b>：cursor/plugins 把编码智能体的插件接口提升为官方规范，与 mattpocock/skills、impeccable、obra/superpowers、marketingskills、agent-sprite-forge 共同构成从插件分发到工程/设计/营销/游戏美术的技能栈；Decepticon 面向授权红队、hermes-agent 主打长期成长，ragflow、firecrawl、MinerU 负责上下文与知识供给，VoxCPM 补足多语种语音合成，agent-wechat 延续「真实世界入口」路线；nv-uefi-unlocker 则代表硬件固件调校的另一极。</li>',
        f'<li><b>里程碑与高星仓库</b>：4 座 10 万+ 同榜——mattpocock/skills 362,626、obra/superpowers 346,231、NousResearch/hermes-agent 278,329、firecrawl 226,571；pbakaus/impeccable 134,170 与 infiniflow/ragflow 97,300（距 10 万约 2,700）紧随；低星高增代表为 physicsdolphin/nv-uefi-unlocker（6,224 星 +1,170）与 yushui2022/Moltskin-Browser（2,894 星 +520）。无 100 万+ 星项目。</li>',
        f'<li><b>内容口径核验</b>：按既有「不收录绕过 AI 安全防护 / 规避访问类」口径，剔除 togg53192-cmd/jailbreaks（+1,164，越狱提示词合集，与 11-xx 同口径）。收录的 15 个仓库无政治敏感、无 VPN / 代理 / 规避访问服务类；Decepticon 与 agent-wechat 沿用 12-29 README 核验结论，Moltskin-Browser 沿用 12-28 README 核验结论（明确不提供 VPN 或网络规避服务），nv-uefi-unlocker 为 GPU 固件解锁与硬件调校，按 AnyPS5 / HermesEnabler 先例中性收录。</li>',
        f'<li><b>数据可信度</b>：原始 HTML 为 605,674 字节、以 &lt;/html&gt; 完整闭合、含 16 个 Box-row，且 mtime 校验为本轮新写入；WebFetch 的 since=daily 独立视图逐项匹配全部 16 个仓库、顺序与今日新增，原始合计同为 +{total + 1164:,}。累计 Star 以原始 HTML 为准。</li>',
    ]


if __name__ == "__main__":
    base.TODAY = date(2026, 12, 31)
    base.TODAY_STR = TODAY_STR
    base.TODAY_FMT = TODAY_FMT
    base.REPOS = REPOS
    base.build_insights = build_insights
    assert len(REPOS) == 15
    assert sum(r[4] for r in REPOS) == 16098
    assert all(REPOS[i][4] >= REPOS[i + 1][4] for i in range(len(REPOS) - 1))
    html_path = f"github-trending-{TODAY_STR}.html"
    md_path = f"github-trending-{TODAY_STR}.md"
    with open(html_path, "w", encoding="utf-8") as f:
        f.write(base.gen_html(REPOS))
    with open(md_path, "w", encoding="utf-8") as f:
        f.write(base.gen_md(REPOS))
    import glob
    days = []
    for fname in glob.glob("github-trending-*.html"):
        ds = fname.replace("github-trending-", "").replace(".html", "")
        if ds == "index" or "-" not in ds:
            continue
        repos = base.parse_generic_for_index(open(fname, encoding="utf-8").read())
        if repos:
            days.append((ds, repos))
    days.sort(key=lambda x: x[0], reverse=True)
    with open("index.html", "w", encoding="utf-8") as f:
        f.write(base.render_index(days))
    nav_utils.inject_nav()
    print(f"Generated {html_path}, {md_path}, index.html ({len(days)} issues), nav injected")
    print("Summary: 15 repos, +16,098 stars today (excluded 1: togg53192-cmd/jailbreaks +1,164)")
