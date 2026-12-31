#!/usr/bin/env python3
"""Build one dollar-quoted upsert statement for the 2026-12-31 report."""
import base64
import json
import re

DATE = "2026-12-31"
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
assert all(repos[i]["today_stars"] >= repos[i + 1]["today_stars"] for i in range(len(repos) - 1))
assert all(r["desc"] for r in repos)
rj = json.dumps(repos, ensure_ascii=False, separators=(",", ":"))
assert "$json$" not in rj
sql = (
    "INSERT INTO trending_reports (report_date, title, total_today, repo_count, repos) VALUES "
    f"('{DATE}', '{title}', {total_today}, {repo_count}, $json${rj}$json$::jsonb) "
    "ON CONFLICT (report_date) DO UPDATE SET "
    "title = EXCLUDED.title, total_today = EXCLUDED.total_today, "
    "repo_count = EXCLUDED.repo_count, repos = EXCLUDED.repos"
)
open("sync_1231.sql", "w", encoding="utf-8").write(sql)
open("sync_1231.b64", "w", encoding="ascii").write(
    base64.b64encode(sql.encode("utf-8")).decode("ascii")
)
print(f"date={DATE} repos={repo_count} total={total_today} sql_chars={len(sql)}")
print("top1:", repos[0]["name"], repos[0]["today_stars"])
print("SQL:")
print(sql)
