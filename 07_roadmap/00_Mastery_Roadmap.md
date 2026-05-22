# Mechanical Design Mastery Roadmap
## From College Beginner → Senior Mechanical Designer who can solve ANY problem
**Learn-by-doing. Real projects. Real deliverables. Real portfolio. Real career.**

---

## The philosophy

> *"You don't learn engineering by reading about it. You learn engineering by doing assignments that force you to use the tools, follow the process, and consult the books — and then defending your work in front of a reviewer."*

This roadmap is a **6-level (≈4–5 year)** journey. Every level has:
1. **Skills to acquire** (specific competencies)
2. **Tools to use** (from the Tools guide)
3. **Books to read** (from the Reading List)
4. **Process to follow** (from the SOP / GD&T / MBD guides)
5. **2–4 assignments** (real deliverables that build the portfolio)
6. **Graduation test** (objective criteria to advance)
7. **Resume milestone** (what to add)

**The non-negotiable rule:** *every assignment is delivered using the actual Design Review SOP from this kit — Designer Self-Check, Checker, Comment Log, Review Meeting, Sign-off, Master Register.* That's how the process becomes muscle memory.

---

## The 6 Levels at a glance

| Level | Title | Duration | Outcome |
|---|---|---|---|
| **L0** | CAD Apprentice | 3–6 months | Can model and detail a part to a basic drawing |
| **L1** | Junior Designer | 6–12 months | Can detail an assembly, follow drawing standards, run a self-check |
| **L2** | Designer | 1–2 years | Can own a sub-system, apply GD&T, run tolerance stack-ups, present at IFR |
| **L3** | Senior Designer | 2–3 years | Can own a product, lead reviews, mentor, simulate, design for X |
| **L4** | Lead Designer | 3–4 years | Owns architecture, runs the design review process, drives standards |
| **L5** | Principal / Sr. Mech Designer | 4–5+ years | Industry-recognised; defines roadmaps; mentors leads; solves the unsolvable |

Time ranges are typical — talent and intensity vary. The **gates between levels are objective**, not time-based.

---

# LEVEL 0 — CAD Apprentice
*"I can model a part and produce a basic drawing."*

**Duration:** 3–6 months (parallel with last year of college, or first 6 months on the job)

## What you'll know how to do
- Navigate Creo/SolidWorks confidently — sketch, extrude, revolve, sweep, loft, fillet, chamfer, mirror, pattern.
- Build a clean part with full feature definition, named features, parameters.
- Generate a basic drawing: 3 views + iso, dimensions, title block.
- Read engineering drawings (views, sections, dims, basic tolerances).
- Understand basic units, scales, line types, projection (1st vs 3rd angle).
- Use PDM at the basic level: check-in, check-out, revisions.

## Tools to learn (from the Tools guide §1, §2, §3)
- **Primary CAD:** Creo Parametric (or whichever your team uses)
- **PDM:** Windchill / SolidWorks PDM (basic check-in/out)
- **Viewer:** Creo View / eDrawings
- **Hardware:** 3Dconnexion SpaceMouse from day 1 (yes, day 1 — it's that important)
- **Productivity:** Snagit/ShareX (screenshots), Loom (record yourself explaining)

## Books to read (from the Reading List)
1. **Creo Parametric — A Comprehensive Guide** (Sham Tickoo) — work through every tutorial
2. **Engineering Drawing and Design** (Jensen/Helsel) — chapters 1–6 (basics)
3. **Machinery's Handbook** — *familiarise* with where to find threads, fits, materials (not read cover-to-cover)
4. **The Design of Everyday Things** (Don Norman) — mindset

## Process to follow (from the SOP)
- For every assignment, even tiny ones, use:
  - `01_Designer_Self_Check.md` (full)
  - `Transmittal.md` (simplified)
- Submit to a "checker" (your mentor / instructor / senior)
- Receive comments in `Comment_Log.csv`
- Implement, sign off, register in `Master_Release_Register.csv`

## Assignments (the portfolio starts NOW)

> **Rule:** every assignment delivered as: native CAD + PDF drawing + STEP + 1-page write-up explaining design intent + completed Self-Check.

### A0.1 — The Hex Bolt + Nut
- **Brief:** Model an M10 × 1.5 hex bolt and matching nut to ISO 4014 / ISO 4032 dimensions. Drawing with 3 views, dims, thread callout, title block.
- **Learning goals:** Sketcher discipline, revolve, helix/cosmetic thread, drawing fundamentals, standard parts research.
- **Reference:** Machinery's Handbook (Fastener section) + ISO 4014/4032.
- **Deliverables:** .prt, .drw, .pdf, .step, self-check, 1-page write-up.

### A0.2 — A Coffee Mug (your way)
- **Brief:** Design any coffee mug you'd actually use. Must hold ≥ 300 ml. Include exploded view and full drawing.
- **Learning goals:** Free-form modelling, sweep/loft, mass properties, ergonomic thinking.
- **Twist:** Calculate the mass empty and full of water. Present in title block.
- **Deliverables:** as above + render (KeyShot/Creo Render).

### A0.3 — A Mechanism (4-bar linkage)
- **Brief:** Model a 4-bar linkage that converts rotation to a defined output motion. Assemble; verify motion in Creo Mechanism (or motion study).
- **Learning goals:** Assembly mates/constraints, motion analysis, design intent.
- **Deliverables:** part files, .asm, drawing with parts list, video of motion (Loom or .mp4).

### A0.4 — Reverse-Engineer a Real Object
- **Brief:** Pick a physical object (stapler, hinge, faucet head). Disassemble, measure with calipers, model it. Drawing of every part + assembly.
- **Learning goals:** Translating physical to digital, measurement discipline, design tree organisation.
- **Deliverables:** full package + photos of the original + measurement notes.

## Graduation test (L0 → L1)
You can advance when:
- [ ] You complete all 4 assignments with checker sign-off.
- [ ] Your drawings pass the **Designer Self-Check** with ≤ 3 Cat-B comments.
- [ ] You can name and demonstrate 10 modelling operations from memory.
- [ ] You can read a drawing you've never seen and explain every callout.
- [ ] You're using the SpaceMouse and PDM without thinking about it.

## Resume milestone
> **CAD Skills:** Creo Parametric — proficient (parts, assemblies, drawings). Familiar with ISO/ASME drawing standards. Portfolio of 4 designed-and-detailed parts/assemblies. *[Link to portfolio]*

---

# LEVEL 1 — Junior Designer
*"I can detail an assembly, apply standards, and run my own self-check."*

**Duration:** 6–12 months

## What you'll know how to do
- Build multi-level assemblies (sub-assemblies, exploded views, BOMs).
- Apply ± tolerances correctly per design intent.
- Use limits & fits (ISO 286 / ASME B4.2).
- Apply surface finishes, weld symbols, thread callouts correctly.
- Generate a BOM from the model; reconcile with assembly.
- Understand and follow your company's drafting standard.
- Run the full Self-Check; respond to a Checker's comments professionally.
- Search standard part libraries (McMaster, Misumi, TraceParts).

## Tools added
- **Standard parts:** McMaster-Carr, Misumi, TraceParts, GrabCAD
- **Drawing markup:** Bluebeam Revu or Adobe Acrobat
- **Mathcad** or **Excel + units** for basic calcs
- **Sheet-metal module** in your CAD

## Books to read
1. **Shigley's Mechanical Engineering Design** — chapters on shafts, fasteners, springs (apply to assignments)
2. **Cogorno — Geometric Dimensioning and Tolerancing** — *first read* (you'll re-read at L2)
3. **Design for Manufacturability** (David Anderson) — chapters on tolerancing and standard parts
4. **Manual of Engineering Drawing** (Simmons — BS 8888) OR **Engineering Drawing Practices** (ASME Y14.100 + Y14.5)

## Process to follow
- Every assignment goes through the **full 7-step review loop** (with a real checker — mentor or peer).
- Use **Comment Log** for every review.
- Practice writing 2-line **MoMs** even for small reviews.
- Add an **ECN** for any post-release change to your own work.

## Assignments

### A1.1 — Design a Pulley + Shaft + Bearing Sub-assembly
- **Brief:** Given a 5 kN radial load and 1500 rpm, design a shaft with two bearings and a V-belt pulley. Select bearings from SKF/NSK catalogue. Detail every part.
- **Learning goals:** Shaft sizing (Shigley Ch. 7), bearing selection, fits (k6/H7/h6), surface finish callouts, full assembly drawing with BOM.
- **Calculations:** Mathcad sheet with shaft sizing, bearing life, key dimensions.
- **Deliverables:** parts + assembly + drawings + BOM + Mathcad calc sheet + write-up.

### A1.2 — Sheet-metal Enclosure for an Electronic Box
- **Brief:** Design a sheet-metal enclosure (1.5 mm steel) for a 200×150×80 mm PCB. Hinged lid, cable cut-outs, M3 PEM nut fastening, ventilation.
- **Learning goals:** Sheet-metal CAD, K-factor, bend radii, flat pattern, DFM for sheet metal.
- **Deliverables:** parts + flat patterns + assembly + drawing showing flat pattern with bend lines + DXF export ready for laser/punch.

### A1.3 — Weldment / Frame
- **Brief:** Design a small welded steel frame (e.g., trolley, jig stand, equipment skid). Use standard structural sections.
- **Learning goals:** Weldments, weld symbols (AWS A2.4 / ISO 2553), cut list, frame design.
- **Deliverables:** weldment model + cut list + drawing with weld callouts + GA drawing.

### A1.4 — Improve an Existing Part (DFM)
- **Brief:** Pick a part from one of your earlier assignments. Apply 5 DFM improvements (consolidate features, reduce stock removal, standardise fasteners, etc.). Document before/after.
- **Learning goals:** DFM mindset, cost-awareness, design iteration.
- **Deliverables:** before/after models + drawings + 1-page DFM rationale + cost-impact estimate.

## Graduation test (L1 → L2)
- [ ] 4 assignments delivered through the full SOP.
- [ ] Your drawings pass Checker review with ≤ 5 total Cat-B comments and 0 Cat-A.
- [ ] You can correctly select & apply: H7/h6 fits, surface finish 1.6 Ra, M-class threads, weld symbols for fillet/groove welds.
- [ ] You can generate a clean BOM that reconciles with assembly mass within 1%.
- [ ] You can explain WHY each tolerance on your drawing is what it is.

## Resume milestone
> **Mechanical Designer (Junior):** Designed and detailed mechanical assemblies including [shaft+bearing assy], [sheet-metal enclosure], [welded frame]. Applied ISO/ASME drafting standards, ISO 286 fits, AWS welding symbols, DFM principles. Portfolio of N completed packages reviewed and released per a formal design-review SOP.

---

# LEVEL 2 — Designer
*"I can own a sub-system. I apply GD&T from function. I run stack-ups. I present at IFR."*

**Duration:** 1–2 years

## What you'll know how to do
- Apply the **10-step GD&T process** from function to FCF.
- Run **1D and 2D tolerance stack-ups** (Excel + first taste of 3D).
- Apply MBD (semantic PMI in Creo) per the **MBD-in-Creo guide**.
- Run **designer-level FEA** (Creo Simulate / SolidWorks Sim / Ansys Discovery).
- Own a sub-system end-to-end: requirements → concept → IFR → IFA → IFC.
- Present your work at a design review and defend your decisions.
- Mentor an L0/L1 informally.

## Tools added
- **MBD module** (Creo MBD or SolidWorks MBD)
- **ModelCHECK** as part of your workflow
- **Designer-level FEA:** Creo Simulate / SW Simulation / Ansys Discovery
- **Tolerance:** Excel RSS template + introduction to CETOL/3DCS/TolAnalyst
- **Python (basics)** — for CAD automation scripts, data analysis
- **Mathcad** for living calculation reports

## Books to read
1. **Cogorno GD&T** — *re-read with rigour* + ASME Y14.5-2018 (cover-to-cover, slowly)
2. **Meadows — Tolerance Stack-Ups for Manufacturing**
3. **Ashby — Materials Selection in Mechanical Design**
4. **Roark's Formulas** — start using actively
5. **Practical Stress Analysis with Finite Elements** (Mac Donald) — to support your FEA
6. **Bickford — Bolted Joints** (start)

## Process to follow
- Now you're the **Originator** for full packages.
- Run formal IFR → IFA → IFC for at least 2 packages.
- Use the **GD&T-specific checklist** (`05_GDT_Specific_Check.md`).
- Use the **MBD release checklist** (`06_MBD_Release_Check.md`) for at least 1 release.
- Run a **tolerance stack-up** for every Cat-A KPC.
- Capture decisions in a project-level **Design Decision Log** (from the Excellence guide).

## Assignments

### A2.1 — Bracket-to-Chassis: Full GD&T Worked Example
- **Brief:** Mounting bracket carrying a Ø20 H7 bore at controlled position relative to a customer's chassis hole pattern (true position ≤ 0.1 mm).
- **Must include:**
  - Functional requirements doc (1 page)
  - Tolerance stack-up (Excel: WC + RSS)
  - Datum cascade diagram
  - Drawing with full GD&T per ASME Y14.5-2018
  - MBD release in Creo (semantic PMI, Combined States, 3D PDF + STEP AP242)
  - GD&T Specific Check completed
- **Learning goals:** End-to-end GD&T process; MBD execution.

### A2.2 — Sub-assembly with FEA
- **Brief:** Design a load-bearing bracket or arm subject to defined loads. Run FEA. Iterate the design twice based on results.
- **Must include:** Loads/BCs documented, mesh convergence study, results report, design iteration log, final drawing.
- **Learning goals:** FEA workflow, design iteration based on data.

### A2.3 — Multi-part Assembly with DFA Scoring
- **Brief:** Design a small assembly (8–15 parts, e.g., a hand-operated clamp, a small gearbox housing). Apply Boothroyd-Dewhurst DFA analysis. Iterate to reduce part count.
- **Must include:** Initial DFA score, identified consolidations, final DFA score, before/after assembly drawings, cost-impact estimate.
- **Learning goals:** DFA discipline, design economics.

### A2.4 — Material Selection Study (Ashby)
- **Brief:** Take an existing part (yours or supplied). Define performance index, plot on Ashby chart, recommend alternative material with sustainability and cost trade-off.
- **Must include:** Ashby chart with candidates, performance index derivation, decision matrix, embedded carbon estimate (CES Selector / Granta / Makersite / Matmatch).
- **Learning goals:** Material selection rigour; introduce sustainability.

### A2.5 — Lead a Design Review (capstone)
- **Brief:** Take one of the above packages and **chair the IFR meeting**. Invite a peer (Checker), a senior (Mfg/Quality reviewer), and a mentor (Lead). Capture MoM. Disposition comments. Sign IFR gate.
- **Learning goals:** Running a review meeting (the soft skill that defines a designer).

## Graduation test (L2 → L3)
- [ ] 5 assignments delivered; capstone successfully chaired.
- [ ] Your tolerance stack-ups close to the requirement on paper, before any drawing change.
- [ ] You can answer all **8 GD&T questions** for any Cat-A FCF on your drawings.
- [ ] At least 1 MBD package released with semantic PMI, ModelCHECK pass, STEP AP242 verified.
- [ ] FEA results documented with mesh convergence; assumptions stated.
- [ ] You have personally been a Checker for at least 2 L0/L1 packages.

## Resume milestone
> **Mechanical Designer:** Owned end-to-end design of [sub-system X] from requirements through IFC release per ASME Y14.5-2018 GD&T. Performed tolerance stack-ups, FEA (Creo Simulate / Ansys), DFA reduction (15→9 parts, ~30% cost saving). Released MBD packages with semantic PMI (Creo MBD, STEP AP242, 3D PDF). Material selection per Ashby methodology. Chaired internal design reviews. Mentored junior designers. *[Portfolio link]*

---

# LEVEL 3 — Senior Designer
*"I can own a product. I lead reviews. I mentor. I simulate. I design for X."*

**Duration:** 2–3 years

## What you'll know how to do
- Own a **complete product** (not just a sub-system) from concept to mass-production.
- Lead a multi-discipline design review (you're the Design Lead in the SOP).
- Run **3D tolerance simulation** (CETOL / 3DCS / VSA).
- Conduct **DFMEA** sessions.
- Apply DFx: DFM, DFA, DFR, DFI, DFS, DFE.
- Run **DoE** / robust design experiments.
- Should-cost a design (aPriori / DFMA).
- Mentor formally (1–2 juniors).
- Write a **technical report** that customers / regulators read.

## Tools added
- **3D tolerance simulation:** Sigmetrix CETOL 6σ or 3DCS or Siemens VSA
- **Advanced FEA:** Ansys Mechanical / Abaqus (work with the analyst, learn to set up models)
- **CAM awareness:** Mastercam / NX CAM (you don't program — you understand the constraints)
- **Should-cost:** aPriori / Boothroyd DFMA Concurrent Costing
- **FMEA:** APIS IQ-RM or Relyence
- **Statistical:** Minitab or JMP for DoE / SPC
- **PLM:** intermediate Windchill — change management, ECN routing

## Books to read
1. **Bickford — Bolted Joints** (full)
2. **O'Connor — Practical Reliability Engineering**
3. **Carlson — Effective FMEAs**
4. **Liker & Morgan — The Toyota Product Development System**
5. **Ulrich & Eppinger — Product Design and Development**
6. **Drake — Dimensioning and Tolerancing Handbook** (reference)
7. **Bathe — Finite Element Procedures** (theoretical depth)

## Process to follow
- You are now the **Design Lead** for at least one product line.
- You **own the package**: nominate reviewers, chair meetings, sign IFR gate, recommend IFA, recommend IFC to the Engineering Manager.
- You **run the comment log consolidation** and disposition.
- You drive **lessons-learned** at end of project and feed corporate knowledge base.

## Assignments

### A3.1 — Own a Full Product Through IFR/IFA/IFC
- **Brief:** Take a real product (or simulated brief: e.g., a portable winch, a robotic gripper, a battery pack housing). Own it from concept to IFC. Use the full SOP.
- **Must include:** Project plan, FRD, DFMEA, multiple design reviews, tolerance simulation (3D where possible), should-cost analysis, full MBD release.
- **Duration:** 3–6 months.

### A3.2 — DFMEA Workshop (you facilitate)
- **Brief:** Lead a DFMEA on one of your products. Invite cross-functional team (Mfg, Quality, Service, real or simulated). Capture FMEA in the standard template. Implement actions.
- **Learning goals:** Facilitation skills, risk thinking, structured failure-mode analysis.

### A3.3 — Robust Design / DoE Study
- **Brief:** Pick a parameter on one of your designs (e.g., a sealing force, an interference fit, a clearance). Design and run a Taguchi or factorial DoE (real or simulated) to find robust setpoints.
- **Learning goals:** Variation thinking; Taguchi/Montgomery.

### A3.4 — Cost-Down Project
- **Brief:** Take an existing product. Apply should-cost analysis. Identify top-5 cost drivers. Propose redesigns. Present business case.
- **Learning goals:** Engineering economics; influencing without authority.

### A3.5 — Technical Paper / Whitepaper
- **Brief:** Write a 4–8 page technical paper on a design challenge you solved. Suitable for: internal knowledge base, an IMechE/ASME conference, or a vendor blog.
- **Learning goals:** Technical writing. The senior-defining skill.

### A3.6 — Mentor an L1 through 4 assignments
- **Brief:** Formally mentor a junior. Sign their checker reviews. Hold weekly 1-on-1s. Help them graduate to L2.
- **Learning goals:** Leadership begins.

## Graduation test (L3 → L4)
- [ ] You've owned at least one complete product from concept to IFC.
- [ ] You've led at least 5 multi-discipline design reviews.
- [ ] You've published one paper or internal whitepaper.
- [ ] You've successfully mentored at least one engineer to a level promotion.
- [ ] You can independently negotiate scope and timing with PM / customer.
- [ ] You're recognised by at least one cross-functional discipline (Mfg / Quality / Service) as their preferred designer to work with.

## Resume milestone
> **Senior Mechanical Designer:** Owned end-to-end design of [product] from concept through mass production, leading multi-discipline reviews per [standard] SOP. Conducted 3D tolerance simulation (CETOL/3DCS), DFMEA, DoE-based robust optimisation, and should-cost analysis (aPriori) reducing BOM cost by X%. Authored technical paper *"[title]"* presented at [venue]. Mentored N junior designers to promotion. *[Portfolio + publications link]*

---

# LEVEL 4 — Lead Designer
*"I own the architecture. I run the process. I drive the standards."*

**Duration:** 3–4 years (cumulative ~6–9 years experience)

## What you'll know how to do
- Define **product architecture** (the decomposition into sub-systems, interfaces, ICDs).
- Run **set-based concurrent engineering** (multiple options carried through IFR).
- Author / evolve **company standards** (drafting, GD&T, MBD, materials).
- Run a **portfolio of projects** simultaneously through their gates.
- Coach Senior Designers; build career ladders.
- Engage **customers/vendors** as the technical authority.
- Drive **digital thread** initiatives (CAD ↔ PLM ↔ ERP ↔ MES ↔ Field).
- Run **post-mortems/retros** that change behaviour.

## Tools added
- **Requirements management:** Jama / DOORS / Polarion
- **Project portfolio:** Jira, MS Project / Smartsheet
- **Analytics:** PowerBI / Tableau for engineering KPI dashboards
- **AI/automation:** scripted ModelCHECK rules, custom JLink/Python tools, AI design-check pilots
- **3D tolerance simulation:** owner-level
- **Generative design:** evaluate and pilot

## Books to read
1. **Pahl & Beitz — Engineering Design** (full)
2. **Allen Ward — Lean Product and Process Development** (SBCE)
3. **Kossiakoff — Systems Engineering Principles and Practice**
4. **Bryan Fischer — Mastering Model-Based Definition**
5. **Stuart Pugh — Total Design**
6. **Genichi Taguchi — Robust Design**
7. **Camille Fournier — The Manager's Path** (even if you stay IC)

## Process to follow
- You **own the SOP itself** for your team. Improve it. Audit compliance.
- You **chair the cross-project Engineering Quality** review.
- You're the **deputy** to the Engineering Manager on the IFC gate for non-strategic releases.
- You **govern** the corporate part library, drafting standard, materials AML.

## Assignments

### A4.1 — Stand Up the Design Decision Log for a Project Family
- **Brief:** Implement Design Decision Log in Confluence/Notion across one product line. Backfill from past 2 projects. Train team.
- **Outcome:** Institutional memory now exists.

### A4.2 — Run an SBCE Pilot
- **Brief:** Pick a complex sub-system on a new project. Carry 2–3 design options through IFR. Use data to eliminate. Document outcome vs traditional approach.

### A4.3 — Improve an Internal Standard
- **Brief:** Pick a corporate standard (e.g., the drafting std, fastener torque table, MBD start part). Lead its annual review with discipline leads. Issue updated revision.

### A4.4 — Audit + Improve Compliance with the Design Review SOP
- **Brief:** Audit 5 recent IFC releases against the SOP checklists. Report gaps. Propose 3 changes. Champion adoption.

### A4.5 — Build an Engineering KPI Dashboard
- **Brief:** Define engineering KPIs (comment trends, cycle times, ECN counts, FAI pass rates). Build live PowerBI/Tableau dashboard. Present monthly to management.

### A4.6 — Customer-Facing Technical Lead Role
- **Brief:** Be the technical face to a customer on a meaningful project. Negotiate requirements. Defend design decisions. Manage scope.

### A4.7 — Develop an L2 → L3 Engineer
- **Brief:** Formally develop a designer through a full year toward promotion. Define their development plan. Mentor weekly. Champion them at calibration.

## Graduation test (L4 → L5)
- [ ] You've shipped multiple products to mass production through your processes.
- [ ] At least one company standard has your name on it.
- [ ] You've successfully developed at least one Senior Designer.
- [ ] You're consulted on engineering decisions outside your direct projects.
- [ ] You can run a customer technical meeting without supervision and walk out with the right outcome.
- [ ] You've contributed to (or are contributing to) an external standard, conference, or publication.

## Resume milestone
> **Lead Mechanical Designer:** Lead engineering authority on [product family] (Rev. value $XXM). Owned architecture, interfaces, and design quality. Established [Design Decision Log / SBCE practice / KPI dashboard / company standard]. Mentored team of N designers; promoted Y to Senior level. Customer-facing technical lead on [marquee project]. Reduced design cycle time X%, drove BOM cost down Y%, improved first-pass FAI yield to Z%. Co-author of [standard / paper / patent]. *[Portfolio]*

---

# LEVEL 5 — Principal / Senior Mechanical Designer
*"Industry-recognised. Defines the roadmap. Mentors leads. Solves the unsolvable."*

**Duration:** 4–5+ years from start (cumulative typically 10+ years)

## What you'll know how to do
- Define **multi-year engineering technology roadmaps** (which CAD, which simulation tools, which AI bets, when MBD Stage 3, etc.).
- **Solve any problem statement** — by knowing how to decompose, who to involve, what to read, when to prototype, when to simulate.
- Set **R&D direction** and link it to business strategy.
- Represent the company in **standards bodies, conferences, customer/regulator boards**.
- Build the **next generation** of senior engineers — your legacy is the team you leave behind.

## Tools — you've moved beyond tools
At this level, tools are means to ends. You **choose** which tools the organisation should adopt, fund, sunset. You pilot frontier tech (AI, generative, AR/VR) and judge what crosses the chasm.

## Books — you re-read the great ones and read across disciplines
- **Pahl & Beitz** (annually)
- **Toyota Product Development System** (re-read in light of current company)
- **Skunk Works** (Ben Rich) — for inspiration on what's possible
- **Engineering and the Mind's Eye** (Ferguson) — for reflection
- **One non-engineering book a quarter** — economics, biography, design, philosophy, history
- **Standards drafts and committee papers** — you're shaping them now

## Process — you ARE the process
You define what "good" looks like. You're the **last line of defense at IFC gate** for strategic releases. You **govern engineering quality** for the organisation.

## What "solves any problem" actually means

A true L5 has built a personal **problem-solving framework**, roughly:

1. **Decompose** — restate the problem in your own words; identify what's actually being asked vs what's been said.
2. **Find the prior art** — does anyone in our team, this company, this industry, or any industry have a similar problem? (Search lessons-learned, ASME papers, patents, conferences, your network.)
3. **Identify what you don't know** — list assumptions, get them tested cheaply.
4. **Choose the cheapest-to-falsify path** — analytical first if possible, prototype next, full sim/test last.
5. **Recruit the team** — who needs to be involved? Who decides? Who's affected?
6. **Apply the right process discipline** — formal review for risk, lighter for novelty.
7. **Iterate with feedback loops** — short cycles, capture learning, share early.
8. **Deliver and document** — not just the solution, but the reasoning (for the next person).

This is what 10+ years of disciplined practice **becomes**.

## Assignments at L5 — they're called "engagements"
- **Set the 3-year mechanical engineering technology roadmap.**
- **Lead a moonshot project** that the company isn't sure is possible.
- **Author a patent** that protects a meaningful business position.
- **Found / lead an internal community of practice** (e.g., MBD guild, materials community).
- **Represent the company** in ASME / ISO / SAE / IMechE working group.
- **Identify and develop your successor** — by name, by plan.

## Resume milestone
> **Principal Mechanical Designer / Senior Mechanical Designer:** Technical authority for [product line / function]. Defined and executed the [3-year engineering technology roadmap / MBD transformation / generative design adoption]. Inventor on N patents. Author of M publications. Active member of [ASME/IMechE/SAE] [committee]. Built engineering practices that scaled the org from X to Y engineers without compromising design quality. Mentored Z engineers to Senior or Lead. *[Patents / publications / talks]*

---

# How to actually run this roadmap (the operating model)

## For the individual

1. **Pick your current level** honestly (use the graduation tests).
2. **Start with the first assignment** at your current level — don't skip.
3. **Open the corresponding chapters** of the books listed.
4. **Use the actual SOP** for every assignment delivery — checklists, comment log, the works.
5. **Find a checker / mentor** for every submission — without external review, you don't grow.
6. **Track progress** in `07_roadmap/trackers/Personal_Progress_Tracker.md`.
7. **Update your portfolio** within 30 days of every assignment.
8. **Update your resume** at every level milestone.

## For the team / manager

1. **Place every engineer on the ladder** during their next 1-on-1.
2. **Assign one growth assignment** per quarter, in addition to project work.
3. **Pair every L0/L1 with an L2+ mentor.**
4. **Run a quarterly "design clinic"** — engineers present a finished assignment for group review.
5. **Maintain a team library** of the books — budget ~£300–500/eng/year.
6. **Recognise progression** publicly when someone graduates a level.
7. **Tie promotions** to the graduation tests — objective, evidence-based.

## Time budgeting

| Activity | Time per week |
|---|---|
| Project / day-job work | 30–35 hrs |
| Growth assignment work | 3–5 hrs |
| Reading | 2–3 hrs |
| Mentoring (giving or receiving) | 1–2 hrs |
| Reviewing others' work | 1–2 hrs |
| **Total** | **~40 hrs** |

Growth time is **part of the job**, not extra. Managers who don't carve it out get teams that stagnate.

---

# Portfolio — what to build and how to present it

A real portfolio (not a list of skills) is the single biggest career multiplier.

### Per-assignment artefacts (always)
1. **One-page summary:** problem, approach, key decisions, result, lessons. With one hero image.
2. **CAD files:** native + STEP + PDF drawing (link to portfolio storage).
3. **Process artefacts:** Self-Check, Comment Log, MoM, Release Register entry (anonymised if needed).
4. **Calculations:** Mathcad / Excel.
5. **Simulation:** if FEA done, results report.
6. **Reflection:** what you'd do differently.

### Where to host
- **GrabCAD Workbench / Onshape Public / GitHub** for files.
- **Personal site** (Carrd, Notion-as-site, simple HTML, Webflow) for the summary pages.
- **LinkedIn** for the headline + key projects.
- **Behance / personal PDF book** for visual presentation.

### What recruiters and managers actually look for
- Evidence you **followed a process** (not just "made cool models")
- Evidence you **thought about cost, manufacturing, quality** — not just geometry
- Evidence you **incorporated feedback** (comment logs showing real iteration)
- Evidence you can **communicate** — written, visual, verbal (a 2-min Loom of you walking through a design is gold)
- Evidence of **progression** — each project visibly harder than the last

---

# Resume — the level-by-level template

Use the resume milestones above as starting points. General principles:

- **Lead with outcomes**, not activities. *"Reduced BOM cost 18%"* > *"Worked on cost reduction"*.
- **Quantify everything** — money, time, mass, count, percentage.
- **Cite standards** — *"per ASME Y14.5-2018"* lands with hiring managers.
- **Show the process** — *"led IFR/IFA/IFC reviews per [company standard]"* signals discipline.
- **Link the portfolio** — a recruiter who can see your work decides in 60 seconds.
- **One page until L4**, two pages from L4 onwards.

See `07_roadmap/portfolio_templates/Resume_Template.md` for full level-by-level resume templates.

---

# Anti-patterns — what kills careers at every level

| Level | The trap |
|---|---|
| L0 | Skipping fundamentals because tutorials feel slow |
| L1 | Modelling beautifully but ignoring drafting standards |
| L2 | Applying GD&T from habit instead of from function and stack-up |
| L3 | Becoming "the CAD expert" instead of "the design expert" |
| L4 | Doing the work yourself because it's faster than coaching |
| L5 | Resting on past technical authority instead of staying current |

---

# Final word

> *"In 5 years, you will be the same person you are today, except for the books you read, the people you meet, and the work you ship."*

This roadmap is the **scaffolding**. The actual climbing is yours.

Every assignment you finish — using the real process, with a real checker, against the real standard — moves you forward by an amount that compounds.

Engineers who run this roadmap consistently for **3 years** out-perform those who don't by an unrecognisable margin.

**Start with assignment A0.1 — the hex bolt. Today.**

---

**Companion files in this folder:**
- `assignments/` — detailed brief for each assignment (one file per assignment)
- `portfolio_templates/Assignment_Writeup_Template.md`
- `portfolio_templates/Resume_Template.md`
- `trackers/Personal_Progress_Tracker.md`
- `trackers/Team_Progression_Board.md`

**Maintained alongside the full Design Review Kit.**
Version 1.0 · 2026-05-21
