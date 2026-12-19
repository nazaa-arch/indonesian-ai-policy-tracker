import unittest
from pathlib import Path

from id_ai_policy.catalog import (
    calculate_countdown,
    filter_regulations,
    get_regulation,
    load_catalog,
    pp33_2026_countdown,
)


class TestCatalog(unittest.TestCase):
    def test_load_catalog_contains_core_instruments(self) -> None:
        records = load_catalog()
        ids = {rec.id for rec in records}
        expected = {
            "rperpres-peta-jalan-ai-2026-2029",
            "rperpres-etika-ai-2026",
            "pp-33-2026",
            "uu-27-2022-pdp",
            "se-menkominfo-9-2023",
            "ruu-kks",
        }
        self.assertTrue(expected.issubset(ids))

    def test_load_catalog_fallback_when_path_missing(self) -> None:
        records = load_catalog(Path("nonexistent_data_file.json"))
        self.assertEqual(len(records), 6)

    def test_get_regulation_and_missing_key(self) -> None:
        pp33 = get_regulation("PP-33-2026")
        self.assertEqual(pp33.effective_date, "2027-01-16")
        with self.assertRaises(KeyError):
            get_regulation("tidak-ada")

    def test_filter_regulations(self) -> None:
        drafts = filter_regulations(status="draft")
        self.assertEqual(len(drafts), 2)
        dpia_regs = filter_regulations(tag="dpia")
        self.assertEqual([r.id for r in dpia_regs], ["pp-33-2026"])
        siber_regs = filter_regulations(query="CSIRT")
        self.assertEqual([r.id for r in siber_regs], ["ruu-kks"])

    def test_pp33_countdown_phases(self) -> None:
        upcoming = pp33_2026_countdown(as_of="2026-12-19")
        self.assertEqual(upcoming.days_remaining, 28)
        self.assertEqual(upcoming.phase, "upcoming")

        today = pp33_2026_countdown(as_of="2027-01-16")
        self.assertEqual(today.days_remaining, 0)
        self.assertEqual(today.phase, "effective_today")

        in_force = pp33_2026_countdown(as_of="2027-02-01")
        self.assertEqual(in_force.days_remaining, -16)
        self.assertEqual(in_force.phase, "in_force")

    def test_countdown_without_effective_date(self) -> None:
        draft = get_regulation("rperpres-etika-ai-2026")
        result = calculate_countdown(draft, as_of="2026-12-19")
        self.assertIsNone(result.days_remaining)
        self.assertEqual(result.phase, "no_effective_date")


if __name__ == "__main__":
    unittest.main()
