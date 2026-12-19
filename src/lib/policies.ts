export type RegulationStatus =
  | "draft"
  | "enacted_pending_effective"
  | "in_force"
  | "bill";

export interface RegulationItem {
  id: string;
  title: string;
  shortName: string;
  authority: string;
  category: string;
  status: RegulationStatus;
  publishedDate: string | null;
  effectiveDate: string | null;
  horizon: string;
  summary: string;
  keyObligations: string[];
  developerImpactTags: string[];
  sourceUrl: string;
}

export interface DraftClauseChange {
  clauseId: string;
  changeType: "added" | "removed" | "modified" | "unchanged";
  oldSummary: string;
  newSummary: string;
  addedSignals: string[];
}

export interface UseCaseOption {
  value: string;
  label: string;
}

export interface StackFlags {
  useCase: string;
  processesPersonalData: boolean;
  automatedDecision: boolean;
  crossBorderTransfer: boolean;
  processesMinorData: boolean;
  syntheticMedia: boolean;
  highVolumeProcessing: boolean;
  publicSector: boolean;
}

export interface EngineeringControl {
  controlId: string;
  title: string;
  regulationId: string;
  priority: "critical" | "high" | "medium";
  deadlineNote: string;
  engineeringAction: string;
}

export const REGULATIONS: RegulationItem[] = [
  {
    id: "rperpres-peta-jalan-ai-2026-2029",
    title: "Rancangan Perpres Peta Jalan Kecerdasan Artifisial Nasional (2026-2029)",
    shortName: "RPerpres Peta Jalan AI",
    authority: "Kemkomdigi / Sekretariat Negara",
    category: "AI Strategy & Governance",
    status: "draft",
    publishedDate: "2026-08-18",
    effectiveDate: null,
    horizon: "2026-2029",
    summary:
      "Kerangka strategis nasional pengembangan talenta, infrastruktur komputasi berdaulat, ekosistem riset, dan adopsi AI lintas sektor prioritas periode 2026-2029.",
    keyObligations: [
      "Inventarisasi dan registrasi sistem AI berdampak tinggi pada sektor strategis",
      "Kepatuhan standar tata kelola data latih dan transparansi model",
      "Pelaporan insiden kegagalan sistem AI di sektor layanan publik dan infrastruktur vital",
    ],
    developerImpactTags: [
      "model-registry",
      "high-risk-ai",
      "compute-governance",
      "public-sector",
    ],
    sourceUrl: "https://jdih.komdigi.go.id",
  },
  {
    id: "rperpres-etika-ai-2026",
    title: "Rancangan Perpres Pedoman dan Tata Kelola Etika Kecerdasan Artifisial",
    shortName: "RPerpres Etika AI",
    authority: "Kemkomdigi",
    category: "AI Ethics & Safety",
    status: "draft",
    publishedDate: "2026-09-04",
    effectiveDate: null,
    horizon: "2026-2029",
    summary:
      "Pengaturan mengikat mengenai klasifikasi tingkat risiko AI, transparansi konten sintetis, mitigasi bias algoritmik, pengawasan manusia (human-in-the-loop), dan akuntabilitas penyelenggara sistem AI.",
    keyObligations: [
      "Pelabelan dan watermarking konten sintetis (teks, audio, gambar, video)",
      "Penilaian dampak algoritmik dan audit bias sebelum rilis produksi untuk AI berisiko tinggi",
      "Mekanisme human-in-the-loop serta hak penjelasan atas keputusan otomatis",
    ],
    developerImpactTags: [
      "synthetic-media",
      "bias-audit",
      "human-in-the-loop",
      "explainability",
    ],
    sourceUrl: "https://jdih.komdigi.go.id",
  },
  {
    id: "pp-33-2026",
    title: "Peraturan Pemerintah Nomor 33 Tahun 2026 tentang Peraturan Pelaksanaan UU Pelindungan Data Pribadi",
    shortName: "PP No. 33/2026",
    authority: "Pemerintah RI / Kemkomdigi",
    category: "Data Protection",
    status: "enacted_pending_effective",
    publishedDate: "2026-01-16",
    effectiveDate: "2027-01-16",
    horizon: "2026-2027",
    summary:
      "Aturan pelaksana teknis UU PDP yang merinci kewajiban pengendali dan prosesor data pribadi, DPIA, penunjukan DPO, notifikasi pelanggaran data 3x24 jam, transfer data lintas batas, dan tata cara sanksi administratif.",
    keyObligations: [
      "Notifikasi insiden kebocoran data pribadi paling lambat 3x24 jam",
      "Pelaksanaan Data Protection Impact Assessment (DPIA) untuk pemrosesan berisiko tinggi termasuk AI/profiling",
      "Penunjukan Pejabat Pelindungan Data Pribadi (DPO) bagi pemroses data skala besar",
      "Verifikasi mekanisme transfer data lintas batas (cross-border data transfer)",
    ],
    developerImpactTags: [
      "dpia",
      "dpo",
      "breach-72h",
      "cross-border-transfer",
      "profiling",
    ],
    sourceUrl: "https://jdih.setneg.go.id",
  },
  {
    id: "uu-27-2022-pdp",
    title: "Undang-Undang Nomor 27 Tahun 2022 tentang Pelindungan Data Pribadi",
    shortName: "UU PDP (UU 27/2022)",
    authority: "DPR RI & Pemerintah RI",
    category: "Data Protection",
    status: "in_force",
    publishedDate: "2022-10-17",
    effectiveDate: "2024-10-17",
    horizon: "2024-2029",
    summary:
      "Payung hukum utama pelindungan data pribadi di Indonesia yang mengatur dasar pemrosesan yang sah, hak subjek data (termasuk hak menolak keputusan otomatis), serta sanksi denda administratif hingga 2% pendapatan tahunan.",
    keyObligations: [
      "Persetujuan eksplisit (explicit consent) atau dasar pemrosesan sah sebelum pengumpulan data latih/inferensi",
      "Pemenuhan hak subjek data untuk akses, koreksi, penghapusan, dan penolakan automated profiling",
      "Kewajiban pengamanan teknis dan organisasi terhadap data pribadi spesifik (biometrik, kesehatan, keuangan)",
    ],
    developerImpactTags: [
      "explicit-consent",
      "automated-decision",
      "biometrics",
      "data-subject-rights",
    ],
    sourceUrl: "https://jdih.komdigi.go.id",
  },
  {
    id: "se-menkominfo-9-2023",
    title: "Surat Edaran Menteri Komunikasi dan Informatika Nomor 9 Tahun 2023 tentang Etika Kecerdasan Artifisial",
    shortName: "SE Menkominfo 9/2023",
    authority: "Kementerian Komunikasi dan Informatika (kini Kemkomdigi)",
    category: "AI Ethics & Soft Law",
    status: "in_force",
    publishedDate: "2023-12-19",
    effectiveDate: "2023-12-19",
    horizon: "2023-2026",
    summary:
      "Pedoman etik non-mengikat bagi penyelenggara sistem elektronik berbasis AI yang menjadi rujukan awal sebelum RPerpres Etika AI disahkan.",
    keyObligations: [
      "Penerapan prinsip transparansi dan pengungkapan interaksi dengan AI",
      "Pencegahan diskriminasi dan perlindungan privasi dalam siklus pengembangan AI",
      "Kesiapan audit internal dan mekanisme pengawasan manusia",
    ],
    developerImpactTags: ["ethics-baseline", "transparency", "human-oversight"],
    sourceUrl: "https://jdih.komdigi.go.id",
  },
  {
    id: "ruu-kks",
    title: "Rancangan Undang-Undang Keamanan dan Ketahanan Siber",
    shortName: "RUU KKS",
    authority: "BSSN / Pemerintah RI / DPR RI",
    category: "Cybersecurity & Critical Infrastructure",
    status: "bill",
    publishedDate: "2025-11-10",
    effectiveDate: null,
    horizon: "2026-2029",
    summary:
      "Rancangan legislasi keamanan siber nasional yang mengatur standar ketahanan infrastruktur informasi vital, kewajiban audit keamanan sistem AI/cloud, serta koordinasi respons insiden dengan CSIRT nasional.",
    keyObligations: [
      "Penerapan standar manajemen keamanan siber pada infrastruktur informasi vital dan penyedia cloud/AI",
      "Pelaporan insiden siber kritis dan kerentanan model/API kepada otoritas CSIRT",
      "Kepatuhan uji penetrasi dan sertifikasi komponen keamanan sistem elektronik",
    ],
    developerImpactTags: [
      "cyber-resilience",
      "incident-reporting",
      "api-security",
      "vital-infrastructure",
    ],
    sourceUrl: "https://www.dpr.go.id",
  },
];

export const DRAFT_CHANGES: DraftClauseChange[] = [
  {
    clauseId: "Pasal 1",
    changeType: "modified",
    oldSummary: "Penyelenggara dapat menerapkan prinsip transparansi dalam pengembangan model.",
    newSummary: "Penyelenggara wajib menerapkan transparansi, pelabelan konten sintetis, dan watermarking.",
    addedSignals: ["wajib", "watermarking", "konten sintetis"],
  },
  {
    clauseId: "Pasal 2",
    changeType: "modified",
    oldSummary: "Penggunaan data pribadi dalam pelatihan memperhatikan ketentuan peraturan.",
    newSummary: "Data pribadi & biometrik wajib persetujuan eksplisit dan DPIA untuk risiko tinggi.",
    addedSignals: ["wajib", "biometrik", "persetujuan eksplisit", "dpia"],
  },
  {
    clauseId: "Pasal 3",
    changeType: "modified",
    oldSummary: "Disarankan menyediakan mekanisme pengawasan manusia pada sektor strategis.",
    newSummary: "Wajib human-in-the-loop dan dilarang keputusan otomatis penuh tanpa hak penjelasan.",
    addedSignals: ["wajib", "dilarang", "human-in-the-loop", "keputusan otomatis"],
  },
  {
    clauseId: "Pasal 4",
    changeType: "added",
    oldSummary: "(Belum ada pada draf v1)",
    newSummary: "Sanksi administratif (teguran, penghentian, denda) dan laporan insiden maks. 3x24 jam.",
    addedSignals: ["sanksi administratif", "denda administratif", "3x24 jam"],
  },
];

export const USE_CASE_OPTIONS: UseCaseOption[] = [
  { value: "llm_chatbot", label: "Conversational LLM / Customer Support Agent" },
  { value: "rag_enterprise", label: "Enterprise RAG / Knowledge Search" },
  { value: "biometric_kyc", label: "Biometric e-KYC / Face or Voice Verification" },
  { value: "credit_scoring", label: "Automated Credit / Risk Scoring & Profiling" },
  { value: "healthcare_triage", label: "Clinical Triage / Health AI Assistant" },
  { value: "content_moderation", label: "Synthetic Media / Automated Moderation" },
  { value: "public_sector", label: "GovTech / Public Service AI System" },
  { value: "general_saas", label: "General SaaS with AI Features" },
];

export function calculateDaysRemaining(effectiveDate: string | null, referenceDate?: Date): number | null {
  if (!effectiveDate) return null;
  const target = new Date(`${effectiveDate}T00:00:00Z`);
  const base = referenceDate ?? new Date();
  const baseUtc = Date.UTC(base.getUTCFullYear(), base.getUTCMonth(), base.getUTCDate());
  return Math.round((target.getTime() - baseUtc) / (1000 * 60 * 60 * 24));
}

export function assessDeveloperStack(flags: StackFlags): {
  overallRisk: "high" | "medium" | "low";
  controls: EngineeringControl[];
  pp33Days: number | null;
} {
  const pp33Days = calculateDaysRemaining("2027-01-16");
  const pp33Note =
    pp33Days !== null && pp33Days >= 0
      ? `Efektif 16 Jan 2027 (${pp33Days} hari lagi)`
      : "Sudah berlaku efektif (sejak 16 Jan 2027)";

  const controls: EngineeringControl[] = [];
  const highRiskUseCase = [
    "biometric_kyc",
    "credit_scoring",
    "healthcare_triage",
    "public_sector",
  ].includes(flags.useCase);

  if (flags.processesPersonalData) {
    controls.push({
      controlId: "PDP-CONSENT-01",
      title: "Explicit Consent & Purpose Limitation Ledger",
      regulationId: "uu-27-2022-pdp",
      priority: "critical",
      deadlineNote: "Berlaku sekarang (UU PDP efektif 17 Okt 2024)",
      engineeringAction:
        "Catat timestamp persetujuan eksplisit dan sediakan endpoint penghapusan data latih/vector index.",
    });
    controls.push({
      controlId: "PP33-BREACH-72H",
      title: "3x24 Hour Breach Telemetry & Notification Workflow",
      regulationId: "pp-33-2026",
      priority: "high",
      deadlineNote: pp33Note,
      engineeringAction:
        "Siapkan log audit akses model, deteksi kebocoran PII, serta alur notifikasi insiden maks. 3x24 jam.",
    });
  }

  if (highRiskUseCase || flags.automatedDecision || flags.highVolumeProcessing) {
    controls.push({
      controlId: "PP33-DPIA-01",
      title: "Data Protection Impact Assessment (DPIA) & Risk Register",
      regulationId: "pp-33-2026",
      priority: "critical",
      deadlineNote: pp33Note,
      engineeringAction:
        "Dokumentasikan alur pemrosesan data AI, minimalisasi PII sebelum inferensi, dan evaluasi risiko re-identifikasi.",
    });
  }

  if (flags.highVolumeProcessing || ["biometric_kyc", "credit_scoring", "healthcare_triage"].includes(flags.useCase)) {
    controls.push({
      controlId: "PP33-DPO-01",
      title: "Designated Data Protection Officer (DPO)",
      regulationId: "pp-33-2026",
      priority: "high",
      deadlineNote: pp33Note,
      engineeringAction:
        "Tetapkan DPO dan integrasikan kanal eskalasi permintaan subjek data (DSAR) di portal admin.",
    });
  }

  if (flags.crossBorderTransfer || ["llm_chatbot", "rag_enterprise"].includes(flags.useCase)) {
    controls.push({
      controlId: "PP33-XBORDER-01",
      title: "Cross-Border LLM API & Cloud Transfer Safeguards",
      regulationId: "pp-33-2026",
      priority: "high",
      deadlineNote: pp33Note,
      engineeringAction:
        "Aktifkan PII redaction gateway sebelum memanggil API LLM luar negeri atau gunakan region lokal.",
    });
  }

  if (flags.automatedDecision || ["credit_scoring", "biometric_kyc", "healthcare_triage"].includes(flags.useCase)) {
    controls.push({
      controlId: "ETHICS-HITL-01",
      title: "Human-in-the-Loop Override & Decision Explanation API",
      regulationId: "rperpres-etika-ai-2026",
      priority: "critical",
      deadlineNote: "RPerpres Etika AI (2026-2029) & Pasal 10 UU PDP",
      engineeringAction:
        "Tambahkan confidence threshold untuk review manusia, alasan keputusan, dan alur banding.",
    });
  }

  if (flags.syntheticMedia || ["llm_chatbot", "content_moderation"].includes(flags.useCase)) {
    controls.push({
      controlId: "ETHICS-WATERMARK-01",
      title: "Synthetic Content Disclosure & Watermarking",
      regulationId: "rperpres-etika-ai-2026",
      priority: flags.syntheticMedia ? "high" : "medium",
      deadlineNote: "RPerpres Etika AI & SE Menkominfo 9/2023",
      engineeringAction:
        "Tampilkan label konten AI di UI dan sematkan metadata C2PA atau watermark kriptografis.",
    });
  }

  if (flags.processesMinorData) {
    controls.push({
      controlId: "PDP-CHILD-01",
      title: "Age Verification & Parental Consent Guardrail",
      regulationId: "uu-27-2022-pdp",
      priority: "critical",
      deadlineNote: "Berlaku sekarang (Pasal 25 UU PDP)",
      engineeringAction:
        "Terapkan verifikasi usia, persetujuan orang tua/wali, dan matikan profiling untuk pengguna anak.",
    });
  }

  if (flags.publicSector || flags.useCase === "public_sector" || flags.useCase === "biometric_kyc") {
    controls.push({
      controlId: "ROADMAP-REG-01",
      title: "High-Risk AI Model Card & National Registry Readiness",
      regulationId: "rperpres-peta-jalan-ai-2026-2029",
      priority: "high",
      deadlineNote: "Peta Jalan AI Nasional 2026-2029",
      engineeringAction:
        "Siapkan model card standar dan pencatatan versi model untuk sektor strategis.",
    });
  }

  const criticalCount = controls.filter((c) => c.priority === "critical").length;
  const overallRisk =
    criticalCount >= 2 || highRiskUseCase || flags.processesMinorData
      ? "high"
      : controls.length > 0
      ? "medium"
      : "low";

  return { overallRisk, controls, pp33Days };
}
