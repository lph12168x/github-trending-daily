"""Generate GitHub Trending report for 2026-12-30 (v141).

Raw snapshot: 546,733 bytes (546,786 on disk with CRLF), complete </html>,
11 Box-row articles, +12,696 stars today across all 11. Independent WebFetch
since=daily view matched all 11 repos/order/today stars.

Content policy: no politically sensitive or VPN / proxy / access-circumvention
service repositories today. Decepticon and agent-wechat follow the 12-29 README
verification; HeyPuter/everything follows the 12-28 precedent. All 11 included.
AI whitelist is explicit: 9/11 (non-AI: thisnick/agent-wechat, HeyPuter/everything).
"""
from datetime import date
import gen_today_v26 as base
import nav_utils

TODAY_STR = "2026-12-30"
TODAY_FMT = "2026年12月30日"
PREV_TOTAL = 12682
PREV_DATE = "12-29"

# (name, url, language, total stars, today stars, Chinese description)
REPOS = [
    ("BitterSecurity/Decepticon", "https://github.com/BitterSecurity/Decepticon", "Python", 30696, 2508,
     "面向授权红队演练的自主攻防智能体，覆盖侦察、利用、提权、横向移动与 C2 全链路，采用管理面与沙箱面双网络隔离，并要求操作者事先取得目标系统所有者的书面授权；今日涨幅第一，连续第二日在榜。"),
    ("0x0funky/agent-sprite-forge", "https://github.com/0x0funky/agent-sprite-forge", "Python", 13468, 2086,
     "面向编码智能体的技能集，可把一句需求转化为 2D 游戏美术素材（角色、动作、地图）乃至可在浏览器直接游玩的完整小游戏；位居 GitHub 原始榜单首位，按今日新增列第 2，连续第五日在榜。"),
    ("thisnick/agent-wechat", "https://github.com/thisnick/agent-wechat", "Rust", 5354, 1877,
     "基于官方微信 Linux 版实现的开源微信客户端替代，支持桌面端、wx 命令行、HTTP/WebSocket API 与 OpenClaw AI 智能体接入，无需运行官方微信或 RPA 点击；连续第二日在榜。"),
    ("Panniantong/Agent-Reach", "https://github.com/Panniantong/Agent-Reach", "Python", 130532, 1676,
     "让 AI 智能体直接读懂并检索小红书、B 站、YouTube、Reddit、Twitter、GitHub 等平台内容的开源 CLI，可一键装进 Claude Code、Codex、Cursor、OpenClaw、WorkBuddy 等智能体；连续第三日在榜。"),
    ("Thysrael/Horizon", "https://github.com/Thysrael/Horizon", "Python", 24006, 1197,
     "AI 驱动的个人新闻雷达，按关注主题自动采集并生成中英文每日简报；位居 GitHub 原始榜单第 3，按今日新增列第 5，连续第六日在榜。"),
    ("mattpocock/skills", "https://github.com/mattpocock/skills", "Shell", 361114, 1134,
     "Matt Pocock 公开的 .agents 技能目录，收录面向真实工程场景的编码智能体技能与工作流规范；回归榜单（上次 12-18）。"),
    ("HeyPuter/everything", "https://github.com/HeyPuter/everything", "JavaScript", 17848, 692,
     "从零重建并开源世界软件的大型社区计划，以开放实现替代闭源桌面与 Web 应用；回归榜单（上次 12-28）。"),
    ("pbakaus/impeccable", "https://github.com/pbakaus/impeccable", "Rust", 133180, 561,
     "面向编码智能体的设计词汇与审查技能集，通过打磨、大胆取舍、批判复核与设计审计，避免「AI 味」粗糙界面被发布；回归榜单（上次 10-30）。"),
    ("NousResearch/hermes-agent", "https://github.com/NousResearch/hermes-agent", "Python", 277631, 390,
     "Nous Research 开源的可随使用持续成长与记忆扩展的自主智能体，支持 Claude、Codex、OpenAI 等主流模型与工具链；回归榜单（上次 12-16）。"),
    ("shinyobjectz/raea", "https://github.com/shinyobjectz/raea", "TypeScript", 8094, 295,
     "Render Anything Engine：用自然语言驱动 AI 在本地 GPU 上渲染视频、动态图形、3D 与游戏，基于 Solid 与 Three.js，支持 macOS、Linux 与 Windows；新面孔。"),
    ("infiniflow/ragflow", "https://github.com/infiniflow/ragflow", "Go", 96790, 280,
     "面向智能体原生的检索增强生成（RAG）数据库，从文档解析与检索引擎演进为智能体上下文基础设施；回归榜单（上次 08-14）。"),
]
REPOS.sort(key=lambda r: r[4], reverse=True)
AI_NAMES = {r[0] for r in REPOS} - {
    "thisnick/agent-wechat",
    "HeyPuter/everything",
}
NON_AI_REASON = {
    "thisnick/agent-wechat": "开源微信客户端本体，OpenClaw/AI 智能体为接入场景，按 dbx 先例不计 AI",
    "HeyPuter/everything": "从零重建开源软件的社区计划，非 AI 本体（沿用 12-28 判定）",
}


def build_insights(repos):
    total = sum(r[4] for r in repos)
    top, second, third = repos[:3]
    diff = total - PREV_TOTAL
    if diff >= 0:
        trend = f"微升约 {round(diff / PREV_TOTAL * 100, 1)}%" if diff else "基本持平"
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
        f'<li><b>Decepticon 涨星登顶，GitHub 原始榜单首位是 agent-sprite-forge</b>：Decepticon（+{top[4]:,}）、agent-sprite-forge（+{second[4]:,}）与 agent-wechat（+{third[4]:,}）分列今日新增前三位；原始榜单首位为 0x0funky/agent-sprite-forge（+{second[4]:,}，按新增重排第 2），原始榜单第 3 为 Thysrael/Horizon（+{repos[4][4]:,}，按新增列第 5）。GitHub 排序不等于今日涨幅，本报告统一按今日新增 Star 降序呈现。</li>',
        f'<li><b>热度与上一期{trend}，维持 1.2 万档</b>：今日合计新增 <b>+{total:,}</b> Stars（{len(repos)} 仓库），较 {PREV_DATE}（+{PREV_TOTAL:,} / 11 仓库）{trend}，席位规模持平。近期走势：12-24 +7,233 → 12-25 +12,075 → 12-26 +10,905 → 12-27 +9,356 → 12-28 +9,501 → 12-29 +12,682 → 今日 +{total:,}，连续两日站稳 1.2 万档。</li>',
        f'<li><b>前三贡献 {round(trio / total * 100)}%、前六占 {round(six / total * 100)}%</b>：前三（Decepticon、agent-sprite-forge、agent-wechat）合计 +{trio:,} Stars，前六再加 Agent-Reach、Horizon、mattpocock/skills 合计 +{six:,}，其余 {len(repos) - 6} 个项目合计 +{total - six:,}；尾仓 infiniflow/ragflow 为 +{repos[-1][4]:,}，头尾差距约 {round(top[4] / repos[-1][4])} 倍，集中度较昨日进一步抬升。</li>',
        f'<li><b>语言分布：{langs}</b>：Python 以 {lang_stats["Python"]} 席居首，Rust 2 席（agent-wechat、impeccable），TypeScript、Go、Shell、JavaScript 各 1 席；全部语言色已内置于引擎，无灰色回退。</li>',
        f'<li><b>榜单换血：延续 5、新进 / 回归 6、掉榜 6</b>：相对 12-29，Decepticon、agent-sprite-forge、agent-wechat、Agent-Reach、Horizon 延续在榜；新进 shinyobjectz/raea，回归 HeyPuter/everything（上次 12-28）、mattpocock/skills（12-18）、NousResearch/hermes-agent（12-16）、pbakaus/impeccable（10-30）、infiniflow/ragflow（08-14）；opendatalab/MinerU、lusor-ai/lusor、sergebulaev/linkedin-skills、NVIDIA/warp、google/or-tools、yushui2022/Moltskin-Browser 退出，换手率约 {round(6 / len(repos) * 100)}%。</li>',
        f'<li><b>AI / Agent 相关 {len(AI_NAMES)}/{len(repos)}（显式白名单）</b>：{ai_list}。非 AI 2 项为 {non_ai}。BitterSecurity/Decepticon 因「自主攻防智能体」本体定位计入 AI；infiniflow/ragflow 因「agent-native database / RAG 上下文基础设施」定位计入。</li>',
        f'<li><b>主题观察：智能体技能与「真实世界入口」双线并进</b>：Decepticon 将自主智能体用于授权红队攻防，agent-sprite-forge、mattpocock/skills、pbakaus/impeccable 分别覆盖游戏美术、工程技能与设计审查三套技能矩阵；agent-wechat 与 Agent-Reach 把即时通讯和社交内容平台接入智能体，Horizon 提供主题化新闻雷达，hermes-agent 主打长期成长的自适应智能体；raea 以本地 GPU 渲染多模态内容，ragflow 负责 RAG 上下文底座，HeyPuter/everything 代表开源软件重建运动。</li>',
        f'<li><b>里程碑与高星仓库</b>：mattpocock/skills 以 361,114 星居首，NousResearch/hermes-agent 277,631、pbakaus/impeccable 133,180、Agent-Reach 130,532 同处 10 万+ 阵营（共 4 座），infiniflow/ragflow 96,790 逼近 10 万；低星高增代表为 shinyobjectz/raea（8,094 星 +295）与 thisnick/agent-wechat（5,354 星 +1,877）。无 100 万+ 星项目。</li>',
        f'<li><b>内容口径核验通过</b>：今日 11 个仓库无政治敏感、无 VPN / 代理 / 规避访问服务类工具，全部收录。Decepticon 与 agent-wechat 沿用 12-29 的 README 核验结论（授权红队需书面授权；开源微信客户端为 AI 接入场景），HeyPuter/everything 沿用 12-28 判定；raea、impeccable、hermes-agent 经 GitHub API 元数据确认定位。</li>',
        f'<li><b>数据可信度</b>：原始 HTML 为 546,733 字节、以 &lt;/html&gt; 完整闭合、含 11 个 Box-row，且 mtime 校验为本轮新写入；WebFetch 的 since=daily 独立视图逐项匹配全部 11 个仓库、顺序与今日新增，合计同为 +{total:,}。累计 Star 以原始 HTML 为准。</li>',
    ]


if __name__ == "__main__":
    base.TODAY = date(2026, 12, 30)
    base.TODAY_STR = TODAY_STR
    base.TODAY_FMT = TODAY_FMT
    base.REPOS = REPOS
    base.build_insights = build_insights
    assert len(REPOS) == 11
    assert sum(r[4] for r in REPOS) == 12696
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
    print("Summary: 11 repos, +12,696 stars today (no exclusions)")
