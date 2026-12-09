# Tests

The `test_inventory.py` unit tests exercise the aggregate inventory prototype using **synthetic input only**. They check date and numeric validity, duplicate snapshot handling, nonmonotonic cumulative values, multi-day observation gaps, and the absence of identifiers in the output report.

Run from repository root:

```bash
python -m unittest discover -s tests -v
```

These software tests do not validate real-data accuracy, Steam collection permissions, clinical predictions, or real-world research findings.
