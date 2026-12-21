#!/usr/bin/env python3
"""Beautify all GitHub Trending reports: re-render every existing daily HTML
and index.html with a new, polished template. Data is parsed from each
existing file so nothing is lost, then everything is committed and pushed.

Design goals:
- index.html  -> month-grouped card grid (date / repo count / today stars)
- daily report -> gradient hero, Top-3 medal cards, language color stripe,
                  real progress bars for language distribution, gradient pills.
"""

import re
import glob
import subprocess
from datetime import date

WORKDIR = "."

# ----------------------------------------------------------------------------
# Shared, polished CSS (light + dark)
# ----------------------------------------------------------------------------
CSS = """
:root{
  --bg:#f6f7f9; --bg-soft:#eceff3; --card:#ffffff; --ink:#0b0f17; --muted:#5a6472;
  --line:#e5e8ee; --accent:#6d5efc; --accent-2:#13c2a3;
  --gold:#f6b73c; --silver:#9aa7b8; --bronze:#cd8a5c;
  --shadow-sm:0 1px 2px rgba(16,24,40,.05); --shadow:0 6px 24px rgba(16,24,40,.08);
  --shadow-lg:0 16px 40px rgba(16,24,40,.12); --radius:18px;
}
[data-theme="dark"]{
  --bg:#080b10; --bg-soft:#0e131b; --card:#10151e; --ink:#e8edf4; --muted:#8a96a8;
  --line:#1c2531; --accent:#8b7bff; --accent-2:#22d3b0;
  --gold:#ffcc5c; --silver:#aab6c6; --bronze:#d99a6c;
  --shadow-sm:0 1px 2px rgba(0,0,0,.3); --shadow:0 8px 28px rgba(0,0,0,.4);
  --shadow-lg:0 18px 44px rgba(0,0,0,.5); --radius:18px;
}
*{box-sizing:border-box;margin:0;padding:0}
body{font-family:-apple-system,BlinkMacSystemFont,'Segoe UI','Noto Sans SC',Helvetica,Arial,sans-serif;
  background:var(--bg);color:var(--ink);line-height:1.6;-webkit-font-smoothing:antialiased;
  transition:background .3s,color .3s;min-height:100vh}
a{color:inherit}
.toggle{position:absolute;top:20px;right:22px;z-index:3;display:inline-flex;align-items:center;gap:8px;
  background:rgba(255,255,255,.1);border:1px solid rgba(255,255,255,.2);color:#fff;padding:8px 14px;
  border-radius:999px;cursor:pointer;font-size:.85rem;font-weight:600;transition:.2s}
.toggle:hover{background:rgba(255,255,255,.18)}
/* ---------- HERO ---------- */
.hero{position:relative;overflow:hidden;color:#fff;text-align:center;padding:74px 24px 60px;
  background:
    radial-gradient(900px 420px at 12% -30%, rgba(109,94,252,.35), transparent 60%),
    radial-gradient(820px 420px at 92% -10%, rgba(19,194,163,.28), transparent 55%),
    linear-gradient(135deg,#0a0e16 0%,#0f1420 55%,#0a0e16 100%)}
.hero::after{content:"";position:absolute;inset:0;pointer-events:none;opacity:.5;
  background-image:linear-gradient(rgba(255,255,255,.04) 1px,transparent 1px),
                   linear-gradient(90deg,rgba(255,255,255,.04) 1px,transparent 1px);
  background-size:46px 46px;
  -webkit-mask-image:radial-gradient(720px 380px at 50% 0%,#000,transparent 75%);
          mask-image:radial-gradient(720px 380px at 50% 0%,#000,transparent 75%)}
.hero-inner{position:relative;z-index:1;max-width:920px;margin:0 auto}
.eyebrow{display:inline-flex;align-items:center;gap:8px;font-size:.78rem;letter-spacing:.14em;
  text-transform:uppercase;color:rgba(255,255,255,.72);background:rgba(255,255,255,.08);
  border:1px solid rgba(255,255,255,.16);padding:6px 14px;border-radius:999px;margin-bottom:18px}
.hero h1{font-size:2.6rem;font-weight:800;letter-spacing:-.02em;margin-bottom:10px;
  background:linear-gradient(180deg,#fff,#cdd3e0);-webkit-background-clip:text;background-clip:text;color:transparent}
.hero .sub{color:rgba(255,255,255,.74);font-size:1.05rem}
.stats{display:flex;gap:14px;justify-content:center;flex-wrap:wrap;margin-top:30px}
.stat{background:rgba(255,255,255,.07);border:1px solid rgba(255,255,255,.14);backdrop-filter:blur(6px);
  border-radius:16px;padding:16px 22px;min-width:132px}
.stat .n{font-size:1.7rem;font-weight:800;background:linear-gradient(90deg,#fff,#b9c0d4);
  -webkit-background-clip:text;background-clip:text;color:transparent}
.stat .l{font-size:.78rem;color:rgba(255,255,255,.66);margin-top:2px}
/* ---------- LAYOUT ---------- */
.wrap{max-width:960px;margin:0 auto;padding:0 20px}
.backnav{max-width:960px;margin:22px auto 0;padding:0 20px}
.backnav a{display:inline-flex;align-items:center;gap:6px;color:var(--muted);text-decoration:none;
  font-size:.9rem;font-weight:600;transition:.15s}
.backnav a:hover{color:var(--accent)}
.section{margin:46px auto}
.section-head{display:flex;align-items:baseline;gap:12px;margin-bottom:18px;flex-wrap:wrap}
.section-head h2{font-size:1.4rem;font-weight:800;letter-spacing:-.01em}
.section-head .hint{font-size:.85rem;color:var(--muted)}
/* ---------- REPO CARD ---------- */
.repo{position:relative;display:grid;grid-template-columns:56px 1fr;gap:18px;background:var(--card);
  border:1px solid var(--line);border-radius:var(--radius);padding:20px 22px 20px 24px;margin-bottom:14px;
  box-shadow:var(--shadow-sm);transition:transform .18s ease,border-color .18s,box-shadow .18s}
.repo:hover{transform:translateY(-3px);border-color:var(--accent);box-shadow:var(--shadow-lg)}
.repo::before{content:"";position:absolute;left:0;top:16px;bottom:16px;width:4px;border-radius:0 4px 4px 0;
  background:var(--stripe,#cbd2dc)}
.rank{width:56px;height:56px;border-radius:14px;display:flex;align-items:center;justify-content:center;
  font-weight:800;font-size:1.15rem;background:var(--bg-soft);color:var(--muted);border:1px solid var(--line)}
.repo.top1 .rank{background:linear-gradient(145deg,#fff3d1,#ffe39a);color:#9a6b00;border-color:#f3d27a}
.repo.top2 .rank{background:linear-gradient(145deg,#f2f5f9,#dde4ee);color:#5b6b7e;border-color:#cfd8e4}
.repo.top3 .rank{background:linear-gradient(145deg,#fbe7d6,#f0c9a6);color:#92552a;border-color:#e6c09a}
.r-main{min-width:0}
.r-head{display:flex;align-items:center;gap:12px;flex-wrap:wrap;margin-bottom:6px}
.r-name{font-size:1.12rem;font-weight:700;color:var(--ink);text-decoration:none;letter-spacing:-.01em}
.r-name:hover{color:var(--accent)}
.r-name .owner{color:var(--muted);font-weight:500}
.gain{margin-left:auto;font-size:.82rem;font-weight:700;color:#fff;
  background:linear-gradient(90deg,var(--accent),var(--accent-2));padding:5px 13px;border-radius:999px;
  white-space:nowrap;box-shadow:var(--shadow-sm)}
.r-desc{font-size:.92rem;color:var(--muted);line-height:1.6;margin-bottom:12px}
.r-meta{display:flex;align-items:center;gap:14px;flex-wrap:wrap;font-size:.85rem;color:var(--muted)}
.lang{display:inline-flex;align-items:center;gap:7px}
.lang .dot{width:11px;height:11px;border-radius:50%}
.r-meta b{color:var(--ink);font-weight:700}
/* ---------- LANGUAGE BARS ---------- */
.lang-list{display:grid;grid-template-columns:1fr 1fr;gap:14px 28px}
.lrow{display:flex;align-items:center;gap:12px}
.lname{width:108px;flex-shrink:0;font-size:.88rem;color:var(--ink);font-weight:600;display:flex;align-items:center;gap:7px}
.lname .dot{width:10px;height:10px;border-radius:50%}
.ltrack{flex:1;height:9px;background:var(--bg-soft);border-radius:999px;overflow:hidden}
.lfill{height:100%;border-radius:999px;background:var(--c,var(--accent))}
.lcount{width:54px;text-align:right;font-size:.82rem;color:var(--muted);font-weight:600}
/* ---------- INSIGHTS ---------- */
.insights{background:var(--card);border:1px solid var(--line);border-radius:var(--radius);padding:24px 26px;
  box-shadow:var(--shadow-sm)}
.insights ul{list-style:none;display:grid;gap:12px;margin-top:6px}
.insights li{position:relative;padding-left:26px;color:var(--muted);line-height:1.6}
.insights li::before{content:"\\25B9";position:absolute;left:0;top:0;color:var(--accent);font-weight:800}
.insights li b{color:var(--ink)}
/* ---------- FOOTER ---------- */
.footer{margin-top:56px;border-top:1px solid var(--line);padding:30px 24px;text-align:center;
  color:var(--muted);font-size:.85rem;line-height:1.8}
.footer a{color:var(--accent);text-decoration:none}
.footer a:hover{text-decoration:underline}
/* ---------- INDEX / ARCHIVE ---------- */
.archive{max-width:1000px;margin:0 auto;padding:0 20px}
.month{margin:46px auto 6px;font-size:1.15rem;font-weight:800;color:var(--ink);display:flex;align-items:center;gap:10px}
.month::after{content:"";flex:1;height:1px;background:var(--line)}
.grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(210px,1fr));gap:16px;margin-top:18px}
.day{display:flex;flex-direction:column;gap:6px;background:var(--card);border:1px solid var(--line);
  border-radius:16px;padding:18px 20px;text-decoration:none;color:inherit;transition:.18s;position:relative;overflow:hidden}
.day:hover{transform:translateY(-4px);border-color:var(--accent);box-shadow:var(--shadow-lg)}
.day .d-date{font-size:1.08rem;font-weight:800;color:var(--ink);letter-spacing:-.01em}
.day .d-sub{font-size:.82rem;color:var(--muted)}
.day .d-bar{margin-top:10px;height:6px;border-radius:999px;background:linear-gradient(90deg,var(--accent),var(--accent-2))}
.badge-new{position:absolute;top:13px;right:13px;font-size:.66rem;font-weight:700;color:#fff;
  background:linear-gradient(90deg,var(--accent),var(--accent-2));padding:3px 9px;border-radius:999px;
  letter-spacing:.04em}
@media(max-width:680px){
  .hero h1{font-size:1.9rem}
  .lang-list{grid-template-columns:1fr}
  .repo{grid-template-columns:48px 1fr;gap:14px;padding:16px 16px 16px 20px}
  .rank{width:48px;height:48px;font-size:1rem}
  .gain{margin-left:0}
}
"""


# ----------------------------------------------------------------------------
# Parse existing daily HTML to recover repo data
# ----------------------------------------------------------------------------
LANG_COLORS = {
    "Python": "#3776AB", "TypeScript": "#3178C6", "JavaScript": "#F7DF1E",
    "Rust": "#CE422B", "Go": "#00ADD8", "C++": "#00599C", "C": "#A8B9CC",
    "Java": "#ED8B00", "Shell": "#89E051", "Ruby": "#CC342D", "PHP": "#777BB4",
    "Swift": "#FA7343", "Kotlin": "#7F52FF", "Dart": "#0175C2", "HTML": "#E34F26",
    "CSS": "#1572B6", "Jupyter Notebook": "#DA5B0B", "Haskell": "#5E5086",
    "C#": "#178600", "Vue": "#41B883", "R": "#276DC3", "Lua": "#000080",
    "Unknown": "#888888", "—": "#888888",
}


def parse_table(html):
    """Table-format reports. Name/url come from either the github.com link or
    (for plain-text tables) an 'owner/repo' token in a cell. Description is the
    cell with the most CJK characters (descriptions are Chinese)."""
    rows = re.findall(r"<tr>(.*?)</tr>", html, re.S)
    repos = []
    for row in rows:
        cells = re.findall(r"<td[^>]*>(.*?)</td>", row, re.S)
        if len(cells) < 4:
            continue
        texts = [re.sub(r"<.*?>", "", c).strip() for c in cells]
        # name: prefer href link, else plain-text owner/repo in a cell
        lm = re.search(r'href="(https://github\.com/([A-Za-z0-9._\-]+/[A-Za-z0-9._\-]+))"', row)
        name = lm.group(2) if lm else None
        url = lm.group(1) if lm else None
        if not name:
            for t in texts:
                mm = re.search(r"([A-Za-z0-9._\-]+/[A-Za-z0-9._\-]+)", t)
                if mm:
                    name = mm.group(1)
                    url = "https://github.com/" + name
                    break
        if not name or name.lower().startswith("lph12168x/"):
            continue
        total = 0
        today = 0
        lang = "Unknown"
        for t in texts:
            if re.fullmatch(r"[\d,]+", t):
                total = int(t.replace(",", ""))
            elif t.startswith("+"):
                today = int(re.sub(r"\D", "", t) or 0)
        for kw in LANG_COLORS:
            if kw in ("Unknown", "—"):
                continue
            if kw in " ".join(texts):
                lang = kw
                break
        # description = the text cell with the most CJK chars; falls back to the
        # longest non-numeric, non-name cell.
        cands = [t for t in texts if len(t) > 10 and t != name and not re.fullmatch(r"[\d,+]+", t)]
        cjk = lambda s: sum(1 for ch in s if "\u4e00" <= ch <= "\u9fff")
        desc = max(cands, key=lambda s: (cjk(s), len(s))) if cands else ""
        repos.append({"name": name, "url": url, "lang": lang,
                      "color": LANG_COLORS.get(lang, "#888888"),
                      "total": total, "today": today, "desc": desc.strip()})
    return repos


def parse_generic(html):
    """Robust parser keyed on github.com/owner/repo links — works across
    every historical HTML schema (cards, tables, lists)."""
    link_re = re.compile(
        r'<a\s+[^>]*href="(https://github\.com/([A-Za-z0-9._\-]+/[A-Za-z0-9._\-]+))/?"', re.I)
    repos = []
    seen = set()
    for m in link_re.finditer(html):
        url = m.group(1)
        name = m.group(2)
        if name in seen or name.lower().startswith("lph12168x/"):
            continue
        seen.add(name)
        pos = m.start()
        win = html[max(0, pos - 250):pos + 1200]
        end = html.find("</a>", pos)
        after = html[end:end + 1700] if end != -1 else html[pos:pos + 1700]

        # total stars
        total = 0
        tm = re.search(r'(?:star-total">|⭐|&#11088;)\s*([\d,]+)', win)
        if tm:
            total = int(tm.group(1).replace(",", ""))
        else:
            bm = re.search(r'(?:^|[\s">])([\d,]{4,})', after)
            if bm:
                total = int(bm.group(1).replace(",", ""))

        # today stars (explicit gain markers only; table 今日 handled by parse_table)
        today = 0
        ym = (re.search(r'star-today">\+([\d,]+)', win)
              or re.search(r'class="stars-today">\+([\d,]+)', win)
              or re.search(r'class="gain">\+([\d,]+)', win)
              or re.search(r'\+([\d,]+)\s*(?:⭐\s*)?today', win))
        if ym:
            today = int(ym.group(1).replace(",", ""))

        # language + color
        lang = "Unknown"
        color = "#888888"
        lm = re.search(r'(?:lang-tag|lang-dot)"\s*style="background:(#?[0-9a-fA-F]{3,8})', win)
        if lm:
            c = lm.group(1)
            color = c if c.startswith("#") else "#" + c
            sm = re.search(r'(?:lang-tag|lang-dot)"\s*style="background:[^"]*"[^>]*>([^<]*)<', win)
            if sm and sm.group(1).strip():
                lang = sm.group(1).strip()
        if lang == "Unknown" or color == "#888888":
            for kw, c in LANG_COLORS.items():
                if kw in ("Unknown", "—"):
                    continue
                if re.search(r">" + re.escape(kw) + r"<", win):
                    lang, color = kw, c
                    break

        # description: first substantial text node after the link
        desc = ""
        dm = re.search(r">\s*([\u4e00-\u9fffA-Za-z][^<>]{15,220}?)\s*<", after)
        if dm:
            d = dm.group(1).strip()
            if d != name and not d.startswith(name.split("/")[-1]):
                desc = d

        repos.append({"name": name, "url": url, "lang": lang, "color": color,
                      "total": total, "today": today, "desc": desc})
    return repos


def parse_day(path):
    html = open(path, encoding="utf-8").read()
    is_table = "<tr>" in html
    repos = []
    seen = set()

    def _merge(src):
        for r in src:
            if r["name"] not in seen:
                repos.append(r)
                seen.add(r["name"])

    # For table-format reports, parse_table is authoritative: parse_generic
    # misaligns name/desc inside dense table cells. For card-format reports,
    # parse_generic is authoritative. The other parser only fills gaps.
    if is_table:
        _merge(parse_table(html))
    _merge(parse_generic(html))
    segs = re.split(r'<div class="repo[ "][^>]*>', html)
    if len(segs) > 1 and "r-name" in segs[1]:
        for seg in segs[1:]:
            try:
                nm = re.search(r'<a class="r-name"[^>]*href="([^"]+)"[^>]*>(.*?)</a>', seg, re.S)
                dm = re.search(r'<p class="r-desc">(.*?)</p>', seg, re.S)
                tm = re.search(r'★\s*<b>([\d,]+)</b>', seg)
                ym = re.search(r'class="gain">\+([\d,]+)', seg) or re.search(r'今日\s*<b>\+([\d,]+)</b>', seg)
                if not (nm and dm and tm and ym):
                    continue
                _merge([{"name": re.sub(r"<.*?>", "", nm.group(2)).strip(), "url": nm.group(1).strip(),
                         "lang": "Unknown", "color": "#888888",
                         "total": int(tm.group(1).replace(",", "")),
                         "today": int(ym.group(1).replace(",", "")),
                         "desc": re.sub(r"<.*?>", "", dm.group(1)).strip()}])
            except Exception:
                continue
    segs = html.split('<div class="repo-card">')
    for seg in segs[1:]:
        try:
            nm = re.search(r'<a class="repo-name"[^>]*href="([^"]+)"[^>]*>(.*?)</a>', seg, re.S)
            dm = re.search(r'(?:<p|<div) class="repo-desc">(.*?)(?:</p>|</div>)', seg, re.S)
            tm = re.search(r'(?:⭐|&#11088;)\s*([\d,]+)', seg)
            ym = re.search(r'class="stars-today">\+([\d,]+)', seg)
            if not (nm and dm and tm and ym):
                continue
            _merge([{"name": re.sub(r"<.*?>", "", nm.group(2)).strip(), "url": nm.group(1).strip(),
                     "lang": "Unknown", "color": "#888888",
                     "total": int(tm.group(1).replace(",", "")),
                     "today": int(ym.group(1).replace(",", "")),
                     "desc": re.sub(r"<.*?>", "", dm.group(1)).strip()}])
        except Exception:
            continue
    return repos


def fmt_date(ds):
    try:
        return date.fromisoformat(ds).strftime("%Y年%m月%d日")
    except ValueError:
        return ds


# ----------------------------------------------------------------------------
# Daily report
# ----------------------------------------------------------------------------
def render_day(date_str, repos):
    # Repos must be ranked by today's gain (desc), then total stars (desc) so
    # that #1 gets the gold medal and the "按今日新增 Star 排序" header is true.
    # Source HTML files are NOT pre-sorted this way, so we sort here.
    repos = sorted(repos, key=lambda r: (r["today"], r["total"]), reverse=True)
    date_fmt = fmt_date(date_str)
    has_today = any(r["today"] > 0 for r in repos)
    total_today = sum(r["today"] for r in repos)
    lang_stats = {}
    for r in repos:
        lang_stats[r["lang"]] = lang_stats.get(r["lang"], 0) + 1
    max_cnt = max(lang_stats.values()) if lang_stats else 1

    cards = []
    for i, r in enumerate(repos, 1):
        owner = r["name"].split("/", 1)[0] if "/" in r["name"] else ""
        repo_part = r["name"].split("/", 1)[1] if "/" in r["name"] else r["name"]
        top_cls = " top1" if i == 1 else " top2" if i == 2 else " top3" if i == 3 else ""
        gain = f'<span class="gain">+{r["today"]:,} ★ 今日</span>' if r["today"] > 0 else ""
        today_meta = f'<span>今日 <b>+{r["today"]:,}</b></span>' if r["today"] > 0 else ""
        cards.append(f'''    <div class="repo{top_cls}" style="--stripe:{r['color']}">
      <div class="rank">#{i}</div>
      <div class="r-main">
        <div class="r-head">
          <a class="r-name" href="{r['url']}" target="_blank"><span class="owner">{owner}/</span>{repo_part}</a>
          {gain}
        </div>
        <p class="r-desc">{r['desc']}</p>
        <div class="r-meta">
          <span class="lang"><span class="dot" style="background:{r['color']}"></span>{r['lang']}</span>
          <span>★ <b>{r['total']:,}</b></span>
          {today_meta}
        </div>
      </div>
    </div>''')
    cards_html = "\n".join(cards)

    lang_rows = []
    for lang, cnt in sorted(lang_stats.items(), key=lambda x: (-x[1], x[0])):
        color = next((r["color"] for r in repos if r["lang"] == lang), "#888")
        pct = max(8, int(cnt / max_cnt * 100))
        lang_rows.append(f'''        <div class="lrow">
          <span class="lname"><span class="dot" style="background:{color}"></span>{lang}</span>
          <span class="ltrack"><span class="lfill" style="--c:{color};width:{pct}%"></span></span>
          <span class="lcount">{cnt} 个</span>
        </div>''')
    lang_html = "\n".join(lang_rows)

    # insights
    top = repos[0]
    top_langs = [l for l, c in lang_stats.items() if c == max_cnt]
    ai_kw = ["ai", "agent", "llm", "gpt", "claude", "codex", "machine learning", "ml"]
    ai = sum(1 for r in repos if any(k in r["desc"].lower() for k in ai_kw))
    rust = lang_stats.get("Rust", 0)
    china = sum(1 for r in repos if any(o in r["name"].lower() for o in
                ["alibaba", "tencent", "baidu", "huawei", "bytedance", "ant-", "dingtalk"]))
    if has_today:
        ins = [f'<li><b>{top["name"]} 领跑今日榜单</b>：今日新增 <b>+{top["today"]:,}</b> Stars。</li>']
    else:
        ins = [f'<li><b>{top["name"]} 领跑榜单</b>：总 Stars 达 <b>{top["total"]:,}</b>。</li>']
    if len(top_langs) > 1:
        ins.append(f'<li><b>多语言并驾齐驱</b>：{"、".join(top_langs)} 各占据 {max_cnt} 个 Trending 席位，并列第一。</li>')
    else:
        ins.append(f'<li><b>{top_langs[0]} 最为活跃</b>：占据 {max_cnt} 个 Trending 席位，占比 {int(max_cnt/len(repos)*100)}%。</li>')
    if ai:
        ins.append(f'<li><b>AI 赛道持续火热</b>：{ai} 个仓库与 AI/Agent 相关，Claude Code 技能生态、AI 助手、Agent 框架多点开花。</li>')
    if rust:
        ins.append(f'<li><b>Rust 表现抢眼</b>：{rust} 个 Rust 项目上榜，端侧高性能工具持续受追捧。</li>')
    if china:
        ins.append(f'<li><b>中国项目表现亮眼</b>：{china} 个来自中国团队/开发者的项目上榜。</li>')
    ins_html = "\n".join(ins)

    today_stat = (f'<div class="stat"><div class="n">+{total_today:,}</div>'
                  f'<div class="l">今日新增 Stars</div></div>') if has_today else ""
    sub_extra = f" · 今日新增 +{total_today:,} Stars" if has_today else ""
    sort_hint = "按今日新增 Star 排序" if has_today else "按总 Star 数排序"

    return f'''<!DOCTYPE html>
<html lang="zh-CN">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>GitHub Trending {date_fmt} · 每日简报</title>
  <style>{CSS}</style>
</head>
<body>
  <header class="hero">
    <button class="toggle" onclick="toggleTheme()" id="themeBtn">🌙 Dark</button>
    <div class="hero-inner">
      <span class="eyebrow">📈 GitHub Trending</span>
      <h1>每日热门仓库简报</h1>
      <p class="sub">{date_fmt} · 共 {len(repos)} 个仓库登上 Trending{sub_extra}</p>
      <div class="stats">
        <div class="stat"><div class="n">{len(repos)}</div><div class="l">Trending 仓库</div></div>
        {today_stat}
        <div class="stat"><div class="n">{len(lang_stats)}</div><div class="l">编程语言</div></div>
      </div>
    </div>
  </header>
  <div class="backnav"><a href="index.html">← 返回日报列表</a></div>
  <div class="wrap section">
    <div class="section-head"><h2>🔥 今日热门</h2><span class="hint">{sort_hint}</span></div>
{cards_html}
  </div>
  <div class="wrap section">
    <div class="section-head"><h2>📊 编程语言分布</h2></div>
    <div class="lang-list">
{lang_html}
    </div>
  </div>
  <div class="wrap section">
    <div class="insights">
      <div class="section-head"><h2>💡 今日看点</h2></div>
      <ul>
{ins_html}
      </ul>
    </div>
  </div>
  <div class="footer">
    🔗 数据来源 <a href="https://github.com/trending" target="_blank">GitHub Trending</a> · 自动生成于 {date_fmt} CST<br>
    由 <a href="https://github.com/lph12168x" target="_blank">@lph12168x</a> 维护 · <a href="index.html">日报列表</a>
  </div>
  <script>
    (function(){{var t=localStorage.getItem("gh-trending-theme");
      if(t==="dark"){{document.documentElement.setAttribute("data-theme","dark");
        document.getElementById("themeBtn").innerHTML="☀️ Light";}})();
    function toggleTheme(){{var d=document.documentElement.getAttribute("data-theme")==="dark";
      if(d){{document.documentElement.removeAttribute("data-theme");localStorage.setItem("gh-trending-theme","light");
        document.getElementById("themeBtn").innerHTML="🌙 Dark";}}
      else{{document.documentElement.setAttribute("data-theme","dark");localStorage.setItem("gh-trending-theme","dark");
        document.getElementById("themeBtn").innerHTML="☀️ Light";}}}}
  </script>
</body>
</html>'''


# ----------------------------------------------------------------------------
# Index / archive
# ----------------------------------------------------------------------------
def render_index(days):
    """days: list of (date_str, repos) sorted desc"""
    total = len(days)
    # group by month
    months = {}
    for ds, repos in days:
        months.setdefault(ds[:7], []).append((ds, repos))
    blocks = []
    for ym in sorted(months.keys(), reverse=True):
        ym_label = date.fromisoformat(ym + "-01").strftime("%Y 年 %m 月")
        cards = []
        for ds, repos in months[ym]:
            total_today = sum(r["today"] for r in repos)
            has_today = any(r["today"] > 0 for r in repos)
            newest = " <span class='badge-new'>最新</span>" if ds == days[0][0] else ""
            sub = (f"{len(repos)} 个仓库 · 今日 +{total_today:,} ★"
                   if has_today else f"{len(repos)} 个仓库")
            cards.append(f'''      <a class="day" href="github-trending-{ds}.html">
        <div class="d-date">{fmt_date(ds)}{newest}</div>
        <div class="d-sub">{sub}</div>
        <div class="d-bar"></div>
      </a>''')
        blocks.append(f'''  <div class="month">{ym_label}</div>
  <div class="grid">
{chr(10).join(cards)}
  </div>''')
    archive_html = "\n".join(blocks)

    return f'''<!DOCTYPE html>
<html lang="zh-CN">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>GitHub Trending 每日简报 · 归档</title>
  <style>{CSS}</style>
</head>
<body>
  <header class="hero">
    <button class="toggle" onclick="toggleTheme()" id="themeBtn">🌙 Dark</button>
    <div class="hero-inner">
      <span class="eyebrow">📚 Archive</span>
      <h1>GitHub Trending 日报归档</h1>
      <p class="sub">已累计 {total} 期每日热门仓库简报</p>
    </div>
  </header>
  <div class="archive">
{archive_html}
  </div>
  <div class="footer">
    🔗 数据来源 <a href="https://github.com/trending" target="_blank">GitHub Trending</a> ·
    <a href="https://github.com/lph12168x/GitHub-Trending-Daily" target="_blank">GitHub 仓库</a>
  </div>
  <script>
    (function(){{var t=localStorage.getItem("gh-trending-theme");
      if(t==="dark"){{document.documentElement.setAttribute("data-theme","dark");
        document.getElementById("themeBtn").innerHTML="☀️ Light";}})();
    function toggleTheme(){{var d=document.documentElement.getAttribute("data-theme")==="dark";
      if(d){{document.documentElement.removeAttribute("data-theme");localStorage.setItem("gh-trending-theme","light");
        document.getElementById("themeBtn").innerHTML="🌙 Dark";}}
      else{{document.documentElement.setAttribute("data-theme","dark");localStorage.setItem("gh-trending-theme","dark");
        document.getElementById("themeBtn").innerHTML="☀️ Light";}}}}
  </script>
</body>
</html>'''


# ----------------------------------------------------------------------------
# Main
# ----------------------------------------------------------------------------
def main():
    import os
    import sys
    os.chdir(WORKDIR)
    files = sorted(glob.glob("github-trending-*.html"), reverse=True)
    days = []
    written = []

    if len(sys.argv) > 1 and sys.argv[1] == "test":
        for f in files:
            ds = f.replace("github-trending-", "").replace(".html", "")
            if ds == "index" or "-" not in ds:
                continue
            repos = parse_day(f)
            sample = repos[0]["name"] if repos else "-"
            nt = sum(1 for r in repos if r["today"] > 0)
            print(f"{f}: {len(repos)} repos | today-known={nt} | e.g. {sample}")
        return

    for f in files:
        ds = f.replace("github-trending-", "").replace(".html", "")
        if ds == "index" or "-" not in ds:
            continue
        repos = parse_day(f)
        if not repos:
            print(f"[skip] {f}: parsed 0 repos")
            continue
        html = render_day(ds, repos)
        with open(f, "w", encoding="utf-8") as fh:
            fh.write(html)
        days.append((ds, repos))
        written.append(f)
        print(f"[ok] {f}: {len(repos)} repos re-rendered")

    days.sort(key=lambda x: x[0], reverse=True)
    index_html = render_index(days)
    with open("index.html", "w", encoding="utf-8") as fh:
        fh.write(index_html)
    written.append("index.html")
    print(f"[ok] index.html: {len(days)} issues")

    print("\nCommitting & pushing...")
    for f in written:
        subprocess.run(["git", "add", f], check=False)
    r = subprocess.run(["git", "commit", "-m", "style: redesign reports & archive with polished template"],
                       capture_output=True, text=True)
    print(r.stdout.strip() or r.stderr.strip())
    p = subprocess.run(["git", "-c", "credential.helper=manager", "push", "origin", "main"],
                       capture_output=True, text=True)
    print(p.stdout.strip() or p.stderr.strip())
    if p.returncode == 0:
        print("\nDone! Live at https://github.com/lph12168x/GitHub-Trending-Daily")


if __name__ == "__main__":
    main()
