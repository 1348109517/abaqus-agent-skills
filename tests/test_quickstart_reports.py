"""Keep the public quickstart previews in sync with the runnable CLI."""

import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
PREVIEWS = ROOT / "docs" / "sample-reports"


class QuickstartReportTests(unittest.TestCase):
    def test_quickstart_previews_match_cli_output(self):
        cases = {
            "complete": {"PASS": 10, "WARNING": 0, "REVIEW_REQUIRED": 0},
            "naming-drift": {"PASS": 7, "WARNING": 0, "REVIEW_REQUIRED": 1},
        }
        with tempfile.TemporaryDirectory() as output_root:
            for scenario, expected in cases.items():
                with self.subTest(scenario=scenario):
                    output = Path(output_root) / scenario
                    result = subprocess.run(
                        [sys.executable, "scripts/run_demo.py", "--scenario", scenario,
                         "--output-dir", str(output)],
                        cwd=ROOT, capture_output=True, text=True, check=False, timeout=30,
                    )
                    self.assertEqual(result.returncode, 0, result.stderr)
                    payload = json.loads((output / "report.json").read_text(encoding="utf-8"))
                    self.assertEqual(payload["summary"], expected)
                    if scenario == "naming-drift":
                        findings = [x for x in payload["findings"] if x["status"] == "REVIEW_REQUIRED"]
                        self.assertEqual(
                            [(x["code"], x["location"]) for x in findings],
                            [("C-REF-001", "loads.Gravity.region")],
                        )
                    self.assertIn("No Abaqus solver execution", payload["boundary"])
                    self.assertEqual(
                        (output / "report.md").read_text(encoding="utf-8"),
                        (PREVIEWS / f"{scenario}.md").read_text(encoding="utf-8"),
                    )
