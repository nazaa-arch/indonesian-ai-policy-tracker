import unittest
from pathlib import Path

from id_ai_policy.feed_parser import parse_feed, parse_feed_file, parse_jdih_html, parse_rss_or_atom


REPO_ROOT = Path(__file__).resolve().parent.parent


class TestFeedParser(unittest.TestCase):
    def test_parse_sample_rss_file(self) -> None:
        notices = parse_feed_file(REPO_ROOT / "examples" / "sample_feed.xml")
        self.assertEqual(len(notices), 3)
        self.assertIn("rperpres-peta-jalan-ai-2026-2029", notices[0].related_regulation_ids)
        self.assertIn("rperpres-etika-ai-2026", notices[1].related_regulation_ids)
        self.assertIn("pp-33-2026", notices[2].related_regulation_ids)
        self.assertGreater(notices[2].relevance_score, 0)

    def test_parse_atom_feed_with_namespace(self) -> None:
        atom_xml = """<?xml version="1.0" encoding="utf-8"?>
        <feed xmlns="http://www.w3.org/2005/Atom">
          <title>JDIH Atom Stream</title>
          <entry>
            <title>Pembaruan RUU KKS dan Pelaporan CSIRT</title>
            <link href="https://www.dpr.go.id/ruu-kks" />
            <updated>2026-11-01</updated>
            <summary>Kewajiban audit keamanan siber infrastruktur informasi vital dan CSIRT.</summary>
          </entry>
        </feed>
        """
        notices = parse_rss_or_atom(atom_xml)
        self.assertEqual(len(notices), 1)
        self.assertEqual(notices[0].link, "https://www.dpr.go.id/ruu-kks")
        self.assertIn("ruu-kks", notices[0].related_regulation_ids)

    def test_parse_jdih_html_offline(self) -> None:
        html_doc = """
        <section class="jdih-list">
          <article class="regulation-card">
            <time datetime="2026-10-05">2026-10-05</time>
            <a href="/dokumen/pp-33-2026">PP No. 33 Tahun 2026 tentang Pelaksanaan UU PDP</a>
            <p>Mengatur DPIA, DPO, transfer lintas batas, dan pelaporan 3x24 jam.</p>
          </article>
          <article class="regulation-card">
            <span class="tanggal">2026-09-12</span>
            <a href="/dokumen/rperpres-etika-ai">Rancangan Perpres Etika Kecerdasan Artifisial</a>
            <p>Kewajiban watermark konten sintetis dan human-in-the-loop.</p>
          </article>
        </section>
        """
        notices = parse_jdih_html(html_doc)
        self.assertEqual(len(notices), 2)
        self.assertEqual(notices[0].published, "2026-10-05")
        self.assertEqual(notices[0].link, "/dokumen/pp-33-2026")
        self.assertIn("pp-33-2026", notices[0].related_regulation_ids)
        self.assertIn("rperpres-etika-ai-2026", notices[1].related_regulation_ids)

    def test_parse_feed_autodetect_html(self) -> None:
        html_snippet = "<ul><li><a href='/se-9-2023'>SE Menkominfo No. 9 Tahun 2023</a> - Etika AI</li></ul>"
        notices = parse_feed(html_snippet, fmt="auto")
        self.assertEqual(len(notices), 1)
        self.assertIn("se-menkominfo-9-2023", notices[0].related_regulation_ids)


if __name__ == "__main__":
    unittest.main()
