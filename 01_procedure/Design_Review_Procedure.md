# Design Review Procedure — 3D Models & Drawings
**Document ID:** ENG-SOP-DR-001
**Revision:** 1.0
**Effective Date:** 2026-05-21
**Owner:** Engineering Manager
**Applies to:** All mechanical 3D models, assemblies, and 2D drawings released by the Engineering team.

---

## 1. Purpose

To ensure every drawing package released by the team is:
- **Correct** — geometry, dimensions, tolerances, BOM and metadata are right.
- **Compliant** — meets internal standards, customer specs, and applicable codes (ASME Y14.5, ISO 128/1101, company drafting standard).
- **Constructible / Manufacturable** — can actually be made, assembled, inspected, and maintained.
- **Traceable** — every change is reviewed, approved, recorded, and reversible.

## 2. Scope

Covers all CAD deliverables: part models, assemblies, weldments, sheet-metal, drawings, BOMs, exploded views, exported neutral files (STEP/IGES/JT), and PDFs. Applies from concept freeze through As-Built.

## 3. Definitions

| Term | Meaning |
|---|---|
| **Package** | A bundle of related models + drawings + BOM + transmittal released together under one revision. |
| **IFR / IFA / IFC / AB** | Issued For Review / Approval / Construction-Manufacture / As-Built. |
| **Originator** | The designer/engineer who created or modified the deliverable. |
| **Checker** | Independent designer who verifies the work, peer of equal or higher seniority. |
| **Discipline Reviewer** | SME from another function (Mfg, Quality, Service, Procurement, Stress, Electrical, etc.). |
| **Approver** | Person with delegated authority to sign the title block at a given stage. |
| **Comment** | A single, actionable observation logged against a specific item. |
| **Disposition** | The decision on a comment: Accept / Reject / Defer / Duplicate. |
| **Back-check** | Verification that an accepted comment has been correctly implemented. |
| **Hold** | A marker on a drawing indicating an unresolved item; no IFC release may contain Holds. |

## 4. Roles & Responsibilities (Summary)

See `02_checklists/RACI_Matrix.md` for the full matrix.

- **Originator (Designer)** — Produces work, runs self-check, addresses comments, back-checks.
- **Checker** — Independent technical check against checklist. Cannot be the originator.
- **Design Lead** — Owns the package, runs the review, dispositions comments, IFR gate owner.
- **Discipline Reviewers** — Mfg Engineering, Quality, Procurement, Service, Stress/FEA, Electrical, Systems.
- **Project Manager** — Schedules releases, manages client interface, IFA gate owner.
- **Engineering Manager** — Final technical authority, IFC gate owner.
- **Document Controller** — Issues revisions, distributes, maintains master register, archives.
- **Client / Vendor (where applicable)** — Reviews at IFA, provides written approval.

## 5. Release Stages

### 5.1 IFR — Issued For Review
- **Maturity target:** ~60%. Major geometry frozen; non-critical details may be approximate.
- **Purpose:** Internal multi-discipline review to find issues *early*.
- **Reviewers:** Checker + all relevant disciplines.
- **Exit criteria:** All Category A & B comments closed or formally deferred; Lead signs off.

### 5.2 IFA — Issued For Approval
- **Maturity target:** ~90%. Detail-complete; BOM costed; all internal comments closed.
- **Purpose:** Formal stakeholder/client approval.
- **Reviewers:** Project Manager + Client/Sponsor + Engineering Manager.
- **Exit criteria:** Written client approval received; only cosmetic comments remain.

### 5.3 IFC — Issued For Construction / Manufacture
- **Maturity target:** 100%. Zero Holds, zero open Category A/B comments.
- **Purpose:** Frozen baseline released to shop floor, vendors, fabricators.
- **Reviewers:** Engineering Manager final sign-off; Mfg/Procurement re-confirm.
- **Exit criteria:** All sign-offs in title block; package locked in PLM/PDM; distributed via controlled transmittal.

### 5.4 AB — As-Built
- **Trigger:** Manufacturing/installation complete; field redlines collected.
- **Purpose:** Capture deviations between IFC and what was actually built.
- **Reviewers:** Originator + Mfg/Field + QA.
- **Exit criteria:** Redlines incorporated, deviations linked to NCRs/ECNs, archived as final record.

### 5.5 Optional intermediate issues
| Code | Use |
|---|---|
| IFI | Issued For Information (no action expected) |
| IFQ | Issued For Quotation (to vendors for pricing only) |
| IFT | Issued For Tender |
| IFP | Issued For Prototype |

## 6. Revision Numbering Convention

- **Pre-release internal drafts:** `A`, `B`, `C` … (lowercase block letters in working folder only).
- **Released to stakeholders:** `0`, `1`, `2` … with stage suffix in the issue field, e.g. *Rev 0 — IFR*, *Rev 1 — IFA*, *Rev 2 — IFC*.
- **Post-IFC changes:** new integer revision + ECN reference. Never edit a released revision.
- **As-Built:** suffix `-AB`, e.g. *Rev 3-AB*.

Every revision change MUST be accompanied by:
1. Revision block entry on the drawing (Rev, Date, Description, By, Chk, App).
2. ECN/ECO number for any post-IFC change.
3. Updated Master Release Register entry.

## 7. The 7-Step Review Loop

Used identically at every stage; only the reviewer list and gate owner change.

### Step 1 — Prepare (Originator, T-5 days)
1. Freeze a working snapshot in PDM; bump to next draft letter.
2. Run **Designer Self-Check** (`02_checklists/01_Designer_Self_Check.md`). Sign and attach.
3. Generate PDFs (full-size + 11x17 review set) and a STEP export.
4. Fill out **Transmittal** (`03_templates/Transmittal.md`) listing every file with its revision and SHA/PDM version.
5. Upload to the review folder: `/Projects/<JobNo>/04_Reviews/<Stage>/<RevDate>/`.

### Step 2 — Kick-off (Design Lead, T-3 days)
1. Identify required disciplines using the **Discipline Trigger Matrix** (§9).
2. Send the **Kick-off Email** (`03_templates/Kickoff_Email.md`) with:
   - Package link, transmittal, review deadline (min 5 working days for IFR, 10 for IFA).
   - Comment-log link (one per package, pre-populated).
   - Time and place of the **Review Meeting** (Day 6 / Day 11).
3. Mark the package as "In Review" in the Master Register.

### Step 3 — Review (Reviewers, Days 1–5)
1. Each reviewer opens 3D model + PDFs.
2. Logs comments in the shared **Comment Log** (`03_templates/Comment_Log.csv`).
3. One row per comment. Required fields:
   - ID (auto), Reviewer, Date, Drawing/Model #, Sheet/Zone, Category (A/B/C), Description, Proposed Action, Reference (std/spec).
4. Reviewers use their **Discipline Checklist** (`02_checklists/03_Discipline_*.md`).
5. **Comment Categories:**
   - **A — Critical / Must fix** (safety, function, code, fit). Blocks release.
   - **B — Significant / Should fix** (manufacturability, cost, standards). Blocks IFC.
   - **C — Minor / Nice-to-have** (cosmetic, preference). May be deferred.

### Step 4 — Consolidate (Design Lead, Day 5–6)
1. Deduplicate overlapping comments.
2. Pre-disposition each comment: **Accept / Reject / Defer / Duplicate**, with rationale.
3. Flag conflicts between reviewers (e.g., Mfg vs. Service) for the meeting.
4. Circulate consolidated log 24h before the meeting.

### Step 5 — Review Meeting (Day 6 or 11)
1. Lead chairs; Originator presents 3D model walkthrough first (~15 min).
2. Walk every Category A and B comment live in CAD.
3. Agree final disposition; capture in **MoM** (`03_templates/MoM_Template.md`).
4. Assign owner + due date to every "Accept".
5. Any comment that cannot be agreed → escalate to Engineering Manager within 48h.

### Step 6 — Back-check (Originator + Checker, Days 7–9)
1. Originator implements each "Accept" comment.
2. Updates the Comment Log: status → **Implemented**, with revision link/screenshot.
3. **Checker independently verifies** every implemented comment, ticks **Verified**.
4. No comment may be self-closed by the originator.
5. If new issues arise during implementation, log them as new comments — do not silently change scope.

### Step 7 — Sign-off & Release (Day 10 / Day 14)
1. All Category A comments **must** be Verified (or formally deferred with Mgr signature).
2. Title block signed (Drawn / Checked / Approved + dates).
3. Revision block updated with description.
4. Document Controller:
   - Locks the revision in PDM.
   - Issues controlled PDFs (watermarked with stage code).
   - Updates **Master Release Register** (`05_logs/Master_Release_Register.csv`).
   - Sends release transmittal to distribution list.
5. Superseded revisions stamped **SUPERSEDED** in PDM.

## 8. Gate Criteria (Hard Rules)

| Stage | Cannot release if… |
|---|---|
| IFR | Designer Self-Check not completed; transmittal missing; no checker assigned |
| IFA | Any open Cat A comment; checker has not signed; required discipline reviews missing |
| IFC | Any open Cat A or B comment; any Hold; missing client approval (where required); BOM not reconciled with model; ECN not raised for post-IFC change |
| AB  | Field redlines not incorporated; deviations not linked to NCR/ECN |

A package failing any gate must be returned to Step 1 with a documented reason.

## 9. Discipline Trigger Matrix

Use this to decide who **must** review a given package.

| Change involves… | Mfg | Quality | Procurement | Service | Stress | Electrical | Systems | Safety |
|---|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|
| New part geometry | ✅ | ✅ | ✅ |   | ⚠️ |   |   |   |
| Material change | ✅ | ✅ | ✅ |   | ✅ |   |   | ⚠️ |
| Tolerance/GD&T change | ✅ | ✅ |   |   |   |   |   |   |
| Fastener/joint change | ✅ |   | ✅ | ⚠️ | ✅ |   |   |   |
| Assembly interface | ✅ | ✅ |   | ✅ | ⚠️ | ⚠️ | ✅ |   |
| Load-bearing structure |   |   |   |   | ✅ |   | ✅ | ✅ |
| Harness / mounting | ✅ |   |   | ✅ |   | ✅ | ✅ |   |
| User-touch surface |   | ✅ |   | ✅ |   |   |   | ✅ |
| Serviceable item |   |   | ✅ | ✅ |   |   |   |   |
| Long-lead / sourced item |   |   | ✅ |   |   |   |   |   |

Legend: ✅ Mandatory · ⚠️ Recommended (Lead's call).

## 10. Tools & Storage

| Activity | Tool of record |
|---|---|
| 3D / 2D source | SolidWorks / Inventor / Creo (specify) |
| File management & revisions | PDM (e.g., SolidWorks PDM, Vault, Windchill) |
| Review markup | Adobe Acrobat / Bluebeam (cloud session) |
| Comment log | Shared spreadsheet (one per package) |
| Master register | `05_logs/Master_Release_Register.csv` (or PLM) |
| Distribution | Controlled PDF transmittal via Document Control |

**Folder structure (per project):**
```
/Projects/<JobNo>/
  01_Inputs/            (specs, customer drawings)
  02_Design_Working/    (live CAD, in PDM)
  03_Calculations/
  04_Reviews/<Stage>/<YYYY-MM-DD>/
      transmittal.pdf
      designer_self_check.pdf
      drawings/ models/ BOM/
      comment_log.xlsx
  05_Released/<Rev>_<Stage>/   (locked, read-only)
  06_AsBuilt/
```

## 11. Change Control After IFC

Any change to an IFC drawing requires:
1. **ECN/ECO** raised describing reason, cost, schedule, and disposition of existing stock.
2. Mini design review (this same loop, scoped to changed items only).
3. New revision integer + ECN number in revision block.
4. Re-distribution via Document Control; superseded copies recalled.

## 12. Deviations & NCRs

When manufacturing cannot meet the drawing:
- **Deviation Request** raised by Mfg/Vendor → engineering disposition (Use-as-is / Rework / Scrap / Repair).
- Logged in `03_templates/Deviation_NCR.md`.
- If Use-as-is, an ECN/redline must follow to update the drawing at next revision (or roll into As-Built).

## 13. Metrics (reviewed monthly)

| Metric | Target |
|---|---|
| Comments per drawing at IFR | track trend |
| % comments closed by IFC | 100% Cat A/B |
| Re-issues per package | ≤ 1 between IFR→IFC |
| Cycle time (IFR → IFC) | per project plan |
| ECNs per IFC package within 90 days | ≤ 0.5 (quality indicator) |
| Field redlines per package | track trend |

## 14. Training & Compliance

- All designers and reviewers must complete the 1-hour onboarding on this SOP.
- A spot audit of one package per project, per quarter, by Design Quality.
- Non-conformance → coaching first, then escalation.

## 15. References

- ASME Y14.5 — Dimensioning & Tolerancing
- ASME Y14.100 — Engineering Drawing Practices
- ISO 128 / ISO 1101 — Technical drawings / GPS
- Company Drafting Standard (link)
- Company PDM User Guide (link)
- ECN/ECO Procedure (link)

---

**Revision History**

| Rev | Date | Description | Author | Approver |
|---|---|---|---|---|
| 1.0 | 2026-05-21 | Initial release | Eng. Quality | Eng. Manager |
