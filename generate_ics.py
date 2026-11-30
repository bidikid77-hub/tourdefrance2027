#!/usr/bin/env python3
"""Build the Vietnamese Tour de France 2027 calendar from its JSON data."""

import argparse
import json
import re
from datetime import date, datetime, timedelta, timezone
from pathlib import Path

BASE = Path(__file__).resolve().parent
JSON_PATH = BASE / "tour-de-france-2027.json"
ICS_PATH = BASE / "tour-de-france-2027.ics"
RACE_START = date(2027, 7, 2)
RACE_END = date(2027, 7, 25)
RESULTS = {
    "stage_winner": ("🏁 Người thắng chặng", "stage_winner_time"),
    "yellow_jersey": ("🟨 Áo vàng", "yellow_jersey_total_time"),
    "green_jersey": ("🟩 Áo xanh", "green_jersey_points"),
    "polka_dot_jersey": ("🔴⚪ Áo chấm bi", "polka_dot_jersey_points"),
    "white_jersey": ("⬜ Áo trắng", "white_jersey_total_time"),
    "team_classification_leader": ("👥 Đội dẫn đầu", "team_classification_total_time"),
}
EMOJI = {"Flat": "🚴", "Hilly": "🌄", "Mountain": "⛰️", "Individual time-trial": "⏱️"}


def escape(value):
    return str(value).replace("\\", "\\\\").replace("\n", "\\n").replace(",", "\\,").replace(";", "\\;")


def fold(line):
    """Limit physical lines to 75 octets, including the continuation space."""
    parts = []
    part = ""
    size = 0
    for char in line:
        width = len(char.encode("utf-8"))
        if size + width > 75:
            parts.append(part)
            part = " "
            size = 1
        part += char
        size += width
    parts.append(part)
    return "\r\n".join(parts)


def validate(rows):
    dates = [date.fromisoformat(row["date_iso"]) for row in rows]
    expected = [RACE_START + timedelta(days=i) for i in range((RACE_END - RACE_START).days + 1)]
    if dates != expected:
        raise ValueError("Lịch phải bao phủ liên tục từ 02/07 đến 25/07/2027.")
    if [row["stage"] for row in rows if row["stage"] != "-"] != [str(i) for i in range(1, 22)]:
        raise ValueError("Lịch phải có đủ 21 chặng theo đúng thứ tự.")
    if any(
        (row["stage"] == "-") != (row["type"] == "Rest Day" and not row["finish"] and not row["distance"])
        for row in rows
    ):
        raise ValueError("Dữ liệu ngày nghỉ không hợp lệ.")


def description(row, day):
    lines = [f"Ngày: {day:%d/%m/%Y}"]
    if row["stage"] == "-":
        lines.append(f"Địa điểm nghỉ: {row['start']}")
    else:
        lines.extend([
            f"Xuất phát: {row['start']}",
            f"Về đích: {row['finish']}",
            f"Cự ly: {row['distance']}",
            f"Loại chặng: {row['terrain_type_vi']}",
        ])
        if "elevation_gain_m" in row:
            lines.append(f"Tổng độ cao leo: {row['elevation_gain_m']:,} m".replace(",", "."))
    lines.append(f"Nguồn ASO: {row['detail']}")
    if row.get("image_url"):
        lines.append(f"Ảnh bình đồ: {row['image_url']}")
    for field, (label, value_field) in RESULTS.items():
        if row.get(field):
            result = row[field]
            if row.get(value_field):
                result += f" · {row[value_field]}"
            lines.append(f"{label}: {result}")
    return "\n".join(lines)


def render(rows, stamp):
    lines = [
        "BEGIN:VCALENDAR",
        "VERSION:2.0",
        "PRODID:-//bidikid77-hub//Tour de France 2027//VI",
        "CALSCALE:GREGORIAN",
        "METHOD:PUBLISH",
        "X-WR-CALNAME:Tour de France 2027",
        "X-WR-TIMEZONE:Asia/Ho_Chi_Minh",
    ]
    rest = 0
    for row in rows:
        day = date.fromisoformat(row["date_iso"])
        n = row["stage"]
        if n == "-":
            rest += 1
            key = f"rest-{rest}"
            title = f"Ngày nghỉ · {row['start']}"
        else:
            key = f"stage-{n}"
            title = f"{EMOJI[row['type']]} Chặng {n} · {row['start']} → {row['finish']}"
        lines.extend([
            "BEGIN:VEVENT",
            f"UID:tdf2027-{key}@bidikid77-hub.github.io",
            f"DTSTAMP:{stamp}",
            f"DTSTART;VALUE=DATE:{day:%Y%m%d}",
            f"DTEND;VALUE=DATE:{day + timedelta(days=1):%Y%m%d}",
            f"SUMMARY:{escape(f'TDF2027 · {title}')}",
            f"DESCRIPTION:{escape(description(row, day))}",
            f"URL:{row['detail']}",
            "STATUS:CONFIRMED",
            "END:VEVENT",
        ])
    lines.append("END:VCALENDAR")
    return ("\r\n".join(map(fold, lines)) + "\r\n").encode("utf-8")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="Check the calendar without writing it.")
    args = parser.parse_args()
    rows = json.loads(JSON_PATH.read_text(encoding="utf-8"))
    validate(rows)
    now = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%SZ")
    current = ICS_PATH.read_bytes() if ICS_PATH.exists() else b""
    match = re.search(rb"\r\nDTSTAMP:(\d{8}T\d{6}Z)\r\n", current)
    if match and current == render(rows, match[1].decode("ascii")):
        print(f"ICS is up to date ({len(rows)} events)")
        return
    if args.check:
        raise SystemExit("ICS differs from JSON. Run python3 generate_ics.py.")
    ICS_PATH.write_bytes(render(rows, now))
    print(f"Generated {len(rows)} events")


if __name__ == "__main__":
    main()
