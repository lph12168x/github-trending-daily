#!/usr/bin/env python3
"""Generate GitHub Pages site: index.html + individual report HTML files from MD sources."""
import os
import re
import glob
from datetime import datetime

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

# ---- HTML Template (shared style) ----
CSS = """
  :root {
    --bg: #0d1117;
    --card: #161b22;
    --card-hover: #1c2230;
    --border: #30363d;
    --text: #e6edf3;
    --text-muted: #8b949e;
    --accent: #58a6ff;
    --accent2: #f78166;
    --green: #3fb950;
    --yellow: #d29922;
    --purple: #bc8cff;
    --red: #f85149;
  }
  * { margin: 0; padding: 0; box-sizing: border-box; }
  body {
    font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", "Noto Sans SC", Helvetica, Arial, sans-serif;
    background: var(--bg);
    color: var(--text);
    line-height: 1.6;
  }
  a { color: var(--accent); text-decoration: none; }
  a:hover { text-decoration: underline; }
  .hero {
    background: linear-gradient(135deg, #0d1117 0%, #161b22 40%, #1a0d2e 70%, #0d1117 100%);
    padding: 48px 24px 40px;
    text-align: center;
    border-bottom: 1px solid var(--border);
    position: relative;
    overflow: hidden;
  }
  .hero::before {
    content: "";
    position: absolute;
    top: -50%; left: -50%;
    width: 200%; height: 200%;
    background: radial-gradient(circle at 30% 50%, rgba(88,166,255,0.06) 0%, transparent 40%),
                radial-gradient(circle at 70% 50%, rgba(247,129,102,0.05) 0%, transparent 40%);
    pointer-events: none;
  }
  .hero-content { position: relative; z-index: 1; max-width: 900px; margin: 0 auto; }
  .hero .badge {
    display: inline-block;
    background: rgba(88,166,255,0.12);
    border: 1px solid rgba(88,166,255,0.3);
    color: var(--accent);
    padding: 4px 16px;
    border-radius: 20px;
    font-size: 13px;
    font-weight: 600;
    margin-bottom: 16px;
    letter-spacing: 0.5px;
  }
  .hero h1 {
    font-size: 36px;
    font-weight: 800;
    background: linear-gradient(135deg, #58a6ff 0%, #bc8cff 50%, #f78166 100%);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    background-clip: text;
    margin-bottom: 8px;
  }
  .hero .subtitle { color: var(--text-muted); font-size: 15px; }
  .container { max-width: 960px; margin: 0 auto; padding: 32px 24px; }
  /* Report content */
  .report-body { padding: 0 0 48px; }
  .report-body h2 {
    font-size: 22px;
    font-weight: 700;
    margin-top: 36px;
    margin-bottom: 12px;
    padding-bottom: 8px;
    border-bottom: 1px solid var(--border);
    color: var(--text);
  }
  .report-body h3 {
    font-size: 18px;
    font-weight: 600;
    margin-top: 24px;
    margin-bottom: 8px;
    color: var(--accent);
  }
  .report-body p { margin-bottom: 12px; color: var(--text); }
  .report-body blockquote {
    border-left: 3px solid var(--accent);
    background: rgba(88,166,255,0.06);
    padding: 12px 16px;
    margin: 16px 0;
    border-radius: 0 6px 6px 0;
    color: var(--text-muted);
    font-size: 14px;
  }
  .report-body blockquote a { color: var(--accent); }
  .report-body table {
    width: 100%;
    border-collapse: collapse;
    margin: 16px 0;
    font-size: 14px;
  }
  .report-body th {
    background: var(--card);
    color: var(--accent);
    font-weight: 600;
    padding: 10px 14px;
    text-align: left;
    border: 1px solid var(--border);
    white-space: nowrap;
  }
  .report-body td {
    padding: 10px 14px;
    border: 1px solid var(--border);
    color: var(--text);
  }
  .report-body tr:nth-child(even) td { background: rgba(22,27,34,0.5); }
  .report-body ul, .report-body ol { margin: 12px 0 12px 24px; }
  .report-body li { margin-bottom: 6px; }
  .report-body strong { color: var(--text); font-weight: 700; }
  .report-body hr { border: none; border-top: 1px solid var(--border); margin: 28px 0; }
  .report-body code {
    background: var(--card);
    padding: 2px 6px;
    border-radius: 4px;
    font-family: "SFMono-Regular", Consolas, monospace;
    font-size: 13px;
    color: var(--accent2);
  }
  .report-body pre {
    background: var(--card);
    border: 1px solid var(--border);
    border-radius: 8px;
    padding: 16px;
    overflow-x: auto;
    margin: 16px 0;
  }
  .report-body pre code {
    background: none;
    padding: 0;
    color: var(--text);
  }
  .report-body a { color: var(--accent); }
  .nav-back {
    display: inline-flex;
    align-items: center;
    gap: 6px;
    color: var(--accent);
    font-size: 14px;
    font-weight: 600;
    padding: 8px 0;
  }
  .footer {
    text-align: center;
    padding: 24px;
    color: var(--text-muted);
    font-size: 13px;
    border-top: 1px solid var(--border);
  }
"""

def md_to_html(md_text):
    """Simple Markdown to HTML converter."""
    lines = md_text.split('\n')
    html_lines = []
    in_table = False
    in_list = False
    in_olist = False
    in_blockquote = False
    in_pre = False

    def inline(text):
        # links [text](url)
        text = re.sub(r'\[([^\]]+)\]\(([^)]+)\)', r'<a href="\2" target="_blank">\1</a>', text)
        # bold **text**
        text = re.sub(r'\*\*([^*]+)\*\*', r'<strong>\1</strong>', text)
        # inline code `code`
        text = re.sub(r'`([^`]+)`', r'<code>\1</code>', text)
        return text

    i = 0
    while i < len(lines):
        line = lines[i]

        # Code block
        if line.strip().startswith('```'):
            if in_pre:
                html_lines.append('</code></pre>')
                in_pre = False
            else:
                html_lines.append('<pre><code>')
                in_pre = True
            i += 1
            continue
        if in_pre:
            html_lines.append(line.replace('<', '&lt;').replace('>', '&gt;'))
            i += 1
            continue

        # Table
        if line.strip().startswith('|') and line.strip().endswith('|'):
            if not in_table:
                # close any open list
                if in_list:
                    html_lines.append('</ul>')
                    in_list = False
                if in_olist:
                    html_lines.append('</ol>')
                    in_olist = False
                if in_blockquote:
                    html_lines.append('</blockquote>')
                    in_blockquote = False
                html_lines.append('<table>')
                # header row
                cells = [c.strip() for c in line.strip().strip('|').split('|')]
                html_lines.append('<tr>' + ''.join(f'<th>{inline(c)}</th>' for c in cells) + '</tr>')
                in_table = True
                i += 1
                # skip separator row
                if i < len(lines) and lines[i].strip().startswith('|') and '---' in lines[i]:
                    i += 1
                continue
            else:
                cells = [c.strip() for c in line.strip().strip('|').split('|')]
                html_lines.append('<tr>' + ''.join(f'<td>{inline(c)}</td>' for c in cells) + '</tr>')
                i += 1
                continue
        else:
            if in_table:
                html_lines.append('</table>')
                in_table = False

        stripped = line.strip()

        # Empty line
        if not stripped:
            if in_list:
                html_lines.append('</ul>')
                in_list = False
            if in_olist:
                html_lines.append('</ol>')
                in_olist = False
            if in_blockquote:
                html_lines.append('</blockquote>')
                in_blockquote = False
            i += 1
            continue

        # Horizontal rule
        if stripped == '---' or stripped == '***':
            if in_list:
                html_lines.append('</ul>')
                in_list = False
            if in_olist:
                html_lines.append('</ol>')
                in_olist = False
            if in_blockquote:
                html_lines.append('</blockquote>')
                in_blockquote = False
            html_lines.append('<hr>')
            i += 1
            continue

        # Headers
        if stripped.startswith('# '):
            if in_list:
                html_lines.append('</ul>')
                in_list = False
            if in_blockquote:
                html_lines.append('</blockquote>')
                in_blockquote = False
            html_lines.append(f'<h2>{inline(stripped[2:])}</h2>')
            i += 1
            continue
        if stripped.startswith('## '):
            if in_list:
                html_lines.append('</ul>')
                in_list = False
            html_lines.append(f'<h2>{inline(stripped[3:])}</h2>')
            i += 1
            continue
        if stripped.startswith('### '):
            if in_list:
                html_lines.append('</ul>')
                in_list = False
            html_lines.append(f'<h3>{inline(stripped[4:])}</h3>')
            i += 1
            continue

        # Blockquote
        if stripped.startswith('>'):
            if not in_blockquote:
                html_lines.append('<blockquote>')
                in_blockquote = True
            content = stripped.lstrip('>').strip()
            html_lines.append(f'<p>{inline(content)}</p>')
            i += 1
            continue
        else:
            if in_blockquote:
                html_lines.append('</blockquote>')
                in_blockquote = False

        # Ordered list
        if re.match(r'^\d+\.\s', stripped):
            if not in_olist:
                if in_list:
                    html_lines.append('</ul>')
                    in_list = False
                html_lines.append('<ol>')
                in_olist = True
            content = re.sub(r'^\d+\.\s*', '', stripped)
            html_lines.append(f'<li>{inline(content)}</li>')
            i += 1
            continue

        # Unordered list
        if stripped.startswith('- ') or stripped.startswith('* '):
            if not in_list:
                if in_olist:
                    html_lines.append('</ol>')
                    in_olist = False
                html_lines.append('<ul>')
                in_list = True
            content = stripped[2:]
            html_lines.append(f'<li>{inline(content)}</li>')
            i += 1
            continue

        # Regular paragraph
        if in_list:
            html_lines.append('</ul>')
            in_list = False
        if in_olist:
            html_lines.append('</ol>')
            in_olist = False
        html_lines.append(f'<p>{inline(stripped)}</p>')
        i += 1

    # Close any open tags
    if in_table:
        html_lines.append('</table>')
    if in_list:
        html_lines.append('</ul>')
    if in_olist:
        html_lines.append('</ol>')
    if in_blockquote:
        html_lines.append('</blockquote>')
    if in_pre:
        html_lines.append('</code></pre>')

    return '\n'.join(html_lines)


def get_date_info(filename):
    """Extract date from filename like github-trending-2026-06-18.md"""
    m = re.search(r'(\d{4})-(\d{2})-(\d{2})', filename)
    if m:
        y, mo, d = int(m.group(1)), int(m.group(2)), int(m.group(3))
        date_str = f"{y}-{mo:02d}-{d:02d}"
        weekdays = ['周一', '周二', '周三', '周四', '周五', '周六', '周日']
        try:
            wd = weekdays[datetime(y, mo, d).weekday()]
        except:
            wd = ''
        return date_str, wd
    return filename, ''


def get_top_repos(md_text):
    """Extract top repos from MD for index card display."""
    repos = []
    seen = set()
    # Look for table rows with repo names
    for line in md_text.split('\n'):
        if line.strip().startswith('|') and line.strip().endswith('|'):
            # Skip header and separator rows
            if '---' in line or line.strip().startswith('| #') or line.strip().startswith('| 排名') or line.strip().startswith('| 仓库'):
                continue
            # Try [name](url) format - capture full owner/repo
            m = re.search(r'\[([^\]]+)\]\(https://github\.com/([^/)]+/[^/)]+)', line)
            if m:
                repo = m.group(2).rstrip('/')
                if repo not in seen:
                    repos.append(repo)
                    seen.add(repo)
            else:
                # Try **owner/repo** format
                m2 = re.search(r'\*\*([a-zA-Z0-9_-]+/[a-zA-Z0-9_.-]+)\*\*', line)
                if m2:
                    repo = m2.group(1)
                    if repo not in seen:
                        repos.append(repo)
                        seen.add(repo)
        if len(repos) >= 3:
            break
    return repos[:3]


def get_total_stars(md_text):
    """Extract total stars from MD."""
    # Look for "今日总新增" or "今日总新增约" patterns first
    m = re.search(r'(?:今日总新增|总新增)[^\d]*(\d[\d,]*)\s*\*?\*?\s*(?:Stars|⭐)', md_text)
    if m:
        return m.group(1)
    # Look for "共 X 个热门仓库" to get repo count
    m = re.search(r'共\s*(\d+)\s*个热门仓库', md_text)
    if m:
        return f"{m.group(1)} repos"
    # Fallback: any "X Stars" pattern in blockquote
    for line in md_text.split('\n'):
        if line.strip().startswith('>'):
            m = re.search(r'(\d[\d,]*)\s*\*?\*?\s*Stars', line)
            if m:
                return m.group(1)
    return ''


def generate_report_html(md_text, date_str, weekday):
    """Generate a full HTML page for a single report."""
    content = md_to_html(md_text)
    return f"""<!DOCTYPE html>
<html lang="zh-CN">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>GitHub Trending 简报 — {date_str}</title>
<style>{CSS}</style>
</head>
<body>
<div class="hero">
  <div class="hero-content">
    <span class="badge">📅 {date_str} {weekday}</span>
    <h1>GitHub Trending 简报</h1>
    <p class="subtitle">数据来源：<a href="https://github.com/trending" target="_blank">github.com/trending</a> · 每日自动生成</p>
  </div>
</div>
<div class="container">
  <a href="index.html" class="nav-back">← 返回首页</a>
  <div class="report-body">
{content}
  </div>
</div>
<div class="footer">
  GitHub Trending Daily · <a href="https://github.com/lph12168x/GitHub-Trending-Daily" target="_blank">查看仓库</a>
</div>
</body>
</html>"""


def generate_index_html(reports):
    """Generate the index.html landing page."""
    # Sort reports by date descending
    reports.sort(key=lambda x: x['date'], reverse=True)

    # Stats
    total_reports = len(reports)
    date_range = f"{reports[-1]['date']} ~ {reports[0]['date']}" if reports else ""

    # Build cards
    cards_html = []
    for r in reports:
        top_repos_html = ''.join(f'<span class="tag">{r}</span>' for r in r['top_repos'])
        stars_badge = f'<span class="stars-badge">≈ {r["total_stars"]} ⭐</span>' if r['total_stars'] else ''
        cards_html.append(f"""
    <a href="github-trending-{r['date']}.html" class="report-card">
      <div class="card-header">
        <span class="card-date">{r['date']}</span>
        <span class="card-weekday">{r['weekday']}</span>
      </div>
      <div class="card-body">
        <div class="card-repos">{top_repos_html}</div>
        {stars_badge}
      </div>
      <div class="card-footer">
        <span>查看详情 →</span>
      </div>
    </a>""")

    cards = '\n'.join(cards_html)

    return f"""<!DOCTYPE html>
<html lang="zh-CN">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>GitHub Trending Daily — 每日 GitHub 热门简报</title>
<style>
{CSS}

  /* Index page specific styles */
  .stats-bar {{
    display: flex;
    justify-content: center;
    gap: 48px;
    padding: 24px;
    background: var(--card);
    border-bottom: 1px solid var(--border);
  }}
  .stat-item {{
    text-align: center;
  }}
  .stat-num {{
    font-size: 28px;
    font-weight: 800;
    background: linear-gradient(135deg, var(--accent), var(--purple));
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    background-clip: text;
  }}
  .stat-label {{
    font-size: 12px;
    color: var(--text-muted);
    margin-top: 4px;
    letter-spacing: 0.5px;
  }}

  .section-title {{
    font-size: 20px;
    font-weight: 700;
    margin-bottom: 20px;
    display: flex;
    align-items: center;
    gap: 8px;
  }}
  .section-title::before {{
    content: '';
    width: 4px;
    height: 20px;
    background: linear-gradient(180deg, var(--accent), var(--accent2));
    border-radius: 2px;
  }}

  .reports-grid {{
    display: grid;
    grid-template-columns: repeat(auto-fill, minmax(280px, 1fr));
    gap: 16px;
    margin-bottom: 32px;
  }}
  .report-card {{
    display: block;
    background: var(--card);
    border: 1px solid var(--border);
    border-radius: 12px;
    padding: 20px;
    transition: all 0.2s ease;
    text-decoration: none;
    position: relative;
    overflow: hidden;
  }}
  .report-card:hover {{
    background: var(--card-hover);
    border-color: var(--accent);
    transform: translateY(-2px);
    box-shadow: 0 8px 24px rgba(0,0,0,0.3);
  }}
  .card-header {{
    display: flex;
    align-items: center;
    justify-content: space-between;
    margin-bottom: 12px;
  }}
  .card-date {{
    font-size: 18px;
    font-weight: 700;
    color: var(--text);
  }}
  .card-weekday {{
    font-size: 12px;
    color: var(--text-muted);
    background: rgba(139,148,158,0.12);
    padding: 2px 10px;
    border-radius: 12px;
  }}
  .card-body {{
    margin-bottom: 12px;
  }}
  .card-repos {{
    display: flex;
    flex-wrap: wrap;
    gap: 6px;
    margin-bottom: 8px;
  }}
  .tag {{
    font-size: 11px;
    color: var(--accent);
    background: rgba(88,166,255,0.1);
    border: 1px solid rgba(88,166,255,0.2);
    padding: 2px 8px;
    border-radius: 10px;
    white-space: nowrap;
  }}
  .stars-badge {{
    display: inline-block;
    font-size: 13px;
    color: var(--yellow);
    font-weight: 600;
    margin-top: 4px;
  }}
  .card-footer {{
    color: var(--accent);
    font-size: 13px;
    font-weight: 600;
    border-top: 1px solid var(--border);
    padding-top: 10px;
    margin-top: 4px;
  }}
  .report-card:first-child .card-date::after {{
    content: ' 🆕';
    font-size: 14px;
  }}
</style>
</head>
<body>

<div class="hero">
  <div class="hero-content">
    <span class="badge">🔥 GitHub Trending Daily</span>
    <h1>每日 GitHub 热门简报</h1>
    <p class="subtitle">自动追踪 GitHub Trending · 每日 10:00 更新 · <a href="https://github.com/lph12168x/GitHub-Trending-Daily" target="_blank">查看仓库 →</a></p>
  </div>
</div>

<div class="stats-bar">
  <div class="stat-item">
    <div class="stat-num">{total_reports}</div>
    <div class="stat-label">期数</div>
  </div>
  <div class="stat-item">
    <div class="stat-num">{date_range.split(' ~ ')[0] if ' ~ ' in date_range else ''}</div>
    <div class="stat-label">最新</div>
  </div>
  <div class="stat-item">
    <div class="stat-num">{date_range.split(' ~ ')[1] if ' ~ ' in date_range else ''}</div>
    <div class="stat-label">起始</div>
  </div>
</div>

<div class="container">
  <div class="section-title">历史简报</div>
  <div class="reports-grid">
{cards}
  </div>
</div>

<div class="footer">
  GitHub Trending Daily · 由 <a href="https://github.com/lph12168x" target="_blank">@lph12168x</a> 维护 · 每日自动生成
</div>

</body>
</html>"""


def main():
    # Find all MD files
    md_files = sorted(glob.glob(os.path.join(BASE_DIR, 'github-trending-*.md')))

    reports = []
    for md_path in md_files:
        filename = os.path.basename(md_path)
        date_str, weekday = get_date_info(filename)

        with open(md_path, 'r', encoding='utf-8') as f:
            md_text = f.read()

        # Generate individual HTML report
        html = generate_report_html(md_text, date_str, weekday)
        html_path = os.path.join(BASE_DIR, f'github-trending-{date_str}.html')
        with open(html_path, 'w', encoding='utf-8') as f:
            f.write(html)
        print(f"Generated: {html_path}")

        # Collect info for index
        top_repos = get_top_repos(md_text)
        total_stars = get_total_stars(md_text)
        reports.append({
            'date': date_str,
            'weekday': weekday,
            'top_repos': top_repos,
            'total_stars': total_stars,
        })

    # Generate index.html
    index_html = generate_index_html(reports)
    index_path = os.path.join(BASE_DIR, 'index.html')
    with open(index_path, 'w', encoding='utf-8') as f:
        f.write(index_html)
    print(f"Generated: {index_path}")

    # Also copy the existing 06-18 HTML if it exists (overwrite with our version for consistency)
    # The existing one is already good, but we'll use our template for consistency
    print(f"\nDone! Generated {len(reports)} report HTML files + index.html")


if __name__ == '__main__':
    main()
