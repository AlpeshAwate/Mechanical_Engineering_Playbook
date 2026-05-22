#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
build.py — Static site generator for the Design Review Kit.

USAGE
    python build.py                     # build everything into docs/

REQUIREMENTS
    Python 3.8+. No third-party packages.

NOTES
    - Output goes to docs/ — this is what GitHub Pages serves.
    - Re-run after editing any source markdown / csv / svg.
    - The page registry below drives navigation, breadcrumbs,
      prev / next pagination and the search index.
"""

from __future__ import annotations
import os
import re
import json
import html
import csv
import shutil
from pathlib import Path

ROOT = Path(__file__).parent.resolve()
DOCS = ROOT / "docs"
DIAGRAMS_DIR = DOCS / "assets" / "diagrams"

VERSION = "1.0"
BUILD_DATE = "2026-05-21"

# =====================================================================
#   SITE STRUCTURE
#   Drives left nav, breadcrumb, prev/next, search index, section
#   landing pages.  Each page has: src (md/csv/None), out, title, num,
#   description, optional diagram(s) injected after the first heading.
# =====================================================================
SECTIONS = [
    {
        "id": "sop", "title": "Procedure",
        "intro": "The single source of truth — the SOP every release follows.",
        "pages": [
            {"src": "01_procedure/Design_Review_Procedure.md",
             "out": "sop/procedure.html",
             "title": "Design Review Procedure",
             "num": "ENG-SOP-DR-001",
             "description": "Master SOP — purpose, scope, roles, stages, gates, 7-step loop, change control.",
             "diagram": "review-loop",
             "diagram_extra": "gate-flow"},
        ],
    },
    {
        "id": "checklists", "title": "Checklists",
        "intro": "Role-specific, printable checklists for every review stage.",
        "pages": [
            {"src": None, "out": "checklists/index.html", "title": "Checklists",
             "num": "", "index": True,
             "description": "Index of every checklist by role and stage."},
            {"src": "02_checklists/01_Designer_Self_Check.md",
             "out": "checklists/designer-self-check.html",
             "title": "Designer Self-Check", "num": "01",
             "description": "Pre-IFR self-check the originator runs before handing to the Checker."},
            {"src": "02_checklists/02_Checker_Independent_Check.md",
             "out": "checklists/checker.html",
             "title": "Checker Independent Review", "num": "02",
             "description": "10-section independent review by a designer who is not the originator."},
            {"src": "02_checklists/03_Discipline_Manufacturing.md",
             "out": "checklists/manufacturing.html",
             "title": "Discipline · Manufacturing", "num": "03a",
             "description": "Process, tolerances, weldments, sheet metal, castings, additive."},
            {"src": "02_checklists/03_Discipline_Quality.md",
             "out": "checklists/quality.html",
             "title": "Discipline · Quality", "num": "03b",
             "description": "Inspectability, GD&T, tolerances, materials, marking, records."},
            {"src": "02_checklists/03_Discipline_Procurement.md",
             "out": "checklists/procurement.html",
             "title": "Discipline · Procurement", "num": "03c",
             "description": "BOM, AVL, lead time, standardisation, cost, compliance."},
            {"src": "02_checklists/03_Discipline_Service_Stress_Other.md",
             "out": "checklists/service-stress-other.html",
             "title": "Discipline · Service / Stress / Other", "num": "03d",
             "description": "Service, FEA, electrical, systems, safety — pick the relevant section."},
            {"src": "02_checklists/04_Release_Gate_IFR.md",
             "out": "checklists/gate-ifr.html",
             "title": "Gate · IFR", "num": "04a",
             "description": "Internal review gate. Owner: Design Lead."},
            {"src": "02_checklists/04_Release_Gate_IFA.md",
             "out": "checklists/gate-ifa.html",
             "title": "Gate · IFA", "num": "04b",
             "description": "Approval gate. Owner: Project Manager."},
            {"src": "02_checklists/04_Release_Gate_IFC.md",
             "out": "checklists/gate-ifc.html",
             "title": "Gate · IFC", "num": "04c",
             "description": "Final release to manufacture. Owner: Engineering Manager."},
            {"src": "02_checklists/04_Release_Gate_AsBuilt.md",
             "out": "checklists/gate-asbuilt.html",
             "title": "Gate · As-Built", "num": "04d",
             "description": "As-built deviation capture. Owner: Project Manager."},
            {"src": "02_checklists/05_GDT_Specific_Check.md",
             "out": "checklists/gdt-specific.html",
             "title": "GD&T Specific Check", "num": "05",
             "description": "Deep review for any drawing carrying GD&T — 8 sections + the 8 FCF questions."},
            {"src": "02_checklists/06_MBD_Release_Check.md",
             "out": "checklists/mbd-release.html",
             "title": "MBD Release Check", "num": "06",
             "description": "Additional gate for MBD releases — semantic PMI, Combined States, exports."},
            {"src": "02_checklists/RACI_Matrix.md",
             "out": "checklists/raci.html",
             "title": "RACI Matrix", "num": "·",
             "description": "Responsibility map across all roles for every SOP activity."},
        ],
    },
    {
        "id": "templates", "title": "Templates",
        "intro": "Process documents — copy and adapt for each release.",
        "pages": [
            {"src": None, "out": "templates/index.html", "title": "Templates",
             "num": "", "index": True,
             "description": "Index of every process template."},
            {"src": "03_templates/Comment_Log.csv",
             "out": "templates/comment-log.html",
             "title": "Comment Log", "num": "",
             "description": "Schema for the per-package comment log — one row per comment."},
            {"src": "03_templates/Transmittal.md",
             "out": "templates/transmittal.html",
             "title": "Transmittal", "num": "",
             "description": "Issue cover sheet listing every file with revision and PDM version."},
            {"src": "03_templates/Kickoff_Email.md",
             "out": "templates/kickoff-email.html",
             "title": "Kickoff Email", "num": "",
             "description": "Review kick-off email — links, deadlines, reviewers, scope."},
            {"src": "03_templates/MoM_Template.md",
             "out": "templates/mom.html",
             "title": "Meeting Minutes", "num": "",
             "description": "Review meeting minutes — attendees, dispositions, actions, gate decision."},
            {"src": "03_templates/Deviation_NCR.md",
             "out": "templates/deviation-ncr.html",
             "title": "Deviation / NCR", "num": "",
             "description": "Non-conformance report — disposition, impact, approvals."},
            {"src": "03_templates/ECN_ECO.md",
             "out": "templates/ecn-eco.html",
             "title": "ECN / ECO", "num": "",
             "description": "Engineering change notice — impact, mini review, approvals, release."},
        ],
    },
    {
        "id": "logs", "title": "Logs",
        "intro": "Master registers and example logs.",
        "pages": [
            {"src": None, "out": "logs/index.html", "title": "Logs",
             "num": "", "index": True,
             "description": "Index of the master registers and example logs."},
            {"src": "05_logs/Master_Release_Register.csv",
             "out": "logs/master-register.html",
             "title": "Master Release Register", "num": "",
             "description": "Authoritative list of every released package and its current status."},
            {"src": "05_logs/Sample_Comment_Log_per_Package.csv",
             "out": "logs/sample-comment-log.html",
             "title": "Sample Comment Log", "num": "",
             "description": "Empty per-package comment log to copy for each new package."},
        ],
    },
    {
        "id": "guides", "title": "Guides",
        "intro": "Deep reference — GD&T, MBD, excellence, tools, reading list.",
        "pages": [
            {"src": None, "out": "guides/index.html", "title": "Guides",
             "num": "", "index": True,
             "description": "Index of the long-form reference guides."},
            {"src": "06_guides/GDT_End_to_End_Process.md",
             "out": "guides/gdt-process.html",
             "title": "GD&T End-to-End Process", "num": "",
             "description": "10-step practical process from functional analysis to 4-layer verification.",
             "diagram": "datum-cascade",
             "diagram_extra": "gdt-decision-tree"},
            {"src": "06_guides/MBD_in_Creo_Best_Practice.md",
             "out": "guides/mbd.html",
             "title": "MBD in Creo", "num": "",
             "description": "Model-Based Definition best practice for Creo, plus a hybrid rollout plan.",
             "diagram": "mbd-stages"},
            {"src": "06_guides/Engineering_Excellence_Beyond_Basics.md",
             "out": "guides/excellence.html",
             "title": "Engineering Excellence", "num": "",
             "description": "8 pillars to move from Level 3 (Managed) to Level 5 (Industry-Leading)."},
            {"src": "06_guides/Maturity_Self_Assessment.md",
             "out": "guides/maturity-assessment.html",
             "title": "Maturity Self-Assessment", "num": "",
             "description": "310-point scored worksheet across the 8 pillars. Run annually."},
            {"src": "06_guides/Useful_Tools_for_Mechanical_Engineers.md",
             "out": "guides/tools.html",
             "title": "Useful Tools", "num": "",
             "description": "23-category curated 2026 toolbox — CAD, PDM, FEA, GD&T, AI, more."},
            {"src": "06_guides/Mastery_Reading_List.md",
             "out": "guides/reading-list.html",
             "title": "Mastery Reading List", "num": "",
             "description": "Tiered reading list — books, handbooks, standards, courses by career stage."},
        ],
    },
    {
        "id": "roadmap", "title": "Roadmap",
        "intro": "6-level mastery roadmap — L0 (Apprentice) → L5 (Principal).",
        "pages": [
            {"src": "07_roadmap/00_README_Roadmap.md",
             "out": "roadmap/index.html",
             "title": "Roadmap · Quick Start", "num": "",
             "description": "How to use the 6-level mastery roadmap.",
             "diagram": "maturity-ladder"},
            {"src": "07_roadmap/00_Mastery_Roadmap.md",
             "out": "roadmap/full.html",
             "title": "Full Roadmap L0 → L5", "num": "",
             "description": "The full journey — skills, books, tools, graduation tests, resume milestones."},
            {"src": "07_roadmap/assignments/L0_Assignments.md",
             "out": "roadmap/l0-assignments.html",
             "title": "L0 · Assignments", "num": "L0",
             "description": "Hex bolt, coffee mug, 4-bar linkage, reverse-engineering."},
            {"src": "07_roadmap/assignments/L1_Assignments.md",
             "out": "roadmap/l1-assignments.html",
             "title": "L1 · Assignments", "num": "L1",
             "description": "Shaft+bearing, sheet-metal, welded frame, DFM redesign."},
            {"src": "07_roadmap/assignments/L2_Assignments.md",
             "out": "roadmap/l2-assignments.html",
             "title": "L2 · Assignments", "num": "L2",
             "description": "GD&T worked example, FEA bracket, DFA, materials, lead a review."},
            {"src": "07_roadmap/assignments/L3_L4_L5_Engagements.md",
             "out": "roadmap/l3-l5-engagements.html",
             "title": "L3 · L4 · L5 · Engagements", "num": "L3+",
             "description": "Senior, Lead, Principal engagement briefs (months-long real projects)."},
            {"src": "07_roadmap/portfolio_templates/Assignment_Writeup_Template.md",
             "out": "roadmap/writeup-template.html",
             "title": "Writeup Template", "num": "",
             "description": "One-page portfolio entry per completed assignment."},
            {"src": "07_roadmap/portfolio_templates/Resume_Template.md",
             "out": "roadmap/resume-template.html",
             "title": "Resume Templates", "num": "",
             "description": "Level-by-level resume templates L0 to L5."},
            {"src": "07_roadmap/trackers/Personal_Progress_Tracker.md",
             "out": "roadmap/personal-tracker.html",
             "title": "Personal Tracker", "num": "",
             "description": "Your private record of assignments, books, tools, lessons."},
            {"src": "07_roadmap/trackers/Team_Progression_Board.md",
             "out": "roadmap/team-board.html",
             "title": "Team Progression Board", "num": "",
             "description": "Manager's view: coverage map, mentors, graduations, hiring pipeline."},
        ],
    },
    {
        "id": "vave", "title": "VAVE",
        "intro": "Value Analysis & Value Engineering — the 6-phase SAVE job plan.",
        "pages": [
            {"src": "08_vave/VAVE_Universal_Procedure.md",
             "out": "vave/index.html",
             "title": "VAVE · Universal Procedure", "num": "",
             "description": "The 6-phase SAVE International job plan + implementation audit.",
             "diagram": "vave-phases"},
            {"src": "08_vave/examples/Example_Bracket_VAVE.md",
             "out": "vave/example-bracket.html",
             "title": "Worked Example · Bracket", "num": "",
             "description": "End-to-end bracket VAVE case study with realised savings."},
            {"src": "08_vave/templates/Scope_Charter.md",
             "out": "vave/scope-charter.html",
             "title": "Scope Charter", "num": "",
             "description": "Workshop charter — scope, target, team, schedule, NRE."},
            {"src": "08_vave/templates/FAST_Diagram_Template.md",
             "out": "vave/fast-diagram.html",
             "title": "FAST Diagram", "num": "",
             "description": "Function Analysis System Technique — how to build the diagram."},
            {"src": "08_vave/templates/VAVE_Proposal_Sheet.md",
             "out": "vave/proposal-sheet.html",
             "title": "VAVE Proposal Sheet", "num": "",
             "description": "One-page per shortlisted idea for Steering Committee."},
            {"src": "08_vave/templates/VAVE_Report_Template.md",
             "out": "vave/report-template.html",
             "title": "VAVE Report", "num": "",
             "description": "Final workshop report structure."},
            {"src": "08_vave/templates/Baseline_Cost_Sheet.csv",
             "out": "vave/baseline-cost-sheet.html",
             "title": "Baseline Cost Sheet", "num": "",
             "description": "Per-part / per-feature cost breakdown."},
            {"src": "08_vave/templates/Function_Cost_Matrix.csv",
             "out": "vave/function-cost-matrix.html",
             "title": "Function-Cost Matrix", "num": "",
             "description": "Functions × cost allocation."},
            {"src": "08_vave/templates/Idea_Log.csv",
             "out": "vave/idea-log.html",
             "title": "Idea Log", "num": "",
             "description": "Phase 3 brainstorm capture."},
            {"src": "08_vave/templates/Decision_Matrix.csv",
             "out": "vave/decision-matrix.html",
             "title": "Decision Matrix", "num": "",
             "description": "Phase 4 weighted scoring."},
            {"src": "08_vave/templates/Killed_Ideas_Log.csv",
             "out": "vave/killed-ideas-log.html",
             "title": "Killed Ideas Log", "num": "",
             "description": "Rejected ideas with rationale — so they don't get re-proposed in 6 months."},
            {"src": "08_vave/templates/Implementation_Tracker.csv",
             "out": "vave/implementation-tracker.html",
             "title": "Implementation Tracker", "num": "",
             "description": "Accepted-idea tracking to realised savings."},
        ],
    },
    {
        "id": "gaps", "title": "Gap Analysis",
        "intro": "Honest reflection on what is still missing from this kit.",
        "pages": [
            {"src": "09_gap_analysis/What_We_Are_Missing.md",
             "out": "gaps/index.html",
             "title": "What We Are Missing", "num": "",
             "description": "Lifecycle, cross-cutting, people-OS, meta and domain gaps — with a build-next priority list."},
        ],
    },
]

# =====================================================================
#   MARKDOWN PARSER (minimal, no external deps)
# =====================================================================

def slugify(text: str) -> str:
    text = re.sub(r"<[^>]+>", "", text)
    text = re.sub(r"[*_`]", "", text)
    text = text.strip().lower()
    text = re.sub(r"[^\w\s\-]", "", text)
    text = re.sub(r"\s+", "-", text)
    return text.strip("-") or "section"


_INLINE_CODE = re.compile(r"`([^`\n]+)`")
_BOLD = re.compile(r"\*\*(.+?)\*\*")
_ITALIC = re.compile(r"(?<!\*)\*(?!\s)([^*\n]+?)(?<!\s)\*(?!\*)")
_LINK = re.compile(r"\[([^\]]+)\]\(([^)\s]+)(?:\s+\"[^\"]*\")?\)")
_AUTOLINK = re.compile(r"(?<!\]\()(?<!\")\bhttps?://[^\s)<>\"']+")


def _placeholder(s, store):
    store.append(s)
    return f"\x00{len(store)-1}\x00"


def inline_md(text: str, rewrite_link) -> str:
    """Inline-level markdown → HTML.  Escapes HTML before processing."""
    if text is None:
        return ""

    # Protect inline code, then escape, then re-insert
    codes: list = []
    def _save_code(m):
        return _placeholder(html.escape(m.group(1)), codes)
    text = _INLINE_CODE.sub(_save_code, text)

    # Escape remaining HTML
    text = html.escape(text)

    # Restore code placeholders
    text = re.sub(r"\x00(\d+)\x00", lambda m: f"<code>{codes[int(m.group(1))]}</code>", text)

    # Bold (must come before italic so ** doesn't match a single *)
    text = _BOLD.sub(r"<strong>\1</strong>", text)

    # Italic — both _foo_ and *foo* but only when balanced & no spaces
    text = _ITALIC.sub(r"<em>\1</em>", text)

    # Links — rewrite internal .md links via callback
    def _link_sub(m):
        label = m.group(1)
        url = m.group(2)
        url = rewrite_link(url)
        return f'<a href="{url}">{label}</a>'
    text = _LINK.sub(_link_sub, text)

    # Bare URLs (only when not already inside an href)
    text = _AUTOLINK.sub(lambda m: f'<a href="{m.group(0)}">{m.group(0)}</a>', text)

    return text


def parse_table_row(line: str) -> list:
    line = line.strip()
    if line.startswith("|"):
        line = line[1:]
    if line.endswith("|"):
        line = line[:-1]
    parts = [p.strip() for p in line.split("|")]
    return parts


_HEADING_RE = re.compile(r"^(#{1,6})\s+(.+?)\s*$")
_HR_RE = re.compile(r"^---+\s*$")
_TABLE_SEP_RE = re.compile(r"^\|?\s*:?-+:?(\s*\|\s*:?-+:?)+\s*\|?\s*$")
_LIST_ITEM_RE = re.compile(r"^(\s*)([-*+]|\d+\.)\s+(.*)$")
_TASK_RE = re.compile(r"^\[([ xX])\]\s+(.*)$")
_FENCE_RE = re.compile(r"^```(\w*)\s*$")
_BLOCKQUOTE_RE = re.compile(r"^>\s?(.*)$")


def md_to_html(md_text: str, rewrite_link, headings_out: list) -> str:
    """Convert markdown to HTML.  Populates headings_out with [(level, slug, text)].

    Supports: headings, paragraphs, bullet + numbered lists (with nesting and
    task-list checkboxes), fenced code blocks, blockquotes, tables, hr.
    """
    lines = md_text.replace("\r\n", "\n").replace("\r", "\n").split("\n")
    out = []
    i = 0
    n = len(lines)

    def render_inline(s):
        return inline_md(s, rewrite_link)

    seen_slugs = {}
    def make_slug(text):
        base = slugify(text)
        if base in seen_slugs:
            seen_slugs[base] += 1
            return f"{base}-{seen_slugs[base]}"
        seen_slugs[base] = 0
        return base

    def parse_list(start_idx, base_indent):
        """Return (html_string, next_idx).  Handles nested lists."""
        items = []
        current = None
        idx = start_idx
        list_kind = None  # 'ul' or 'ol'
        is_task_list = False
        while idx < n:
            ln = lines[idx]
            if not ln.strip():
                # blank line — peek next line to see if list continues
                nxt = idx + 1
                while nxt < n and not lines[nxt].strip():
                    nxt += 1
                if nxt < n:
                    m = _LIST_ITEM_RE.match(lines[nxt])
                    if m and len(m.group(1)) >= base_indent:
                        idx = nxt
                        continue
                break
            m = _LIST_ITEM_RE.match(ln)
            if not m:
                break
            indent = len(m.group(1))
            marker = m.group(2)
            content = m.group(3)
            if indent < base_indent:
                break
            kind = "ol" if marker[0].isdigit() else "ul"
            if list_kind is None:
                list_kind = kind
            if indent > base_indent:
                # nested list — attach to current item
                if current is not None:
                    nested_html, idx = parse_list(idx, indent)
                    current["children"].append(nested_html)
                    continue
            # New item at this level
            task_m = _TASK_RE.match(content)
            task_state = None
            if task_m:
                is_task_list = True
                task_state = task_m.group(1).strip().lower() == "x"
                content = task_m.group(2)
            current = {"content": content, "task": task_state, "children": []}
            items.append(current)
            idx += 1
            # Consume continuation lines for this item
            while idx < n:
                cl = lines[idx]
                if not cl.strip():
                    break
                m2 = _LIST_ITEM_RE.match(cl)
                if m2:
                    break
                if cl.startswith(" " * (base_indent + 2)) or cl.startswith("\t"):
                    current["content"] += " " + cl.strip()
                    idx += 1
                else:
                    break

        # Render
        ul_class = ' class="task-list"' if is_task_list else ""
        s = f"<{list_kind}{ul_class}>"
        for it in items:
            li_class = ""
            if it["task"] is True:
                li_class = ' class="checked"'
            elif it["task"] is False:
                li_class = ""  # task-list li without checked class
            s += f"<li{li_class}>{render_inline(it['content'])}"
            for child in it["children"]:
                s += child
            s += "</li>"
        s += f"</{list_kind}>"
        return s, idx

    while i < n:
        line = lines[i]

        # Fenced code block
        m = _FENCE_RE.match(line)
        if m:
            i += 1
            code = []
            while i < n and not lines[i].startswith("```"):
                code.append(lines[i])
                i += 1
            i += 1  # consume closing fence
            out.append('<pre><code>' + html.escape("\n".join(code)) + '</code></pre>')
            continue

        # Heading
        m = _HEADING_RE.match(line)
        if m:
            level = len(m.group(1))
            text = m.group(2).strip()
            slug = make_slug(text)
            headings_out.append((level, slug, re.sub(r"[*_`]", "", text)))
            rendered = render_inline(text)
            anchor = '' if level == 1 else f' <a class="anchor" href="#{slug}" aria-label="Link to section">#</a>'
            out.append(f'<h{level} id="{slug}">{rendered}{anchor}</h{level}>')
            i += 1
            continue

        # Horizontal rule
        if _HR_RE.match(line):
            out.append("<hr>")
            i += 1
            continue

        # Table
        if "|" in line and i + 1 < n and _TABLE_SEP_RE.match(lines[i + 1]):
            header_cells = parse_table_row(line)
            i += 2
            body_rows = []
            while i < n and "|" in lines[i] and lines[i].strip():
                body_rows.append(parse_table_row(lines[i]))
                i += 1
            tbl = ['<div class="table-wrap"><table>']
            tbl.append("<thead><tr>")
            for c in header_cells:
                tbl.append(f"<th>{render_inline(c)}</th>")
            tbl.append("</tr></thead>")
            tbl.append("<tbody>")
            for row in body_rows:
                # pad / truncate to header length
                if len(row) < len(header_cells):
                    row = row + [""] * (len(header_cells) - len(row))
                tbl.append("<tr>")
                for c in row[: len(header_cells)]:
                    tbl.append(f"<td>{render_inline(c)}</td>")
                tbl.append("</tr>")
            tbl.append("</tbody></table></div>")
            out.append("".join(tbl))
            continue

        # Blockquote
        if line.startswith(">"):
            quote_lines = []
            while i < n and lines[i].startswith(">"):
                quote_lines.append(_BLOCKQUOTE_RE.match(lines[i]).group(1))
                i += 1
            # Recursively parse the quoted content as markdown
            inner = md_to_html("\n".join(quote_lines), rewrite_link, [])
            out.append(f"<blockquote>{inner}</blockquote>")
            continue

        # List
        if _LIST_ITEM_RE.match(line):
            indent = len(_LIST_ITEM_RE.match(line).group(1))
            list_html, i = parse_list(i, indent)
            out.append(list_html)
            continue

        # Blank line
        if not line.strip():
            i += 1
            continue

        # Paragraph
        para_lines = [line]
        i += 1
        while i < n and lines[i].strip() \
                and not _HEADING_RE.match(lines[i]) \
                and not _HR_RE.match(lines[i]) \
                and not _FENCE_RE.match(lines[i]) \
                and not _LIST_ITEM_RE.match(lines[i]) \
                and not lines[i].startswith(">") \
                and not ("|" in lines[i] and i + 1 < n and _TABLE_SEP_RE.match(lines[i + 1])):
            para_lines.append(lines[i])
            i += 1
        text = " ".join(p.strip() for p in para_lines)
        out.append(f"<p>{render_inline(text)}</p>")

    return "\n".join(out)


# =====================================================================
#   CSV  →  HTML table
# =====================================================================

def csv_to_html(csv_path: Path) -> tuple:
    """Return (title_text, html_block, body_text_for_search)."""
    with open(csv_path, "r", encoding="utf-8", newline="") as f:
        reader = csv.reader(f)
        rows = [row for row in reader if any(c.strip() for c in row)]
    if not rows:
        return ("(empty)", "<p class='muted'>Empty file.</p>", "")

    title = csv_path.stem.replace("_", " ")
    header = rows[0]
    body = rows[1:]

    parts = ['<div class="table-wrap"><table>']
    parts.append("<thead><tr>")
    for c in header:
        parts.append(f"<th>{html.escape(c)}</th>")
    parts.append("</tr></thead><tbody>")
    for r in body:
        if len(r) < len(header):
            r = r + [""] * (len(header) - len(r))
        parts.append("<tr>")
        for c in r[: len(header)]:
            parts.append(f"<td>{html.escape(c)}</td>")
        parts.append("</tr>")
    parts.append("</tbody></table></div>")
    body_text = " ".join(" ".join(r) for r in [header] + body)
    return (title, "".join(parts), body_text)


# =====================================================================
#   LINK REWRITING — turn source-relative MD links into site links
# =====================================================================

def build_src_to_out_map() -> dict:
    m = {}
    for sec in SECTIONS:
        for p in sec["pages"]:
            if p.get("src"):
                m[p["src"]] = p["out"]
    return m


def rewrite_link_factory(current_out: str, src_to_out: dict):
    """Return a function that rewrites a single URL string.

    Internal markdown links (matching a known source) become relative
    paths from current_out to the target page.  Anything starting with
    http/mailto/# is left alone.  Unknown internal paths are left alone.
    """
    current_dir = (Path("docs") / current_out).parent

    def _relpath(target_out: str) -> str:
        target = Path("docs") / target_out
        try:
            rel = os.path.relpath(target, current_dir).replace(os.sep, "/")
        except ValueError:
            rel = target_out
        return rel

    def rewrite(url: str) -> str:
        if not url:
            return url
        if url.startswith(("http://", "https://", "mailto:", "tel:", "#", "/")):
            return url
        # Strip query/anchor
        anchor = ""
        if "#" in url:
            url_path, anchor = url.split("#", 1)
            anchor = "#" + anchor
        else:
            url_path = url
        # Normalise — resolve relative paths from the SOURCE position is hard;
        # we treat the URL as a path relative to the project root.
        url_path_norm = url_path.replace("\\", "/").lstrip("./")
        if url_path_norm in src_to_out:
            return _relpath(src_to_out[url_path_norm]) + anchor
        # Try with backslash variants
        for src, out in src_to_out.items():
            if Path(src).as_posix() == url_path_norm:
                return _relpath(out) + anchor
        # SVG references — copy the file across if it's under 04_flowchart or 06_guides
        if url_path_norm.endswith(".svg"):
            src_file = ROOT / url_path_norm
            if src_file.exists():
                dest = DIAGRAMS_DIR / src_file.name
                dest.parent.mkdir(parents=True, exist_ok=True)
                if not dest.exists():
                    shutil.copyfile(src_file, dest)
                return _relpath(f"assets/diagrams/{src_file.name}") + anchor
        return url

    return rewrite


# =====================================================================
#   TEMPLATE
# =====================================================================

def base_path_for(current_out: str) -> str:
    """Return a relative URL prefix that points to the docs/ root from a page."""
    depth = current_out.count("/")
    return "../" * depth if depth else ""


def render_nav(current_out: str) -> str:
    base = base_path_for(current_out)
    parts = []
    # Home link
    parts.append('<div class="nav-section">')
    parts.append('<span class="nav-section-title">Overview</span>')
    parts.append('<ul class="nav-list">')
    active = ' class="active"' if current_out == "index.html" else ""
    parts.append(f'<li><a href="{base}index.html"{active}><span class="nav-num">·</span>Home</a></li>')
    parts.append('</ul></div>')

    for sec in SECTIONS:
        parts.append('<div class="nav-section">')
        parts.append(f'<span class="nav-section-title">{html.escape(sec["title"])}</span>')
        parts.append('<ul class="nav-list">')
        for p in sec["pages"]:
            active = ' class="active"' if current_out == p["out"] else ""
            num = html.escape(p.get("num") or "·")
            title = html.escape(p["title"])
            href = base + p["out"]
            parts.append(f'<li><a href="{href}"{active}><span class="nav-num">{num}</span>{title}</a></li>')
        parts.append('</ul></div>')
    return "\n".join(parts)


def render_toc(headings: list) -> str:
    """headings: list of (level, slug, text). Only level 2-3 shown."""
    items = [h for h in headings if 2 <= h[0] <= 3]
    if not items:
        return ""
    parts = ['<aside class="toc-rail">',
             '<div class="toc-label">On this page</div>',
             '<ul class="toc-list">']
    for level, slug, text in items:
        cls = "toc-h2" if level == 2 else "toc-h3"
        parts.append(f'<li class="{cls}"><a href="#{slug}">{html.escape(text)}</a></li>')
    parts.append('</ul></aside>')
    return "\n".join(parts)


def render_breadcrumb(section_title: str, page_title: str, current_out: str) -> str:
    base = base_path_for(current_out)
    if current_out == "index.html":
        return f'<nav class="breadcrumb">DESIGN REVIEW KIT</nav>'
    return (f'<nav class="breadcrumb">'
            f'<a href="{base}index.html">Kit</a><span class="sep">/</span>'
            f'<span>{html.escape(section_title)}</span>'
            f'<span class="sep">/</span>'
            f'<span>{html.escape(page_title)}</span>'
            f'</nav>')


def render_pagination(prev_page, next_page, current_out: str) -> str:
    if not prev_page and not next_page:
        return ""
    base = base_path_for(current_out)
    parts = ['<nav class="pagination">']
    if prev_page:
        parts.append(f'<a class="prev" href="{base}{prev_page["out"]}">'
                     f'<span class="pag-label">Previous</span>'
                     f'<span class="pag-title">{html.escape(prev_page["title"])}</span></a>')
    if next_page:
        parts.append(f'<a class="next" href="{base}{next_page["out"]}">'
                     f'<span class="pag-label">Next</span>'
                     f'<span class="pag-title">{html.escape(next_page["title"])}</span></a>')
    parts.append('</nav>')
    return "\n".join(parts)


PAGE_TEMPLATE = """<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="theme-color" content="#ffffff">
<title>{title_tag}</title>
<meta name="description" content="{description}">
<link rel="stylesheet" href="{base}assets/css/main.css">
<link rel="stylesheet" href="{base}assets/css/print.css" media="print">
<link rel="icon" href="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 32 32'%3E%3Crect width='32' height='32' fill='%23000'/%3E%3Ctext x='16' y='22' font-family='monospace' font-size='14' font-weight='600' text-anchor='middle' fill='%23fff'%3EDR%3C/text%3E%3C/svg%3E">
</head>
<body data-base-path="{base}">
<header class="site-header">
  <div class="brand">
    <span class="brand-mark">DR</span>
    <a href="{base}index.html">Design Review Kit</a>
  </div>
  <div class="header-mid">{section_label}</div>
  <div class="header-actions">
    <button class="menu-toggle" type="button" aria-expanded="false" aria-controls="nav-rail">Menu</button>
    <button class="search-trigger" type="button" aria-haspopup="dialog">
      <svg width="14" height="14" viewBox="0 0 16 16" fill="none" stroke="currentColor" stroke-width="1.5" aria-hidden="true"><circle cx="7" cy="7" r="5"/><line x1="11" y1="11" x2="14.5" y2="14.5"/></svg>
      <span class="placeholder">Search</span>
      <span class="kbd">Ctrl K</span>
    </button>
  </div>
</header>
<div class="nav-backdrop"></div>
<div class="page{page_cls}">
  <aside class="nav-rail" id="nav-rail" aria-label="Site navigation">
    {nav}
  </aside>
  <main class="content" id="content">
    {breadcrumb}
    <article>
      {body}
    </article>
    {pagination}
  </main>
  {toc}
</div>
<footer class="site-footer">
  <div>Design Review Kit · v{version} · Built {build_date}</div>
  <div><a href="{base}gaps/index.html">Gap analysis</a> · <a href="{base}index.html">Home</a></div>
</footer>

<div class="search-overlay" role="dialog" aria-label="Search">
  <div class="search-panel">
    <input class="search-input" type="search" placeholder="Search the kit…" autocomplete="off" spellcheck="false">
    <div class="search-results"></div>
    <div class="search-hint">
      <span><span class="kbd">↑↓</span>navigate <span class="kbd">↵</span>open <span class="kbd">Esc</span>close</span>
      <span><span class="kbd">Ctrl K</span>open anywhere</span>
    </div>
  </div>
</div>

<script src="{base}assets/js/site.js" defer></script>
<script src="{base}assets/js/search.js" defer></script>
</body>
</html>
"""


def wrap_page(*, current_out, title, description, section_title, body_html,
              headings, prev_page, next_page) -> str:
    base = base_path_for(current_out)
    nav = render_nav(current_out)
    toc = render_toc(headings)
    breadcrumb = render_breadcrumb(section_title, title, current_out)
    pagination = render_pagination(prev_page, next_page, current_out)
    page_cls = "" if toc else " no-toc"
    section_label = section_title.upper() if section_title else ""
    title_tag = title if current_out == "index.html" else f"{title} · Design Review Kit"
    return PAGE_TEMPLATE.format(
        title_tag=html.escape(title_tag),
        description=html.escape(description or ""),
        base=base,
        section_label=html.escape(section_label),
        page_cls=page_cls,
        nav=nav,
        breadcrumb=breadcrumb,
        body=body_html,
        pagination=pagination,
        toc=toc,
        version=VERSION,
        build_date=BUILD_DATE,
    )


# =====================================================================
#   DIAGRAM INJECTION
# =====================================================================

def load_diagram(name: str) -> str:
    """Read a diagram SVG file and return its content wrapped in .diagram block."""
    p = DIAGRAMS_DIR / f"{name}.svg"
    if not p.exists():
        return ""
    svg = p.read_text(encoding="utf-8")
    # Strip XML decl if any
    svg = re.sub(r"<\?xml[^>]+\?>", "", svg).strip()
    caption_map = {
        "review-loop": "FIG. 1 · The 7-step review loop",
        "gate-flow": "FIG. 2 · Release stage progression",
        "datum-cascade": "FIG. 3 · Datum cascade from assembly to part",
        "mbd-stages": "FIG. 4 · MBD adoption stages",
        "vave-phases": "FIG. 5 · SAVE 6-phase job plan",
        "maturity-ladder": "FIG. 6 · Mastery ladder L0 → L5",
        "comment-categories": "FIG. 7 · Comment categories and what they block",
        "gdt-decision-tree": "FIG. 8 · GD&T symbol decision tree",
    }
    cap = caption_map.get(name, "")
    return f'<figure class="diagram">{svg}<figcaption class="diagram-caption">{cap}</figcaption></figure>'


def inject_diagrams(body_html: str, page: dict) -> str:
    """Insert configured diagrams after the first H1 in the body."""
    diagrams = []
    for key in ("diagram", "diagram_extra"):
        name = page.get(key)
        if name:
            d = load_diagram(name)
            if d:
                diagrams.append(d)
    if not diagrams:
        return body_html
    # Insert after the first </h1>; else prepend
    block = "\n".join(diagrams)
    idx = body_html.find("</h1>")
    if idx >= 0:
        end = idx + len("</h1>")
        return body_html[:end] + "\n" + block + "\n" + body_html[end:]
    return block + "\n" + body_html


# =====================================================================
#   PAGE RENDERING
# =====================================================================

def flatten_pages() -> list:
    flat = []
    for sec in SECTIONS:
        for p in sec["pages"]:
            flat.append({**p, "section_title": sec["title"], "section_id": sec["id"],
                         "section_intro": sec.get("intro", "")})
    return flat


def render_section_index(section: dict, current_out: str) -> tuple:
    """Build the body HTML for a section landing page.  Returns (body, headings)."""
    body = []
    body.append(f'<h1 id="top">{html.escape(section["title"])}</h1>')
    if section.get("intro"):
        body.append(f'<p class="lede">{html.escape(section["intro"])}</p>')
    body.append('<div class="card-grid">')
    base = base_path_for(current_out)
    for p in section["pages"]:
        if p.get("index"):
            continue
        href = base + p["out"]
        num = html.escape(p.get("num") or "")
        title = html.escape(p["title"])
        desc = html.escape(p.get("description") or "")
        body.append(
            f'<a class="card" href="{href}">'
            f'<span class="card-num">{num}</span>'
            f'<h3 class="card-title">{title}</h3>'
            f'<p class="card-desc">{desc}</p>'
            f'</a>'
        )
    body.append('</div>')
    return ("\n".join(body), [(1, "top", section["title"])])


def render_home(src_to_out: dict) -> str:
    """Custom home page HTML."""
    base = ""  # home is at root

    sections_html = []
    for sec in SECTIONS:
        cards = []
        # link to section landing if exists, else to first page
        first = next((p for p in sec["pages"] if p.get("index")), sec["pages"][0])
        cards.append(
            f'<a class="card" href="{first["out"]}">'
            f'<span class="card-num">{html.escape(sec["title"]).upper()}</span>'
            f'<h3 class="card-title">{html.escape(sec["pages"][0]["title"] if sec["pages"][0].get("index") else sec["title"])}</h3>'
            f'<p class="card-desc">{html.escape(sec.get("intro",""))}</p>'
            f'</a>'
        )
        for p in sec["pages"]:
            if p.get("index"):
                continue
            num = html.escape(p.get("num") or "·")
            title = html.escape(p["title"])
            desc = html.escape(p.get("description") or "")
            cards.append(
                f'<a class="card" href="{p["out"]}">'
                f'<span class="card-num">{num}</span>'
                f'<h3 class="card-title">{title}</h3>'
                f'<p class="card-desc">{desc}</p>'
                f'</a>'
            )
        sections_html.append(
            f'<section><h2 id="{sec["id"]}">{html.escape(sec["title"])}</h2>'
            f'<p class="muted">{html.escape(sec.get("intro",""))}</p>'
            f'<div class="card-grid">{"".join(cards)}</div></section>'
        )

    review_loop = load_diagram("review-loop")
    gate_flow = load_diagram("gate-flow")

    body = f'''
<section class="hero">
  <div class="eyebrow">DESIGN REVIEW KIT · v{VERSION} · {BUILD_DATE}</div>
  <h1>A daily reference for releasing mechanical drawings &amp; models cleanly.</h1>
  <p class="lede">A complete, opinionated operating system for 3D models and 2D drawings — SOP, checklists, templates, GD&amp;T, MBD, VAVE, and a 6-level mastery roadmap. Built for engineers who release packages on real projects.</p>
  <div class="callout">
    <div class="callout-label">5-MINUTE START</div>
    <ol>
      <li>Read the <a href="sop/procedure.html">SOP</a> end-to-end once.</li>
      <li>Run each release using the <a href="checklists/index.html">checklists</a>.</li>
      <li>Record every review with the <a href="templates/index.html">templates</a>.</li>
      <li>Track every package in the <a href="logs/master-register.html">Master Release Register</a>.</li>
    </ol>
  </div>
</section>

<section>
  <h2 id="loop">The 7-step review loop</h2>
  <p>Every release uses the same loop — only the reviewers and the gate owner change.</p>
  {review_loop}
</section>

<section>
  <h2 id="stages">Release stages</h2>
  <p>Packages progress through four release stages. Maturity rises; gate ownership shifts.</p>
  {gate_flow}
</section>

{"".join(sections_html)}
'''
    return wrap_page(
        current_out="index.html",
        title="Design Review Kit",
        description="A complete operating system for releasing 3D models and 2D drawings — SOP, checklists, templates, GD&T, MBD, VAVE, and a mastery roadmap.",
        section_title="",
        body_html=body,
        headings=[(2, "loop", "The 7-step review loop"),
                  (2, "stages", "Release stages")]
                  + [(2, s["id"], s["title"]) for s in SECTIONS],
        prev_page=None,
        next_page={"out": SECTIONS[0]["pages"][0]["out"], "title": SECTIONS[0]["pages"][0]["title"]},
    )


# =====================================================================
#   SEARCH INDEX
# =====================================================================

def strip_html_for_search(s: str) -> str:
    s = re.sub(r"<script.*?</script>", "", s, flags=re.S)
    s = re.sub(r"<style.*?</style>", "", s, flags=re.S)
    s = re.sub(r"<[^>]+>", " ", s)
    s = html.unescape(s)
    s = re.sub(r"\s+", " ", s).strip()
    return s


# =====================================================================
#   MAIN BUILD
# =====================================================================

def main():
    print("Building Design Review Kit site...")
    DOCS.mkdir(exist_ok=True)
    DIAGRAMS_DIR.mkdir(parents=True, exist_ok=True)

    # Copy any SVGs from the source kit folders into docs/assets/diagrams
    for src_svg in ROOT.rglob("*.svg"):
        try:
            rel = src_svg.relative_to(ROOT)
        except ValueError:
            continue
        # Skip those already in docs/
        if rel.parts and rel.parts[0] == "docs":
            continue
        dest = DIAGRAMS_DIR / src_svg.name
        if not dest.exists():
            shutil.copyfile(src_svg, dest)
            print(f"  copied {rel} -> assets/diagrams/")

    flat = flatten_pages()
    src_to_out = build_src_to_out_map()
    search_index = []

    # Render the home page
    home_html = render_home(src_to_out)
    (DOCS / "index.html").write_text(home_html, encoding="utf-8")
    search_index.append({
        "title": "Design Review Kit — Home",
        "section": "Overview",
        "url": "index.html",
        "body": strip_html_for_search(home_html)[:1200],
    })

    # Render each page
    for i, page in enumerate(flat):
        prev_page = flat[i - 1] if i > 0 else None
        next_page = flat[i + 1] if i < len(flat) - 1 else None
        out_path = DOCS / page["out"]
        out_path.parent.mkdir(parents=True, exist_ok=True)

        if page.get("index"):
            # Section landing page
            section = next(s for s in SECTIONS if s["id"] == page["section_id"])
            body_html, headings = render_section_index(section, page["out"])
            description = section.get("intro", page["title"])
        elif page["src"] and page["src"].endswith(".csv"):
            csv_title, body_html, body_text = csv_to_html(ROOT / page["src"])
            body_html = (f'<h1 id="top">{html.escape(page["title"])}</h1>'
                         f'<p class="lede">{html.escape(page.get("description",""))}</p>'
                         f'{body_html}')
            headings = [(1, "top", page["title"])]
            description = page.get("description") or page["title"]
        else:
            md_text = (ROOT / page["src"]).read_text(encoding="utf-8")
            rewrite = rewrite_link_factory(page["out"], src_to_out)
            headings = []
            body_html = md_to_html(md_text, rewrite, headings)
            body_html = inject_diagrams(body_html, page)
            description = page.get("description") or page["title"]

        html_doc = wrap_page(
            current_out=page["out"],
            title=page["title"],
            description=description,
            section_title=page["section_title"],
            body_html=body_html,
            headings=headings,
            prev_page=prev_page,
            next_page=next_page,
        )
        out_path.write_text(html_doc, encoding="utf-8")

        # Search index entry
        search_index.append({
            "title": page["title"],
            "section": page["section_title"],
            "url": page["out"],
            "body": strip_html_for_search(body_html)[:1500],
        })

        # Sub-headings as their own searchable entries (boosted)
        for level, slug, text in headings:
            if level >= 2 and len(text) > 3:
                search_index.append({
                    "title": text,
                    "section": f'{page["section_title"]} · {page["title"]}',
                    "url": f'{page["out"]}#{slug}',
                    "body": "",
                })

    # Write search index
    (DOCS / "assets" / "search-index.json").write_text(
        json.dumps(search_index, ensure_ascii=False), encoding="utf-8")

    # 404 page
    not_found = wrap_page(
        current_out="404.html",
        title="Not found",
        description="Page not found.",
        section_title="",
        body_html='<h1>Page not found</h1><p>That page does not exist. Try the <a href="index.html">home page</a> or <a href="#" onclick="document.querySelector(\'.search-trigger\').click(); return false;">search</a>.</p>',
        headings=[],
        prev_page=None,
        next_page=None,
    )
    (DOCS / "404.html").write_text(not_found, encoding="utf-8")

    # .nojekyll so GitHub Pages serves underscore/dotted paths as-is
    (DOCS / ".nojekyll").write_text("", encoding="utf-8")

    print(f"  wrote {len(flat) + 2} HTML pages and a search index with {len(search_index)} entries")
    print(f"  output: {DOCS}")
    print("Done.")


if __name__ == "__main__":
    main()
