"""Indonesian regulatory keyword extractor and clause-level revision diff analyzer."""

from __future__ import annotations

import difflib
import re
from dataclasses import asdict, dataclass


_OBLIGATION_PATTERNS = [
    r"\bwajib\b",
    r"\bharus\b",
    r"\bberkewajiban\b",
    r"\bdiwajibkan\b",
    r"\bdiharuskan\b",
]

_PROHIBITION_PATTERNS = [
    r"\bdilarang\b",
    r"\btidak diperbolehkan\b",
    r"\btidak boleh\b",
]

_SANCTION_PATTERNS = [
    r"\bsanksi administratif\b",
    r"\bdenda administratif\b",
    r"\bdenda\b",
    r"\bpidana\b",
    r"\bpencabutan izin\b",
    r"\bpenghentian sementara\b",
    r"\bteguran tertulis\b",
    r"\bganti rugi\b",
]

_DEADLINE_PATTERNS = [
    r"\bpaling lambat\s+\d+(?:x\d+)?\s+(?:hari|jam|bulan|tahun)(?:\s+(?:kalender|kerja))?",
    r"\b\d+x\d+\s+jam\b",
    r"\b\d+\s+(?:hari|jam|bulan|tahun)\s+(?:kalender|kerja)\b",
    r"\bmasa transisi\b",
    r"\bjangka waktu\s+\d+\s+(?:hari|jam|bulan|tahun)\b",
    r"\bberlaku efektif(?:\s+pada)?\b",
]

_AI_PDP_ENTITY_PATTERNS = [
    r"\bkecerdasan artifisial\b",
    r"\bdata pribadi\b",
    r"\bbiometrik\b",
    r"\bdpia\b",
    r"\bdpo\b",
    r"\bpejabat pelindungan data pribadi\b",
    r"\bpersetujuan eksplisit\b",
    r"\bkeputusan otomatis\b",
    r"\bprofiling\b",
    r"\bwatermark(?:ing)?\b",
    r"\bkonten sintetis\b",
    r"\brisiko tinggi\b",
    r"\bhuman-in-the-loop\b",
    r"\bpengawasan manusia\b",
    r"\blintas batas\b",
    r"\bkebocoran data\b",
    r"\bcsirt\b",
]

_PASAL_HEADING_RE = re.compile(
    r"^(?:BAB\s+[IVXLC]+\b.*|Pasal\s+\d+[A-Za-z]*\b.*)$",
    re.MULTILINE,
)
_NUMBERED_CLAUSE_RE = re.compile(r"^(?:\d+\.|\(\d+\))\s+.+$", re.MULTILINE)
_SENTENCE_SPLIT_RE = re.compile(r"(?<=[.!?])\s+|\n+")


@dataclass(frozen=True)
class SignalExtractionResult:
    """Structured regulatory signals extracted from Indonesian legal/policy text."""

    obligations: list[str]
    prohibitions: list[str]
    sanctions: list[str]
    deadlines: list[str]
    entities: list[str]
    highlighted_sentences: list[str]
    counts: dict[str, int]
    compliance_intensity: str

    def to_dict(self) -> dict[str, object]:
        return asdict(self)


@dataclass(frozen=True)
class ClauseDiff:
    """Comparison result for a single regulatory clause."""

    clause_id: str
    change_type: str  # "added" | "removed" | "modified" | "unchanged"
    similarity: float
    old_text: str
    new_text: str
    unified_diff: list[str]
    added_signals: dict[str, list[str]]
    removed_signals: dict[str, list[str]]

    def to_dict(self) -> dict[str, object]:
        return asdict(self)


@dataclass(frozen=True)
class DraftDiffResult:
    """Aggregate clause-level diff summary between two regulatory draft revisions."""

    total_clauses_old: int
    total_clauses_new: int
    added_count: int
    removed_count: int
    modified_count: int
    unchanged_count: int
    overall_similarity: float
    clauses: list[ClauseDiff]
    old_signals: SignalExtractionResult
    new_signals: SignalExtractionResult

    def to_dict(self) -> dict[str, object]:
        return asdict(self)


def _find_matches(text: str, patterns: list[str]) -> list[str]:
    matches: list[str] = []
    seen: set[str] = set()
    for pattern in patterns:
        for match in re.finditer(pattern, text, flags=re.IGNORECASE):
            normalized = re.sub(r"\s+", " ", match.group(0).strip().lower())
            if normalized not in seen:
                seen.add(normalized)
                matches.append(normalized)
    return matches


def _count_pattern_occurrences(text: str, patterns: list[str]) -> int:
    total = 0
    for pattern in patterns:
        total += len(re.findall(pattern, text, flags=re.IGNORECASE))
    return total


def extract_regulatory_signals(text: str) -> SignalExtractionResult:
    """Extract Indonesian regulatory obligations, prohibitions, sanctions, and deadlines."""
    obligations = _find_matches(text, _OBLIGATION_PATTERNS)
    prohibitions = _find_matches(text, _PROHIBITION_PATTERNS)
    sanctions = _find_matches(text, _SANCTION_PATTERNS)
    deadlines = _find_matches(text, _DEADLINE_PATTERNS)
    entities = _find_matches(text, _AI_PDP_ENTITY_PATTERNS)

    counts = {
        "obligations": _count_pattern_occurrences(text, _OBLIGATION_PATTERNS),
        "prohibitions": _count_pattern_occurrences(text, _PROHIBITION_PATTERNS),
        "sanctions": _count_pattern_occurrences(text, _SANCTION_PATTERNS),
        "deadlines": _count_pattern_occurrences(text, _DEADLINE_PATTERNS),
        "entities": _count_pattern_occurrences(text, _AI_PDP_ENTITY_PATTERNS),
    }

    action_patterns = _OBLIGATION_PATTERNS + _PROHIBITION_PATTERNS + _SANCTION_PATTERNS + _DEADLINE_PATTERNS
    highlighted: list[str] = []
    seen_sentences: set[str] = set()
    for raw_sentence in _SENTENCE_SPLIT_RE.split(text.strip()):
        sentence = re.sub(r"\s+", " ", raw_sentence).strip()
        if not sentence or sentence in seen_sentences:
            continue
        if any(re.search(pat, sentence, flags=re.IGNORECASE) for pat in action_patterns):
            seen_sentences.add(sentence)
            highlighted.append(sentence)

    weighted_score = (
        counts["obligations"] * 2
        + counts["prohibitions"] * 3
        + counts["sanctions"] * 3
        + counts["deadlines"] * 2
    )
    if weighted_score >= 10:
        intensity = "high"
    elif weighted_score >= 4:
        intensity = "medium"
    else:
        intensity = "low"

    return SignalExtractionResult(
        obligations=obligations,
        prohibitions=prohibitions,
        sanctions=sanctions,
        deadlines=deadlines,
        entities=entities,
        highlighted_sentences=highlighted,
        counts=counts,
        compliance_intensity=intensity,
    )


def segment_clauses(text: str) -> list[tuple[str, str]]:
    """Split Indonesian draft regulation text into ordered `(clause_id, clause_body)` pairs."""
    cleaned = text.strip()
    if not cleaned:
        return []

    pasal_matches = list(re.finditer(r"^(Pasal\s+\d+[A-Za-z]*)\b.*$", cleaned, flags=re.MULTILINE))
    if pasal_matches:
        clauses: list[tuple[str, str]] = []
        preamble = cleaned[: pasal_matches[0].start()].strip()
        if preamble:
            clauses.append(("Pembukaan", preamble))
        for idx, match in enumerate(pasal_matches):
            start = match.start()
            end = pasal_matches[idx + 1].start() if idx + 1 < len(pasal_matches) else len(cleaned)
            clause_id = re.sub(r"\s+", " ", match.group(1)).strip()
            body = cleaned[start:end].strip()
            clauses.append((clause_id, body))
        return clauses

    numbered = list(_NUMBERED_CLAUSE_RE.finditer(cleaned))
    if numbered:
        clauses = []
        for idx, match in enumerate(numbered):
            start = match.start()
            end = numbered[idx + 1].start() if idx + 1 < len(numbered) else len(cleaned)
            token_match = re.match(r"^(\d+\.|\(\d+\))", match.group(0))
            clause_id = f"Butir {token_match.group(1)}" if token_match else f"Butir {idx + 1}"
            clauses.append((clause_id, cleaned[start:end].strip()))
        return clauses

    return [("Bagian 1", cleaned)]


def _signal_dict(signals: SignalExtractionResult) -> dict[str, list[str]]:
    return {
        "obligations": signals.obligations,
        "prohibitions": signals.prohibitions,
        "sanctions": signals.sanctions,
        "deadlines": signals.deadlines,
    }


def _diff_signal_maps(
    old_map: dict[str, list[str]],
    new_map: dict[str, list[str]],
) -> tuple[dict[str, list[str]], dict[str, list[str]]]:
    added: dict[str, list[str]] = {}
    removed: dict[str, list[str]] = {}
    for key in old_map:
        old_set = set(old_map[key])
        new_set = set(new_map[key])
        add_items = sorted(new_set - old_set)
        rem_items = sorted(old_set - new_set)
        if add_items:
            added[key] = add_items
        if rem_items:
            removed[key] = rem_items
    return added, removed


def compare_drafts(old_text: str, new_text: str) -> DraftDiffResult:
    """Analyze clause-by-clause changes and regulatory signal deltas between two drafts."""
    old_clauses = segment_clauses(old_text)
    new_clauses = segment_clauses(new_text)

    old_map = {cid: body for cid, body in old_clauses}
    new_map = {cid: body for cid, body in new_clauses}

    ordered_ids: list[str] = [cid for cid, _ in old_clauses]
    for cid, _ in new_clauses:
        if cid not in old_map:
            ordered_ids.append(cid)

    clause_diffs: list[ClauseDiff] = []
    added_count = 0
    removed_count = 0
    modified_count = 0
    unchanged_count = 0

    for cid in ordered_ids:
        old_body = old_map.get(cid, "")
        new_body = new_map.get(cid, "")
        old_sig = _signal_dict(extract_regulatory_signals(old_body))
        new_sig = _signal_dict(extract_regulatory_signals(new_body))
        added_sig, removed_sig = _diff_signal_maps(old_sig, new_sig)

        if cid not in old_map:
            change_type = "added"
            similarity = 0.0
            added_count += 1
        elif cid not in new_map:
            change_type = "removed"
            similarity = 0.0
            removed_count += 1
        elif old_body == new_body:
            change_type = "unchanged"
            similarity = 1.0
            unchanged_count += 1
        else:
            change_type = "modified"
            similarity = round(difflib.SequenceMatcher(None, old_body, new_body).ratio(), 4)
            modified_count += 1

        udiff = list(
            difflib.unified_diff(
                old_body.splitlines(),
                new_body.splitlines(),
                fromfile=f"v1/{cid}",
                tofile=f"v2/{cid}",
                lineterm="",
            )
        )

        clause_diffs.append(
            ClauseDiff(
                clause_id=cid,
                change_type=change_type,
                similarity=similarity,
                old_text=old_body,
                new_text=new_body,
                unified_diff=udiff,
                added_signals=added_sig,
                removed_signals=removed_sig,
            )
        )

    overall_similarity = round(
        difflib.SequenceMatcher(None, old_text.strip(), new_text.strip()).ratio(),
        4,
    )

    return DraftDiffResult(
        total_clauses_old=len(old_clauses),
        total_clauses_new=len(new_clauses),
        added_count=added_count,
        removed_count=removed_count,
        modified_count=modified_count,
        unchanged_count=unchanged_count,
        overall_similarity=overall_similarity,
        clauses=clause_diffs,
        old_signals=extract_regulatory_signals(old_text),
        new_signals=extract_regulatory_signals(new_text),
    )
