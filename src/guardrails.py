def evaluate_reporting_batch(batch, dry_run=False):
    reasons = []

    if batch.get("cdc_lag_minutes", 0) > 15:
        reasons.append("CDC freshness threshold exceeded for reporting batch.")

    if batch.get("schema_breaking"):
        reasons.append("Schema compatibility risk detected for downstream reporting consumers.")

    if batch.get("quality_score", 0) < 0.95:
        reasons.append("Quality score is below reporting release threshold.")

    semantic_layer_errors = batch.get("semantic_layer_errors", 0)
    if reasons:
        decision = "manual_review"
    elif semantic_layer_errors > 0:
        decision = "retry"
        reasons.append("Semantic-layer errors detected; retry before releasing reports.")
    else:
        decision = "report_ready"
        reasons.append("Reporting guardrails passed.")

    return {
        "decision": decision,
        "dry_run": dry_run,
        "reasons": reasons,
    }


def summarize_batches(rows):
    summary = {"report_ready": 0, "manual_review": 0, "retry": 0}
    for row in rows:
        decision = row.get("decision")
        if decision in summary:
            summary[decision] += 1
    return summary


def render_markdown_report(pipeline_name, result):
    lines = [
        f"# Reporting Guardrail Report: {pipeline_name}",
        "",
        f"- Decision: `{result['decision']}`",
        f"- Dry run: `{result['dry_run']}`",
        "- Reasons:",
    ]
    for reason in result["reasons"]:
        lines.append(f"  - {reason}")
    return "\n".join(lines)
