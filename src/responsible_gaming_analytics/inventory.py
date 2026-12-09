"""Aggregate quality checks for private cumulative-playtime snapshots.

This module intentionally reads no remote services and emits no player-level data.
It does not diagnose gaming disorder or infer session-level behavior.
"""
from __future__ import annotations

import argparse
import csv
import json
from collections import defaultdict
from dataclasses import asdict, dataclass
from datetime import date
from pathlib import Path
from typing import Iterable, Mapping

REQUIRED_COLUMNS = ("steam_id", "game_id", "minutes", "date")


@dataclass(frozen=True)
class InventoryReport:
    rows_total: int
    rows_parsed: int
    rows_missing_required: int
    rows_invalid_date: int
    rows_invalid_minutes: int
    duplicate_snapshot_rows: int
    distinct_profiles: int
    distinct_games: int
    profile_game_series: int
    profile_game_series_with_intervals: int
    comparable_intervals: int
    positive_intervals: int
    zero_intervals: int
    decreasing_intervals: int
    multi_day_intervals: int

    def as_dict(self) -> dict[str, int]:
        return asdict(self)


def _parse_iso_date(value: str) -> date | None:
    try:
        parsed = date.fromisoformat(value)
    except ValueError:
        return None
    return parsed if parsed.isoformat() == value else None


def audit_rows(rows: Iterable[Mapping[str, str | None]]) -> InventoryReport:
    """Audit one row per (profile, game, collection date).

    'minutes' is *assumed* cumulative lifetime minutes, pending source confirmation.
    Duplicate snapshot keys are considered ambiguous and excluded from intervals.
    Missing observations are never filled with zero. Output is aggregate only.
    """
    rows_total = rows_parsed = rows_missing = rows_bad_date = rows_bad_minutes = 0
    duplicates = 0
    # Identifiers are used only transiently for grouping and never returned.
    series: dict[tuple[str, str], dict[date, int]] = defaultdict(dict)
    ambiguous: set[tuple[str, str, date]] = set()
    profiles: set[str] = set()
    games: set[str] = set()

    for row in rows:
        rows_total += 1
        fields = [row.get(c) for c in REQUIRED_COLUMNS]
        if any(not isinstance(v, str) or not v.strip() for v in fields):
            rows_missing += 1
            continue
        steam_id, game_id, minutes_text, date_text = (v.strip() for v in fields)  # type: ignore[union-attr]
        snapshot_date = _parse_iso_date(date_text)
        if snapshot_date is None:
            rows_bad_date += 1
            continue
        if not (minutes_text.isascii() and minutes_text.isdigit()):
            rows_bad_minutes += 1
            continue

        minutes = int(minutes_text)
        rows_parsed += 1
        profiles.add(steam_id)
        games.add(game_id)
        key = (steam_id, game_id)
        snapshot_key = (steam_id, game_id, snapshot_date)
        if snapshot_date in series[key]:
            duplicates += 1
            ambiguous.add(snapshot_key)
        else:
            series[key][snapshot_date] = minutes

    comparable = positive = zero = decreasing = multi_day = comparable_series = 0
    for (steam_id, game_id), by_date in series.items():
        points = sorted(
            (day, minutes)
            for day, minutes in by_date.items()
            if (steam_id, game_id, day) not in ambiguous
        )
        if len(points) >= 2:
            comparable_series += 1
        for (previous_date, previous_minutes), (current_date, current_minutes) in zip(
            points, points[1:]
        ):
            gap = (current_date - previous_date).days
            if gap > 1:
                multi_day += 1
            delta = current_minutes - previous_minutes
            if delta < 0:
                decreasing += 1
            else:
                comparable += 1
                if delta > 0:
                    positive += 1
                else:
                    zero += 1

    return InventoryReport(
        rows_total=rows_total,
        rows_parsed=rows_parsed,
        rows_missing_required=rows_missing,
        rows_invalid_date=rows_bad_date,
        rows_invalid_minutes=rows_bad_minutes,
        duplicate_snapshot_rows=duplicates,
        distinct_profiles=len(profiles),
        distinct_games=len(games),
        profile_game_series=len(series),
        profile_game_series_with_intervals=comparable_series,
        comparable_intervals=comparable,
        positive_intervals=positive,
        zero_intervals=zero,
        decreasing_intervals=decreasing,
        multi_day_intervals=multi_day,
    )


def audit_csv(path: str | Path) -> InventoryReport:
    """Read a locally held CSV with the candidate pipeline schema."""
    with Path(path).open("r", encoding="utf-8-sig", newline="") as handle:
        reader = csv.DictReader(handle)
        columns = set(reader.fieldnames or ())
        missing = set(REQUIRED_COLUMNS) - columns
        if missing:
            raise ValueError("Missing required CSV columns: " + ", ".join(sorted(missing)))
        return audit_rows(reader)


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Print aggregate quality metrics for private snapshot CSV data."
    )
    parser.add_argument("--input", required=True, help="Local private CSV path")
    args = parser.parse_args()
    try:
        report = audit_csv(args.input)
    except (OSError, ValueError) as error:
        parser.error(str(error))
    print(json.dumps(report.as_dict(), indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
