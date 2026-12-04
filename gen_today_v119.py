"""Generate GitHub Trending report for 2026-12-04 (v119).

DATA SOURCE (verified this run)
-------------------------------
curl via --resolve 140.82.112.3: rc=0, 599,031 chars / 599,228 bytes,
complete document ending in </html>, exactly 16 Box-row articles; raw file
mtime 2026-12-04 12:33:37 CST, fresh. WebFetch cross-check: SAME 16 repos,
SAME display order, SAME stars-today values
(1422/904/585/513/290/966/119/126/759/689/490/402/365/446/833/694);
both views +9,603 (WebFetch's cached total-star counts lag by a few stars,
so cumulative stars are taken from the fresh raw HTML).

CONTENT JUDGMENT
----------------
All 16 repos carry over from 12-03 (thirteenth consecutive all-carryover
issue), same raw display order and same upstream blurbs. AI / Agent
whitelist reused from v107's README verification: 11/16. No
circumvention/VPN tools, no political sensitivity. Ghost-Downloader-3
remains included per the 2026-09-30 rule.

Reuses the polished light/dark HTML + MD + index generation engine from
gen_today_v26 (via v118) by overriding its module globals.
"""

from datetime import date

import gen_today_v118 as prev
import gen_today_v26 as base
import nav_utils

TODAY_STR = "2026-12-04"
TODAY_FMT = "2026年12月4日"

# name -> (total_stars, today_stars), from the fresh raw HTML
UPDATES = {
    "elementalsouls/Claude-BugHunter": (34636, 1422),
    "obra/superpowers": (332366, 904),
    "HKUDS/CLI-Anything": (70662, 585),
    "jingyaogong/minimind": (75377, 513),
    "cursor/plugins": (21425, 290),
    "firecrawl/firecrawl": (216398, 966),
    "nginx/nginx": (34376, 119),
    "openvinotoolkit/openvino": (13767, 126),
    "cathrynlavery/diagram-design": (78688, 759),
    "mvanhorn/last30days-skill": (80334, 689),
    "google-labs-code/stitch-skills": (16211, 490),
    "mjmirza/app-store-compliance": (11019, 402),
    "Tracer-Cloud/opensre": (18080, 365),
    "toeverything/AFFiNE": (82211, 446),
    "XiaoYouChR/Ghost-Downloader-3": (24397, 833),
    "zhouxiaoka/autoclip": (21703, 694),
}

# Cumulative-star strings embedded in yesterday's Chinese blurbs.
STAR_OLD_NEW = {
    "33,377": "34,636", "331,587": "332,366", "70,086": "70,662",
    "74,928": "75,377", "21,162": "21,425", "215,580": "216,398",
    "34,268": "34,376", "13,633": "13,767", "78,016": "78,688",
    "79,702": "80,334", "15,799": "16,211", "10,665": "11,019",
    "17,675": "18,080", "81,818": "82,211", "23,697": "24,397",
    "21,107": "21,703",
}

# Daily-gain strings embedded in yesterday's Chinese blurbs (always with '+').
GAIN_OLD_NEW = {
    "+1,595": "+1,422", "+973": "+904", "+839": "+966", "+809": "+759",
    "+771": "+833", "+790": "+694", "+693": "+689", "+132": "+119",
}

# Ranking phrases that changed with today's gains (sorted by today's stars).
RANK_OLD_NEW = {
    "obra/superpowers": ("今日涨幅第二", "今日涨幅第三"),
    "firecrawl/firecrawl": ("今日涨幅第三", "今日涨幅第二"),
    "cathrynlavery/diagram-design": ("今日涨幅第四", "今日涨幅第五"),
    "XiaoYouChR/Ghost-Downloader-3": ("今日涨幅第六", "今日涨幅第四"),
    "zhouxiaoka/autoclip": ("今日涨幅第五", "今日涨幅第六"),
}

# Chinese ordinals for "连续第N日在榜": shift every day by one, longest first
# to avoid cascading replacements.
DAY_OLD_NEW = [("十六", "十七"), ("十五", "十六"), ("十四", "十五"),
               ("十三", "十四"), ("十二", "十三")]


def _desc(name, old):
    for a, b in STAR_OLD_NEW.items():
        old = old.replace(a, b)
    for a, b in GAIN_OLD_NEW.items():
        old = old.replace(a, b)
    if name in RANK_OLD_NEW:
        a, b = RANK_OLD_NEW[name]
        assert a in old, (name, a)
        old = old.replace(a, b)
    for a, b in DAY_OLD_NEW:
        old = old.replace("连续第" + a + "日在榜", "连续第" + b + "日在榜")
    if name == "elementalsouls/Claude-BugHunter":
        old = old.replace("突破 3.3 万大关", "突破 3.4 万大关")
    if name == "HKUDS/CLI-Anything":
        old = old.replace("累计 Star 70,662，首破 7 万。", "累计 Star 70,662，站稳 7 万。")
    if name == "mvanhorn/last30days-skill":
        old = old.replace("距 8 万仅 298 星", "突破 8 万大关")
    return old


REPOS = []
for name, url, lang, _old_stars, _old_today, old_desc in prev.REPOS:
    total, today = UPDATES[name]
    desc = _desc(name, old_desc)
    assert not any(a in desc for a in STAR_OLD_NEW), (name, "stale total star count")
    assert not any(a in desc for a in GAIN_OLD_NEW), (name, "stale daily gain")
    REPOS.append((name, url, lang, total, today, desc))

CATS = {}
AI_NAMES = prev.AI_NAMES
NON_AI_REASON = prev.NON_AI_REASON


def build_insights(repos):
    repos = sorted(repos, key=lambda r: (r[4], r[3]), reverse=True)
    ins = []
    lang_stats = {}
    for r in repos:
        lang_stats[r[2] or "Unknown"] = lang_stats.get(r[2] or "Unknown", 0) + 1
    total_today = sum(r[4] for r in repos)
    top, second, third = repos[0], repos[1], repos[2]
    rank1 = REPOS[0]

    ins.append(f'<li><b>{top[0].split("/")[-1]} 今日涨星最快，且为 GitHub 原始榜单首位</b>：单日新增 <b>+{top[4]:,}</b> Stars，连续第十三日在榜并再度登顶涨幅榜；README 维持 85 个技能、16 条斜杠命令与 681 个已公开漏洞报告模式，累计 Star {top[3]:,}，突破 3.4 万。GitHub 的榜单排序并非按当日涨幅，但今日两者恰好一致；本报告统一按「今日新增 Star」重排，原始榜单首位为 {rank1[0].split("/")[-1]}（+{rank1[4]:,}），与重排后第一名相同。</li>')

    maxc = max(lang_stats.values())
    top_langs = [l for l, c in lang_stats.items() if c == maxc]
    others = "、".join(f"{l}（{c}）" for l, c in sorted(lang_stats.items(), key=lambda x: -x[1]) if l not in top_langs)
    ins.append(f'<li><b>{"与".join(top_langs)} 以 {maxc}/{len(repos)} 席居首</b>：Python 包揽 Claude-BugHunter、CLI-Anything、minimind、last30days-skill、opensre、Ghost-Downloader-3、autoclip 七席；其余分布：{others}，共 {len(lang_stats)} 种语言（TypeScript 4 / Shell 2 / C、C++、HTML 各 1），无缺色回退。</li>')

    trio_pct = int(round((top[4] + second[4] + third[4]) / total_today * 100))
    ins.append(f'<li><b>头部三强贡献约 {trio_pct}% 增量</b>：Claude-BugHunter（+{top[4]:,}）、firecrawl（+{second[4]:,}）与 superpowers（+{third[4]:,}）领跑，合计占今日总增量（+{total_today:,}）的 <b>{trio_pct}%</b>；16 个仓库中仍仅 1 席单日涨幅破千，长尾由 nginx +{repos[-1][4]:,} 收尾，全部 16 席均破百。</li>')

    delta_pct = int(round(abs(total_today - 9686) / 9686 * 100))
    ins.append(f'<li><b>热度微降约 −{delta_pct}%，仓库数持平 16</b>：今日新增合计 <b>+{total_today:,}</b> Stars（{len(repos)} 个仓库），较上期 12-03（+9,686 / 16 个仓库）微降约 <b>{delta_pct}%</b>；近期走势 11-30 +8,114 → 12-01 +10,132 → 12-02 +10,386 → 12-03 +9,686 → 今日 +9,603，连续两日站 9 千档。</li>')

    ai_list = "、".join(r[0].split("/")[-1] for r in repos if r[0] in AI_NAMES)
    non_ai = [r for r in repos if r[0] not in AI_NAMES]
    non_ai_txt = "、".join(f"{r[0].split('/')[-1]}（{NON_AI_REASON.get(r[0], '无 AI 身份')}）" for r in non_ai)
    ins.append(f'<li><b>AI / Agent 相关 {len(AI_NAMES)}/{len(repos)}</b>：{ai_list}。非 AI 的 5 个为 {non_ai_txt}。口径沿用 11-20 的 README 核验：opensre / diagram-design 计入 AI；app-store-compliance 的 AI 技能为附属功能不计入；Ghost-Downloader-3 属通用媒体下载器，按 09-30 规则不剔除、也不计 AI。</li>')

    ins.append('<li><b>新面孔 0、回归 0、延续 16、掉榜 0——连续第十三日「零换手」</b>：今日 16 席与 12-03 <b>完全一致</b>，GitHub 原始榜单的展示顺序及上游简介亦未变，换手率连续第十三期为 0%。榜单稳定性极高，变化主要来自各仓库的星数与当日涨幅。</li>')

    ins.append('<li><b>主题观察：「技能 + 真实工作流」双线延续第十三期</b>——<b>Claude-BugHunter</b> 以 85 个漏洞挖掘/红队技能、单日 +1,422 再度登顶，<b>firecrawl</b>（+966）作为外部知识底座升至涨幅第二，<b>superpowers</b>（+904）把 TDD、评审、子智能体协作固化为可组合技能退居第三，<b>Ghost-Downloader-3</b>（+833）、<b>diagram-design</b>（+759）与 <b>autoclip</b>（+694）分列四至六位。中文阵营四席：minimind、Ghost-Downloader-3、autoclip 与 AFFiNE。</li>')

    ins.append('<li><b>里程碑观察</b>：今日 <b>2 个 10 万+ 星仓库</b>——<b>superpowers 332,366</b> 站稳 33 万、<b>firecrawl 216,398</b> 站稳 21 万；<b>Claude-BugHunter 34,636</b> 突破 3.4 万，<b>last30days-skill 80,334 如期突破 8 万</b>（昨日 79,702），AFFiNE 82,211 站稳 8 万，diagram-design 78,688 与 minimind 75,377 构成 7 万梯队，CLI-Anything 70,662 站稳 7 万；app-store-compliance 仅 11,019 星却单日 +402，仍是典型「低星高增」。今日无 100 万+ 仓库。</li>')

    for label, kws in CATS.items():
        matched = [r for r in repos if any(k in (r[5] or "").lower() or k in r[0].lower() for k in kws)]
        if matched:
            names = "、".join(r[0].split("/")[-1] for r in matched)
            ins.append(f'<li><b>{label}</b>：{names} 上榜，成为今日看点。</li>')
    return ins


if __name__ == "__main__":
    base.TODAY = date(2026, 12, 4)
    base.TODAY_STR = TODAY_STR
    base.TODAY_FMT = TODAY_FMT
    base.REPOS = REPOS
    base.build_insights = build_insights
    # Today's languages: Python / TypeScript / Shell / C / C++ / HTML --
    # all present in v26's LANG_COLORS, no patch needed.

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
    missing = sorted({r[2] for r in REPOS if r[2] and r[2] not in base.LANG_COLORS})
    print("Languages missing color:", missing if missing else "none")
