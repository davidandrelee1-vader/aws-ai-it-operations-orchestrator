import os
import unittest
from unittest.mock import patch

os.environ["AI_MODE"] = "local"

from app.orchestrator import orchestrator


class TestOrchestration(unittest.TestCase):

    def setUp(self):
        self.incident = {
            "incident": (
                "Application returning HTTP 503 "
                "and load balancer has no healthy targets"
            ),
            "logs": "ALB healthy target count: 0",
            "approved": False,
            "retry_count": 0
        }

    def run_workflow(self, decisions):

        with patch(
            "agents.research.ask_model",
            return_value="Mock research completed"
        ), patch(
            "agents.diagnostics.ask_model",
            return_value="Mock diagnostics completed"
        ), patch(
            "agents.resolution.ask_model",
            return_value="Mock resolution completed"
        ) as resolution, patch(
            "agents.validation.ask_model",
            side_effect=decisions
        ):
            result = orchestrator.invoke(
                self.incident.copy()
            )

            return result, resolution.call_count

    def test_approved_first_attempt(self):

        result, attempts = self.run_workflow([
            "APPROVED\nMock validation passed"
        ])

        self.assertTrue(result["approved"])
        self.assertEqual(result["retry_count"], 1)
        self.assertEqual(attempts, 1)
        self.assertEqual(len(result["sources"]), 3)

        self.assertTrue(
            all(
                source.startswith("http_503.md")
                for source in result["sources"]
            )
        )

    def test_rejected_then_approved(self):

        result, attempts = self.run_workflow([
            "REJECTED\nMock revision required",
            "APPROVED\nMock validation passed"
        ])

        self.assertTrue(result["approved"])
        self.assertEqual(result["retry_count"], 2)
        self.assertEqual(attempts, 2)

    def test_retry_limit(self):

        result, attempts = self.run_workflow([
            "REJECTED\nMock revision required",
            "REJECTED\nMock revision required",
            "REJECTED\nMock human review required"
        ])

        self.assertFalse(result["approved"])
        self.assertEqual(result["retry_count"], 3)
        self.assertEqual(attempts, 3)


if __name__ == "__main__":
    unittest.main()