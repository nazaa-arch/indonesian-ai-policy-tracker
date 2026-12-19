"use client";

import { useMemo, useState } from "react";
import {
  DRAFT_CHANGES,
  REGULATIONS,
  RegulationStatus,
  USE_CASE_OPTIONS,
  assessDeveloperStack,
  calculateDaysRemaining,
} from "@/lib/policies";

const STATUS_LABELS: Record<RegulationStatus, { label: string; className: string }> = {
  draft: { label: "Draf Perpres", className: "badge badge-draft" },
  enacted_pending_effective: {
    label: "Disahkan (Menunggu Efektif)",
    className: "badge badge-pending",
  },
  in_force: { label: "Berlaku Efektif", className: "badge badge-force" },
  bill: { label: "Rancangan UU", className: "badge badge-bill" },
};

export default function HomePage() {
  const [statusFilter, setStatusFilter] = useState<string>("all");
  const [searchQuery, setSearchQuery] = useState<string>("");

  const [useCase, setUseCase] = useState<string>("llm_chatbot");
  const [processesPersonalData, setProcessesPersonalData] = useState<boolean>(true);
  const [automatedDecision, setAutomatedDecision] = useState<boolean>(false);
  const [crossBorderTransfer, setCrossBorderTransfer] = useState<boolean>(true);
  const [processesMinorData, setProcessesMinorData] = useState<boolean>(false);
  const [syntheticMedia, setSyntheticMedia] = useState<boolean>(true);
  const [highVolumeProcessing, setHighVolumeProcessing] = useState<boolean>(false);
  const [publicSector, setPublicSector] = useState<boolean>(false);

  const pp33Days = useMemo(() => calculateDaysRemaining("2027-01-16"), []);

  const filteredRegulations = useMemo(() => {
    const q = searchQuery.trim().toLowerCase();
    return REGULATIONS.filter((reg) => {
      if (statusFilter !== "all" && reg.status !== statusFilter) {
        return false;
      }
      if (!q) return true;
      const haystack = [
        reg.title,
        reg.shortName,
        reg.authority,
        reg.summary,
        ...reg.developerImpactTags,
      ]
        .join(" ")
        .toLowerCase();
      return haystack.includes(q);
    });
  }, [statusFilter, searchQuery]);

  const impactReport = useMemo(
    () =>
      assessDeveloperStack({
        useCase,
        processesPersonalData,
        automatedDecision,
        crossBorderTransfer,
        processesMinorData,
        syntheticMedia,
        highVolumeProcessing,
        publicSector,
      }),
    [
      useCase,
      processesPersonalData,
      automatedDecision,
      crossBorderTransfer,
      processesMinorData,
      syntheticMedia,
      highVolumeProcessing,
      publicSector,
    ]
  );

  const draftCount = REGULATIONS.filter((r) => r.status === "draft").length;
  const inForceCount = REGULATIONS.filter((r) => r.status === "in_force").length;

  return (
    <>
      <header className="site-header">
        <div className="header-inner">
          <div>
            <p className="eyebrow">Kemkomdigi • UU PDP • PP 33/2026</p>
            <h1 id="page-title" tabIndex={-1}>
              Indonesian AI Policy &amp; Roadmap Tracker (2026–2029)
            </h1>
            <p className="subtitle">
              Pemantau draf Rancangan Perpres Peta Jalan AI Nasional &amp; Etika AI, kesiapan
              PP No. 33 Tahun 2026, serta pemetaan kontrol teknis bagi developer AI lokal.
            </p>
          </div>
          <nav className="nav-links" aria-label="Navigasi bagian dasbor">
            <a href="#regulasi">Katalog Regulasi</a>
            <a href="#diff-pasal">Diff Revisi Draf</a>
            <a href="#dampak-developer">Dampak Developer</a>
          </nav>
        </div>
      </header>

      <main id="main-content" className="container">
        <section aria-label="Ringkasan tenggat dan metrik">
          <div className="countdown-banner">
            <div>
              <strong>Hitung Mundur PP No. 33 Tahun 2026 (Pelaksanaan UU PDP)</strong>
              <p className="section-desc">
                Berlaku efektif <strong>16 Januari 2027</strong> — mencakup DPIA, DPO, notifikasi
                kebocoran data 3x24 jam, dan verifikasi transfer lintas batas.
              </p>
            </div>
            <div className="countdown-value" aria-live="polite">
              {pp33Days !== null && pp33Days >= 0
                ? `${pp33Days} hari lagi`
                : "Sudah berlaku efektif"}
            </div>
          </div>

          <div className="kpi-grid">
            <div className="kpi-card">
              <span className="kpi-label">Instrumen Terpantau</span>
              <span className="kpi-number">{REGULATIONS.length}</span>
            </div>
            <div className="kpi-card">
              <span className="kpi-label">Draf Perpres AI Kemkomdigi</span>
              <span className="kpi-number">{draftCount}</span>
            </div>
            <div className="kpi-card">
              <span className="kpi-label">Sudah Berlaku Penuh</span>
              <span className="kpi-number">{inForceCount}</span>
            </div>
            <div className="kpi-card">
              <span className="kpi-label">Horison Peta Jalan</span>
              <span className="kpi-number">2026–2029</span>
            </div>
          </div>
        </section>

        <section id="regulasi" className="section-block">
          <div className="section-header">
            <div>
              <h2>Katalog Regulasi AI, PDP &amp; Siber Indonesia</h2>
              <p className="section-desc">
                Saring instrumen regulasi berdasarkan status atau kata kunci teknis developer.
              </p>
            </div>
          </div>

          <div className="filter-bar">
            <div className="field-group">
              <label htmlFor="status-filter">Status Regulasi</label>
              <select
                id="status-filter"
                value={statusFilter}
                onChange={(e) => setStatusFilter(e.target.value)}
              >
                <option value="all">Semua Status</option>
                <option value="draft">Draf Perpres (Kemkomdigi)</option>
                <option value="enacted_pending_effective">Disahkan (Menunggu Efektif)</option>
                <option value="in_force">Berlaku Efektif</option>
                <option value="bill">Rancangan UU</option>
              </select>
            </div>
            <div className="field-group">
              <label htmlFor="search-filter">Cari Judul, Otoritas, atau Tag</label>
              <input
                id="search-filter"
                type="search"
                value={searchQuery}
                onChange={(e) => setSearchQuery(e.target.value)}
                placeholder="Contoh: dpia, watermark, kemkomdigi, csirt"
              />
            </div>
          </div>

          <div className="cards-grid">
            {filteredRegulations.map((reg) => {
              const badge = STATUS_LABELS[reg.status];
              return (
                <article key={reg.id} className="card">
                  <div className="card-top">
                    <h3>{reg.shortName}</h3>
                    <span className={badge.className}>{badge.label}</span>
                  </div>
                  <p className="meta-line">
                    {reg.authority} • Efektif: {reg.effectiveDate ?? "Menunggu pengesahan"}
                  </p>
                  <p>{reg.summary}</p>
                  <ul className="obligations-list">
                    {reg.keyObligations.map((item) => (
                      <li key={item}>{item}</li>
                    ))}
                  </ul>
                  <div className="tag-row">
                    {reg.developerImpactTags.map((tag) => (
                      <span key={tag} className="tag">
                        #{tag}
                      </span>
                    ))}
                  </div>
                </article>
              );
            })}
          </div>
        </section>

        <section id="diff-pasal" className="section-block">
          <div className="section-header">
            <div>
              <h2>Analisis Diff Revisi Draf (v1 ke v2)</h2>
              <p className="section-desc">
                Contoh pelacakan pergeseran frasa sukarela menjadi kewajiban hukum &amp; sanksi
                administratif pada RPerpres Etika AI.
              </p>
            </div>
          </div>

          <div className="diff-table-wrap">
            <table>
              <caption className="visually-hidden">
                Perbandingan perubahan pasal antara draf v1 dan draf v2
              </caption>
              <thead>
                <tr>
                  <th scope="col">Pasal</th>
                  <th scope="col">Status</th>
                  <th scope="col">Draf v1</th>
                  <th scope="col">Draf v2</th>
                  <th scope="col">Sinyal Baru</th>
                </tr>
              </thead>
              <tbody>
                {DRAFT_CHANGES.map((row) => (
                  <tr key={row.clauseId}>
                    <td>
                      <strong>{row.clauseId}</strong>
                    </td>
                    <td>{row.changeType}</td>
                    <td>{row.oldSummary}</td>
                    <td>{row.newSummary}</td>
                    <td>{row.addedSignals.join(", ")}</td>
                  </tr>
                ))}
              </tbody>
            </table>
          </div>
        </section>

        <section id="dampak-developer" className="section-block">
          <div className="section-header">
            <div>
              <h2>Pemeta Dampak Teknis Developer</h2>
              <p className="section-desc">
                Pilih arsitektur produk AI Anda untuk menghasilkan daftar kontrol rekayasa prioritas.
              </p>
            </div>
          </div>

          <div className="impact-layout">
            <form className="panel" onSubmit={(e) => e.preventDefault()}>
              <div className="field-group">
                <label htmlFor="use-case-select">Use Case AI</label>
                <select
                  id="use-case-select"
                  value={useCase}
                  onChange={(e) => setUseCase(e.target.value)}
                >
                  {USE_CASE_OPTIONS.map((opt) => (
                    <option key={opt.value} value={opt.value}>
                      {opt.label}
                    </option>
                  ))}
                </select>
              </div>

              <div className="checkbox-stack">
                <label className="checkbox-label" htmlFor="flag-personal-data">
                  <input
                    id="flag-personal-data"
                    type="checkbox"
                    checked={processesPersonalData}
                    onChange={(e) => setProcessesPersonalData(e.target.checked)}
                  />
                  <span>Memproses Data Pribadi</span>
                </label>

                <label className="checkbox-label" htmlFor="flag-xborder">
                  <input
                    id="flag-xborder"
                    type="checkbox"
                    checked={crossBorderTransfer}
                    onChange={(e) => setCrossBorderTransfer(e.target.checked)}
                  />
                  <span>Transfer Lintas Batas / API LLM Luar Negeri</span>
                </label>

                <label className="checkbox-label" htmlFor="flag-auto-decision">
                  <input
                    id="flag-auto-decision"
                    type="checkbox"
                    checked={automatedDecision}
                    onChange={(e) => setAutomatedDecision(e.target.checked)}
                  />
                  <span>Keputusan Otomatis / Profiling</span>
                </label>

                <label className="checkbox-label" htmlFor="flag-synthetic">
                  <input
                    id="flag-synthetic"
                    type="checkbox"
                    checked={syntheticMedia}
                    onChange={(e) => setSyntheticMedia(e.target.checked)}
                  />
                  <span>Menghasilkan Konten Sintetis</span>
                </label>

                <label className="checkbox-label" htmlFor="flag-high-volume">
                  <input
                    id="flag-high-volume"
                    type="checkbox"
                    checked={highVolumeProcessing}
                    onChange={(e) => setHighVolumeProcessing(e.target.checked)}
                  />
                  <span>Pemrosesan Data Skala Besar</span>
                </label>

                <label className="checkbox-label" htmlFor="flag-minor">
                  <input
                    id="flag-minor"
                    type="checkbox"
                    checked={processesMinorData}
                    onChange={(e) => setProcessesMinorData(e.target.checked)}
                  />
                  <span>Melibatkan Data Anak</span>
                </label>

                <label className="checkbox-label" htmlFor="flag-public">
                  <input
                    id="flag-public"
                    type="checkbox"
                    checked={publicSector}
                    onChange={(e) => setPublicSector(e.target.checked)}
                  />
                  <span>Sektor Publik / Layanan Pemerintah</span>
                </label>
              </div>
            </form>

            <div className="panel" aria-live="polite">
              <div className="card-top">
                <h3>
                  Risiko Kepatuhan:{" "}
                  <span style={{ textTransform: "uppercase" }}>
                    {impactReport.overallRisk}
                  </span>
                </h3>
                <span className="badge badge-pending">
                  {impactReport.controls.length} Kontrol Prioritas
                </span>
              </div>
              <div className="control-list">
                {impactReport.controls.map((ctrl) => (
                  <article key={ctrl.controlId} className="control-item">
                    <p className="meta-line">
                      [{ctrl.priority.toUpperCase()}] {ctrl.controlId} • {ctrl.regulationId}
                    </p>
                    <h3>{ctrl.title}</h3>
                    <p className="meta-line">Tenggat: {ctrl.deadlineNote}</p>
                    <p>{ctrl.engineeringAction}</p>
                  </article>
                ))}
              </div>
            </div>
          </div>
        </section>
      </main>

      <footer className="site-footer">
        Indonesian AI Policy &amp; Roadmap Tracker (2026–2029) • Open-source starter untuk
        pemantauan regulasi AI &amp; PDP di Indonesia.
      </footer>
    </>
  );
}
