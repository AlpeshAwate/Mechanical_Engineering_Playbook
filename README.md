# Design Review Kit — 3D Models & Drawings

A complete, ready-to-use process for reviewing and releasing CAD packages (3D models + 2D drawings) across all stages of a product design lifecycle.

**Scope:** Mechanical / product design (SolidWorks, Inventor, Creo, Fusion, NX, etc.)
**Team size:** 15+ people, multi-discipline + client/vendor involvement
**Lifecycle stages covered:** IFR → IFA → IFC → As-Built

---

## How to use this kit

1. **Read** `01_procedure/Design_Review_Procedure.md` end-to-end once — it explains the whole process.
2. **Run** each release using `02_checklists/` (designer self-check + checker + discipline + release gate).
3. **Record** every review using `03_templates/` (comment log, MoM, transmittal, NCR).
4. **Track** every package in `05_logs/Master_Release_Register.csv`.
5. Pin `04_flowchart/Design_Review_Flowchart.svg` in your team room / Confluence page.

---

## Folder map

| Folder | Contents |
|---|---|
| `01_procedure/` | The master SOP. The single source of truth. |
| `02_checklists/` | Printable, role-specific checklists for each review stage. |
| `03_templates/` | Comment log, transmittal, MoM, NCR/Deviation, kick-off email. |
| `04_flowchart/` | Visual one-pager of the end-to-end process flow. |
| `05_logs/` | Master register + sample comment log to copy per package. |

---

## Release stages at a glance

| Code | Name | Purpose | Gate Owner |
|---|---|---|---|
| **IFR** | Issued For Review | Internal multi-discipline review, ~60% maturity | Design Lead |
| **IFA** | Issued For Approval | Client/stakeholder approval, ~90% maturity | Project Manager |
| **IFC** | Issued For Construction / Manufacture | Frozen, released to shop/vendor, 100% | Engineering Manager |
| **AB**  | As-Built | Updated to reflect what was actually made/installed | Project Manager |

Optional intermediate revisions: **IFI** (Issued For Information), **IFQ** (Issued For Quotation), **IFT** (Issued For Tender).

---

## The 7-step review loop (every stage uses this)

1. **Prepare** — Designer freezes a snapshot, runs self-check, fills transmittal.
2. **Kick-off** — Lead nominates reviewers, sets due date, issues package.
3. **Review** — Each reviewer logs comments in the shared Comment Log.
4. **Consolidate** — Lead deduplicates and dispositions comments (Accept / Reject / Defer).
5. **Review Meeting** — Walk the model & drawings, agree dispositions, capture MoM.
6. **Back-check** — Designer implements; Checker verifies every closed comment.
7. **Sign-off & Release** — Title block signed, revision bumped, package distributed, register updated.

---

Maintained by: *Engineering — Design Quality*
Version: 1.0 · Last reviewed: 2026-05-21
