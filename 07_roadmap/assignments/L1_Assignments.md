# Level 1 — Junior Designer — Assignment Briefs

> Every L1 assignment runs through the **full 7-step Design Review loop** with a real checker.

---

## A1.1 — Pulley + Shaft + Bearing Sub-assembly

**Time budget:** 20–30 hours
**Difficulty:** ★★★☆☆

### Brief
Design a shaft sub-assembly subjected to:
- Radial load **5 kN** on the pulley
- Rotation **1500 rpm**
- Service life **10,000 hours**
- Shaft material: AISI 4140 (or your stocked equivalent)
- Two ball bearings supporting the shaft
- V-belt pulley (SPA section, PCD 200 mm) mounted with a key

### Learning goals
- Shaft sizing per Shigley Ch. 7 (bending + torsion + fatigue)
- Bearing selection from SKF/NSK catalogue (L10 life)
- Fits: shaft-bearing (k6), housing-bearing (H7), key (P9/h9)
- Surface finish callouts per function (Ra 0.8 under bearings, Ra 3.2 elsewhere)
- Mathcad calculation sheet (living document, units-checked)

### Required reading
- Shigley Ch. 7 (Shafts)
- Shigley Ch. 11 (Bearings) + SKF General Catalogue
- Machinery's Handbook — Keys section
- ISO 286 (Limits and Fits)

### Deliverables
- Shaft, pulley, housing(s), key, bearings (use library/standard parts), retaining rings
- Assembly with exploded view
- Drawings: each non-standard part + assembly with BOM
- **Mathcad calc sheet** showing: shaft diameter check, bearing L10 life, key shear stress
- Standard SOP package (transmittal, self-check, comment log, sign-off)

### Acceptance criteria
- [ ] Calculations show factor of safety ≥ 2.0 on shaft
- [ ] Bearing L10 ≥ required 10,000 hr
- [ ] Fits noted on drawing per ISO 286 (e.g., ⌀30 k6, housing bore ⌀62 H7)
- [ ] Surface finish symbols on bearing seats and key slot
- [ ] BOM mass roll-up matches model mass within 1%
- [ ] Passes Checker review with ≤ 5 Cat-B comments, 0 Cat-A

---

## A1.2 — Sheet-metal Enclosure for an Electronic Box

**Time budget:** 15–20 hours
**Difficulty:** ★★★☆☆

### Brief
Design a sheet-metal enclosure for a PCB measuring 200 × 150 × 80 mm (clearance 10 mm all sides).
- Material: 1.5 mm cold-rolled steel, zinc-plated finish
- Hinged removable lid
- Cable cut-outs: 1× 16 mm dia, 1× 25×10 mm rectangle
- M3 PEM nuts for PCB mounting (4 off, on standoffs)
- Vent louvres for cooling
- Mounting feet at corners (4 off)

### Learning goals
- Sheet-metal CAD (flange, bend, hem, sheet-metal cuts)
- K-factor / bend allowance
- Flat pattern generation
- DFM for sheet metal (bend radii ≥ material thickness, relief notches, hole-to-bend distances)
- DXF export ready for laser/punch

### Required reading
- Your sheet-metal CAD tutorial chapter
- Bralla — Design for Manufacturability (sheet-metal section)
- A laser-cutting / punching service's design guidelines (e.g., Protolabs, Xometry — they're free and excellent)

### Deliverables
- Each sheet-metal part as .prt
- Flat patterns
- Assembly with PCB mock-up (a simple rectangular block stands in)
- Drawing of each part with **flat pattern AND folded view** with bend lines + bend table
- DXF export of flat pattern
- Standard SOP package

### Acceptance criteria
- [ ] Bend radii ≥ material thickness (1.5 mm)
- [ ] Bend reliefs at all corners
- [ ] Hole-to-bend distance ≥ 2.5× material thickness
- [ ] K-factor specified on drawing
- [ ] Flat pattern fits standard sheet size (note size on drawing)
- [ ] No interference between lid and body when closed
- [ ] DXF opens cleanly in a DXF viewer with bend lines visible

---

## A1.3 — Welded Frame / Stand

**Time budget:** 15–20 hours
**Difficulty:** ★★★☆☆

### Brief
Design a welded steel frame for one of:
- A small workshop trolley (load 100 kg, 4 castors)
- An equipment skid (mounts a 50 kg piece of equipment)
- A jig stand (holds a part for inspection)

Use standard structural sections (RHS, SHS, angle, channel). Steel grade S275 or A36.

### Learning goals
- CAD weldments (frame from profiles, structural members)
- Weld symbols (AWS A2.4 or ISO 2553) — fillet welds with size, length, type
- Cut list generation
- Frame design fundamentals (triangulation, gussets)
- GA (General Arrangement) drawing conventions

### Required reading
- AWS A2.4 (welding symbols) — free quick-reference cards online
- Shigley — Chapter on welded joints
- Your CAD weldments tutorial

### Deliverables
- Weldment model (single .prt or .asm depending on CAD)
- Cut list (auto-generated, cleaned up)
- GA drawing
- Detail drawings for any plate parts (gussets, base plates)
- Welding drawing (separate sheet) with all weld symbols
- Standard SOP package

### Acceptance criteria
- [ ] Standard sections used (no custom extrusions)
- [ ] Weld symbols specify: process (e.g., FCAW), size (e.g., 5 mm fillet), length, all-around/field as appropriate
- [ ] Cut list matches model
- [ ] Frame has lifting points or jacking provisions
- [ ] Stability sanity-check (CoG inside support base)
- [ ] Hand calc for one critical member shows σ ≤ allowable

---

## A1.4 — DFM Improvement of an Existing Part

**Time budget:** 8–12 hours
**Difficulty:** ★★★☆☆

### Brief
Take **any part from your A0 or A1 assignments** (or one supplied). Identify and implement **5 DFM improvements**. Document the before/after with cost-impact reasoning.

### Possible improvements
- Consolidate adjacent features (combine two pockets into one)
- Replace machined feature with stock standard (e.g., turned shoulder → snap ring)
- Round all internal corners ≥ 1× tool radius
- Replace special fastener with standard
- Increase tolerance where function allows (look for tolerance creep)
- Combine multiple parts into one (if it can be done without function loss)
- Change material to lower-cost grade where strength allows
- Add draft for castings; relieve sharp transitions

### Learning goals
- DFM mindset (cost-driven design)
- Engineering trade-offs (function vs cost vs weight)
- Communicating design decisions in writing
- Should-cost thinking

### Required reading
- David Anderson — Design for Manufacturability (entire book is essentially this assignment)
- Bralla — DFM for Mechanical Engineers (relevant process chapter)

### Deliverables
- Before/after models and drawings (clearly labelled)
- DFM improvement table (5 rows): description, before cost driver, change, expected impact
- 1-page rationale with order-of-magnitude cost estimate
- Standard SOP package

### Acceptance criteria
- [ ] 5 substantive improvements (not just cosmetic)
- [ ] Each improvement justified with manufacturing reasoning
- [ ] Cost-impact estimate at least directionally correct (e.g., "saves ~30% by eliminating 2 operations")
- [ ] Function not compromised (FEA or hand-calc to back this up if mass reduction)

---

## L1 Capstone — 30-minute portfolio review + technical interview

After all four assignments:
- Present your portfolio (15 min)
- Mentor asks **one technical question per assignment** (e.g., "Why H7 fit on this bore?" / "What's the bend allowance you used?")
- Walk through one Comment Log and explain how you addressed comments
- Demonstrate sheet-metal CAD live (5 min)

**Pass criteria** = answer 80% of questions correctly + clean portfolio + clean review record across 4 packages.

**On pass: you're a Designer (L2).**

Update resume to L1 milestone wording. Update LinkedIn. Start the GD&T deep dive (Cogorno) — you'll need it for L2.
