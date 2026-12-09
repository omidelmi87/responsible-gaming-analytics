# Module 01: Data Inventory and Longitudinal Gaming Behavior

**Status:** Data specification and an initial, synthetic-testable quality-check utility. No empirical analysis of real users has been completed or claimed.

## Objective

Evaluate the feasibility and integrity of repeated observations of video game playtime. The first observable outcome is **change in reported cumulative playtime between snapshots**, not addiction, clinical risk, the number of gaming sessions, or actual minutes played on a particular calendar day.

## Candidate existing data sources — access not verified

A previously described Steam pipeline used these candidate database tables. Their actual present schema and access permissions **must be checked** before use:

| Candidate table | Fields described previously | Research use |
| --- | --- | --- |
| `games.games` | `appid`, `name`, `type`, release date | Non-sensitive game metadata, if terms permit |
| `users.profiles` | `steam_id`, `status` | Private local source-quality review only; no public player IDs |
| `users.user_game.times` | `steam_id`, `game_id`, `minutes`, `date` | Candidate longitudinal snapshots; cumulative semantics need confirmation |

The database schema above is a **provisional design assumption**, not a verified inventory. No API or database access has been performed in this module.

## Access and permission gate: complete before working with real records

1. Identify the exact API, version, original collector, accounts/users covered, and whether data were user-requested or obtained with informed permission.
2. Verify use, retention, research, and publication rights against the current Steam Web API terms and other applicable agreements. Public profile visibility alone is **not** a substitute for permission.
3. Record a privacy/legal determination for any existing independently scraped profiles before using those records. If the collection provenance is unclear or noncompliant, exclude them and choose an approved alternate source (e.g., consented research participants or licensed aggregate research data).
4. Confirm original `minutes` meaning: cumulative lifetime minutes at snapshot time, or a different value.
5. Confirm whether `date` represents a collection date and the time zone; identify any missing or repeated collections.
6. Keep raw data and identifiers outside this public repository. Never commit API keys or database credentials.

Sources to review:
- [Steam Web API Terms of Use](https://steamcommunity.com/dev/apiterms) (particularly retrieval on end-user request, storage disclosure, and API key confidentiality).
- [Steamworks IPlayerService reference](https://partner.steamgames.com/doc/webapi/iplayerservice), including owned-game visibility conditions.
These links document restrictions, not permission or clearance for this project.

## Working observation specification

The prototype expects CSV headers `steam_id,game_id,minutes,date` with one row per profile, game, and *snapshot date*. The fields and assumptions are detailed in [data-dictionary.md](data-dictionary.md).

Each observed lifetime-playtime interval is defined for a profile/game by two successive *valid, distinct* snapshots:
`observed_interval_change = minutes(t2) - minutes(t1)`.

A positive difference describes an increase in reported cumulative playtime **over the whole interval**; it does not indicate gaming sessions, activity on a particular day, or problematic use. First observations have no comparable previous observation. Negative differences are flagged as possible corrections, game/account changes, or data errors and are not treated as negative play. Missing profile/game observations are **not zeros**. Duplicate keys are excluded from interval comparisons. Multi-day gaps remain multi-day intervals.

The quality tool produces **aggregate counts only**. It does not output player IDs, row-level classifications, game labels, or clinical labels.

## Module 01 work packages

1. **M01-A — Data rights and provenance**: fill in [source-register.md](source-register.md), with decision and documentation.
2. **M01-B — Schema reconciliation**: verify source column names, types, cumulative meaning, update cadence, snapshot coverage, and timezone.
3. **M01-C — Aggregate quality audit**: run the lightweight CLI on a permission-approved local CSV and inspect missing/invalid values, duplicate keys, monotonicity anomalies, and gap duration.
4. **M01-D — Feasibility decision**: document sample coverage and identify whether longitudinal change analysis is possible without mischaracterizing observations.
5. **M01-E — Descriptive study design**: only after approval and suitable data, predefine summaries, selection criteria, missingness assessment, and robustness checks.

## Acceptance criteria for moving to empirical analysis

- [ ] A documented data source with explicitly reviewed access, use, and publication rights.
- [ ] Verified source schema and data dictionary.
- [ ] Dated snapshots with adequate coverage and understood missingness.
- [ ] Reproducible aggregate quality report on permitted data stored outside Git.
- [ ] Written limitations on selection, observation interval, cumulative units, and causal interpretation.
- [ ] No unsupported inference of gaming disorder or public individual-risk profiling.

## Evidence discipline

Keep dated commits and the project log as proof of *development*, but distinguish these artifacts from evidence of scientifically validated findings, external adoption, or demonstrated national impact. Record empirical results only after actually conducting and documenting the analyses.
