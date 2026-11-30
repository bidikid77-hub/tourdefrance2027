#!/usr/bin/env python3
"""Fetch Tour de France 2027 stage results from the official ASO rankings."""

import argparse
import json
import re
import sys
from concurrent.futures import ThreadPoolExecutor
from datetime import date, datetime, timedelta, timezone
from html import unescape
from urllib.error import HTTPError, URLError
from urllib.request import Request, urlopen

from generate_ics import JSON_PATH, RACE_END, RACE_START

ASO = "https://www.letour.fr"
VN_TZ = timezone(timedelta(hours=7))
RANKINGS = {
    "ite": ("stage_winner", "stage_winner_time"),
    "itg": ("yellow_jersey", "yellow_jersey_total_time"),
    "ipg": ("green_jersey", "green_jersey_points"),
    "img": ("polka_dot_jersey", "polka_dot_jersey_points"),
    "ijg": ("white_jersey", "white_jersey_total_time"),
    "etg": ("team_classification_leader", "team_classification_total_time"),
}
LAST_UPDATE = RACE_END + timedelta(days=6)


def fetch(url):
    request = Request(url, headers={"User-Agent": "Mozilla/5.0", "X-Requested-With": "XMLHttpRequest"})
    with urlopen(request, timeout=15) as response:
        return response.read().decode("utf-8")


def clean(markup):
    return " ".join(unescape(re.sub(r"<[^>]+>", " ", markup)).split())


def first_result(html, kind):
    for block in re.findall(r"<tr\b[^>]*>(.*?)</tr>", html, re.S):
        name = re.search(r'rankingTables__row__profile--name"[^>]*>(.*?)</[^>]+>', block, re.S)
        if name is None and kind == "etg":
            name = re.search(r'<td class="break-line team"[^>]*>(.*?)</td>', block, re.S)
        if name is None or not clean(name[1]):
            continue
        pattern = r"\d+\s*PTS?\b" if kind in {"ipg", "img"} else r"\d+h\s*\d{2}'\s*\d{2}''"
        cells = [clean(cell) for cell in re.findall(r"<td\b[^>]*>(.*?)</td>", block, re.S)]
        value = next((cell for cell in cells if re.fullmatch(pattern, cell, re.I)), "")
        return clean(name[1]), value.replace("''", "″").replace("'", "′")
    return "", ""


def ranking_paths(html, stage):
    paths = {}
    for target, kind in re.findall(r'data-tabs-ajax="([^"]+)"[^>]*data-type="(\w+)"', html):
        if kind in RANKINGS:
            paths[kind] = unescape(target)
    for raw in re.findall(r"data-ajax-stack\s*=\s*({[^}]+})", html):
        for kind, target in json.loads(unescape(raw)).items():
            if kind in RANKINGS:
                paths.setdefault(kind, target)
    return {
        kind: target for kind, target in paths.items()
        if re.fullmatch(rf"/en/ajax/ranking/{stage}/{kind}/[a-f0-9]+/(?:subtab|none)", target)
    }


def fetch_rankings(stage):
    try:
        page = fetch(f"{ASO}/en/rankings/stage-{stage}")
    except (HTTPError, URLError, TimeoutError) as error:
        print(f"Chặng {stage}: {error}", file=sys.stderr)
        return {}
    # The page metadata can advertise 2027 while the ranking body still shows 2026.
    heading = re.search(r'<div class="ranking__header-title">\s*<h2\b[^>]*>(.*?)</h2>', page, re.S)
    if heading is None or clean(heading[1]) != f"2027 Rankings - Stage {stage}":
        return {}
    paths = ranking_paths(page, stage)
    results = {}
    for kind, (name_field, value_field) in RANKINGS.items():
        if kind not in paths:
            continue
        try:
            name, value = first_result(fetch(ASO + paths[kind]), kind)
        except (HTTPError, URLError, TimeoutError) as error:
            print(f"Chặng {stage}, {kind}: {error}", file=sys.stderr)
            continue
        if name:
            results[name_field] = name
            if value:
                results[value_field] = value
    return results if results.get("stage_winner") else {}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--refresh-all", action="store_true", help="Recheck every stage already raced.")
    args = parser.parse_args()
    today = datetime.now(VN_TZ).date()
    if today < RACE_START or (today > LAST_UPDATE and not args.refresh_all):
        print("Ngoài thời gian cập nhật Tour de France 2027.")
        return

    rows = json.loads(JSON_PATH.read_text(encoding="utf-8"))
    candidates = []
    for row in rows:
        day = date.fromisoformat(row["date_iso"])
        if row["stage"] == "-" or day > today:
            continue
        missing_rankings = any(not row.get(field) for field, _ in RANKINGS.values())
        if args.refresh_all or day >= today - timedelta(days=2) or missing_rankings:
            candidates.append(row)

    changed = False
    with ThreadPoolExecutor(max_workers=4) as workers:
        for row, result in zip(candidates, workers.map(fetch_rankings, (row["stage"] for row in candidates))):
            if any(row.get(key) != value for key, value in result.items()):
                row.update(result)
                changed = True
                print(f"Đã cập nhật chặng {row['stage']}.")
    if changed:
        temporary = JSON_PATH.with_suffix(".json.tmp")
        temporary.write_text(json.dumps(rows, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        temporary.replace(JSON_PATH)
    else:
        print("Chưa có kết quả mới.")


if __name__ == "__main__":
    main()
