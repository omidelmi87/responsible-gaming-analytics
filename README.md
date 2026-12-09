# Responsible Gaming Analytics

Open-source research on video game engagement, behavioral patterns, and game design mechanisms to support responsible gaming and digital well-being.

## Research objective

Build transparent, reproducible methods to examine longitudinal gaming behavior and relationships between game-design events and engagement. The project draws on quantitative behavioral research but does **not** currently diagnose gaming disorder or claim that high engagement equals harmful gaming.

**Project status:** Research planning and repository setup. No completed empirical analyses, clinical risk models, or external adoption are claimed.

## Research roadmap

1. **Data inventory and descriptive analysis:** evaluate legally accessible game metadata and engagement records; document collection practices, completeness, and limitations.
2. **Longitudinal modeling:** study variability and heterogeneity in observed gaming patterns using interpretable baselines.
3. **Game-design and event analysis:** assess documented updates and esports events when data permit; avoid causal claims without suitable identification.
4. **Responsible design research:** translate validated insights into reproducible methods and research reports. Work on clinical screening requires appropriately labeled data, ethical review, and expert validation.

## Repository structure

| Path | Purpose |
| --- | --- |
| [docs/research-plan.md](docs/research-plan.md) | Research questions, methods, and proposed milestones |
| [docs/data-governance.md](docs/data-governance.md) | Data permissions, security, and ethical safeguards |
| [docs/project-log.md](docs/project-log.md) | Dated record of actual milestones and evidence |
| [data/](data/) | Data handling notes; raw or restricted data excluded |
| [notebooks/](notebooks/) | Proposed exploratory and analytical notebooks |
| [src/](src/) | Future reusable research code |
| [tests/](tests/) | Future reproducibility and validation checks |

## Getting started

At this stage, review the research plan and document the first data source, its terms of use, observation unit, and available variables. No Python environment or software package is required yet.

## Scientific and ethical limitations

Observed playtime, frequency, and retention are not clinical diagnoses. Analysis will distinguish association, prediction, and causal inference and will disclose missingness, selection bias, and other limitations. See the [data governance policy](docs/data-governance.md) before importing, collecting, or publishing player-level data.

## License

Original code and documentation are available under the [MIT License](LICENSE). Third-party data remain subject to their own terms; the license does not authorize publication of restricted datasets.
