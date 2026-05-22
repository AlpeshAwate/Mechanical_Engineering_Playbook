# Checklist 05 — GD&T-Specific Review Checklist

**Use this in addition to the standard Checker checklist whenever a drawing carries any FCF.**

**Drawing No:** ____________  **Rev:** _____  **Reviewer:** ____________  **Date:** _________
**Standard cited on drawing:** ☐ ASME Y14.5-2009 ☐ ASME Y14.5-2018 ☐ ISO 1101 ☐ Other: _______

---

## A. Foundation — was the work done top-down?
- [ ] A Functional Requirements / KPC list exists for the parent assembly.
- [ ] A tolerance stack-up exists and shows the chosen FCF values close the budget.
- [ ] A datum cascade diagram (assembly DRF → part DRFs) is on file.
- [ ] Datums on this part match how it is **clamped/located in the assembly fixture**.

> If any of the above is "no" → the GD&T may look right but is built on sand. Reject and ask for the upstream work.

## B. Datum scheme
- [ ] Every datum letter used in an FCF has a datum-feature symbol on the actual feature.
- [ ] Datum letters are not re-used with different meanings anywhere on the drawing.
- [ ] Datum sequence (A|B|C) reflects 3-2-1 contact order in assembly.
- [ ] Datum features are functional, accessible, stable, repeatable, manufacturable (the 5 tests).
- [ ] If the part is as-cast / as-forged → datum targets are used (not raw surfaces).
- [ ] No more than 3 datums in any DRF (a 4th is always over-constrained).

## C. Symbol selection
- [ ] Form (flatness/straightness/circularity/cylindricity) — used only without datums.
- [ ] Orientation (perp/parallel/angularity) — used with exactly one datum.
- [ ] Location (position/profile) — used with full DRF.
- [ ] Runout — used on rotating axes only, with axis datum.
- [ ] **No Concentricity or Symmetry symbols** (deprecated per Y14.5-2018; use Position or Profile).
- [ ] Position on size features (holes/pins/slots); Profile on surfaces.
- [ ] ⌀ symbol in FCF for cylindrical tolerance zones (all hole positions).

## D. Material condition modifiers
- [ ] Ⓜ MMC used on clearance-fit features (bonus tolerance welcome).
- [ ] RFS (no modifier) used on press fits, bearing seats, seals, alignment features.
- [ ] Ⓛ LMC used only where minimum wall thickness or minimum engagement is at risk.
- [ ] Modifiers on datums (e.g., B Ⓜ) are intentional and matched by the gauge/CMM strategy.

## E. Tolerance values
- [ ] Each FCF value traceable to the stack-up (ask: "Why this value?").
- [ ] No tolerance tighter than process capability (or process change documented).
- [ ] No tolerance looser than function requires (no "lazy" tolerancing).
- [ ] No conflict between ± tolerances and GD&T on the same characteristic.
- [ ] General tolerance block (e.g., ISO 2768-mK) covers all unspecified dimensions.
- [ ] Refinements (a tighter form inside a profile) are smaller, never larger.

## F. Drawing presentation
- [ ] General note cites the governing standard.
- [ ] Basic dimensions (boxed) used for theoretical locations referenced by FCFs.
- [ ] FCF cells in correct order: symbol | zone (⌀) | tol | modifier | A | B | C.
- [ ] Composite FCFs (PLTZF / FRTZF) used correctly where pattern location vs feature-to-feature differs.
- [ ] No "implied" 90° / parallel relationships — explicit FCF or note.
- [ ] No "TBD", "approx", "~" anywhere near a GD&T callout.

## G. Inspectability
- [ ] Quality / Mfg confirm each FCF is measurable with available metrology.
- [ ] CMM datum alignment plan matches drawing datum order and modifiers.
- [ ] For Ⓜ features, a functional gauge concept exists (or simulated soft gauge).
- [ ] Datum features are reachable by the probe / gauge.

## H. Manufacturability
- [ ] Tolerances achievable on chosen process (see capability table).
- [ ] Datum features are produced **early** in the process route (before features that reference them).
- [ ] No FCFs that require a 5-axis grind on a milled part (unless justified).

## I. The 8 questions — answered for each Cat-A FCF

For every FCF that controls a Key Product Characteristic, the reviewer can answer:

1. Why this symbol?  ___________________________
2. Why these datums in this order?  ___________________________
3. Why this tolerance value?  ___________________________
4. Why this material modifier?  ___________________________
5. Is the zone shape correct?  ___________________________
6. Is it inspectable?  ___________________________
7. Is it manufacturable?  ___________________________
8. Failure mode if it drifts to limit?  ___________________________

---

**Comments logged in main Comment Log:** A: ___  B: ___  C: ___

**Recommendation:** ☐ Accept · ☐ Accept w/ comments · ☐ Rework required (upstream stack-up / datum strategy)

**Reviewer signature:** _____________________  **Date:** _________
