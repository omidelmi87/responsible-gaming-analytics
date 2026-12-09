# Source code

The initial module `responsible_gaming_analytics/inventory.py` implements **aggregate data-quality counts** for locally supplied CSV snapshots matching the *provisional* schema in `docs/data-dictionary.md`.

It does not access any Steam or AWS services, produce row-level results, or diagnose gaming disorder. Only synthetic test examples have been authored here. Future modules may add descriptive features and longitudinal analysis after data rights and suitability are established.

See `docs/module-01-running-the-audit.md` for use.
