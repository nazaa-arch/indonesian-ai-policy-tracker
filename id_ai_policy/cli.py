"""Command-line interface for Indonesian AI Policy & Roadmap Tracker."""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path
from typing import Sequence

from .catalog import (
    calculate_countdown,
    filter_regulations,
    get_regulation,
    load_catalog,
    pp33_2026_countdown,
)
from .feed_parser import parse_feed_file
from .impact import SUPPORTED_USE_CASES, DeveloperProfile, assess_developer_impact
from .nlp_diff import compare_drafts, extract_regulatory_signals


def _build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="id-ai-policy",
        description="Indonesian AI Policy & Roadmap Tracker (2026-2029) CLI",
    )
    subparsers = parser.add_subparsers(dest="command", required=True)

    # list
    list_cmd = subparsers.add_parser("list", help="List tracked Indonesian AI & PDP regulations")
    list_cmd.add_argument("--status", help="Filter by status (draft, enacted_pending_effective, in_force, bill)")
    list_cmd.add_argument("--category", help="Filter by category substring")
    list_cmd.add_argument("--tag", help="Filter by developer impact tag")
    list_cmd.add_argument("--query", help="Free-text search query")
    list_cmd.add_argument("--json", action="store_true", help="Output JSON")

    # countdown
    cd_cmd = subparsers.add_parser("countdown", help="Show countdown to effective date (defaults to PP 33/2026)")
    cd_cmd.add_argument("--reg-id", default="pp-33-2026", help="Regulation ID (default: pp-33-2026)")
    cd_cmd.add_argument("--as-of", help="Reference ISO date YYYY-MM-DD (default: today)")
    cd_cmd.add_argument("--json", action="store_true", help="Output JSON")

    # extract
    ext_cmd = subparsers.add_parser("extract", help="Extract Indonesian regulatory obligations/sanctions/deadlines")
    ext_cmd.add_argument("--input", required=True, help="Path to regulatory text file")
    ext_cmd.add_argument("--json", action="store_true", help="Output JSON")

    # diff
    diff_cmd = subparsers.add_parser("diff", help="Compare two draft regulation text files clause-by-clause")
    diff_cmd.add_argument("--old", required=True, help="Path to older draft text file")
    diff_cmd.add_argument("--new", required=True, help="Path to newer draft text file")
    diff_cmd.add_argument("--json", action="store_true", help="Output JSON")

    # parse-feed
    feed_cmd = subparsers.add_parser("parse-feed", help="Parse an offline RSS/Atom XML or JDIH HTML notice file")
    feed_cmd.add_argument("--input", required=True, help="Path to local XML or HTML file")
    feed_cmd.add_argument("--format", default="auto", choices=["auto", "xml", "html"], help="Feed format")
    feed_cmd.add_argument("--json", action="store_true", help="Output JSON")

    # impact
    imp_cmd = subparsers.add_parser("impact", help="Map developer AI stack to Indonesian compliance controls")
    imp_cmd.add_argument(
        "--use-case",
        default="general_saas",
        choices=sorted(SUPPORTED_USE_CASES.keys()),
        help="Target AI use case",
    )
    imp_cmd.add_argument("--no-personal-data", action="store_true", help="System does not process personal data")
    imp_cmd.add_argument("--automated-decision", action="store_true", help="Performs automated profiling/decisions")
    imp_cmd.add_argument("--cross-border", action="store_true", help="Transfers data/prompts outside Indonesia")
    imp_cmd.add_argument("--minor-data", action="store_true", help="Processes children/minor personal data")
    imp_cmd.add_argument("--synthetic-media", action="store_true", help="Generates synthetic text/audio/image/video")
    imp_cmd.add_argument("--high-volume", action="store_true", help="High-volume personal data processing")
    imp_cmd.add_argument("--public-sector", action="store_true", help="Deployed for public/government services")
    imp_cmd.add_argument("--as-of", help="Reference ISO date YYYY-MM-DD for countdown notes")
    imp_cmd.add_argument("--json", action="store_true", help="Output JSON")

    return parser


def main(argv: Sequence[str] | None = None) -> int:
    parser = _build_parser()
    args = parser.parse_args(argv)

    if args.command == "list":
        records = filter_regulations(
            load_catalog(),
            status=args.status,
            category=args.category,
            tag=args.tag,
            query=args.query,
        )
        if args.json:
            print(json.dumps([r.to_dict() for r in records], indent=2, ensure_ascii=False))
        else:
            if not records:
                print("Tidak ada regulasi yang cocok dengan filter.")
                return 0
            for rec in records:
                eff = rec.effective_date or "TBD"
                print(f"[{rec.status}] {rec.id} | {rec.short_name} (Efektif: {eff})")
                print(f"  Otoritas: {rec.authority} | Horizon: {rec.horizon}")
                print(f"  Tags    : {', '.join(rec.developer_impact_tags)}")
        return 0

    if args.command == "countdown":
        if args.reg_id == "pp-33-2026":
            res = pp33_2026_countdown(as_of=args.as_of)
        else:
            rec = get_regulation(args.reg_id)
            res = calculate_countdown(rec, as_of=args.as_of)
        if args.json:
            print(json.dumps(res.to_dict(), indent=2, ensure_ascii=False))
        else:
            if res.days_remaining is None:
                print(f"{res.short_name}: belum memiliki tanggal efektif tetap.")
            elif res.days_remaining > 0:
                print(
                    f"{res.short_name}: {res.days_remaining} hari menuju efektif "
                    f"({res.effective_date}, acuan {res.as_of})."
                )
            elif res.days_remaining == 0:
                print(f"{res.short_name}: berlaku efektif HARI INI ({res.effective_date}).")
            else:
                print(
                    f"{res.short_name}: sudah berlaku efektif sejak {res.effective_date} "
                    f"({abs(res.days_remaining)} hari lalu)."
                )
        return 0

    if args.command == "extract":
        text = Path(args.input).read_text(encoding="utf-8")
        res = extract_regulatory_signals(text)
        if args.json:
            print(json.dumps(res.to_dict(), indent=2, ensure_ascii=False))
        else:
            print(f"Intensitas Kepatuhan: {res.compliance_intensity.upper()}")
            print(f"Kewajiban ({res.counts['obligations']}): {', '.join(res.obligations) or '-'}")
            print(f"Larangan  ({res.counts['prohibitions']}): {', '.join(res.prohibitions) or '-'}")
            print(f"Sanksi    ({res.counts['sanctions']}): {', '.join(res.sanctions) or '-'}")
            print(f"Tenggat   ({res.counts['deadlines']}): {', '.join(res.deadlines) or '-'}")
            print(f"Entitas   ({res.counts['entities']}): {', '.join(res.entities) or '-'}")
        return 0

    if args.command == "diff":
        old_text = Path(args.old).read_text(encoding="utf-8")
        new_text = Path(args.new).read_text(encoding="utf-8")
        diff_res = compare_drafts(old_text, new_text)
        if args.json:
            print(json.dumps(diff_res.to_dict(), indent=2, ensure_ascii=False))
        else:
            print(
                f"Ringkasan Diff: +{diff_res.added_count} ditambah | "
                f"-{diff_res.removed_count} dihapus | ~{diff_res.modified_count} diubah | "
                f"={diff_res.unchanged_count} tetap (Kemiripan: {diff_res.overall_similarity:.1%})"
            )
            for clause in diff_res.clauses:
                print(f"- {clause.clause_id}: {clause.change_type} (similarity={clause.similarity:.2f})")
                if clause.added_signals:
                    print(f"    + Sinyal baru: {clause.added_signals}")
        return 0

    if args.command == "parse-feed":
        notices = parse_feed_file(args.input, fmt=args.format)
        if args.json:
            print(json.dumps([n.to_dict() for n in notices], indent=2, ensure_ascii=False))
        else:
            for item in notices:
                regs = ", ".join(item.related_regulation_ids) or "-"
                print(f"[{item.published or 'N/A'}] {item.title} (skor={item.relevance_score}, regulasi={regs})")
                print(f"  Link: {item.link}")
        return 0

    if args.command == "impact":
        profile = DeveloperProfile(
            use_case=args.use_case,
            processes_personal_data=not args.no_personal_data,
            automated_decision=args.automated_decision,
            cross_border_transfer=args.cross_border,
            processes_minor_data=args.minor_data,
            synthetic_media=args.synthetic_media,
            high_volume_processing=args.high_volume,
            public_sector=args.public_sector,
        )
        assessment = assess_developer_impact(profile, as_of=args.as_of)
        if args.json:
            print(json.dumps(assessment.to_dict(), indent=2, ensure_ascii=False))
        else:
            print(assessment.summary)
            print(f"Regulasi terkait: {', '.join(assessment.applicable_regulations)}")
            for ctrl in assessment.controls:
                print(f"- [{ctrl.priority.upper()}] {ctrl.control_id}: {ctrl.title} ({ctrl.regulation_id})")
                print(f"  Tenggat: {ctrl.deadline_note}")
                print(f"  Aksi   : {ctrl.engineering_action}")
        return 0

    parser.print_help()
    return 1


if __name__ == "__main__":
    sys.exit(main())
