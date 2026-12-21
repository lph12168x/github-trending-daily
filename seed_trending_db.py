#!/usr/bin/env python3
"""Parse recent daily MD reports and generate idempotent SQL seed files
for the trending-miniprogram cloud database (table trending_reports).

Each output file contains ONE SQL statement (multi-row INSERT with
ON CONFLICT upsert), using dollar-quoting for the JSONB literals so no
quote escaping is needed. Files: seed_sql/seed_01.sql ... seed_NN.sql
(newest 5 issues per file)."""

import glob
import json
import os
import re

ROOT = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(ROOT, "seed_sql")
os.makedirs(OUT, exist_ok=True)
for f in glob.glob(os.path.join(OUT, "*.sql")):
    os.remove(f)

md_files = sorted(glob.glob(os.path.join(ROOT, "github-trending-*.md")))
issues = []
for path in md_files:
    fname = os.path.basename(path)
    m = re.match(r"github-trending-(\d{4}-\d{2}-\d{2})\.md$", fname)
    if not m:
        continue
    date = m.group(1)
    text = open(path, encoding="utf-8").read()

    mtotal = re.search(r"共 (\d+) 个热门仓库，今日新增 ([\d,]+) Stars", text)
    repo_count = int(mtotal.group(1)) if mtotal else 0
    total_today = int(mtotal.group(2).replace(",", "")) if mtotal else 0
    title = "GitHub Trending 每日简报 · " + date

    repos = []
    # Sections look like: "## #1 [owner/repo](url)" then "> desc" then "- **语言**：X" / "**总 Stars**：N" / "**今日新增**：+N ⭐"
    blocks = re.split(r"\n## ", text)[1:]
    for i, block in enumerate(blocks, 1):
        mh = re.match(r"#\d+ \[([^\]]+)\]\((https://github\.com/[^)]+)\)", block)
        if not mh:
            continue
        name, url = mh.group(1), mh.group(2)
        md = re.search(r"^> (.+)$", block, re.M)
        desc = md.group(1).strip() if md else ""
        ml = re.search(r"\*\*语言\*\*：(.+)", block)
        lang = ml.group(1).strip() if ml else ""
        ms = re.search(r"\*\*总 Stars\*\*：([\d,]+)", block)
        total_stars = int(ms.group(1).replace(",", "")) if ms else 0
        mt = re.search(r"\*\*今日新增\*\*：\+([\d,]+)", block)
        today_stars = int(mt.group(1).replace(",", "")) if mt else 0
        repos.append({
            "rank": len(repos) + 1,
            "name": name,
            "url": url,
            "lang": lang,
            "total_stars": total_stars,
            "today_stars": today_stars,
            "desc": desc,
        })
    if repos:
        issues.append((date, title, total_today, repo_count, repos))

issues.sort(key=lambda x: x[0])  # ascending; keep the latest 14 (earlier ones can be backfilled on demand)
issues = issues[-14:]
print(f"parsed {len(issues)} issues, dates {issues[0][0]} .. {issues[-1][0]}")

CHUNK = 5
files = []
for ci in range(0, len(issues), CHUNK):
    chunk = issues[ci:ci + CHUNK]
    values = []
    for date, title, total_today, repo_count, repos in chunk:
        rj = json.dumps(repos, ensure_ascii=False, indent=1)
        values.append(
            f"('{date}', '{title}', {total_today}, {repo_count}, $json${rj}$json$)"
        )
    sql = (
        "INSERT INTO trending_reports (report_date, title, total_today, repo_count, repos) VALUES\n"
        + ",\n".join(values)
        + "\nON CONFLICT (report_date) DO UPDATE SET\n"
        "  title = EXCLUDED.title,\n"
        "  total_today = EXCLUDED.total_today,\n"
        "  repo_count = EXCLUDED.repo_count,\n"
        "  repos = EXCLUDED.repos"
    )
    idx = ci // CHUNK + 1
    fp = os.path.join(OUT, f"seed_{idx:02d}.sql")
    with open(fp, "w", encoding="utf-8") as f:
        f.write(sql)
    files.append((fp, len(chunk), len(sql)))

for fp, n, size in files:
    print(f"{os.path.basename(fp)}: {n} issues, {size:,} bytes")
