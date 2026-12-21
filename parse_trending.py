#!/usr/bin/env python3
"""Parse local GitHub Trending HTML and generate daily report."""

import re
import json
from datetime import date

TODAY = date.today()
TODAY_STR = TODAY.isoformat()
TODAY_FMT = TODAY.strftime("%Y年%m月%d日")

LANG_COLORS = {
    "Python": "#3776AB", "TypeScript": "#3178C6", "JavaScript": "#F7DF1E",
    "Swift": "#FA7343", "Go": "#00ADD8", "Rust": "#CE422B",
    "C++": "#00599C", "C": "#A8B9CC", "Java": "#ED8B00",
    "Dart": "#0175C2", "Kotlin": "#7F52FF", "HTML": "#E34F26",
    "Shell": "#89E051", "Ruby": "#CC342D", "PHP": "#777BB4",
    "Jupyter Notebook": "#DA5B0B", "Haskell": "#5E5086",
    "Lua": "#000080", "C#": "#178600", "Objective-C": "#438EFF",
    "Scala": "#C22D40", "Perl": "#0298C3", "R": "#198CE7",
    "Vim Script": "#199F4D",
}

def parse_trending_html(html_file):
    """Parse local GitHub Trending HTML file."""
    with open(html_file, "r", encoding="utf-8") as f:
        html = f.read()

    repos = []

    # Find all article tags containing repo info
    # GitHub's trending page uses <article> tags for each repo
    article_pattern = r'<article[^>]*>(.*?)</article>'
    articles = re.findall(article_pattern, html, re.DOTALL)

    print(f"Found {len(articles)} article tags")

    for i, article_html in enumerate(articles):
        try:
            # Extract repo name from h2 > a tag
            # Format: <h2 ...><a href="/owner/repo" ...>owner/repo</a></h2>
            name_match = re.search(r'<h2[^>]*>\s*<a\s+href="/(/[^"]+)"', article_html, re.DOTALL)
            if not name_match:
                # Try alternative pattern
                name_match = re.search(r'<a\s+href="/(/[^/]+/[^"]+)"[^>]*>\s*<span', article_html, re.DOTALL)
            if not name_match:
                # Try another pattern
                name_match = re.search(r'<h2[^>]*>.*?<a\s+href="(/[^"]+)"', article_html, re.DOTALL)

            if not name_match:
                print(f"  Article {i}: Could not extract repo name")
                continue

            repo_path = name_match.group(1).strip("/")
            if "/" not in repo_path:
                continue
            repo_name = repo_path
            repo_url = f"https://github.com/{repo_path}"

            # Extract description - usually in a <p> tag with class containing "color-fg-muted"
            desc = ""
            desc_patterns = [
                r'<p[^>]*class="[^"]*pr[^"]*"[^>]*>(.*?)</p>',
                r'<p[^>]*class="[^"]*muted[^"]*"[^>]*>(.*?)</p>',
                r'<p[^>]*>(.*?)</p>',
            ]
            for pattern in desc_patterns:
                desc_match = re.search(pattern, article_html, re.DOTALL)
                if desc_match:
                    desc = re.sub(r'<[^>]+>', '', desc_match.group(1)).strip()
                    if desc:
                        break

            # Extract language
            lang = "Unknown"
            lang_match = re.search(r'<span[^>]*itemprop="programmingLanguage"[^>]*>(.*?)</span>', article_html, re.DOTALL)
            if lang_match:
                lang = lang_match.group(1).strip()

            # Extract total stars
            total = 0
            # Look for stargazers link
            star_patterns = [
                r'/stargazers"[^>]*>\s*(.*?)</a>',
                r'stargazers[^>]*>.*?([\d,\.]+)\s*([kK]?)',
            ]
            for pattern in star_patterns:
                star_match = re.search(pattern, article_html, re.DOTALL)
                if star_match:
                    star_text = re.sub(r'<[^>]+>', '', star_match.group(1)).strip()
                    num_match = re.search(r'([\d,\.]+)\s*([kK]?)', star_text)
                    if num_match:
                        num = float(num_match.group(1).replace(',', ''))
                        if num_match.group(2).lower() == 'k':
                            num *= 1000
                        total = int(num)
                        break

            # If total is still 0, try another approach
            if total == 0:
                # Look for any number near "star" text
                star_match = re.search(r'([\d,\.]+)\s*([kK]?)\s*star', article_html, re.IGNORECASE)
                if star_match:
                    num = float(star_match.group(1).replace(',', ''))
                    if star_match.group(2).lower() == 'k':
                        num *= 1000
                    total = int(num)

            # Extract stars today
            today = 0
            today_match = re.search(r'([\d,\.]+)\s*([kK]?)\s*stars?\s*today', article_html, re.IGNORECASE)
            if today_match:
                num = float(today_match.group(1).replace(',', ''))
                if today_match.group(2).lower() == 'k':
                    num *= 1000
                today = int(num)

            repos.append({
                "name": repo_name,
                "desc": desc,
                "lang": lang,
                "total": total,
                "today": today,
                "url": repo_url,
            })
            print(f"  Parsed: {repo_name} (lang={lang}, today=+{today}, total={total})")

        except Exception as e:
            print(f"  Error parsing article {i}: {e}")
            continue

    return repos

def make_css():
    return """*, *::before, *::after { box-sizing: border-box; margin:0; padding:0; }
:root {
    --bg: #f6f8fa; --bg-card: #ffffff; --text: #1f2328; --text-secondary: #656d76;
    --border: #d0d7de; --accent: #0969da; --accent-light: #ddf4ff;
    --star-color: #e67700; --rank-bg: #f6f8fa; --shadow: 0 1px 3px rgba(0,0,0,0.08);
}
[data-theme="dark"] {
    --bg: #0d1117; --bg-card: #161b22; --text: #e6edf3; --text-secondary: #8b949e;
    --border: #30363d; --accent: #58a6ff; --accent-light: #0c2d6b;
    --star-color: #f0883e; --rank-bg: #0d1117; --shadow: 0 1px 3px rgba(0,0,0,0.3);
}
body { font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", "Noto Sans SC", Helvetica, Arial, sans-serif; background: var(--bg); color: var(--text); line-height:1.6; transition: background 0.3s, color 0.3s; }
.header { background: linear-gradient(135deg, #0d1117 0%, #161b22 50%, #0d1117 100%); color: #fff; padding: 48px 24px 36px; text-align: center; position: relative; }
.header h1 { font-size: 2rem; font-weight: 700; margin-bottom: 8px; }
.header .subtitle { color: rgba(255,255,255,0.7); font-size: 1rem; }
.theme-toggle { position: absolute; top: 20px; right: 24px; background: rgba(255,255,255,0.15); border:1px solid rgba(255,255,255,0.25); color: #fff; padding: 8px 16px; border-radius: 8px; cursor: pointer; font-size: 0.9rem; }
.theme-toggle:hover { background: rgba(255,255,255,0.25); }
.summary { max-width: 900px; margin: 32px auto 0; padding: 20px 24px; background: var(--bg-card); border:1px solid var(--border); border-radius: 12px; display: flex; gap: 32px; flex-wrap: wrap; justify-content: center; box-shadow: var(--shadow); }
.summary-item { text-align: center; }
.summary-num { font-size: 1.8rem; font-weight: 700; color: var(--accent); }
.summary-label { font-size: 0.85rem; color: var(--text-secondary); margin-top: 2px; }
.container { max-width: 900px; margin: 32px auto; padding:0 24px; }
.repo-card { display: flex; gap: 16px; padding: 20px; background: var(--bg-card); border:1px solid var(--border); border-radius: 12px; margin-bottom: 12px; box-shadow: var(--shadow); transition: transform 0.15s; }
.repo-card:hover { transform: translateY(-2px); }
.repo-rank { flex-shrink: 0; width: 40px; height: 40px; display: flex; align-items: center; justify-content: center; background: var(--rank-bg); border:1px solid var(--border); border-radius: 10px; font-weight: 700; font-size: 0.95rem; color: var(--text-secondary); }
.repo-card:nth-child(1) .repo-rank { background: #ffd70022; border-color: #ffd70044; color: #ffd700; }
.repo-card:nth-child(2) .repo-rank { background: #c0c0c022; border-color: #c0c0c044; color: #c0c0c0; }
.repo-card:nth-child(3) .repo-rank { background: #cd7f3222; border-color: #cd7f3244; color: #cd7f32; }
.repo-body { flex:1; min-width: 0; }
.repo-header { display: flex; align-items: center; gap: 12px; flex-wrap: wrap; margin-bottom: 6px; }
.repo-name { font-size: 1.1rem; font-weight: 600; color: var(--accent); text-decoration: none; }
.repo-name:hover { text-decoration: underline; }
.stars-today { font-size: 0.8rem; background: var(--accent-light); color: var(--accent); padding: 2px 10px; border-radius: 20px; font-weight: 600; white-space: nowrap; }
.repo-desc { font-size: 0.9rem; color: var(--text-secondary); margin-bottom: 10px; line-height:1.5; }
.repo-meta { display: flex; align-items: center; gap: 6px; font-size: 0.85rem; color: var(--text-secondary); flex-wrap: wrap; }
.lang-dot { width: 12px; height: 12px; border-radius: 50%; display: inline-block; flex-shrink: 0; }
.meta-sep { color: var(--border); }
.today-stars { color: var(--star-color); font-weight: 600; }
.stats-section { max-width: 900px; margin: 0 auto 32px; padding: 0 24px; }
.stats-section h2 { font-size: 1.3rem; font-weight: 700; margin-bottom: 16px; color: var(--text); border-bottom: 1px solid var(--border); padding-bottom: 8px; }
.lang-grid { display: flex; flex-wrap: wrap; gap: 10px; }
.lang-badge { display: flex; align-items: center; gap: 6px; background: var(--bg-card); border: 1px solid var(--border); padding: 6px 14px; border-radius: 20px; font-size: 0.85rem; color: var(--text-secondary); box-shadow: var(--shadow); }
.lang-badge .dot { width: 10px; height: 10px; border-radius: 50%; }
.lang-badge strong { color: var(--text); }
.insight-box { max-width: 900px; margin: 0 auto 32px; padding: 20px 24px; background: var(--bg-card); border: 1px solid var(--border); border-radius: 12px; box-shadow: var(--shadow); }
.insight-box h2 { font-size: 1.2rem; font-weight: 700; margin-bottom: 12px; color: var(--text); }
.insight-box ul { margin-left: 20px; }
.insight-box li { margin-bottom: 8px; color: var(--text-secondary); line-height: 1.5; }
.insight-box li strong { color: var(--text); }
.back-nav { max-width: 900px; margin: 0 auto 20px; padding: 0 24px; }
.back-nav a { color: var(--accent); text-decoration: none; font-size: 0.9rem; font-weight: 600; }
.back-nav a:hover { text-decoration: underline; }
.footer { text-align: center; padding: 32px 24px; color: var(--text-secondary); font-size: 0.85rem; border-top:1px solid var(--border); margin-top: 32px; }
.footer a { color: var(--accent); text-decoration: none; }
@media (max-width: 600px) { .repo-card { flex-direction: column; gap: 8px; } .header h1 { font-size: 1.5rem; } .summary { gap: 16px; } }"""

def gen_html(repos, d):
    """Generate HTML report."""
    today = d.isoformat()
    today_fmt = d.strftime("%Y年%m月%d日")
    total_stars = sum(r["today"] for r in repos)

    # Language stats
    lang_stats = {}
    for r in repos:
        lang_stats[r["lang"]] = lang_stats.get(r["lang"], 0) + 1

    # Count China repos (simple heuristic: org names that might be Chinese)
    china_count = 0
    for r in repos:
        name_lower = r["name"].lower()
        # Simple heuristic for Chinese projects
        if any(c in name_lower for c in ["tencent", "alibaba", "baidu", "bytedance", "huawei", "xiaomi", "netease", "hku"]):
            china_count += 1

    cards = ""
    for i, r in enumerate(repos, 1):
        lc = LANG_COLORS.get(r["lang"], "#888")
        cards += f'''
        <div class="repo-card">
            <div class="repo-rank">#{i}</div>
            <div class="repo-body">
                <div class="repo-header">
                    <a class="repo-name" href="{r["url"]}" target="_blank">{r["name"]}</a>
                    <span class="stars-today">+{r["today"]:,} &#11088; today</span>
                </div>
                <p class="repo-desc">{r["desc"]}</p>
                <div class="repo-meta">
                    <span class="lang-dot" style="background:{lc}"></span>
                    <span>{r["lang"]}</span>
                    <span class="meta-sep">&middot;</span>
                    <span>&#11088; {r["total"]:,}</span>
                    <span class="meta-sep">&middot;</span>
                    <span class="today-stars">&#128200; +{r["today"]:,} today</span>
                </div>
            </div>
        </div>'''

    # Language grid
    lang_items = ""
    for lang, count in sorted(lang_stats.items(), key=lambda x: -x[1]):
        lc = LANG_COLORS.get(lang, "#888")
        lang_items += f'<div class="lang-badge"><span class="dot" style="background:{lc}"></span> <strong>{lang}</strong> {count} repos</div>\n'

    # Insights (auto-generated based on data)
    insights = gen_insights(repos, lang_stats)

    html = f'''<!DOCTYPE html>
<html lang="zh-CN">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>GitHub Trending {today_fmt} &middot; 每日简报</title>
<style>{make_css()}</style>
</head>
<body>
<header class="header">
    <button class="theme-toggle" onclick="toggleTheme()" id="themeBtn">&#127769; Dark</button>
    <h1>&#128299; GitHub Trending 每日简报</h1>
    <p class="subtitle">{today_fmt} &middot; {len(repos)} repos &middot; +{total_stars:,} stars today</p>
</header>
<div class="back-nav" style="padding-top:24px"><a href="index.html">&larr; 返回日报列表</a></div>
<div class="summary">
    <div class="summary-item"><div class="summary-num">{len(repos)}</div><div class="summary-label">Trending 仓库</div></div>
    <div class="summary-item"><div class="summary-num">+{total_stars:,}</div><div class="summary-label">今日新增 Stars</div></div>
    <div class="summary-item"><div class="summary-num">{china_count}</div><div class="summary-label">中国项目</div></div>
    <div class="summary-item"><div class="summary-num">{len(lang_stats)}</div><div class="summary-label">编程语言</div></div>
</div>

<div class="container">
{cards}
</div>

<div class="stats-section">
    <h2>&#128200; 编程语言分布</h2>
    <div class="lang-grid">
{lang_items}
    </div>
</div>

<div class="insight-box">
    <h2>&#128161; 今日看点</h2>
    <ul>
{insights}
    </ul>
</div>

<div class="footer">
    &#128299; GitHub Trending Daily &middot; 数据来源 <a href="https://github.com/trending" target="_blank">GitHub Trending</a> &middot; 自动生成于 {today_fmt} CST<br>
    由 <a href="https://github.com/lph12168x" target="_blank">@lph12168x</a> 维护 &middot; <a href="index.html">日报列表</a>
</div>

<script>
(function(){{
    var t = localStorage.getItem('gh-trending-theme');
    if (t === 'dark') document.documentElement.setAttribute('data-theme','dark');
}})();
function toggleTheme(){{
    var isDark = document.documentElement.getAttribute('data-theme') === 'dark';
    if (isDark) {{
        document.documentElement.removeAttribute('data-theme');
        localStorage.setItem('gh-trending-theme','light');
        document.getElementById('themeBtn').innerHTML = '&#127769; Dark';
    }} else {{
        document.documentElement.setAttribute('data-theme','dark');
        localStorage.setItem('gh-trending-theme','dark');
        document.getElementById('themeBtn').innerHTML = '&#9728;&#65039; Light';
    }}
}}
</script>
</body>
</html>'''
    return html

def gen_insights(repos, lang_stats):
    """Generate insights based on the trending data."""
    items = []

    # Top repo insight
    if repos:
        top = repos[0]
        items.append(f'<li><strong>{top["name"]} 领跑今日榜单</strong>：以 +{top["today"]:,} Stars 领跑，{top["desc"][:50]}...</li>')

    # Language insight
    if lang_stats:
        top_lang = max(lang_stats.items(), key=lambda x: x[1])
        items.append(f'<li><strong>{top_lang[0]} 最为活跃</strong>：占据 {top_lang[1]} 个 Trending 席位，占比 {top_lang[1]/len(repos)*100:.0f}%。</li>')

    # AI trend insight
    ai_count = sum(1 for r in repos if any(kw in r["desc"].lower() for kw in ["ai", "agent", "llm", "gpt", "claude"]))
    if ai_count > 0:
        items.append(f'<li><strong>AI 赛道持续火热</strong>：{ai_count} 个仓库与 AI/LLM 相关，AI 基础设施和应用层创新仍在爆发期。</li>')

    # Security insight
    sec_count = sum(1 for r in repos if any(kw in r["desc"].lower() for kw in ["security", "vulnerability", "penetration", "hack"]))
    if sec_count > 0:
        items.append(f'<li><strong>安全工具受关注</strong>：{sec_count} 个安全相关仓库上榜，AI 安全赛道正在崛起。</li>')

    return "\n".join(items)

def gen_md(repos, d):
    """Generate Markdown report."""
    today = d.isoformat()
    today_fmt = d.strftime("%Y年%m月%d日")
    total_stars = sum(r["today"] for r in repos)
    lines = [
        f"# GitHub Trending 每日简报 · {today_fmt}",
        "",
        f"> 数据来源：[GitHub Trending](https://github.com/trending) · 生成时间：{today}",
        f"> 共 {len(repos)} 个热门仓库，今日新增 {total_stars:,} Stars",
        "",
        "---",
        "",
    ]
    for i, r in enumerate(repos, 1):
        lines.append(f"## #{i} [{r['name']}]({r['url']})")
        lines.append("")
        lines.append(f"> {r['desc']}")
        lines.append("")
        lines.append(f"- **语言**：{r['lang']}")
        lines.append(f"- **总 Stars**：{r['total']:,}")
        lines.append(f"- **今日新增**：+{r['today']:,} ⭐")
        lines.append("")
    return "\n".join(lines)

if __name__ == "__main__":
    print(f"Parsing GitHub Trending for {TODAY_STR}...")
    repos = parse_trending_html("github-trending-raw.html")

    if not repos:
        print("ERROR: No repositories found! Check the HTML file.")
        exit(1)

    print(f"\nFound {len(repos)} repositories")
    print(json.dumps(repos, indent=2, ensure_ascii=False))

    html = gen_html(repos, TODAY)
    md = gen_md(repos, TODAY)

    html_path = f"github-trending-{TODAY_STR}.html"
    md_path = f"github-trending-{TODAY_STR}.md"

    with open(html_path, "w", encoding="utf-8") as f:
        f.write(html)
    with open(md_path, "w", encoding="utf-8") as f:
        f.write(md)

    print(f"\nGenerated: {html_path}")
    print(f"Generated: {md_path}")

    total_stars = sum(r["today"] for r in repos)
    print(f"\nSummary: {len(repos)} repos, +{total_stars:,} stars today")
    print("Top 3:")
    for i, r in enumerate(repos[:3], 1):
        print(f"  #{i} {r['name']} (+{r['today']:,} stars)")
