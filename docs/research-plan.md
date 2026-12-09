# Research Plan

**Status:** Proposed empirical research with an initial data inventory/quality-check software prototype. No empirical results are reported.

## Purpose

Develop reproducible quantitative methods to understand longitudinal video game engagement and examine relationships between observable game-design events and player behavior. A longer-term aim is to inform responsible gaming and digital well-being.

## Research questions

1. How do game-level and player-level engagement patterns vary over time, where data allow?
2. Can longitudinal behavior be characterized using interpretable features, heterogeneity analyses, and transparent models?
3. Are game updates and esports events associated with changes in observable engagement, and under what assumptions could effects be estimated?
4. What limitations prevent engagement metrics from being interpreted as evidence of gaming disorder?

## First module: Data inventory and descriptive engagement analysis

See [Module 01 specification](module-01-data-inventory.md), [provisional data dictionary](data-dictionary.md), and [source register](source-register.md). Source rights and access must be resolved **before** real-data analysis.

**Inputs (conditional on lawful, feasible access):** game metadata, dated snapshots of cumulative playtime or other permitted engagement measures, and documented public event/update dates.

**Tasks:**
1. Record data sources, collection dates, terms of use, missingness, and unit of observation.
2. Define a data dictionary and validate keys, duplicates, time ordering, and missing values.
3. Explore distributions of measured engagement across games and time periods.
4. Compare cohorts and investigate longitudinal patterns without claiming clinical risk.
5. Publish reproducible methods and a report with limitations and provenance.

**Outputs:** data dictionary and audit prototype are being prepared; empirical notebooks, figures, research findings, and a technical report are **planned only**.

## Methods and validation

Start with exploratory statistics and simple, interpretable baselines. Use more complex methods only when the data and research questions justify them. Document measurement error, selection bias, temporal ambiguity, and robustness checks. Observational associations should not be presented as causal estimates without a credible identification strategy.

## Important boundary

Playtime, frequency, and retention do not establish *gaming disorder*. A clinical risk or screening model would require appropriately sourced outcomes, expert input, ethical review as needed, and independent validation. No clinical diagnostic functionality is claimed by this project.

## Milestones

- **M1:** Data access and provenance audit; data dictionary and analysis specification (**in progress, permissions unresolved**).
- **M2:** Reproducible descriptive engagement analysis (**planned**).
- **M3:** Longitudinal patterns and model benchmarking if data are suitable (**planned**).
- **M4:** Design-event analysis and independent technical feedback (**planned**).

Milestones are targets, not representations of completed work.
