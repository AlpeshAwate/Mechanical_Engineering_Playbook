# Level 0 — CAD Apprentice — Assignment Briefs

For each assignment, deliver as a single zipped folder containing:
```
A0.X_<YourName>_<YYYYMMDD>/
├── CAD/                 (.prt, .asm, .drw)
├── exports/             (.pdf, .step, .png renders)
├── 01_self_check.pdf    (completed Designer Self-Check)
├── 02_transmittal.pdf
├── 03_writeup.pdf       (1-page write-up; see template)
└── 04_comment_log.csv   (filled after checker review)
```

---

## A0.1 — Hex Bolt & Nut to ISO 4014 / ISO 4032

**Time budget:** 4–6 hours
**Difficulty:** ★☆☆☆☆

### Brief
Model a hex-head bolt M10 × 1.5 × 60 mm (ISO 4014) and the matching hex nut (ISO 4032). Produce a fully dimensioned drawing for each, plus an assembly drawing with the nut threaded onto the bolt.

### Learning goals
- Sketcher discipline (fully constrained sketches)
- Revolved features, helical threads (cosmetic + true)
- Drawing fundamentals: views, dimensions, title block
- Reading and applying a standard (ISO 4014)
- Using a Self-Check before submission

### Required tools
- Creo Parametric (or your CAD)
- ISO 4014, ISO 4032 (from your standards library)
- Machinery's Handbook — Fastener section
- The Designer Self-Check (`02_checklists/01_Designer_Self_Check.md`)

### Deliverables
1. Bolt and nut .prt files
2. Assembly .asm
3. Three drawings (bolt, nut, assembly) — A4 or A3, ISO/ASME format
4. STEP export
5. Filled self-check
6. 1-page write-up: what you learned + your top 3 mistakes caught by the self-check

### Acceptance criteria (checker checks)
- [ ] Sketches fully constrained
- [ ] Thread callout per ISO (M10×1.5-6g for bolt, 6H for nut)
- [ ] Across-flats dimension matches ISO 4014 table (16 mm for M10)
- [ ] Title block populated with name, date, material (Steel 8.8), scale, sheet x of y
- [ ] Assembly drawing shows thread engagement correctly

---

## A0.2 — A Coffee Mug (Design + Detail)

**Time budget:** 6–8 hours
**Difficulty:** ★★☆☆☆

### Brief
Design a coffee mug you'd actually want to use. Hold capacity ≥ 300 ml. Include handle. Detail it for ceramic manufacturing.

### Learning goals
- Free-form modelling (sweep, loft, or revolve)
- Mass properties (calculate empty mass and full-of-water mass)
- Ergonomic thinking (handle position, lip thickness)
- Render the result for portfolio

### Required tools
- Your CAD
- KeyShot / Creo Render Studio / Photoview (for the render)
- A real coffee mug (measure with calipers!)

### Deliverables
1. .prt
2. Drawing with key views + cross-section showing wall thickness
3. STEP
4. PNG render (1920×1080) — your "hero image" for portfolio
5. Self-check + write-up
6. Mass calc: empty mass + full mass (assume water density 1000 kg/m³)

### Acceptance criteria
- [ ] Capacity verified ≥ 300 ml via Creo's Volume tool
- [ ] Wall thickness uniform (2.5–4 mm typical for ceramic)
- [ ] Handle has min 25 mm finger clearance
- [ ] Render presentable enough for a portfolio
- [ ] Title-block mass matches calculation

---

## A0.3 — 4-bar Linkage Mechanism

**Time budget:** 8–10 hours
**Difficulty:** ★★★☆☆

### Brief
Design a 4-bar linkage that converts continuous input rotation into a defined output motion (your choice: rocker, slider, double-rocker). Assemble the mechanism. Simulate motion. Produce drawings.

### Learning goals
- Assembly mates / constraints (revolute joints)
- Motion analysis (Creo Mechanism Dynamics, or motion study)
- Design intent in assemblies
- Producing a parts-list (BOM) on assembly drawing

### Required tools
- Your CAD with motion/mechanism module
- A reference (Norton "Design of Machinery" Ch.3 OR Shigley Ch.16)

### Deliverables
1. 4 link parts + 2 pivot pins + base = 7 parts minimum
2. Assembly with revolute joints
3. Motion video (10 seconds, MP4 or Loom)
4. Assembly drawing with BOM (parts list)
5. Individual part drawings (4 link drawings)
6. Self-check + write-up

### Acceptance criteria
- [ ] Grashof condition checked (state in write-up)
- [ ] No interference during motion (run Interference Check at multiple positions)
- [ ] BOM shows correct quantities
- [ ] Motion video clearly shows intended output
- [ ] Parts have meaningful names (not `Part1`, `Part2`)

---

## A0.4 — Reverse-Engineer a Real Object

**Time budget:** 10–15 hours
**Difficulty:** ★★★★☆

### Brief
Pick a physical mechanical object with 5–15 distinct parts (suggestions: stapler, door hinge, faucet aerator, hand drill chuck, bicycle pedal, computer mouse internal, lock cylinder). Disassemble (if you own it!), measure every part with calipers, model every part, assemble, draw.

### Learning goals
- Measurement discipline (calipers, scale)
- Translating physical to digital
- Reasoning about *why* a feature exists (function)
- Building a real assembly tree

### Required tools
- Your CAD
- Digital calipers (or a ruler if you have none — but get calipers)
- Phone camera
- The object itself

### Deliverables
1. Photos of original (assembled + disassembled + close-ups)
2. Measurement notebook (sketches + dims)
3. All part files (5–15)
4. Assembly .asm
5. Exploded view drawing
6. BOM
7. 2-page write-up: what each part does, why it's shaped that way, what you couldn't measure and how you guessed
8. Self-check

### Acceptance criteria
- [ ] Every part measured (not guessed) within ±0.5 mm
- [ ] Assembly tree logical (sub-assemblies where natural)
- [ ] Exploded view actually makes assembly sequence clear
- [ ] You can explain the function of every part
- [ ] At least one observation about a DFM/DFA choice the original designer made

---

## L0 Capstone — Present All 4 Assignments

After completing all four assignments, do a **20-minute portfolio review** with your mentor.

You should be able to:
- Show your portfolio (online or PDF)
- Walk through each assignment in 3 minutes
- Defend a design decision in each one
- Explain a mistake you caught in your self-check
- Show your filled Master Release Register entry for all four

**On successful capstone, you're a Junior Designer (L1). Update LinkedIn. Celebrate.**
