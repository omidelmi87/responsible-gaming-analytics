# Responsible Gaming Analytics

Open-source research on video game engagement, behavioral patterns, and game design mechanisms to support responsible gaming and digital well-being.

## Research objective

Build transparent, reproducible methods to examine longitudinal gaming behavior and relationships between game-design events and engagement. The project draws on quantitative behavioral research but does **not** diagnose gaming disorder or claim that high engagement equals harmful gaming.

**Project status:** A data-inventory specification and an initial **aggregate quality-audit utility** for privately held, permission-approved playtime snapshots. No real-user analyses, validated clinical risk models, or external adoption are claimed.

## Research roadmap

1. **Data inventory and descriptive analysis:** evaluate lawful sources and snapshot quality; document provenance, collection practices, completeness, and limitations.
2. **Longitudinal modeling:** study engagement variation and heterogeneity using interpretable methods.
3. **Game-design and event analysis:** examine updates and esports events if suitable data become available; do not make unsupported causal claims.
4. **Responsible design research:** disseminate reproducible methods, technical reports, and eventually externally evaluated findings.

## Repository structure

| Path | Purpose |
| --- | --- |
| [docs/research-plan.md](docs/research-plan.md) | Questions, methods, milestones |
| [docs/module-01-data-inventory.md](docs/module-01-data-inventory.md) | Module 01 specification and completion criteria |
| [docs/data-dictionary.md](docs/data-dictionary.md) | Provisional snapshot schema and derived measures |
| [docs/source-register.md](docs/source-register.md) | Data access and rights decision record |
| [docs/module-01-running-the-audit.md](docs/module-01-running-the-audit.md) | Quality-audit execution instructions |
| [docs/data-governance.md](docs/data-governance.md) | Privacy, terms, security, and ethics |
| [docs/project-log.md](docs/project-log.md) | Dated record of actual milestones |
| [data/](data/) | Data-handling notes; raw and restricted datasets excluded |
| [notebooks/](notebooks/) | Future empirical research notebooks |
| [src/responsible_gaming_analytics/inventory.py](src/responsible_gaming_analytics/inventory.py) | Aggregate, local-only snapshot quality audit |
| [tests/](tests/) | Synthetic fixture tests |

## Getting started

No real data is required to test the current utility. With Python 3.11+, from the repository root:

```bash
python -m unittest discover -s tests -v
```

**Before running on any real Steam-derived data:** complete the source-provenance and permission checks described in [Module 01](docs/module-01-data-inventory.md) and [source register](docs/source-register.md). The program does not call Steam APIs or connect to AWS. For approved private CSV use, see [running the audit](docs/module-01-running-the-audit.md).

## Scientific and ethical limitations

Observed playtime, frequency, and retention are not clinical diagnoses. The analysis must distinguish association, prediction, and causal inference and disclose missingness, selection bias, and other limitations. Never upload real player histories or API secrets into this public repository.

## License

Original software and documentation are available under the [MIT License](LICENSE). Third-party data are governed by their own terms; this license does not authorize publication of restricted datasets.
