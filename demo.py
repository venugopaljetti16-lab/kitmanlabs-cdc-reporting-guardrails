from src.guardrails import evaluate_reporting_batch, render_markdown_report


if __name__ == "__main__":
    sample = {
        "cdc_lag_minutes": 6,
        "schema_breaking": False,
        "quality_score": 0.98,
        "semantic_layer_errors": 0,
    }
    result = evaluate_reporting_batch(sample, dry_run=True)
    print(render_markdown_report("kitmanlabs_reporting_batch", result))
