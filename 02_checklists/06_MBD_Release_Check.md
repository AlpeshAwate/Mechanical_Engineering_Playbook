# Checklist 06 — MBD (Model-Based Definition) Release Check

**Use this in addition to the standard IFC gate whenever the release is MBD (3D model is the authority).**

**Model / Package:** ____________  **Rev:** _____  **Stage:** ☐ IFR ☐ IFA ☐ IFC ☐ AB
**MBD Target Stage:** ☐ 1 (drawing master) ☐ 2 (hybrid — model master + ref drawing) ☐ 3 (drawingless)
**Reviewer:** ____________  **Date:** _________

---

## A. Setup & template compliance
- [ ] Built from company MBD start part / assembly template.
- [ ] config.pro / ModelCHECK rules applied; report attached.
- [ ] Units, tolerance class, mass accuracy correct per project.
- [ ] Drawing standard cited as model parameter (`STANDARD` = ASME Y14.5-2018 or ISO 1101).

## B. Model parameters (the "digital title block")
- [ ] PART_NO populated and matches PDM.
- [ ] DESCRIPTION, MATERIAL, FINISH, MASS, REV, PROJECT populated.
- [ ] Title-block note in the model reads parameters via placeholders (not static text).
- [ ] Mass calculated and matches BOM roll-up within 1%.

## C. Datums
- [ ] Datum feature symbols placed on functional geometry (not default planes).
- [ ] Datum letters single-letter, sequential (A/B/C), match GD&T scheme.
- [ ] Datum cascade from assembly DRF documented (skeleton or assembly PMI).

## D. PMI — semantic, not cosmetic
- [ ] **Every** dimension, GTOL, datum, surface finish has a semantic reference.
- [ ] Verified via Tools → Annotation Feature Verification — no errors.
- [ ] No cosmetic-only text masquerading as PMI.
- [ ] No deprecated symbols (Concentricity, Symmetry per Y14.5-2018).
- [ ] Material modifiers (Ⓜ / Ⓛ) applied per GD&T process; consistent with fit type.
- [ ] Basic dimensions (boxed) used for theoretical locations referenced by FCFs.

## E. Annotation features & planes
- [ ] Annotation Features named per convention (`AF_<purpose>`).
- [ ] No orphan annotations outside any Annotation Feature.
- [ ] Annotation Planes per logical view direction (`AP_FRONT`, `AP_TOP`, etc.).
- [ ] No PMI placed on default planes unless those planes ARE the functional datums.

## F. Combined States (the "drawing views" of MBD)
- [ ] `CS_DEFAULT` opens to a clean, readable iso view with title-block + general notes.
- [ ] One Combined State per logical view (`CS_FRONT_PMI`, `CS_TOP_PMI`, etc.).
- [ ] One Combined State per Key Product Characteristic (KPC).
- [ ] `CS_FAI_VIEW` exists for inspector use.
- [ ] All Combined States open cleanly, show intended PMI only, and are current.

## G. ModelCHECK / automated audit
- [ ] ModelCHECK run; report attached.
- [ ] Zero critical errors; warnings reviewed and accepted.
- [ ] Naming / feature / annotation rules all pass.

## H. Exports — published in this release
- [ ] **STEP AP242** exported with PMI; verified in neutral viewer (CADIQ / Creo View / supplier CMM).
- [ ] **3D PDF** exported; opens in Adobe Reader; Combined States navigable; parameters populate.
- [ ] **JT with PMI** (if required by customer/supplier).
- [ ] (Hybrid Stage 2 only) Minimal 2D drawing carries the ASME Y14.41 note: *"FOR REFERENCE ONLY — SEE 3D MODEL FOR AUTHORITATIVE PMI"*.
- [ ] All exports generated from the SAME revision as the .prt/.asm.

## I. Downstream consumability
- [ ] CMM team has confirmed the STEP AP242 imports with usable semantic PMI.
- [ ] CAM team has confirmed tolerances are readable for tool-path generation.
- [ ] At least one supplier has confirmed the 3D PDF is usable on their floor.
- [ ] Inspection plan / FAI form drafted from Combined States or auto-extracted from PMI.

## J. Assembly-level PMI (if assembly release)
- [ ] Assembly KPCs (gap, alignment, sealing) carry assembly-level GTOLs.
- [ ] Build sequence, torque, adhesive notes captured as assembly annotations.
- [ ] Mass / CoG / envelope annotations present.
- [ ] Skeleton (if used) carries interface datums and propagates to children.

## K. Configuration management
- [ ] Revision parameter incremented; title-block note shows new rev.
- [ ] Revision history note / table updated in the model.
- [ ] Family table / configurations: every instance verified for correct PMI inheritance.
- [ ] Previous revision marked SUPERSEDED in PDM.

## L. Reviewer sign-off

**Cosmetic-only PMI found:** ___ (must be 0 for IFC)
**ModelCHECK critical errors:** ___ (must be 0 for IFC)
**Combined States failing to open:** ___ (must be 0 for IFC)

**Recommendation:**
☐ Accept for IFC release
☐ Accept with comments (Cat C only)
☐ Rework required — return to designer

**Reviewer signature:** _____________________  **Date:** _________
**Engineering Manager (IFC gate):** _____________________  **Date:** _________
