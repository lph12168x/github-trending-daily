#!/usr/bin/env python3
"""Parse saved GitHub Trending HTML file."""

import re
import json
from datetime import date

TODAY = date.today()
TODAY_STR = TODAY.isoformat()

LANG_COLORS = {
    "Python": "#3776AB", "TypeScript": "#3178C6", "JavaScript": "#F7DF1E",
    "Swift": "#FA7343", "Go": "#00ADD8", "Rust": "#CE422B",
    "C++": "#00599C", "C": "#A8B9CC", "Java": "#ED8B00",
    "Dart": "#0175C2", "Kotlin": "#7F52FF", "HTML": "#E34F26",
    "Shell": "#89E051", "Ruby": "#CC342D", "PHP": "#777BB4",
    "Jupyter Notebook": "#DA5B0B", "Haskell": "#5E5086",
}


def parse_html_file(filepath):
    """Parse the saved HTML file to extract repo data."""
    with open(filepath, "r", encoding="utf-8") as f:
        html = f.read()
    
    repos = []
    
    # Find all article tags containing repo info
    # Pattern to match article tags
    article_pattern = r'<article[^>]*>(.*?)</article>'
    articles = re.findall(article_pattern, html, re.DOTALL)
    
    print(f"Found {len(articles)} article tags")
    
    for i, article_html in enumerate(articles):
        try:
            # Extract repo name from h2 > a href
            name_match = re.search(r'<h2[^>]*>.*?<a\s+href="/( [^"?]+ )"', article_html, re.DOTALL | re.IGNORECASE)
            if not name_match:
                # Try alternative pattern
                name_match = re.search(r'<h2[^>]*>.*?<a[^>]+href="/( [^"]+ )"', article_html, re.DOTALL)
            if not name_match:
                print(f"  Article {i}: No repo name found")
                continue
            
            repo_name = name_match.group(1).strip()
            if "/" not in repo_name:
                print(f"  Article {i}: Invalid repo name: {repo_name}")
                continue
            
            # Extract description - look for p tag with color-fg-muted class
            desc = ""
            desc_patterns = [
                r'<p[^>]*class="[^"]*color-fg-muted[^"]*"[^>]*>(.*?)</p>',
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
            
            # Extract total stars - look for stargazers link
            total = 0
            # Pattern: look for number near stargazers link
            stargazers_pattern = r'/stargazers"[^>]*>.*?([\d,\.]+)\s*([kK]?)'
            star_match = re.search(stargazers_pattern, article_html, re.DOTALL)
            if star_match:
                num_str = star_match.group(1).replace(',', '')
                try:
                    num = float(num_str)
                    if star_match.group(2).lower() == 'k':
                        num *= 1000
                    total = int(num)
                except ValueError:
                    pass
            
            # If total is still 0, try alternative pattern
            if total == 0:
                # Look for any number that might be stars (before a fork link or stargazers)
                alt_pattern = r'([\d,\.]+)\s*([kK]?)\s*(?:stars?|⭐)'
                alt_match = re.search(alt_pattern, article_html, re.IGNORECASE)
                if alt_match:
                    num_str = alt_match.group(1).replace(',', '')
                    try:
                        num = float(num_str)
                        if alt_match.group(2).lower() == 'k':
                            num *= 1000
                        total = int(num)
                    except ValueError:
                        pass
            
            # Extract stars today
            today = 0
            today_patterns = [
                r'([\d,\.]+)\s*([kK]?)\s*stars?\s*today',
                r'(\d+)\s*stars?\s*today',
                r'(\d+)\s*&#9733;\s*today',
            ]
            for pattern in today_patterns:
                today_match = re.search(pattern, article_html, re.IGNORECASE)
                if today_match:
                    num_str = today_match.group(1).replace(',', '')
                    try:
                        num = float(num_str)
                        if len(today_match.groups()) > 1 and today_match.group(2).lower() == 'k':
                            num *= 1000
                        today = int(num)
                        break
                    except ValueError:
                        pass
            
            repos.append({
                "name": repo_name,
                "desc": desc,
                "lang": lang,
                "total": total,
                "today": today,
                "url": f"https://github.com/{repo_name}",
            })
            print(f"  Found: {repo_name} ({lang}) - {today} stars today")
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
body { font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Helvetica, Arial, sans-serif; background: var(--bg); color: var(--text); line-height:1.6; transition: background 0.3s, color 0.3s; }
.header { background: linear-gradient(135deg, #0d1117 0%, #161b22 50%, #0d1117 100%); color: #fff; padding: 48px 24px 36px; text-align: center; position: relative; }
.header h1 { font-size: 2rem; font-weight: 700; margin-bottom: 8px; }
.header .subtitle { color: rgba(255,255,255,0.7); font-size: 1rem; }
.theme-toggle { position: absolute; top: 20px; right: 24px; background: rgba(255,255,255,0.15); border:1px solid rgba(255,255,255,0.25); color: #fff; padding: 8px 16px; border-radius: 8px; cursor: pointer; font-size: 0.9rem; }
.summary { max-width: 900px; margin: 32px auto 0; padding: 20px 24px; background: var(--bg-card); border:1px solid var(--border); border-radius: 12px; display: flex; gap: 32px; flex-wrap: wrap; justify-content: center; box-shadow: var(--shadow); }
.summary-item { text-align: center; }
.summary-num { font-size: 1.8rem; font-weight: 700; color: var(--accent); }
.summary-label { font-size: 0.85rem; color: var(--text-secondary); margin-top: 2px; }
.container { max-width: 900px; margin: 32px auto; padding:0 24px; }
.repo-card { display: flex; gap: 16px; padding: 20px; background: var(--bg-card); border:1px solid var(--border); border-radius: 12px; margin-bottom: 12px; box-shadow: var(--shadow); transition: transform 0.15s; }
.repo-card:hover { transform: translateY(-2px); }
.repo-rank { flex-shrink: 0; width: 40px; height: 40px; display: flex; align-items: center; justify-content: center; background: var(--rank-bg); border:1px solid var(--border); border-radius: 10px; font-weight: 700; font-size: 0.95rem; color: var(--text-secondary); }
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
.footer { text-align: center; padding: 32px 24px; color: var(--text-secondary); font-size: 0.85rem; border-top:1px solid var(--border); margin-top: 32px; }
.footer a { color: var(--accent); text-decoration: none; }"""


def gen_html(repos, d):
    today = d.isoformat()
    today_fmt = d.strftime("%Y年%m月%d日")
    total_stars = sum(r["today"] for r in repos)
    
    lang_stats = {}
    for r in repos:
        lang_stats[r["lang"]] = lang_stats.get(r["lang"], 0) + 1
    lang_top = sorted(lang_stats.items(), key=lambda x: -x[1])[:5]
    lang_stats_str = " &middot; ".join(f"{l} {c}" for l, c in lang_top)
    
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
<div class="summary">
    <div class="summary-item"><div class="summary-num">{len(repos)}</div><div class="summary-label">Repositories</div></div>
    <div class="summary-item"><div class="summary-num">{total_stars:,}</div><div class="summary-label">Stars Today</div></div>
    <div class="summary-item"><div class="summary-num">{len(lang_stats)}</div><div class="summary-label">Languages</div></div>
    <div class="summary-item"><div class="summary-num" style="font-size:0.9rem;color:var(--text-secondary)">{lang_stats_str}</div><div class="summary-label">Top Languages</div></div>
</div>
<div class="container">{cards}
</div>
<footer class="footer">
    <p>Source: <a href="https://github.com/trending" target="_blank">GitHub Trending</a> &middot; {today} &middot; <a href="index.html">&#8592; Archive</a></p>
</footer>
<script>
function toggleTheme(){{
    const body=document.body;
    const btn=document.getElementById('themeBtn');
    const current=body.getAttribute('data-theme');
    if(current==='dark'){{body.removeAttribute('data-theme');btn.innerHTML='&#127769; Dark';localStorage.setItem('theme','light');}}
    else{{body.setAttribute('data-theme','dark');btn.innerHTML='&#9728;&#65039; Light';localStorage.setItem('theme','dark');}}
}}
(function(){{
    const saved=localStorage.getItem('theme');
    if(saved==='dark'){{document.body.setAttribute('data-theme','dark');document.getElementById('themeBtn').innerHTML='&#9728;&#65039; Light';}}
}})();
</script>
</body>
</html>'''
    return html


def gen_md(repos, d):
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
    import sys
    html_file = "github-trending-page.html"
    
    print(f"Parsing {html_file}...")
    repos = parse_html_file(html_file)
    
    if not repos:
        print("ERROR: No repositories found! Check the HTML file.", file=sys.stderr)
        sys.exit(1)
    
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
    # Sort by today stars
    sorted_repos = sorted(repos, key=lambda x: -x["today"])
    for i, r in enumerate(sorted_repos[:3], 1):
        print(f"  #{i} {r['name']} (+{r['today']:,} stars)")
