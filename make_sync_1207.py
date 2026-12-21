#!/usr/bin/env python3
"""Print batched upsert/UPDATE SQL for 2026-12-07 trending report to stdout."""
import json
import re

DATE = "2026-12-07"
text = open(f"github-trending-{DATE}.md", encoding="utf-8").read()
mtotal = re.search(r"共 (\d+) 个热门仓库，今日新增 ([\d,]+) Stars", text)
repo_count = int(mtotal.group(1))
total_today = int(mtotal.group(2).replace(",", ""))
title = f"GitHub Trending 每日简报 · {DATE}"

repos = []
for block in re.split(r"\n## ", text)[1:]:
    mh = re.match(r"#\d+ \[([^\]]+)\]\((https://github\.com/[^)]+)\)", block)
    if not mh:
        continue
    md = re.search(r"^> (.+)$", block, re.M)
    ml = re.search(r"\*\*语言\*\*：(.+)", block)
    ms = re.search(r"\*\*总 Stars\*\*：([\d,]+)", block)
    mt = re.search(r"\*\*今日新增\*\*：\+([\d,]+)", block)
    repos.append({
        "rank": len(repos) + 1,
        "name": mh.group(1),
        "url": mh.group(2),
        "lang": ml.group(1).strip() if ml else "",
        "total_stars": int(ms.group(1).replace(",", "")),
        "today_stars": int(mt.group(1).replace(",", "")),
        "desc": md.group(1).strip() if md else "",
    })

assert len(repos) == repo_count, (len(repos), repo_count)
assert sum(r["today_stars"] for r in repos) == total_today
assert all(r["today_stars"] >= repos[i + 1]["today_stars"] for i, r in enumerate(repos[:-1]))
assert all(r["desc"] for r in repos)

upsert = (
    "INSERT INTO trending_reports (report_date, title, total_today, repo_count, repos) VALUES "
    f"('{DATE}', '{title}', {total_today}, {repo_count}, $json$[]$json$::jsonb) "
    "ON CONFLICT (report_date) DO UPDATE SET "
    "title = EXCLUDED.title, total_today = EXCLUDED.total_today, "
    "repo_count = EXCLUDED.repo_count, repos = EXCLUDED.repos"
)
print("===SQL===")
print(upsert)
for i in range(0, len(repos), 4):
    chunk = repos[i:i + 4]
    rj = json.dumps(chunk, ensure_ascii=False, separators=(",", ":"))
    assert "$json$" not in rj
    print("===SQL===")
    print(f"UPDATE trending_reports SET repos = repos || $json${rj}$json$::jsonb WHERE report_date = '{DATE}'")
