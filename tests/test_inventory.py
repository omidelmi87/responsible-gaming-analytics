"""Synthetic-only tests for the aggregate snapshot audit."""
import csv
import json
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from responsible_gaming_analytics.inventory import audit_csv, audit_rows


def row(profile="synthetic-A", game="synthetic-1", minutes="10", day="2026-01-01"):
    return {"steam_id": profile, "game_id": game, "minutes": minutes, "date": day}


class InventoryTests(unittest.TestCase):
    def test_cumulative_intervals_and_multiday_gap(self):
        report = audit_rows([
            row(minutes="10"),
            row(minutes="35", day="2026-01-02"),
            row(minutes="35", day="2026-01-05"),
        ])
        self.assertEqual(report.rows_total, 3)
        self.assertEqual(report.comparable_intervals, 2)
        self.assertEqual(report.positive_intervals, 1)
        self.assertEqual(report.zero_intervals, 1)
        self.assertEqual(report.multi_day_intervals, 1)
        self.assertEqual(report.decreasing_intervals, 0)

    def test_duplicate_date_is_ambiguous_not_arbitrarily_chosen(self):
        report = audit_rows([
            row(minutes="10"),
            row(minutes="12"),
            row(minutes="20", day="2026-01-02"),
        ])
        self.assertEqual(report.duplicate_snapshot_rows, 1)
        self.assertEqual(report.comparable_intervals, 0)
        self.assertEqual(report.profile_game_series_with_intervals, 0)

    def test_decreasing_cumulative_minutes_flagged(self):
        report = audit_rows([
            row(minutes="50"),
            row(minutes="40", day="2026-01-02"),
            row(minutes="45", day="2026-01-03"),
        ])
        self.assertEqual(report.decreasing_intervals, 1)
        self.assertEqual(report.comparable_intervals, 1)
        self.assertEqual(report.positive_intervals, 1)

    def test_invalid_missing_and_calendar_dates(self):
        report = audit_rows([
            row(profile="", day="2026-01-01"),
            row(day="2026-02-30"),
            row(minutes="-2"),
            row(minutes="2.4"),
            row(minutes="0"),
        ])
        self.assertEqual(report.rows_missing_required, 1)
        self.assertEqual(report.rows_invalid_date, 1)
        self.assertEqual(report.rows_invalid_minutes, 2)
        self.assertEqual(report.rows_parsed, 1)
        self.assertEqual(report.comparable_intervals, 0)

    def test_profiles_never_appear_in_report(self):
        secret_id = "private-profile-never-emit"
        report = audit_rows([row(profile=secret_id)])
        self.assertNotIn(secret_id, json.dumps(report.as_dict()))
        self.assertEqual(report.distinct_profiles, 1)

    def test_empty_input(self):
        report = audit_rows([])
        self.assertEqual(report.rows_total, 0)
        self.assertEqual(report.profile_game_series, 0)

    def test_csv_and_required_headers(self):
        with tempfile.TemporaryDirectory() as folder:
            good_path = Path(folder) / "good.csv"
            with good_path.open("w", newline="", encoding="utf-8") as stream:
                writer = csv.DictWriter(stream, fieldnames=["steam_id", "game_id", "minutes", "date"])
                writer.writeheader()
                writer.writerow(row())
            self.assertEqual(audit_csv(good_path).rows_parsed, 1)

            bad_path = Path(folder) / "bad.csv"
            bad_path.write_text("steam_id,date\ns,2026-01-01\n", encoding="utf-8")
            with self.assertRaisesRegex(ValueError, "game_id"):
                audit_csv(bad_path)


if __name__ == "__main__":
    unittest.main()
