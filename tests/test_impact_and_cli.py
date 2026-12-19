import io
import json
import unittest
from contextlib import redirect_stdout
from pathlib import Path

from id_ai_policy.cli import main
from id_ai_policy.impact import DeveloperProfile, assess_developer_impact


REPO_ROOT = Path(__file__).resolve().parent.parent


class TestImpactAndCli(unittest.TestCase):
    def test_assess_developer_impact_high_risk_biometric_kyc(self) -> None:
        profile = DeveloperProfile(
            use_case="biometric_kyc",
            processes_personal_data=True,
            automated_decision=True,
            cross_border_transfer=True,
            processes_minor_data=True,
            high_volume_processing=True,
            public_sector=True,
        )
        assessment = assess_developer_impact(profile, as_of="2026-12-19")
        self.assertEqual(assessment.overall_risk, "high")
        self.assertEqual(assessment.pp33_days_remaining, 28)
        control_ids = {c.control_id for c in assessment.controls}
        self.assertTrue(
            {
                "PDP-CONSENT-01",
                "PP33-BREACH-72H",
                "PP33-DPIA-01",
                "PP33-DPO-01",
                "PP33-XBORDER-01",
                "ETHICS-HITL-01",
                "PDP-CHILD-01",
                "ROADMAP-REG-01",
                "KKS-CSIRT-01",
            }.issubset(control_ids)
        )

    def test_assess_developer_impact_invalid_use_case(self) -> None:
        with self.assertRaises(ValueError):
            assess_developer_impact(DeveloperProfile(use_case="unknown_stack"))

    def _run_cli_json(self, argv: list[str]) -> object:
        buf = io.StringIO()
        with redirect_stdout(buf):
            exit_code = main(argv)
        self.assertEqual(exit_code, 0)
        return json.loads(buf.getvalue())

    def test_cli_subcommands_json(self) -> None:
        reg_list = self._run_cli_json(["list", "--status", "draft", "--json"])
        self.assertEqual(len(reg_list), 2)

        countdown = self._run_cli_json(["countdown", "--as-of", "2026-12-19", "--json"])
        self.assertEqual(countdown["regulation_id"], "pp-33-2026")
        self.assertEqual(countdown["days_remaining"], 28)

        extracted = self._run_cli_json(
            ["extract", "--input", str(REPO_ROOT / "examples" / "draft_v2.txt"), "--json"]
        )
        self.assertEqual(extracted["compliance_intensity"], "high")

        diff_res = self._run_cli_json(
            [
                "diff",
                "--old",
                str(REPO_ROOT / "examples" / "draft_v1.txt"),
                "--new",
                str(REPO_ROOT / "examples" / "draft_v2.txt"),
                "--json",
            ]
        )
        self.assertEqual(diff_res["added_count"], 1)

        feed_res = self._run_cli_json(
            ["parse-feed", "--input", str(REPO_ROOT / "examples" / "sample_feed.xml"), "--json"]
        )
        self.assertEqual(len(feed_res), 3)

        impact_res = self._run_cli_json(
            [
                "impact",
                "--use-case",
                "llm_chatbot",
                "--cross-border",
                "--synthetic-media",
                "--as-of",
                "2026-12-19",
                "--json",
            ]
        )
        self.assertIn("pp-33-2026", impact_res["applicable_regulations"])
        self.assertEqual(impact_res["pp33_days_remaining"], 28)


if __name__ == "__main__":
    unittest.main()
