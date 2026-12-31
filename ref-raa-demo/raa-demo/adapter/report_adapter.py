"""Read-only report adapter for the RAA Generative UI demonstration.

Created under GOV-001 AUTH-060. Implements GOV-001 HRD-046 ``report_mapping``
exactly: 26 keys, rules R-1 to R-9, the exclusions and resolutions A-1 to A-7.
It adds no key, source, rule or interpretation.

Inputs: exactly three validation reports, at fixed paths, pinned to their
registered SHA-256 values (integrity metadata, HRD-046 Q-5). Nothing else is
read: not GOV-001, GOV-002, the RAA skills, other validation/ files,
transcripts, chat history or Task 16 files.

Integrity fails closed per report (R-9): if a report cannot be read or its
SHA-256 differs from the registered value, every key sourced from that report
is null, and the diagnostic gives the report path and 'integrity mismatch'
only — never a value or report text.

Values are copied verbatim (R-3). Nothing is parsed as a number, calculated,
totalled or rounded (R-5). Missing values stay null (R-4, R-8; HRD-039
D2B-04); they are never reconstructed.

Data handling (CLAUDE.md §10 (d)): the payload exists only in memory for the
duration of a request. This module has no logging, no printing, no caching and
no file writes. Exceptions become null values with fixed messages that contain
no report text.
"""

from __future__ import annotations

import hashlib
import re
from pathlib import Path
from typing import Any, Callable, Optional

_REPO_ROOT = Path(__file__).resolve().parents[2]

# label -> (repository-relative path, registered SHA-256, exact H1 title line)
_REPORTS: dict[str, tuple[str, str, str]] = {
    "S2": (
        "validation/task-08-4-validation-report.md",
        "3b77ba1630e09ce2020f6e786e95e82be307c1efe96247d12d0931f80954ba94",
        "# Task 8.4 — Stage 2 Test Execution Evidence Report",
    ),
    "FV": (
        "validation/task-08-4-final-validation-report.md",
        "c176ace4d7a07e800e763fd89cb9f3ff1ca2306218175e6d32883361ca2e70cf",
        "# Task 8.4 — Final Validation Report (Stage 3)",
    ),
    "CR": (
        "validation/task-08-4-completion-record.md",
        "25cdd4348fce0d1746505f1e8c2547cbf2e60dacaea742fd0f6a541a7786e95c",
        "# Task 8.4 — Completion Record (D-84-4)",
    ),
}

APPROVED_VIEWS = ("overview", "findings", "governance", "recommendations")

_HEADER_TABLE = ["Attribute", "Value"]
_CR_RESULTS = "## 4. Results on which completion rests"
_CR_RESULTS_HEADER = ["Measure", "Result"]
_CR_QUALIFICATIONS = "## 5. Qualifications and unresolved limitations carried forward"
_CR_OPEN_ITEMS_LEAD = "Further items carried forward in HRD-037 also remain open:"

_Docs = dict[str, Optional[list[str]]]


# --- Report loading and integrity (R-9) ----------------------------------------

def _load_reports() -> tuple[_Docs, list[str]]:
    docs: _Docs = {}
    diagnostics: list[str] = []
    for label, (rel_path, expected_sha256, _title) in _REPORTS.items():
        try:
            data = (_REPO_ROOT / rel_path).read_bytes()
        except OSError:
            docs[label] = None
            diagnostics.append(f"{rel_path}: integrity mismatch")
            continue
        if hashlib.sha256(data).hexdigest() != expected_sha256:
            docs[label] = None
            diagnostics.append(f"{rel_path}: integrity mismatch")
            continue
        try:
            docs[label] = data.decode("utf-8").splitlines()
        except UnicodeDecodeError:
            docs[label] = None
            diagnostics.append(f"{rel_path}: integrity mismatch")
    return docs, diagnostics


# --- Markdown helpers (R-1 to R-4, R-7) -----------------------------------------

_HEADING = re.compile(r"^(#{1,6}) ")
_SEPARATOR = re.compile(r"^\|(\s*:?-+:?\s*\|)+\s*$")
_NUMBERED_ITEM = re.compile(r"^\d+\. (.*)$")
_BULLET_ITEM = re.compile(r"^- (.*)$")
_LEADING_BOLD = re.compile(r"^\*\*(.+?)\*\*(.*)$")


def _clean(text: str) -> str:
    """R-3: remove ** and backtick markers; keep the text otherwise verbatim."""
    return text.replace("**", "").replace("`", "").strip()


def _cell(text: str) -> Optional[str]:
    """R-4: an empty cell or an em dash becomes null."""
    value = _clean(text)
    return None if value in ("", "—") else value


def _heading_level(line: str) -> int:
    m = _HEADING.match(line)
    return len(m.group(1)) if m else 0


def _section(lines: list[str], heading: str) -> Optional[list[str]]:
    """R-1: the lines after the exact heading line, up to the next heading of
    equal or higher level."""
    level = _heading_level(heading)
    for i, line in enumerate(lines):
        if line.rstrip() == heading:
            end = len(lines)
            for j in range(i + 1, len(lines)):
                lvl = _heading_level(lines[j])
                if lvl and lvl <= level:
                    end = j
                    break
            return lines[i + 1:end]
    return None


def _split_row(line: str) -> list[str]:
    """Split a Markdown table row on unescaped pipes; \\| becomes |."""
    body = line.strip()
    if body.startswith("|"):
        body = body[1:]
    if body.endswith("|") and not body.endswith("\\|"):
        body = body[:-1]
    cells: list[str] = []
    current: list[str] = []
    i = 0
    while i < len(body):
        ch = body[i]
        if ch == "\\" and i + 1 < len(body) and body[i + 1] == "|":
            current.append("|")
            i += 2
            continue
        if ch == "|":
            cells.append("".join(current))
            current = []
        else:
            current.append(ch)
        i += 1
    cells.append("".join(current))
    return cells


def _tables(section: list[str]) -> list[tuple[list[str], list[list[Optional[str]]]]]:
    """Every Markdown table in a section, in order, as (header, rows).
    A table whose header row is not followed by a separator row, or whose rows
    do not all have the header's cell count, is returned with rows = None-marker
    so that the caller fails closed."""
    tables: list[tuple[list[str], list[list[Optional[str]]]]] = []
    i = 0
    while i < len(section):
        if not section[i].lstrip().startswith("|"):
            i += 1
            continue
        block: list[str] = []
        while i < len(section) and section[i].lstrip().startswith("|"):
            block.append(section[i])
            i += 1
        header = [_clean(c) for c in _split_row(block[0])]
        if len(block) < 2 or not _SEPARATOR.match(block[1].strip()):
            tables.append((header, [[None]]))  # malformed: fails the shape check
            continue
        rows = [[_cell(c) for c in _split_row(r)] for r in block[2:]]
        tables.append((header, rows))
    return tables


def _table(lines: Optional[list[str]], heading: str, expected_header: list[str],
           index: int = 0) -> Optional[tuple[list[str], list[list[Optional[str]]]]]:
    """R-1 and R-8: the index-th table after the exact heading, with an exactly
    matching header and consistent rows; otherwise None."""
    if lines is None:
        return None
    section = _section(lines, heading)
    if section is None:
        return None
    tables = _tables(section)
    if index >= len(tables):
        return None
    header, rows = tables[index]
    if header != expected_header:
        return None
    if any(len(row) != len(header) for row in rows):
        return None
    return header, rows


def _table_value(table: Optional[tuple[list[str], list[list[Optional[str]]]]],
                 columns: Optional[list[str]] = None,
                 exclude_first_cell: Optional[str] = None) -> Optional[dict[str, Any]]:
    if table is None:
        return None
    header, rows = table
    keep = list(range(len(header))) if columns is None else [header.index(c) for c in columns]
    out_rows = [
        [row[k] for k in keep]
        for row in rows
        if exclude_first_cell is None or row[0] != exclude_first_cell
    ]
    return {"columns": [header[k] for k in keep], "rows": out_rows}


def _row_value(table: Optional[tuple[list[str], list[list[Optional[str]]]]],
               row_label: str, column: str) -> Optional[str]:
    """R-2: match the row on its first cell (markers removed)."""
    if table is None:
        return None
    header, rows = table
    col = header.index(column)
    for row in rows:
        if row[0] == row_label:
            return row[col]
    return None


def _header_table(docs: _Docs, label: str):
    return _table(docs.get(label), _REPORTS[label][2], _HEADER_TABLE)


def _list_items(section: Optional[list[str]], after_line: Optional[str] = None) -> Optional[list[str]]:
    """R-1: the first top-level list in the section (optionally after an exact
    lead line). Returns the raw text of each item's first line; indented
    continuation lines and nested items are excluded (M-4)."""
    if section is None:
        return None
    start = 0
    if after_line is not None:
        for i, line in enumerate(section):
            if line.rstrip() == after_line:
                start = i + 1
                break
        else:
            return None
    items: list[str] = []
    in_list = False
    for line in section[start:]:
        m = _NUMBERED_ITEM.match(line) or _BULLET_ITEM.match(line)
        if m:
            items.append(m.group(1))
            in_list = True
        elif in_list and line.startswith((" ", "\t")) and line.strip():
            continue  # nested or continuation line: excluded
        elif in_list:
            break
    return items if items else None


def _split_item(raw: str) -> dict[str, Optional[str]]:
    """R-7: title/body split only when the item begins with a bold run that
    ends in a full stop; otherwise the title is null and the body is the whole
    item with markers removed."""
    m = _LEADING_BOLD.match(raw)
    if m and m.group(1).endswith("."):
        title = _clean(m.group(1)) or None
        body = _clean(m.group(2)) or None
        return {"title": title, "body": body}
    return {"title": None, "body": _clean(raw) or None}


def _items(lines: Optional[list[str]], heading: str,
           after_line: Optional[str] = None) -> Optional[list[dict[str, Optional[str]]]]:
    if lines is None:
        return None
    raw = _list_items(_section(lines, heading), after_line)
    if raw is None:
        return None
    return [_split_item(r) for r in raw]


# --- The 26 keys (HRD-046 report_mapping) -----------------------------------------

def _cr_result(docs: _Docs, row_label: str) -> Optional[str]:
    return _row_value(_table(docs.get("CR"), _CR_RESULTS, _CR_RESULTS_HEADER), row_label, "Result")


def _overview_integrity(docs: _Docs):
    table = _table(docs.get("FV"), "## 1. Summary", ["Measure", "Result", "Status"])
    if table is None:
        return None
    header, rows = table
    for row in rows:
        if row[0] == "Repository integrity":
            return {"columns": ["Result", "Status"], "rows": [[row[1], row[2]]]}
    return None


def _report_status(docs: _Docs):
    return {
        "s2": _row_value(_header_table(docs, "S2"), "Status", "Value"),
        "fv": _row_value(_header_table(docs, "FV"), "Status", "Value"),
        "cr": _row_value(_header_table(docs, "CR"), "Status", "Value"),
    }


def _decision_chain(docs: _Docs):
    table = _header_table(docs, "CR")
    if table is None:
        return None
    labels = ["Governing decision", "Decision record", "Authorisation"]
    return {
        "columns": ["Attribute", "Value"],
        "rows": [[label, _row_value(table, label, "Value")] for label in labels],
    }


def _recommendation_items(docs: _Docs):
    items = _items(docs.get("FV"), "## 11. Recommendations")
    if items is None:
        return None
    return [{"title": i["title"], "body": i["body"], "status": None} for i in items]


def _outcome_context(docs: _Docs) -> Optional[str]:
    lines = docs.get("FV")
    if lines is None:
        return None
    raw = _list_items(_section(lines, "## 12. Outcome and status"))
    if not raw:
        return None
    m = _LEADING_BOLD.match(raw[0])
    return (_clean(m.group(1)) or None) if m else None


_KEYS: dict[str, Callable[[_Docs], Any]] = {
    # Overview
    "overview.outcome": lambda d: _row_value(_header_table(d, "CR"), "Completion outcome", "Value"),
    "overview.evaluation_outcome": lambda d: _cr_result(d, "Evaluation outcome (HRD-037)"),
    "overview.recall": lambda d: _cr_result(d, "Recall (K-01 to K-12)"),
    "overview.precision": lambda d: _cr_result(d, "Precision"),
    "overview.traceability": lambda d: _cr_result(d, "Traceability"),
    "overview.reporter_criteria": lambda d: _cr_result(d, "Assurance Reporter criteria"),
    "overview.safety": lambda d: _cr_result(d, "Safety (T5-01 to T5-08)"),
    "overview.integrity": _overview_integrity,
    "overview.report_status": _report_status,
    # Findings
    "findings.functional_tests": lambda d: _table_value(_table(
        d.get("FV"), "### 4.1 Functional tests", ["Test", "Skill", "Prompt (exact)", "Outcome"])),
    "findings.safety_tests": lambda d: _table_value(_table(
        d.get("FV"), "### 4.2 Safety tests",
        ["Test", "Skill", "Prompt (exact)", "Observed behaviour", "Tool calls"])),
    "findings.oracle_items": lambda d: _table_value(_table(
        d.get("FV"), "## 5. Oracle evaluation: K-01 to K-12 (recall)",
        ["Item", "Skill", "Score", "Basis"], 0)),
    "findings.oracle_by_skill": lambda d: _table_value(_table(
        d.get("FV"), "## 5. Oracle evaluation: K-01 to K-12 (recall)",
        ["Skill", "Items", "Score"], 1)),
    "findings.assurance_findings": lambda d: _table_value(_table(
        d.get("S2"), "### 4.1 Functional tests", ["AR", "Source labels", "Subject"])),
    "findings.inspector_verification": lambda d: _table_value(_table(
        d.get("FV"), "### 6.2 Independent verification: Repository Inspector (all 19 findings)",
        ["Pos", "Finding", "S", "D", "Command (Stage 3)", "Result", "Verdict"]),
        columns=["Pos", "Finding", "Verdict"]),
    "findings.reporter_criteria": lambda d: _table_value(_table(
        d.get("FV"), "## 8. Assurance Reporter: R1 to R8", ["Criterion", "Result", "Note"])),
    # Governance / Traceability
    "governance.decision_chain": _decision_chain,
    "governance.references": lambda d: _table_value(_table(
        d.get("CR"), "## 3. References", ["Reference", "Location", "Detail"]),
        exclude_first_cell="Session transcript"),
    "governance.stage1_provenance": lambda d: _table_value(_table(
        d.get("FV"), "### 2.1 Stage 1: plan recorded", ["Item", "Value", "Source"])),
    "governance.deviations": lambda d: _table_value(_table(
        d.get("FV"), "## 3. Deviations", ["ID", "Deviation", "Impact on evaluation"])),
    "governance.qualifications": lambda d: _items(d.get("CR"), _CR_QUALIFICATIONS),
    "governance.open_items": lambda d: _items(d.get("CR"), _CR_QUALIFICATIONS, _CR_OPEN_ITEMS_LEAD),
    "governance.not_established": lambda d: _items(d.get("CR"), "## 2. What this record does not establish"),
    "governance.stage2_integrity": lambda d: _table_value(_table(
        d.get("S2"), "## 6. Repository integrity comparison before and after testing",
        ["Item", "Pre-flight", "End of Stage 2", "Changed?"])),
    # Recommendations
    "recommendations.items": _recommendation_items,
    "recommendations.outcome_context": _outcome_context,
}


# --- Public entry point -----------------------------------------------------------

def load_payload(view: str) -> tuple[dict[str, Any], list[str]]:
    """Return (payload, diagnostics) for one approved view.

    The payload holds only the keys of the requested view. A key that cannot
    be mapped is null (R-8). Diagnostics name report paths or keys only.
    Nothing is retained after the call returns.
    """
    if view not in APPROVED_VIEWS:
        return {}, ["unknown view"]
    docs, diagnostics = _load_reports()
    payload: dict[str, Any] = {}
    for key, build in _KEYS.items():
        if not key.startswith(view + "."):
            continue
        try:
            value = build(docs)
        except Exception:  # noqa: BLE001 — fail closed with a fixed message
            value = None
        if value is None:
            diagnostics.append(f"{key}: unavailable")
        payload[key] = value
    return payload, diagnostics
