# Indonesian AI Policy & Roadmap Tracker (2026–2029)

[![CI](https://github.com/nazaa-arch/indonesian-ai-policy-tracker/actions/workflows/ci.yml/badge.svg)](https://github.com/nazaa-arch/indonesian-ai-policy-tracker/actions/workflows/ci.yml) ![Update](https://img.shields.io/badge/label-update%20%7C%202026--12--19-2ea44f) ![License: MIT](https://img.shields.io/badge/license-MIT-blue.svg)

Toolkit Python **zero-dependency** (stdlib only) dan dasbor pemantau **Next.js App Router** untuk melacak draf regulasi kecerdasan artifisial (AI), pelindungan data pribadi (PDP), dan ketahanan siber di Indonesia periode **2026–2029**, lengkap dengan ringkasan dampak teknis bagi developer lokal.

## Tujuan Proyek

Ekosistem pengembangan AI di Indonesia menghadapi gelombang regulasi teknis baru dari **Kemkomdigi**, **Pemerintah RI**, dan **DPR RI**. Repositori ini membantu tim engineering, CTO, dan pengembang AI lokal untuk:

1. **Memantau status instrumen regulasi** lintas fase (*draft*, *enacted_pending_effective*, *in_force*, *bill*) beserta hitung mundur tanggal efektif **PP No. 33 Tahun 2026** (**16 Januari 2027**).
2. **Mengekstrak sinyal kewajiban & sanksi** (*wajib*, *dilarang*, *sanksi administratif*, *denda*, tenggat *3x24 jam*, *DPIA*, *DPO*, *watermark*, *human-in-the-loop*) dari naskah hukum berbahasa Indonesia.
3. **Membandingkan revisi draf per pasal** (`Pasal 1`, `Pasal 2`, dst.) untuk mendeteksi pergeseran dari pedoman sukarela menjadi kewajiban hukum yang mengikat.
4. **Mem-parsing pengumuman JDIH / RSS / Atom secara offline** dan memetakannya ke ID regulasi terkait.
5. **Memetakan profil arsitektur AI developer** (*LLM chatbot*, *RAG enterprise*, *biometric e-KYC*, *credit scoring*, *healthcare triage*, dll.) ke kontrol rekayasa konkret.

## Cakupan Regulasi AI & PDP Indonesia (2026–2029)

| ID | Instrumen Regulasi | Otoritas | Status | Tanggal Efektif |
| --- | --- | --- | --- | --- |
| `rperpres-peta-jalan-ai-2026-2029` | Rancangan Perpres Peta Jalan Kecerdasan Artifisial Nasional (2026–2029) | Kemkomdigi / Setneg | `draft` | Menunggu pengesahan |
| `rperpres-etika-ai-2026` | Rancangan Perpres Pedoman dan Tata Kelola Etika Kecerdasan Artifisial | Kemkomdigi | `draft` | Menunggu pengesahan |
| `pp-33-2026` | Peraturan Pemerintah Nomor 33 Tahun 2026 tentang Peraturan Pelaksanaan UU PDP | Pemerintah RI / Kemkomdigi | `enacted_pending_effective` | `2027-01-16` |
| `uu-27-2022-pdp` | Undang-Undang Nomor 27 Tahun 2022 tentang Pelindungan Data Pribadi | DPR RI & Pemerintah RI | `in_force` | `2024-10-17` |
| `se-menkominfo-9-2023` | SE Menkominfo Nomor 9 Tahun 2023 tentang Etika Kecerdasan Artifisial | Kominfo (kini Kemkomdigi) | `in_force` | `2023-12-19` |
| `ruu-kks` | Rancangan Undang-Undang Keamanan dan Ketahanan Siber | BSSN / Pemerintah RI / DPR RI | `bill` | Menunggu pengesahan |

## Arsitektur & Fitur

- **`id_ai_policy/catalog.py`**: Registri terstruktur berbasis [`data/regulations.json`](data/regulations.json) dengan filter status/tag/query dan helper hitung mundur tanggal efektif (`pp33_2026_countdown`).
- **`id_ai_policy/nlp_diff.py`**: Ekstraktor kata kunci regulasi Indonesia (`extract_regulatory_signals`) dan penganalisis diff revisi draf per pasal (`segment_clauses`, `compare_drafts`) berbasis `re` dan `difflib`.
- **`id_ai_policy/feed_parser.py`**: Parser feed RSS 2.0, Atom XML, dan HTML pengumuman JDIH/Kemkomdigi secara *offline-safe* (`xml.etree.ElementTree` & `html.parser.HTMLParser`) dengan klasifikasi topik otomatis.
- **`id_ai_policy/impact.py`**: Pemeta dampak teknis (`assess_developer_impact`) yang menerjemahkan *use case* dan flag arsitektur (transfer lintas batas, keputusan otomatis, data anak, konten sintetis) menjadi daftar kontrol teknis prioritas.
- **`id_ai_policy/cli.py`**: Antarmuka CLI (`id-ai-policy`) dengan dukungan output teks maupun `--json`.
- **Next.js App Router UI (`src/`)**: Dasbor interaktif dengan hitung mundur PP 33/2026, filter katalog regulasi, tabel diff revisi pasal, dan simulator dampak developer.

## Instalasi & Pengujian

### 1. Python Core (Zero Runtime Dependencies)

Membutuhkan **Python 3.10+**. Paket `id_ai_policy` tidak memerlukan dependensi `pip` eksternal sama sekali.

```bash
# Jalankan unit test
python -m unittest discover -s tests -v

# Opsional: install editable untuk mengaktifkan perintah `id-ai-policy`
pip install -e . --no-build-isolation
```

### 2. Contoh Penggunaan CLI

Anda dapat menjalankan via `python -m id_ai_policy` atau `id-ai-policy`:

```bash
# Lihat seluruh regulasi dengan status draf
python -m id_ai_policy list --status draft

# Hitung mundur menuju berlakunya PP No. 33 Tahun 2026 (16 Januari 2027)
python -m id_ai_policy countdown --reg-id pp-33-2026

# Ekstrak sinyal kewajiban, larangan, sanksi, dan tenggat dari naskah draf
python -m id_ai_policy extract --input examples/draft_v2.txt

# Bandingkan revisi draf v1 dan v2 per pasal
python -m id_ai_policy diff --old examples/draft_v1.txt --new examples/draft_v2.txt

# Parse feed JDIH/RSS lokal secara offline
python -m id_ai_policy parse-feed --input examples/sample_feed.xml

# Pemetaan dampak teknis untuk LLM chatbot dengan transfer lintas batas & konten sintetis
python -m id_ai_policy impact --use-case llm_chatbot --cross-border --synthetic-media
```

### 3. Next.js App Router Dashboard

```bash
npm install
npm run dev
```

Buka `http://localhost:3000` untuk mengakses dasbor pemantau regulasi, tabel diff revisi draf, dan pemeta dampak teknis developer.

## Lisensi

Proyek ini dirilis di bawah lisensi MIT. Lihat berkas [LICENSE](LICENSE).
