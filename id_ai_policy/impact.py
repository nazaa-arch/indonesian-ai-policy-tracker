"""Technical compliance impact mapper for Indonesian AI & PDP developer stacks."""

from __future__ import annotations

from dataclasses import asdict, dataclass
from datetime import date

from .catalog import pp33_2026_countdown


SUPPORTED_USE_CASES: dict[str, str] = {
    "llm_chatbot": "Conversational LLM / Customer Support Agent",
    "rag_enterprise": "Enterprise RAG / Internal Knowledge Search",
    "biometric_kyc": "Biometric e-KYC / Face or Voice Verification",
    "credit_scoring": "Automated Credit / Risk Scoring & Profiling",
    "healthcare_triage": "Clinical Triage / Health Data AI Assistant",
    "content_moderation": "Synthetic Media / Automated Content Moderation",
    "public_sector": "GovTech / Public Service AI System",
    "general_saas": "General SaaS with AI Features",
}


@dataclass(frozen=True)
class DeveloperProfile:
    """Technical profile of a developer's AI system and data pipeline."""

    use_case: str = "general_saas"
    processes_personal_data: bool = True
    automated_decision: bool = False
    cross_border_transfer: bool = False
    processes_minor_data: bool = False
    synthetic_media: bool = False
    high_volume_processing: bool = False
    public_sector: bool = False

    def to_dict(self) -> dict[str, object]:
        return asdict(self)


@dataclass(frozen=True)
class ControlRequirement:
    """Actionable engineering compliance control mapped to Indonesian regulations."""

    control_id: str
    title: str
    regulation_id: str
    priority: str  # "critical" | "high" | "medium"
    deadline_note: str
    engineering_action: str

    def to_dict(self) -> dict[str, object]:
        return asdict(self)


@dataclass(frozen=True)
class ImpactAssessment:
    """Full compliance impact report for a developer stack."""

    use_case: str
    use_case_label: str
    overall_risk: str  # "high" | "medium" | "low"
    applicable_regulations: list[str]
    controls: list[ControlRequirement]
    pp33_days_remaining: int | None
    summary: str

    def to_dict(self) -> dict[str, object]:
        return {
            "use_case": self.use_case,
            "use_case_label": self.use_case_label,
            "overall_risk": self.overall_risk,
            "applicable_regulations": self.applicable_regulations,
            "controls": [c.to_dict() for c in self.controls],
            "pp33_days_remaining": self.pp33_days_remaining,
            "summary": self.summary,
        }


def assess_developer_impact(
    profile: DeveloperProfile,
    as_of: date | str | None = None,
) -> ImpactAssessment:
    """Map an AI product profile to concrete engineering controls and applicable Indonesian rules."""
    use_case = profile.use_case.strip().lower()
    if use_case not in SUPPORTED_USE_CASES:
        raise ValueError(
            f"Unsupported use_case '{profile.use_case}'. Choose from: {', '.join(SUPPORTED_USE_CASES)}"
        )

    countdown = pp33_2026_countdown(as_of=as_of)
    pp33_days = countdown.days_remaining
    pp33_note = (
        f"Efektif 2027-01-16 ({pp33_days} hari lagi per {countdown.as_of})"
        if pp33_days is not None and pp33_days >= 0
        else "Sudah berlaku efektif (sejak 2027-01-16)"
    )

    controls: list[ControlRequirement] = []
    applicable_regs: list[str] = []

    def add_reg(reg_id: str) -> None:
        if reg_id not in applicable_regs:
            applicable_regs.append(reg_id)

    def add_control(control: ControlRequirement) -> None:
        if all(existing.control_id != control.control_id for existing in controls):
            controls.append(control)
        add_reg(control.regulation_id)

    # Baseline ethics & personal data protection
    add_reg("se-menkominfo-9-2023")
    if profile.processes_personal_data:
        add_control(
            ControlRequirement(
                control_id="PDP-CONSENT-01",
                title="Explicit Consent & Purpose Limitation Ledger",
                regulation_id="uu-27-2022-pdp",
                priority="critical",
                deadline_note="Berlaku sekarang (UU PDP efektif sejak 2024-10-17)",
                engineering_action=(
                    "Catat versi kebijakan privasi, timestamp persetujuan eksplisit, dan sediakan "
                    "endpoint penarikan persetujuan serta penghapusan data latih/vector index."
                ),
            )
        )
        add_control(
            ControlRequirement(
                control_id="PP33-BREACH-72H",
                title="3x24 Hour Breach Telemetry & Notification Workflow",
                regulation_id="pp-33-2026",
                priority="high",
                deadline_note=pp33_note,
                engineering_action=(
                    "Siapkan deteksi kebocoran prompt/PII, log audit akses model, dan playbook "
                    "notifikasi insiden ke otoritas & subjek data maksimal 3x24 jam."
                ),
            )
        )

    is_high_risk_use_case = use_case in {
        "biometric_kyc",
        "credit_scoring",
        "healthcare_triage",
        "public_sector",
    }

    if is_high_risk_use_case or profile.automated_decision or profile.high_volume_processing:
        add_control(
            ControlRequirement(
                control_id="PP33-DPIA-01",
                title="Data Protection Impact Assessment (DPIA) & Risk Register",
                regulation_id="pp-33-2026",
                priority="critical",
                deadline_note=pp33_note,
                engineering_action=(
                    "Dokumentasikan alur data AI, minimalisasi PII sebelum inferensi, serta evaluasi "
                    "risiko kebocoran embedding atau re-identifikasi."
                ),
            )
        )

    if profile.high_volume_processing or use_case in {"biometric_kyc", "credit_scoring", "healthcare_triage"}:
        add_control(
            ControlRequirement(
                control_id="PP33-DPO-01",
                title="Designated Data Protection Officer (DPO) & Governance Contact",
                regulation_id="pp-33-2026",
                priority="high",
                deadline_note=pp33_note,
                engineering_action=(
                    "Tetapkan DPO internal/eksternal dan integrasikan alur eskalasi permintaan "
                    "subjek data (DSAR) ke portal admin."
                ),
            )
        )

    if profile.cross_border_transfer or use_case in {"llm_chatbot", "rag_enterprise"}:
        add_control(
            ControlRequirement(
                control_id="PP33-XBORDER-01",
                title="Cross-Border LLM API & Cloud Transfer Safeguards",
                regulation_id="pp-33-2026",
                priority="high",
                deadline_note=pp33_note,
                engineering_action=(
                    "Aktifkan PII redaction gateway sebelum memanggil API LLM luar negeri, atau "
                    "gunakan region/inference lokal beserta kontrak transfer data standar."
                ),
            )
        )

    if profile.automated_decision or use_case in {"credit_scoring", "biometric_kyc", "healthcare_triage"}:
        add_control(
            ControlRequirement(
                control_id="ETHICS-HITL-01",
                title="Human-in-the-Loop Override & Decision Explanation API",
                regulation_id="rperpres-etika-ai-2026",
                priority="critical",
                deadline_note="Rancangan Perpres Etika AI (2026-2029) & Pasal 10 UU PDP",
                engineering_action=(
                    "Tambahkan confidence threshold untuk eskalasi manual, alasan keputusan yang "
                    "mudah dipahami pengguna, dan jalur banding keputusan otomatis."
                ),
            )
        )
        add_control(
            ControlRequirement(
                control_id="ETHICS-BIAS-01",
                title="Algorithmic Bias & Fairness Regression Suite",
                regulation_id="rperpres-etika-ai-2026",
                priority="high",
                deadline_note="Rancangan Perpres Etika AI (2026-2029)",
                engineering_action=(
                    "Jalankan evaluasi disparitas performa model lintas kelompok demografis di CI/CD "
                    "sebelum deployment model baru."
                ),
            )
        )

    if profile.synthetic_media or use_case in {"llm_chatbot", "content_moderation"}:
        add_control(
            ControlRequirement(
                control_id="ETHICS-WATERMARK-01",
                title="Synthetic Content Disclosure & Watermarking",
                regulation_id="rperpres-etika-ai-2026",
                priority="high" if profile.synthetic_media else "medium",
                deadline_note="Rancangan Perpres Etika AI & SE Menkominfo 9/2023",
                engineering_action=(
                    "Berikan label 'Dihasilkan oleh AI' pada UI serta sematkan metadata C2PA atau "
                    "watermark kriptografis untuk audio/gambar/video sintetis."
                ),
            )
        )

    if profile.processes_minor_data:
        add_control(
            ControlRequirement(
                control_id="PDP-CHILD-01",
                title="Age Verification & Parental Consent Guardrail",
                regulation_id="uu-27-2022-pdp",
                priority="critical",
                deadline_note="Berlaku sekarang (Pasal 25 UU PDP)",
                engineering_action=(
                    "Terapkan verifikasi usia dan persetujuan orang tua/wali yang dapat diaudit "
                    "serta nonaktifkan profiling personalisasi bagi pengguna anak."
                ),
            )
        )

    if profile.public_sector or use_case == "public_sector" or use_case == "biometric_kyc":
        add_control(
            ControlRequirement(
                control_id="ROADMAP-REG-01",
                title="High-Risk AI Model Card & National Registry Readiness",
                regulation_id="rperpres-peta-jalan-ai-2026-2029",
                priority="high",
                deadline_note="Peta Jalan AI Nasional 2026-2029",
                engineering_action=(
                    "Siapkan model card standar (arsitektur, sumber data latih, batasan sistem) "
                    "dan jejak versi model untuk kebutuhan registrasi sektor prioritas."
                ),
            )
        )
        add_control(
            ControlRequirement(
                control_id="KKS-CSIRT-01",
                title="AI API Hardening & CSIRT Incident Reporting",
                regulation_id="ruu-kks",
                priority="medium",
                deadline_note="Kesiapan RUU Keamanan dan Ketahanan Siber",
                engineering_action=(
                    "Terapkan rate limiting, prompt-injection filtering, SBOM dependensi AI, dan "
                    "integrasi pelaporan kerentanan kritis."
                ),
            )
        )

    critical_count = sum(1 for c in controls if c.priority == "critical")
    if critical_count >= 2 or is_high_risk_use_case or profile.processes_minor_data:
        overall_risk = "high"
    elif controls:
        overall_risk = "medium"
    else:
        overall_risk = "low"

    label = SUPPORTED_USE_CASES[use_case]
    summary = (
        f"Profil '{label}' diklasifikasikan berisiko {overall_risk.upper()} dengan "
        f"{len(controls)} kontrol teknis prioritas lintas {len(applicable_regs)} instrumen regulasi."
    )

    return ImpactAssessment(
        use_case=use_case,
        use_case_label=label,
        overall_risk=overall_risk,
        applicable_regulations=applicable_regs,
        controls=controls,
        pp33_days_remaining=pp33_days,
        summary=summary,
    )
