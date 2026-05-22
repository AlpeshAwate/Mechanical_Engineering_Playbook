# Level 2 — Designer — Assignment Briefs

> L2 is where you move from "I make drawings" to "I own design intent." Every assignment now requires upfront functional analysis, tolerance stack-up, and design review leadership.

---

## A2.1 — Bracket-to-Chassis: Full GD&T Worked Example

**Time budget:** 30–40 hours
**Difficulty:** ★★★★☆

### Brief
A bracket bolts to a customer's chassis using 4 × M8 bolts on a 100 × 80 mm pattern. A shaft passes through a Ø20H7 bore in the bracket and must align with the chassis hole within **0.1 mm true position** when assembled.

### Functional requirements (you'll write this — start here)
Write a 1-page FRD covering:
- Bracket mass < 0.5 kg
- Must not deflect > 0.2 mm under shaft side-load of 200 N
- Service life: 10 years outdoor (consider corrosion)
- Must align with chassis hole within 0.1 mm true position

### Process to follow (the GD&T 10 steps)
1. Functional requirements (above)
2. Identify mating interfaces (3-2-1 analysis)
3. **Tolerance stack-up in Excel** — show worst-case + RSS for the 0.1 mm KPC
4. Datum cascade diagram
5. Pick datum features (Steps 5-test)
6. Choose GD&T symbols (decision tree)
7. Allocate tolerance values (from stack-up)
8. Document on drawing per ASME Y14.5-2018
9. Peer check using `05_GDT_Specific_Check.md`
10. Verify (L1: design-time review with mentor)

### Required reading
- Cogorno — GD&T (re-read Chs. 1–6)
- Meadows — Tolerance Stack-Ups (Chs. 1–4)
- ASME Y14.5-2018 (sections 5, 7, 8, 9 minimum)
- This kit's `GDT_End_to_End_Process.md`

### Deliverables
- 1-page Functional Requirements Document
- Excel stack-up showing WC and RSS, with each contributor explained
- Datum cascade diagram (sketch or in CAD)
- Bracket model with full geometry
- **MBD release** in Creo: semantic GTOLs, Combined States, ModelCHECK pass
- 2D drawing (hybrid release) carrying ASME Y14.41 "for reference" note
- STEP AP242 + 3D PDF
- Completed GD&T Specific Check + MBD Release Check
- Standard SOP package

### Acceptance criteria
- [ ] Stack-up closes the 0.1 mm KPC with WC and proves margin via RSS
- [ ] Every datum letter on drawing has a datum-feature symbol on functional geometry
- [ ] All GTOLs are semantic (verified by Annotation Feature Verification)
- [ ] Position tolerance on bore = stack-up-allocated value
- [ ] Material modifiers (Ⓜ on clearance, RFS on bore) used correctly per fit type
- [ ] No deprecated symbols
- [ ] STEP AP242 opens in a neutral viewer with PMI visible
- [ ] Pass IFR + IFC reviews

---

## A2.2 — Load-bearing Bracket with FEA

**Time budget:** 25–35 hours
**Difficulty:** ★★★★☆

### Brief
Design a wall-mounted bracket carrying a 30 kg vertical load at 250 mm from the wall. Material: aluminium 6082-T6. Optimise for mass while meeting:
- Stress: σ_max ≤ allowable (yield / 2)
- Deflection at load point: ≤ 1.5 mm
- Fatigue: design for 10⁶ cycles of 0–30 kg pulsating load

### Process to follow
- Concept FEA before detailing (rough geometry)
- Two design iterations based on FEA results (capture in design log)
- Mesh convergence study (3 mesh sizes, document)
- Final FEA report including assumptions, BCs, results, conclusions
- Full drawing release

### Required reading
- Mac Donald — Practical Stress Analysis with Finite Elements
- Shigley — Ch. 6 (fatigue)
- Your FEA tool's verification manual (read at least one benchmark)

### Tools
- Creo Simulate / SolidWorks Sim / Ansys Discovery
- Excel for fatigue calc (Soderberg / Goodman)

### Deliverables
- Concept FEA report (1 page)
- Iteration log (3 versions: initial, after iter-1, final)
- Mesh convergence chart (stress vs element size)
- Final FEA report (5–8 pages): geometry, material, BCs, loads, mesh, results, assumptions, conclusions
- Full release drawing
- Standard SOP package

### Acceptance criteria
- [ ] Mesh convergence demonstrated (< 5% change in max stress between finest two meshes)
- [ ] Loads/BCs justified in writing
- [ ] Final design meets all three constraints
- [ ] Fatigue calculation explicit (mean, alternating, factor of safety)
- [ ] At least 20% mass reduction from iteration 1 to final
- [ ] FEA report could be handed to a customer

---

## A2.3 — DFA Reduction Project

**Time budget:** 20–30 hours
**Difficulty:** ★★★★☆

### Brief
Design an 8–15 part assembly (a hand-operated clamp, a small gearbox housing, a connector with strain relief, a quick-release mechanism). Apply Boothroyd-Dewhurst DFA methodology. Iterate to reduce part count by ≥ 30%.

### Process
1. Initial concept design (10–15 parts)
2. DFA analysis: for each part, ask the three Boothroyd questions:
   - Does it move relative to all other parts?
   - Must it be of a different material?
   - Must it be separate to allow assembly/service of other parts?
3. If "no" to all three → candidate for elimination/consolidation
4. Redesign with consolidations
5. Final DFA score + assembly time estimate
6. Full release

### Required reading
- Boothroyd, Dewhurst, Knight — Product Design for M&A (DFA chapters)
- DFMA training material (if you have access)

### Deliverables
- Initial concept (model + drawing + part list)
- DFA worksheet (Excel, one row per part) with Boothroyd questions and disposition
- Final design (model + drawing + part list)
- Before/after comparison (parts, mass, est. assembly time, est. cost)
- 1-page rationale
- Standard SOP package

### Acceptance criteria
- [ ] ≥ 30% part-count reduction
- [ ] DFA worksheet completed for every original part
- [ ] Function preserved (demonstrate via motion sim or hand calc)
- [ ] Cost-impact estimate provided
- [ ] No tolerance compromise that creates a problem upstream

---

## A2.4 — Material Selection Study (Ashby Method)

**Time budget:** 12–18 hours
**Difficulty:** ★★★☆☆

### Brief
Take an existing part (yours or supplied: e.g., a structural arm, a heat sink, a pressure plate). Define the performance index using Ashby's methodology. Plot candidate materials on the appropriate Ashby chart. Recommend an alternative material with full trade-off analysis covering performance, cost, AND embedded carbon.

### Process
1. Define function, objective, constraints, free variable
2. Derive the performance index (e.g., for stiff-light beam: E^(1/2)/ρ)
3. Plot on Ashby chart (use Granta Selector or sketch on log-log paper)
4. Shortlist 5 candidates
5. Decision matrix: performance, cost (£/kg from Matmatch), embedded carbon (kgCO₂e/kg)
6. Recommend + justify

### Required reading
- Ashby — Materials Selection in Mechanical Design (Chs. 1–6 are the core)

### Tools
- Granta Selector (CES EduPack) if you have access, or
- Matmatch + manual Ashby chart sketching, or
- Makersite / Ecochain for embedded carbon

### Deliverables
- Function/objective/constraints/free-variable table
- Performance index derivation
- Ashby chart with candidates highlighted
- Decision matrix
- 2-page recommendation
- Standard SOP package (lighter — this is a study, not a release)

### Acceptance criteria
- [ ] Performance index correctly derived (algebra shown)
- [ ] At least 5 candidate materials, including the incumbent
- [ ] Embedded carbon considered with quantitative data
- [ ] Recommendation defensible against challenge

---

## A2.5 — Capstone: Lead a Real Design Review

**Time budget:** 8–12 hours (preparation), 2 hours (meeting), 4 hours (follow-up)
**Difficulty:** ★★★★★ (the soft skill that defines a designer)

### Brief
Take **A2.1 or A2.2 or A2.3** package. **Chair** the IFR meeting for it. Invite:
- A peer (your Checker)
- A senior (Mfg or Quality reviewer)
- A mentor (acts as Design Lead — but YOU chair)
- (Optional) a junior (L0/L1) to observe

### Process to follow
1. Send Kick-off Email 5 days before
2. Collect comments via shared log
3. Consolidate + pre-disposition 24h before meeting
4. **Chair the meeting** using the MoM template
5. Walk every Cat A & B comment live in CAD/3D PDF
6. Capture agreed dispositions
7. Send MoM within 24h
8. Implement comments
9. Back-check with peer
10. Sign IFR gate

### Learning goals
- Running a meeting (controlling time, drawing out quiet voices, parking off-topic)
- Defending design decisions with data
- Handling disagreement gracefully
- Writing crisp MoMs

### Deliverables
- Kick-off email
- Pre-meeting consolidated comment log
- MoM (your write-up)
- Updated package post-implementation
- Signed IFR gate
- 1-page reflection on how the meeting went and what you'd do differently

### Acceptance criteria
- [ ] Meeting started and ended on time
- [ ] Every comment addressed (not "noted")
- [ ] MoM circulated within 24h, capturing decisions accurately
- [ ] Back-check completed by Checker
- [ ] Reflection shows self-awareness

---

## L2 Capstone Review — 45 minutes with senior + manager

- Present portfolio (15 min)
- **GD&T deep dive** (15 min): senior picks one drawing from A2.1 and asks the **8 questions** about each Cat-A FCF
- **FEA scrutiny** (10 min): defend your A2.2 mesh, BCs, conclusions
- **Process discussion** (5 min): what's the SOP step you find hardest, and why?

**Pass criteria:** answer 80% of GD&T questions correctly + FEA defensible + signs of leadership in A2.5.

**On pass: you're a Senior Designer (L3).**

This is the **first promotion that requires defending your work technically and leading others**. Take it seriously.
