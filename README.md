# Kitman Labs POC: CDC Reporting Guardrails

Small data-engineering POC aligned to reporting and analytics platform delivery:

- classifies CDC-fed reporting batches by freshness, schema safety, and quality drift
- supports `dry_run` execution for non-destructive release checks
- produces stakeholder-readable markdown summaries for analytics/reporting consumers
- models retry and manual-review decisions before data reaches dashboards or semantic layers

## Structure

- `src/guardrails.py`: core decision logic
- `tests/test_guardrails.py`: unit tests
- `demo.py`: small runnable example

## Run tests

```bash
python -m unittest discover -s tests -v
```
