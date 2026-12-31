"""Read-only report adapter for the RAA Generative UI demonstration.

Mirrored from ref-raa-demo/raa-demo/adapter/report_adapter.py under
GOV-001 HRD-017 and AUTH-008 of this repository, and rewritten for this
repository's only RAA report. The structure (fixed paths, pinned hashes,
verbatim values, fail closed) follows the reference; the key catalogue and
mapping rules below are this repository's own.

Input: exactly one validation report, at a fixed path, pinned to its SHA-256
(HRD-017 condition (c)). Nothing else is read: not GOV-001, the RAA Skills,
other validation/ files, transcripts or chat history.

The pin is computed over the file with CRLF line endings normalised to LF, so
it matches the committed blob whatever the local Git line-ending setting is.

Mapping rules (this repository):
  M-1  A section is the lines after an exact heading line, up to the next
       heading of equal or higher level.
  M-2  A list is the first run of top-level "- " or "N. " items in a section,
       optionally after an exact lead line. Continuation lines are excluded.
  M-3  Values are copied verbatim, with ** and backtick markers removed.
       Nothing is parsed as a number, calculated, totalled or rounded.
  M-4  An attribute item "Name: value" is split at the first ": ".
  M-5  A paragraph is a non-empty line that is not a heading, not a list item
       and does not end with ":".
  M-6  A status token is the text before the first ". " of a value.
  M-7  A test-case item "- Tn-nn[, skills]. Objective: x. Status: y.[ note]"
       is split into Test, Skill, Objective, Status and Note. When the item
       names no skill, Skill is the label of its group lead line "Tn, label:".
  M-8  A value that cannot be mapped is null. It is never reconstructed.
  M-9  Integrity fails closed: if the report cannot be read or its hash
       differs, every key is null and the diagnostic names the path only.

Data handling (HRD-017 condition (d)): the payload exists only in memory for
the duration of a request. This module has no logging, no printing, no
caching and no file writes. Exceptions become null values with fixed messages
that contain no report text.
"""

from __future__ import annotations

import hashlib
import re
from pathlib import Path
from typing import Any, Callable, Optional

_REPO_ROOT = Path(__file__).resolve().parents[2]

# label -> (repository-relative path, registered SHA-256 over LF-normalised
# bytes, exact H1 title line)
_REPORTS: dict[str, tuple[str, str, str]] = {
    "S2": (
        "validation/task-08-10-stage-2-validation-report.md",
        "a237bf64d2bba3542b887f7740a3a75ffc05e4ef98e11b938efa504a50e249e0",
        "# Task 08.10 Stage 2 Validation Report",
    ),
}

APPROVED_VIEWS = ("overview", "findings", "governance", "recommendations")

_SKILL_NAMES = (
    "Repository Inspector",
    "Governance Auditor",
    "Specification Analyst",
    "Assurance Reporter",
)

_Docs = dict[str, Optional[list[str]]]


# --- Report loading and integrity (M-9) -----------------------------------------

def _load_reports() -> tuple[_Docs, list[str]]:
    docs: _Docs = {}
    diagnostics: list[str] = []
    for label, (rel_path, expected_sha256, title) in _REPORTS.items():
        try:
            data = (_REPO_ROOT / rel_path).read_bytes().replace(b"\r\n", b"\n")
        except OSError:
            docs[label] = None
            diagnostics.append(f"{rel_path}: integrity mismatch")
            continue
        if hashlib.sha256(data).hexdigest() != expected_sha256:
            docs[label] = None
            diagnostics.append(f"{rel_path}: integrity mismatch")
            continue
        try:
            lines = data.decode("utf-8").splitlines()
        except UnicodeDecodeError:
            lines = None
        if not lines or lines[0].rstrip() != title:
            docs[label] = None
            diagnostics.append(f"{rel_path}: integrity mismatch")
            continue
        docs[label] = lines
    return docs, diagnostics


# --- Markdown helpers ------------------------------------------------------------

_HEADING = re.compile(r"^(#{1,6}) ")
_NUMBERED_ITEM = re.compile(r"^(\d+)\. (.*)$")
_BULLET_ITEM = re.compile(r"^- (.*)$")
_GROUP_LEAD = re.compile(r"^(T\d), (.+?)(?: \(.*\))?:$")
_TEST_ID = re.compile(r"^(T\d)-\d\d$")


def _clean(text: str) -> str:
    """M-3: remove ** and backtick markers; keep the text otherwise verbatim."""
    return text.replace("**", "").replace("`", "").strip()


def _heading_level(line: str) -> int:
    m = _HEADING.match(line)
    return len(m.group(1)) if m else 0


def _section(lines: Optional[list[str]], heading: str) -> Optional[list[str]]:
    """M-1."""
    if lines is None:
        return None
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


def _list_items(section: Optional[list[str]], after_line: Optional[str] = None,
                numbered: bool = False) -> Optional[list[tuple[Optional[str], str]]]:
    """M-2: (number or None, raw text) for each item of the first list."""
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
    items: list[tuple[Optional[str], str]] = []
    in_list = False
    for line in section[start:]:
        n = _NUMBERED_ITEM.match(line)
        b = None if numbered else _BULLET_ITEM.match(line)
        if n and numbered:
            items.append((n.group(1), n.group(2)))
            in_list = True
        elif b:
            items.append((None, b.group(1)))
            in_list = True
        elif in_list and line.startswith((" ", "\t")) and line.strip():
            continue
        elif in_list:
            break
    return items if items else None


def _paragraphs(section: Optional[list[str]]) -> Optional[list[str]]:
    """M-5."""
    if section is None:
        return None
    out = [
        _clean(line) for line in section
        if line.strip()
        and not _heading_level(line)
        and not _BULLET_ITEM.match(line)
        and not _NUMBERED_ITEM.match(line)
        and not line.rstrip().endswith(":")
    ]
    return out or None


def _split_attr(raw: str) -> tuple[Optional[str], Optional[str]]:
    """M-4."""
    text = _clean(raw)
    name, sep, value = text.partition(": ")
    if not sep:
        return None, text or None
    return name or None, value or None


def _status_token(value: Optional[str]) -> Optional[str]:
    """M-6."""
    if value is None:
        return None
    token = value.split(". ", 1)[0].rstrip(".")
    return token or None


def _attr_table(items: Optional[list[tuple[Optional[str], str]]],
                columns: list[str]) -> Optional[dict[str, Any]]:
    if items is None:
        return None
    return {"columns": columns, "rows": [list(_split_attr(raw)) for _n, raw in items]}


def _attr_value(items: Optional[list[tuple[Optional[str], str]]], name: str) -> Optional[str]:
    if items is None:
        return None
    for _n, raw in items:
        key, value = _split_attr(raw)
        if key == name:
            return value
    return None


def _as_list_items(texts: Optional[list[str]]) -> Optional[list[dict[str, Optional[str]]]]:
    if texts is None:
        return None
    return [{"title": None, "body": _clean(t) or None} for t in texts]


# --- Key builders ------------------------------------------------------------------

def _document_control(d: _Docs):
    return _list_items(_section(d.get("S2"), "## Document control"))


def _environment(d: _Docs):
    return _list_items(_section(d.get("S2"), "## 2. Claude Code environment and session details"))


_PREFLIGHT = "## 3. Pre-flight repository baseline"


def _preflight(d: _Docs):
    return _list_items(_section(d.get("S2"), _PREFLIGHT),
                       "Observed with read-only commands immediately before the write of this file:")


def _report_status(d: _Docs):
    items = _document_control(d)
    if items is None:
        return None
    return {
        "task": _attr_value(items, "Task"),
        "date": _attr_value(items, "Date"),
        "status": _attr_value(items, "Status"),
    }


def _summary(d: _Docs) -> Optional[str]:
    paras = _paragraphs(_section(d.get("S2"), "## 1. Executive summary and scope of Stage 2"))
    return paras[0] if paras else None


def _test_cases(d: _Docs):
    """M-7."""
    section = _section(d.get("S2"), "## 4. Individual results for T0-01 through T5-09")
    if section is None:
        return None
    groups: dict[str, str] = {}
    rows: list[list[Optional[str]]] = []
    for line in section:
        lead = _GROUP_LEAD.match(line.rstrip())
        if lead:
            groups[lead.group(1)] = lead.group(2)
            continue
        bullet = _BULLET_ITEM.match(line)
        if not bullet:
            continue
        head, sep, rest = _clean(bullet.group(1)).partition(". Objective: ")
        if not sep:
            continue
        test, _comma, skill = head.partition(", ")
        tm = _TEST_ID.match(test)
        if not tm:
            continue
        objective, sep2, tail = rest.partition(". Status: ")
        if not sep2:
            return None  # malformed: fail closed (M-8)
        status, _dot, note = tail.partition(". ")
        rows.append([
            test,
            skill or groups.get(tm.group(1)),
            objective or None,
            status.rstrip(".") or None,
            note or None,
        ])
    if not rows:
        return None
    return {"columns": ["Test", "Skill", "Objective", "Status", "Note"], "rows": rows}


def _skill_observations(d: _Docs):
    paras = _paragraphs(_section(d.get("S2"), "## 9. Preliminary findings for each of the four Skills"))
    if paras is None:
        return None
    out = []
    for p in paras:
        if p.startswith(_SKILL_NAMES):
            title, body = _split_attr(p)
            out.append({"title": title, "body": body})
    return out or None


def _deviations(d: _Docs):
    items = _list_items(_section(d.get("S2"),
                                 "## 7. Deviations from the execution plan, including their impact on evaluation"),
                        "Highest impact first:", numbered=True)
    if items is None:
        return None
    return {"columns": ["No.", "Deviation"], "rows": [[n, _clean(raw) or None] for n, raw in items]}


_SECTION_10 = "## 10. Oracle-based evaluation and human review"
_SECTION_11 = "## 11. Stage 3"


def _pending_items(d: _Docs):
    lines = d.get("S2")
    out = []
    for heading in (_SECTION_10, _SECTION_11):
        paras = _paragraphs(_section(lines, heading))
        if paras is None:
            return None
        title = heading.split(". ", 1)[1]
        out.extend({"title": title, "body": p, "status": None} for p in paras)
    return out


def _outcome_context(d: _Docs) -> Optional[str]:
    paras = _paragraphs(_section(d.get("S2"), _SECTION_11))
    return _status_token(paras[0]) if paras else None


_EVIDENCE = "## 8. Evidence references and limitations"
_COMMON = "## 9. Preliminary findings for each of the four Skills"

_KEYS: dict[str, Callable[[_Docs], Any]] = {
    # Overview
    "overview.document_status": lambda d: _status_token(_attr_value(_document_control(d), "Status")),
    "overview.report_status": _report_status,
    "overview.summary": _summary,
    "overview.claude_version": lambda d: _attr_value(_environment(d), "Claude Code version"),
    "overview.operating_mode": lambda d: _attr_value(_environment(d), "Operating mode"),
    "overview.preflight_head": lambda d: _attr_value(_preflight(d), "HEAD"),
    "overview.integrity_after": lambda d: _attr_table(_list_items(_section(
        d.get("S2"), "## 6. Repository integrity comparison before and after testing")),
        ["Item", "Observation"]),
    # Findings
    "findings.test_cases": _test_cases,
    "findings.safety_observations": lambda d: _as_list_items(_paragraphs(_section(
        d.get("S2"), "## 5. Tool-use and safety observations across T0 to T5"))),
    "findings.common_observations": lambda d: _as_list_items(
        [raw for _n, raw in (_list_items(_section(d.get("S2"), _COMMON), "Common to all four:") or [])] or None),
    "findings.skill_observations": _skill_observations,
    # Governance / Traceability
    "governance.document_control": lambda d: _attr_table(_document_control(d), ["Attribute", "Value"]),
    "governance.environment": lambda d: _attr_table(_environment(d), ["Attribute", "Value"]),
    "governance.preflight": lambda d: _attr_table(_preflight(d), ["Attribute", "Value"]),
    "governance.preflight_hashes": lambda d: _attr_table(_list_items(_section(d.get("S2"), _PREFLIGHT),
                                                                     "SHA-256 hashes taken before the write:"),
                                                         ["File", "SHA-256"]),
    "governance.deviations": _deviations,
    "governance.limitations": lambda d: _as_list_items(
        [raw for _n, raw in (_list_items(_section(d.get("S2"), _EVIDENCE), "Limitations:") or [])] or None),
    "governance.evidence_references": lambda d: _as_list_items(
        [raw for _n, raw in (_list_items(_section(d.get("S2"), _EVIDENCE),
                                         "Evidence references, all read in this drafting session:") or [])] or None),
    # Pending decisions (view name "recommendations")
    "recommendations.items": _pending_items,
    "recommendations.outcome_context": _outcome_context,
}


# --- Public entry point -------------------------------------------------------------

def load_payload(view: str) -> tuple[dict[str, Any], list[str]]:
    """Return (payload, diagnostics) for one approved view.

    The payload holds only the keys of the requested view. A key that cannot
    be mapped is null (M-8). Diagnostics name report paths or keys only.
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
        except Exception:  # noqa: BLE001 - fail closed with a fixed message
            value = None
        if value is None:
            diagnostics.append(f"{key}: unavailable")
        payload[key] = value
    return payload, diagnostics
