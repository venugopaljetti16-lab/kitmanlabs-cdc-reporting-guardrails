import unittest

from src.guardrails import evaluate_reporting_batch, summarize_batches


class GuardrailTests(unittest.TestCase):
    def test_flags_batch_for_manual_review_when_cdc_is_stale(self):
        batch = {
            "cdc_lag_minutes": 42,
            "schema_breaking": False,
            "quality_score": 0.99,
            "semantic_layer_errors": 0,
        }

        result = evaluate_reporting_batch(batch, dry_run=False)

        self.assertEqual(result["decision"], "manual_review")
        self.assertIn("cdc freshness", result["reasons"][0].lower())

    def test_summary_counts_report_ready_batches(self):
        rows = [
            {"decision": "report_ready"},
            {"decision": "manual_review"},
            {"decision": "retry"},
            {"decision": "report_ready"},
        ]

        self.assertEqual(
            summarize_batches(rows),
            {"report_ready": 2, "manual_review": 1, "retry": 1},
        )


if __name__ == "__main__":
    unittest.main()
