"""Offline-safe RSS/Atom and HTML JDIH/Kemkomdigi notice parser."""

from __future__ import annotations

import re
import xml.etree.ElementTree as ET
from dataclasses import asdict, dataclass
from html.parser import HTMLParser
from pathlib import Path


_TOPIC_RULES: list[tuple[str, str, list[str]]] = [
    (
        "rperpres-peta-jalan-ai-2026-2029",
        "AI Roadmap & Governance",
        [r"\bpeta jalan\b", r"\broadmap ai\b", r"\bkecerdasan artifisial nasional\b", r"\bkomputasi berdaulat\b"],
    ),
    (
        "rperpres-etika-ai-2026",
        "AI Ethics & Transparency",
        [r"\betika ai\b", r"\betika kecerdasan artifisial\b", r"\bwatermark\b", r"\bkonten sintetis\b", r"\bhuman-in-the-loop\b"],
    ),
    (
        "pp-33-2026",
        "PP 33/2026 (PDP Implementation)",
        [r"\bpp\s*(?:no\.?|nomor)?\s*33(?:\s*tahun)?\s*2026\b", r"\bdpia\b", r"\bdpo\b", r"\b3x24\s*jam\b", r"\blintas batas\b"],
    ),
    (
        "uu-27-2022-pdp",
        "Personal Data Protection (UU PDP)",
        [r"\buu\s*(?:no\.?|nomor)?\s*27(?:\s*tahun)?\s*2022\b", r"\buu pdp\b", r"\bdata pribadi\b", r"\bbiometrik\b"],
    ),
    (
        "se-menkominfo-9-2023",
        "SE Menkominfo 9/2023",
        [r"\bse\s*(?:menkominfo)?\s*(?:no\.?|nomor)?\s*9(?:\s*tahun)?\s*2023\b"],
    ),
    (
        "ruu-kks",
        "Cybersecurity (RUU KKS)",
        [r"\bruu kks\b", r"\bketahanan siber\b", r"\bkeamanan siber\b", r"\bcsirt\b", r"\binfrastruktur informasi vital\b"],
    ),
]

_GENERAL_KEYWORDS = [
    r"\bkecerdasan artifisial\b",
    r"\bartificial intelligence\b",
    r"\bkomdigi\b",
    r"\bkominfo\b",
    r"\bjdih\b",
    r"\bperpres\b",
    r"\bdata pribadi\b",
    r"\balgoritm[ae]\b",
    r"\bsiber\b",
]


@dataclass(frozen=True)
class PolicyNotice:
    """Normalized regulatory announcement parsed from RSS/Atom or JDIH HTML."""

    title: str
    link: str
    published: str
    source: str
    summary: str
    matched_topics: list[str]
    related_regulation_ids: list[str]
    relevance_score: int

    def to_dict(self) -> dict[str, object]:
        return asdict(self)


def _clean_text(text: str | None) -> str:
    if not text:
        return ""
    stripped = re.sub(r"<[^>]+>", " ", text)
    return re.sub(r"\s+", " ", stripped).strip()


def _classify_notice(title: str, summary: str) -> tuple[list[str], list[str], int]:
    haystack = f"{title} {summary}".lower()
    topics: list[str] = []
    reg_ids: list[str] = []
    score = 0

    for reg_id, topic_label, patterns in _TOPIC_RULES:
        hits = sum(1 for pat in patterns if re.search(pat, haystack, flags=re.IGNORECASE))
        if hits > 0:
            topics.append(topic_label)
            reg_ids.append(reg_id)
            score += hits * 2

    general_hits = sum(1 for pat in _GENERAL_KEYWORDS if re.search(pat, haystack, flags=re.IGNORECASE))
    score += general_hits
    if general_hits > 0 and not topics:
        topics.append("General Digital & AI Regulation")

    return topics, reg_ids, score


def _local_name(tag: str) -> str:
    if "}" in tag:
        return tag.split("}", 1)[1].lower()
    return tag.lower()


def _child_text(elem: ET.Element, *names: str) -> str:
    targets = {n.lower() for n in names}
    for child in elem:
        if _local_name(child.tag) in targets:
            text = _clean_text("".join(child.itertext()))
            if text:
                return text
    return ""


def _atom_link(elem: ET.Element) -> str:
    for child in elem:
        if _local_name(child.tag) == "link":
            href = child.attrib.get("href")
            if href:
                return href.strip()
            text = _clean_text(child.text)
            if text:
                return text
    return ""


def parse_rss_or_atom(xml_content: str, source_name: str = "RSS/Atom") -> list[PolicyNotice]:
    """Parse RSS 2.0 or Atom XML feeds without making any network requests."""
    root = ET.fromstring(xml_content.strip())
    root_name = _local_name(root.tag)
    notices: list[PolicyNotice] = []

    if root_name == "rss" or root.find("./channel") is not None:
        channel = root.find("./channel")
        feed_title = _child_text(channel, "title") if channel is not None else ""
        resolved_source = feed_title or source_name
        items = channel.findall("./item") if channel is not None else root.findall(".//item")
        for item in items:
            title = _child_text(item, "title")
            link = _child_text(item, "link")
            published = _child_text(item, "pubdate", "date", "published")
            summary = _child_text(item, "description", "summary", "content")
            if not title and not link:
                continue
            topics, reg_ids, score = _classify_notice(title, summary)
            notices.append(
                PolicyNotice(
                    title=title,
                    link=link,
                    published=published,
                    source=resolved_source,
                    summary=summary,
                    matched_topics=topics,
                    related_regulation_ids=reg_ids,
                    relevance_score=score,
                )
            )
        return notices

    if root_name == "feed":
        feed_title = _child_text(root, "title") or source_name
        for entry in root:
            if _local_name(entry.tag) != "entry":
                continue
            title = _child_text(entry, "title")
            link = _atom_link(entry)
            published = _child_text(entry, "updated", "published")
            summary = _child_text(entry, "summary", "content")
            if not title and not link:
                continue
            topics, reg_ids, score = _classify_notice(title, summary)
            notices.append(
                PolicyNotice(
                    title=title,
                    link=link,
                    published=published,
                    source=feed_title,
                    summary=summary,
                    matched_topics=topics,
                    related_regulation_ids=reg_ids,
                    relevance_score=score,
                )
            )
        return notices

    raise ValueError(f"Unsupported XML feed root element: {root.tag}")


class _JDIHHTMLParser(HTMLParser):
    """Stdlib HTML parser extracting structured regulation items from JDIH-style pages."""

    _CONTAINER_TAGS = {"article", "li", "tr"}
    _DATE_RE = re.compile(r"\b(\d{4}-\d{2}-\d{2}|\d{1,2}\s+[A-Za-z]+\s+\d{4})\b")

    def __init__(self) -> None:
        super().__init__(convert_charrefs=True)
        self.items: list[dict[str, str]] = []
        self._in_container = False
        self._container_tag = ""
        self._container_depth = 0
        self._in_link = False
        self._current_href = ""
        self._link_parts: list[str] = []
        self._text_parts: list[str] = []
        self._date_hint = ""
        self._in_time_or_date = False
        self._date_parts: list[str] = []

    def _is_notice_div(self, tag: str, attrs_dict: dict[str, str]) -> bool:
        if tag != "div":
            return False
        classes = attrs_dict.get("class", "").lower()
        return any(
            token in classes
            for token in ("notice", "regulation", "regulasi", "policy-item", "jdih-item", "card")
        )

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        tag = tag.lower()
        attrs_dict = {k.lower(): (v or "") for k, v in attrs}

        if not self._in_container and (tag in self._CONTAINER_TAGS or self._is_notice_div(tag, attrs_dict)):
            self._in_container = True
            self._container_tag = tag
            self._container_depth = 1
            self._current_href = ""
            self._link_parts = []
            self._text_parts = []
            self._date_hint = ""
            return

        if self._in_container:
            if tag == self._container_tag:
                self._container_depth += 1
            if tag == "a" and not self._current_href:
                self._in_link = True
                self._current_href = attrs_dict.get("href", "").strip()
            if tag == "time" or "date" in attrs_dict.get("class", "").lower() or "tanggal" in attrs_dict.get("class", "").lower():
                self._in_time_or_date = True
                self._date_parts = []
                if attrs_dict.get("datetime"):
                    self._date_hint = attrs_dict["datetime"].strip()

    def handle_endtag(self, tag: str) -> None:
        tag = tag.lower()
        if not self._in_container:
            return

        if tag == "a" and self._in_link:
            self._in_link = False

        if self._in_time_or_date and tag in {"time", "span", "small", "td", "div"}:
            self._in_time_or_date = False
            candidate = _clean_text(" ".join(self._date_parts))
            if candidate and not self._date_hint:
                self._date_hint = candidate

        if tag == self._container_tag:
            self._container_depth -= 1
            if self._container_depth <= 0:
                title = _clean_text(" ".join(self._link_parts))
                full_text = _clean_text(" ".join(self._text_parts))
                if not self._date_hint:
                    date_match = self._DATE_RE.search(full_text)
                    if date_match:
                        self._date_hint = date_match.group(1)
                summary = full_text
                if title and summary.startswith(title):
                    summary = summary[len(title) :].strip(" -:|")
                if self._date_hint and summary.startswith(self._date_hint):
                    summary = summary[len(self._date_hint) :].strip(" -:|")
                if title or self._current_href:
                    self.items.append(
                        {
                            "title": title or full_text[:80],
                            "link": self._current_href,
                            "published": self._date_hint,
                            "summary": summary,
                        }
                    )
                self._in_container = False

    def handle_data(self, data: str) -> None:
        if not self._in_container:
            return
        self._text_parts.append(data)
        if self._in_link:
            self._link_parts.append(data)
        if self._in_time_or_date:
            self._date_parts.append(data)


def parse_jdih_html(html_content: str, source_name: str = "JDIH Kemkomdigi") -> list[PolicyNotice]:
    """Parse JDIH/Kemkomdigi announcement HTML fragments offline using stdlib HTMLParser."""
    parser = _JDIHHTMLParser()
    parser.feed(html_content)
    parser.close()

    notices: list[PolicyNotice] = []
    for item in parser.items:
        topics, reg_ids, score = _classify_notice(item["title"], item["summary"])
        notices.append(
            PolicyNotice(
                title=item["title"],
                link=item["link"],
                published=item["published"],
                source=source_name,
                summary=item["summary"],
                matched_topics=topics,
                related_regulation_ids=reg_ids,
                relevance_score=score,
            )
        )
    return notices


def parse_feed(content: str, fmt: str = "auto", source_name: str | None = None) -> list[PolicyNotice]:
    """Auto-detect or explicitly parse RSS/Atom XML or JDIH HTML content."""
    selected = fmt.strip().lower()
    stripped = content.lstrip()
    if selected == "auto":
        if stripped.startswith("<?xml") or "<rss" in stripped[:300].lower() or "<feed" in stripped[:300].lower():
            selected = "xml"
        else:
            selected = "html"

    if selected in {"xml", "rss", "atom"}:
        return parse_rss_or_atom(content, source_name=source_name or "RSS/Atom")
    if selected == "html":
        return parse_jdih_html(content, source_name=source_name or "JDIH Kemkomdigi")
    raise ValueError(f"Unsupported feed format: {fmt}")


def parse_feed_file(path: Path | str, fmt: str = "auto") -> list[PolicyNotice]:
    """Read and parse a local RSS/Atom XML or JDIH HTML file."""
    file_path = Path(path)
    content = file_path.read_text(encoding="utf-8")
    inferred_fmt = fmt
    if fmt == "auto":
        suffix = file_path.suffix.lower()
        if suffix in {".xml", ".rss", ".atom"}:
            inferred_fmt = "xml"
        elif suffix in {".html", ".htm"}:
            inferred_fmt = "html"
    return parse_feed(content, fmt=inferred_fmt)
