# Data Governance and Research Ethics

**Status:** Initial policy; review it before collecting, importing, or publishing data.

## Data access and provenance

- Use only data sources accessed under applicable law, licenses, platform rules, and research permissions.
- For every dataset, document the provider, endpoint or collection method, terms, access date, observation unit, and allowed uses.
- Do not assume that a publicly visible profile or API response may be republished in bulk.
- Do not upload private Steam profiles, user identifiers, raw identifiable histories, or other personal data to the public repository without an appropriate lawful basis and review.
- If terms or permissions are uncertain, pause collection/publication and seek clarification.

## Privacy and security

- Minimize data collection; prefer aggregate statistics and synthetic examples in public outputs.
- Keep raw or restricted datasets outside Git; exclude credentials, API keys, database connection strings, and local configuration.
- Avoid deanonymization, reidentification, targeted profiling, and public player-level risk rankings.
- Consider applicable institutional or human-subjects review requirements before collecting surveys, sensitive outcomes, or identifiable behavioral data.

## Scientific integrity

- Record source timestamps, collection cadence, transformations, exclusions, and missingness.
- Distinguish publicly observed engagement from self-reported outcomes and clinically assessed gaming disorder.
- Do not label a person as addicted based solely on playtime, unusual timing, or other engagement measures.
- Report limits on generalizability, confounding, and causal inference.
- Preserve reproducible analysis code while withholding data that cannot legally or ethically be shared.

## Publication checklist

Before releasing a dataset, figure, notebook, or model:
1. Verify source permissions and any attribution requirements.
2. Check that results cannot expose identifiable or sensitive player information.
3. Review whether outputs are descriptive, predictive, or causal, and label them accurately.
4. Document version, methods, limitations, and reproducibility instructions.

The MIT license in this repository covers original software and documentation as applicable; it does not override third-party data restrictions.
