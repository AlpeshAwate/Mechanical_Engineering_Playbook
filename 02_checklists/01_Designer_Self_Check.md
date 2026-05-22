# Checklist 01 — Designer Self-Check (pre-IFR)

**Package:** _____________________  **Rev:** _____  **Stage:** IFR / IFA / IFC / AB
**Originator:** _____________________  **Date:** _________

> Complete BEFORE handing to the Checker. Tick every item or mark **N/A** with reason.

## A. 3D Model — Part Level
- [ ] Part opens with **no errors / no warnings** (rebuild clean).
- [ ] All features fully defined (no dangling sketches, no "?" in tree).
- [ ] Material assigned; mass/density correct.
- [ ] Origin and primary planes used as design intent reference.
- [ ] No suppressed or "for-show-only" features required for manufacture.
- [ ] Feature names are meaningful (no `Boss-Extrude17`).
- [ ] Custom properties populated: PartNo, Description, Material, Finish, Mass, Rev, Project.
- [ ] File named per company convention `<PartNo>_<Desc>_<Rev>.sldprt`.

## B. 3D Model — Assembly Level
- [ ] Assembly opens without missing references.
- [ ] No interferences (run Interference Detection — global, including hidden/suppressed reviewed).
- [ ] No floating / over-defined components (mates fully resolved).
- [ ] Mates use stable references (faces/planes, not edges/vertices where avoidable).
- [ ] Sub-assemblies grouped logically; BOM-friendly structure.
- [ ] Exploded view created (if drawing requires).
- [ ] Configurations clean — only released configs flagged for BOM.
- [ ] Fasteners use library / Toolbox parts; no orphan duplicates.

## C. 2D Drawing — Format & Title Block
- [ ] Correct sheet size, template, scale.
- [ ] Title block: Part No, Title, Material, Finish, Mass, Scale, Sheet x of y, Rev, Date.
- [ ] Drawn / Checked / Approved fields show correct names.
- [ ] Revision block updated; revision description meaningful.
- [ ] Issue stamp matches release stage (IFR/IFA/IFC).
- [ ] Logo, project number, client number correct.

## D. 2D Drawing — Views & Dimensions
- [ ] Sufficient views to fully define the part (no hidden datums needed).
- [ ] All views aligned and to scale; section/detail views labelled.
- [ ] Dimensions reference correct datums; no duplicates; no closed chains.
- [ ] Tolerances applied (general note + specific where required).
- [ ] GD&T per ASME Y14.5 / ISO 1101; datums defined and consistent.
- [ ] Surface finish symbols where required.
- [ ] Welding symbols complete (size, type, length, all-around, field) where applicable.
- [ ] Thread callouts include class, depth, and drill spec.
- [ ] Hole callouts include qty, size, depth, tolerance.
- [ ] Notes are unambiguous; no "TBD" / "TBC" / "approx" on IFA or IFC.

## E. BOM & Metadata
- [ ] BOM auto-generated from model; manual edits avoided.
- [ ] Every line item has Part No, Description, Qty, Material/Spec, Source (Make/Buy).
- [ ] Long-lead items flagged.
- [ ] Standard parts use company-approved library numbers.
- [ ] Mass roll-up matches model mass within 1%.

## F. Standards & Compliance
- [ ] Drafting standard: company / ASME Y14.5 / ISO 128 (delete as appropriate).
- [ ] Customer-specific requirements addressed (spec ref: __________).
- [ ] Applicable codes (e.g., AWS D1.1, ASME BPVC) noted on drawing.
- [ ] Safety/regulatory marks (CE, UL, etc.) shown where required.

## G. Manufacturability Sanity Check
- [ ] Tooling access checked (drill clearance, tool reach, bend radii).
- [ ] Minimum wall thickness, min hole size, min feature size respected.
- [ ] Sheet-metal: K-factor, flat pattern, bend table present and reasonable.
- [ ] Weldments: cut list correct, sufficient access for welding/inspection.
- [ ] No features unmakeable on existing equipment without consultation.

## H. Files & PDM
- [ ] All files checked in to PDM; no local-only copies.
- [ ] STEP / PDF exports generated at the SAME revision as source.
- [ ] File list in transmittal matches folder contents 1:1.
- [ ] Previous revision marked superseded.

## I. Deliverables packaged
- [ ] Transmittal completed and signed.
- [ ] PDFs (full-size + 11x17 review set).
- [ ] STEP/JT for downstream users.
- [ ] BOM (PDF + Excel).
- [ ] This self-check signed and attached.

---

**Originator signature:** _____________________  **Date:** _________
**Comments / known issues / known deferrals:**

_____________________________________________________________________
_____________________________________________________________________
