# Module 01: Provisional Data Dictionary

**Status:** Working assumptions; the source database, collection semantics, and permissions have not been verified.

## Proposed local CSV snapshot contract

| Column | Type / format | Meaning | Checks |
| --- | --- | --- | --- |
| `steam_id` | nonempty string | Private local profile key; never included in quality report | Required, not blank |
| `game_id` | nonempty string | Game/app identifier | Required, not blank |
| `minutes` | nonnegative integer | *Assumed* cumulative lifetime playtime in minutes, as observed on collection date | Required, integer >= 0 |
| `date` | ISO date `YYYY-MM-DD` | *Assumed* snapshot collection date | Required, valid ISO calendar date |

**Candidate unique key:** (`steam_id`, `game_id`, `date`). Repeated records for this key are ambiguous even if values coincide, and the audit tool excludes the key/date from interval comparisons.

## Derived variables (future, not original measurements)

| Variable | Definition | Interpretation |
| --- | --- | --- |
| `interval_days` | difference in calendar days between consecutive valid snapshots for a profile/game | Observation gap, not a count of sessions |
| `delta_minutes` | later cumulative minutes minus previous cumulative minutes | Change in reported cumulative value over the interval |
| `valid_interval` | both observations valid, distinct dates, nonnegative change | Comparable by tool convention; not proof of error-free source |
| `multi_day_interval` | interval_days > 1 | Change cannot be assigned to any individual day within the gap |

## Source mapping to verify

Potential source database: `users.user_game.times` with fields `steam_id,game_id,minutes,date`, previously described in the Steam collection pipeline. **Verify the schema and the origin/meaning of `minutes`** before treating any exported CSV as a longitudinal measure.

If actual data provide timestamps instead of dates, preserve full collection timestamps in the private source data and document the intended aggregation. Do not pretend daily dates are the original measurement times.

## Interpretation limits

- `minutes` is **not** a measure of symptoms, impairment, or gaming disorder.
- Snapshot-to-snapshot differences are not observations of session start/stop times.
- The appearance or absence of a game may depend on profile visibility, API behavior, account changes, and collection success.
- Users who expose their game details may differ systematically from other gamers.
- Aggregating over multiple days does not identify the day of activity.
- Any clinically validated outcomes, if later obtained lawfully, will require a separate dictionary and protocol.
