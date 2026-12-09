# Module 01: Running the Aggregate Inventory Audit

**Status:** Prototype utility; validated only against synthetic test scenarios unless separately documented. It does not access Steam or AWS or publish a dataset.

## Prerequisites

- Python 3.11 or newer.
- A **privately held, permission-approved** CSV using columns `steam_id,game_id,minutes,date`, each value as defined by the [provisional dictionary](data-dictionary.md).
- Explicit approval in the [source register](source-register.md). Do not use personal gaming records of unrelated profiles while rights and collection provenance are unresolved.

## Test without any dataset

From the repository root:

```bash
python -m unittest discover -s tests -v
```

Tests use only synthetic, fabricated profile identifiers. No installation or network access is required.

## Audit approved local data (not yet executed by this repository)

On macOS/Linux:

```bash
PYTHONPATH=src python -m responsible_gaming_analytics.inventory --input /path/to/private/snapshots.csv
```

Windows PowerShell:

```powershell
$env:PYTHONPATH = "src"
python -m responsible_gaming_analytics.inventory --input "C:\\path\\to\\private\\snapshots.csv"
```

This prints **aggregate JSON counters only**. It never prints profile IDs or records. Do not send the private CSV into a public issue, PR, or notebook output.

## Counters and caveats

- `rows_total`: all input records; `rows_parsed`: rows with parseable required fields, including duplicate keys.
- `rows_missing_required`, `rows_invalid_date`, `rows_invalid_minutes`: mutually exclusive parsing-rejection categories.
- `duplicate_snapshot_rows`: additional records with the same profile/game/date. Those date keys are excluded from interval comparisons.
- `profile_game_series`: observed profile/game pairs; `profile_game_series_with_intervals`: pairs having at least two *unambiguous* dated snapshots, even if a decrease is present.
- `comparable_intervals`: adjacent unambiguous snapshots with nonnegative cumulative changes. A source may still have errors despite being parseable.
- `positive_intervals` / `zero_intervals`: increases / unchanged reported cumulative minutes among comparable intervals.
- `decreasing_intervals`: decreases flagged for review, **not** interpreted as negative gaming.
- `multi_day_intervals`: gaps greater than one day among adjacent unambiguous observations, whether the cumulative difference is positive, zero, or negative.

No report field implies an actual number of sessions, a measured daily play duration, problematic gaming, clinical risk, or causal effects of game design.

## Next deliverable

Once source approval and schema verification are documented, produce a **separate local summary** of permission-approved aggregate statistics and a reproducible analysis protocol. Never add private snapshots to Git.
