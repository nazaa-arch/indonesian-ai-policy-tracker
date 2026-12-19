import unittest
from pathlib import Path

from id_ai_policy.nlp_diff import compare_drafts, extract_regulatory_signals, segment_clauses


REPO_ROOT = Path(__file__).resolve().parent.parent


class TestNlpDiff(unittest.TestCase):
    def test_extract_regulatory_signals(self) -> None:
        text = (
            "Penyelenggara sistem AI wajib melakukan DPIA, dilarang memproses data biometrik tanpa "
            "persetujuan eksplisit, serta dikenai sanksi administratif dan denda apabila gagal "
            "melaporkan kebocoran data paling lambat 3x24 jam."
        )
        signals = extract_regulatory_signals(text)
        self.assertIn("wajib", signals.obligations)
        self.assertIn("dilarang", signals.prohibitions)
        self.assertIn("sanksi administratif", signals.sanctions)
        self.assertTrue(any("3x24 jam" in d for d in signals.deadlines))
        self.assertIn("dpia", signals.entities)
        self.assertEqual(signals.compliance_intensity, "high")
        self.assertEqual(len(signals.highlighted_sentences), 1)

    def test_segment_clauses_pasal_and_fallback(self) -> None:
        draft_v2 = (REPO_ROOT / "examples" / "draft_v2.txt").read_text(encoding="utf-8")
        clauses = segment_clauses(draft_v2)
        clause_ids = [cid for cid, _ in clauses]
        self.assertIn("Pasal 1", clause_ids)
        self.assertIn("Pasal 4", clause_ids)

        numbered = segment_clauses("1. Ketentuan umum.\n2. Kewajiban pelaporan.")
        self.assertEqual([cid for cid, _ in numbered], ["Butir 1.", "Butir 2."])

    def test_compare_drafts_v1_vs_v2(self) -> None:
        v1 = (REPO_ROOT / "examples" / "draft_v1.txt").read_text(encoding="utf-8")
        v2 = (REPO_ROOT / "examples" / "draft_v2.txt").read_text(encoding="utf-8")
        result = compare_drafts(v1, v2)

        self.assertEqual(result.added_count, 1)
        self.assertEqual(result.removed_count, 0)
        self.assertGreaterEqual(result.modified_count, 3)
        self.assertLess(result.overall_similarity, 1.0)

        pasal4 = next(c for c in result.clauses if c.clause_id == "Pasal 4")
        self.assertEqual(pasal4.change_type, "added")
        self.assertIn("sanksi administratif", pasal4.added_signals["sanctions"])

    def test_compare_identical_drafts(self) -> None:
        text = "Pasal 1\nKetentuan umum AI."
        result = compare_drafts(text, text)
        self.assertEqual(result.modified_count, 0)
        self.assertEqual(result.added_count, 0)
        self.assertEqual(result.overall_similarity, 1.0)


if __name__ == "__main__":
    unittest.main()
