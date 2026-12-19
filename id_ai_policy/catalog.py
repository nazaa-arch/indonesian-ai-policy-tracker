"""Structured registry of Indonesian AI, PDP, and Cybersecurity regulations (2026-2029)."""

from __future__ import annotations

import json
from dataclasses import asdict, dataclass
from datetime import date
from pathlib import Path
from typing import Any


DEFAULT_DATA_PATH = Path(__file__).resolve().parent.parent / "data" / "regulations.json"

_EMBEDDED_REGULATIONS: list[dict[str, Any]] = [
    {
        "id": "rperpres-peta-jalan-ai-2026-2029",
        "title": "Rancangan Perpres Peta Jalan Kecerdasan Artifisial Nasional (2026-2029)",
        "short_name": "RPerpres Peta Jalan AI",
        "authority": "Kemkomdigi / Sekretariat Negara",
        "category": "AI Strategy & Governance",
        "status": "draft",
        "published_date": "2026-08-18",
        "effective_date": None,
        "horizon": "2026-2029",
        "summary": (
            "Kerangka strategis nasional pengembangan talenta, infrastruktur komputasi berdaulat, "
            "ekosistem riset, dan adopsi AI lintas sektor prioritas periode 2026-2029."
        ),
        "key_obligations": [
            "Inventarisasi dan registrasi sistem AI berdampak tinggi pada sektor strategis",
            "Kepatuhan standar tata kelola data latih dan transparansi model",
            "Pelaporan insiden kegagalan sistem AI di sektor layanan publik dan infrastruktur vital",
        ],
        "developer_impact_tags": [
            "model-registry",
            "high-risk-ai",
            "compute-governance",
            "public-sector",
        ],
        "source_url": "https://jdih.komdigi.go.id",
    },
    {
        "id": "rperpres-etika-ai-2026",
        "title": "Rancangan Perpres Pedoman dan Tata Kelola Etika Kecerdasan Artifisial",
        "short_name": "RPerpres Etika AI",
        "authority": "Kemkomdigi",
        "category": "AI Ethics & Safety",
        "status": "draft",
        "published_date": "2026-09-04",
        "effective_date": None,
        "horizon": "2026-2029",
        "summary": (
            "Pengaturan mengikat mengenai klasifikasi tingkat risiko AI, transparansi konten sintetis, "
            "mitigasi bias algoritmik, pengawasan manusia (human-in-the-loop), dan akuntabilitas penyelenggara sistem AI."
        ),
        "key_obligations": [
            "Pelabelan dan watermarking konten sintetis (teks, audio, gambar, video)",
            "Penilaian dampak algoritmik dan audit bias sebelum rilis produksi untuk AI berisiko tinggi",
            "Mekanisme human-in-the-loop serta hak penjelasan atas keputusan otomatis",
        ],
        "developer_impact_tags": [
            "synthetic-media",
            "bias-audit",
            "human-in-the-loop",
            "explainability",
        ],
        "source_url": "https://jdih.komdigi.go.id",
    },
    {
        "id": "pp-33-2026",
        "title": "Peraturan Pemerintah Nomor 33 Tahun 2026 tentang Peraturan Pelaksanaan UU Pelindungan Data Pribadi",
        "short_name": "PP No. 33/2026",
        "authority": "Pemerintah RI / Kemkomdigi",
        "category": "Data Protection",
        "status": "enacted_pending_effective",
        "published_date": "2026-01-16",
        "effective_date": "2027-01-16",
        "horizon": "2026-2027",
        "summary": (
            "Aturan pelaksana teknis UU PDP yang merinci kewajiban pengendali dan prosesor data pribadi, "
            "DPIA, penunjukan DPO, notifikasi pelanggaran data 3x24 jam, transfer data lintas batas, "
            "dan tata cara sanksi administratif."
        ),
        "key_obligations": [
            "Notifikasi insiden kebocoran data pribadi paling lambat 3x24 jam",
            "Pelaksanaan Data Protection Impact Assessment (DPIA) untuk pemrosesan berisiko tinggi termasuk AI/profiling",
            "Penunjukan Pejabat Pelindungan Data Pribadi (DPO) bagi pemroses data skala besar",
            "Verifikasi mekanisme transfer data lintas batas (cross-border data transfer)",
        ],
        "developer_impact_tags": [
            "dpia",
            "dpo",
            "breach-72h",
            "cross-border-transfer",
            "profiling",
        ],
        "source_url": "https://jdih.setneg.go.id",
    },
    {
        "id": "uu-27-2022-pdp",
        "title": "Undang-Undang Nomor 27 Tahun 2022 tentang Pelindungan Data Pribadi",
        "short_name": "UU PDP (UU 27/2022)",
        "authority": "DPR RI & Pemerintah RI",
        "category": "Data Protection",
        "status": "in_force",
        "published_date": "2022-10-17",
        "effective_date": "2024-10-17",
        "horizon": "2024-2029",
        "summary": (
            "Payung hukum utama pelindungan data pribadi di Indonesia yang mengatur dasar pemrosesan yang sah, "
            "hak subjek data (termasuk hak menolak keputusan otomatis), serta sanksi denda administratif hingga 2% pendapatan tahunan."
        ),
        "key_obligations": [
            "Persetujuan eksplisit (explicit consent) atau dasar pemrosesan sah sebelum pengumpulan data latih/inferensi",
            "Pemenuhan hak subjek data untuk akses, koreksi, penghapusan, dan penolakan automated profiling",
            "Kewajiban pengamanan teknis dan organisasi terhadap data pribadi spesifik (biometrik, kesehatan, keuangan)",
        ],
        "developer_impact_tags": [
            "explicit-consent",
            "automated-decision",
            "biometrics",
            "data-subject-rights",
        ],
        "source_url": "https://jdih.komdigi.go.id",
    },
    {
        "id": "se-menkominfo-9-2023",
        "title": "Surat Edaran Menteri Komunikasi dan Informatika Nomor 9 Tahun 2023 tentang Etika Kecerdasan Artifisial",
        "short_name": "SE Menkominfo 9/2023",
        "authority": "Kementerian Komunikasi dan Informatika (kini Kemkomdigi)",
        "category": "AI Ethics & Soft Law",
        "status": "in_force",
        "published_date": "2023-12-19",
        "effective_date": "2023-12-19",
        "horizon": "2023-2026",
        "summary": (
            "Pedoman etik non-mengikat bagi penyelenggara sistem elektronik berbasis AI yang menekankan nilai inklusivitas, "
            "kemanusiaan, keamanan, aksesibilitas, transparansi, kredibilitas, dan akuntabilitas."
        ),
        "key_obligations": [
            "Penerapan prinsip transparansi dan pengungkapan interaksi dengan AI",
            "Pencegahan diskriminasi dan perlindungan privasi dalam siklus pengembangan AI",
            "Kesiapan audit internal dan mekanisme pengawasan manusia",
        ],
        "developer_impact_tags": [
            "ethics-baseline",
            "transparency",
            "human-oversight",
        ],
        "source_url": "https://jdih.komdigi.go.id",
    },
    {
        "id": "ruu-kks",
        "title": "Rancangan Undang-Undang Keamanan dan Ketahanan Siber",
        "short_name": "RUU KKS",
        "authority": "BSSN / Pemerintah RI / DPR RI",
        "category": "Cybersecurity & Critical Infrastructure",
        "status": "bill",
        "published_date": "2025-11-10",
        "effective_date": None,
        "horizon": "2026-2029",
        "summary": (
            "Rancangan legislasi keamanan siber nasional yang mengatur standar ketahanan infrastruktur informasi vital, "
            "kewajiban audit keamanan sistem AI/cloud, serta koordinasi respons insiden dengan CSIRT nasional."
        ),
        "key_obligations": [
            "Penerapan standar manajemen keamanan siber pada infrastruktur informasi vital dan penyedia cloud/AI",
            "Pelaporan insiden siber kritis dan kerentanan model/API kepada otoritas CSIRT",
            "Kepatuhan uji penetrasi dan sertifikasi komponen keamanan sistem elektronik",
        ],
        "developer_impact_tags": [
            "cyber-resilience",
            "incident-reporting",
            "api-security",
            "vital-infrastructure",
        ],
        "source_url": "https://www.dpr.go.id",
    },
]


@dataclass(frozen=True)
class RegulationRecord:
    """Represents a single Indonesian AI/PDP/Cybersecurity regulatory instrument."""

    id: str
    title: str
    short_name: str
    authority: str
    category: str
    status: str
    published_date: str | None
    effective_date: str | None
    horizon: str
    summary: str
    key_obligations: list[str]
    developer_impact_tags: list[str]
    source_url: str

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)


@dataclass(frozen=True)
class CountdownResult:
    """Countdown status toward a regulation's effective date."""

    regulation_id: str
    short_name: str
    effective_date: str | None
    as_of: str
    days_remaining: int | None
    phase: str

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)


def _parse_iso_date(value: date | str | None) -> date:
    if value is None:
        return date.today()
    if isinstance(value, date):
        return value
    return date.fromisoformat(value)


def _record_from_dict(item: dict[str, Any]) -> RegulationRecord:
    return RegulationRecord(
        id=str(item["id"]),
        title=str(item["title"]),
        short_name=str(item["short_name"]),
        authority=str(item["authority"]),
        category=str(item["category"]),
        status=str(item["status"]),
        published_date=item.get("published_date"),
        effective_date=item.get("effective_date"),
        horizon=str(item.get("horizon", "")),
        summary=str(item.get("summary", "")),
        key_obligations=list(item.get("key_obligations", [])),
        developer_impact_tags=list(item.get("developer_impact_tags", [])),
        source_url=str(item.get("source_url", "")),
    )


def load_catalog(data_path: Path | str | None = None) -> list[RegulationRecord]:
    """Load the regulation registry from JSON, falling back to the embedded catalog."""
    target = Path(data_path) if data_path is not None else DEFAULT_DATA_PATH
    if target.exists():
        raw = json.loads(target.read_text(encoding="utf-8"))
    else:
        raw = _EMBEDDED_REGULATIONS
    return [_record_from_dict(entry) for entry in raw]


def get_regulation(
    reg_id: str,
    records: list[RegulationRecord] | None = None,
) -> RegulationRecord:
    """Retrieve a regulation by exact ID (case-insensitive)."""
    catalog = records if records is not None else load_catalog()
    needle = reg_id.strip().lower()
    for record in catalog:
        if record.id.lower() == needle:
            return record
    raise KeyError(f"Regulation not found: {reg_id}")


def filter_regulations(
    records: list[RegulationRecord] | None = None,
    *,
    status: str | None = None,
    category: str | None = None,
    tag: str | None = None,
    query: str | None = None,
) -> list[RegulationRecord]:
    """Filter regulations by status, category, developer impact tag, or free-text query."""
    catalog = records if records is not None else load_catalog()
    results: list[RegulationRecord] = []
    q = query.strip().lower() if query else None
    t = tag.strip().lower() if tag else None
    st = status.strip().lower() if status else None
    cat = category.strip().lower() if category else None

    for record in catalog:
        if st and record.status.lower() != st:
            continue
        if cat and cat not in record.category.lower():
            continue
        if t and not any(t == item.lower() for item in record.developer_impact_tags):
            continue
        if q:
            haystack = " ".join(
                [
                    record.id,
                    record.title,
                    record.short_name,
                    record.authority,
                    record.category,
                    record.summary,
                    " ".join(record.key_obligations),
                    " ".join(record.developer_impact_tags),
                ]
            ).lower()
            if q not in haystack:
                continue
        results.append(record)
    return results


def calculate_countdown(
    regulation: RegulationRecord,
    as_of: date | str | None = None,
) -> CountdownResult:
    """Compute days remaining until a regulation's effective date."""
    ref_date = _parse_iso_date(as_of)
    if not regulation.effective_date:
        return CountdownResult(
            regulation_id=regulation.id,
            short_name=regulation.short_name,
            effective_date=None,
            as_of=ref_date.isoformat(),
            days_remaining=None,
            phase="no_effective_date",
        )

    eff_date = date.fromisoformat(regulation.effective_date)
    delta_days = (eff_date - ref_date).days
    if delta_days > 0:
        phase = "upcoming"
    elif delta_days == 0:
        phase = "effective_today"
    else:
        phase = "in_force"

    return CountdownResult(
        regulation_id=regulation.id,
        short_name=regulation.short_name,
        effective_date=eff_date.isoformat(),
        as_of=ref_date.isoformat(),
        days_remaining=delta_days,
        phase=phase,
    )


def pp33_2026_countdown(
    as_of: date | str | None = None,
    records: list[RegulationRecord] | None = None,
) -> CountdownResult:
    """Shortcut countdown helper for PP No. 33 Tahun 2026 (effective 16 January 2027)."""
    record = get_regulation("pp-33-2026", records=records)
    return calculate_countdown(record, as_of=as_of)
