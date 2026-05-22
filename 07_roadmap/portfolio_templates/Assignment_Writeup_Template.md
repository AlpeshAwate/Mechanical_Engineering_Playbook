# Assignment Write-up Template
**Use this template for every assignment. It IS your portfolio entry.**

> Aim for **1 page**. If it spills to 2, you're explaining too much. The portfolio is the work — this is the signpost.

---

## [Assignment Code: Title]
*e.g., A2.1 — Bracket-to-Chassis GD&T*

**Designer:** [Your name]
**Level:** L0 / L1 / L2 / L3 / L4 / L5
**Duration:** [actual hours]   **Completed:** [YYYY-MM-DD]
**Reviewer / Checker:** [Name]
**Mentor / Lead:** [Name]

---

### Problem (1–2 sentences)
What were you trying to solve? State it the way you'd explain it to another engineer.

> *Example: Design a bracket that mounts to a customer's chassis and locates a shaft bore within 0.1 mm true position, surviving outdoor service for 10 years.*

### Approach (3–5 bullets)
What process did you follow? Name the methodology. Cite the standards.

- *Started with Functional Requirements Document defining the 0.1 mm KPC*
- *Ran 1D worst-case + RSS tolerance stack-up in Excel*
- *Built datum cascade aligned with customer's chassis fixture*
- *Applied GD&T per ASME Y14.5-2018 (10-step process)*
- *Released as MBD package: Creo with semantic PMI + STEP AP242 + 3D PDF*

### Key decisions (the heart of the page)
2–4 decisions you made, what alternatives you considered, why you chose what you did.

| Decision | Alternatives considered | Chose | Why |
|---|---|---|---|
| Datum A = back face | Front face, edge | Back face | Mates against chassis — functional contact |
| Position tol 0.05 Ⓜ on bore | 0.1 / 0.025 | 0.05 Ⓜ | Stack-up showed margin 0.05; Ⓜ for clearance bonus |
| Material AlSi10Mg cast | Steel 1.4301 / billet Al | AlSi10Mg | Mass target met; 40% cheaper at volume; outdoor OK with coating |

### Result (with numbers)
- Stack-up closes at WC = 0.09 mm vs required 0.10 ← **margin: 11%**
- Mass: 0.42 kg vs 0.50 kg target
- BOM cost (should-cost): £8.40 vs £12 budget
- IFR review: 2 Cat-B comments, 0 Cat-A
- IFC released [date]

### Lessons learned
What would you do differently next time? (Be honest — this is what marks you as a serious engineer.)

> *I tolerance-stacked after the first concept and discovered the dowel was over-tight. Next time I'll stack-up before any FCF value goes on the drawing.*

### Artefacts (links)
- 📁 CAD package: [link to GrabCAD / Onshape Public / Drive]
- 📄 Drawing PDF: [link]
- 📊 Tolerance stack-up: [link to Excel]
- 📐 STEP AP242: [link]
- 📑 FEA / calc report: [link if applicable]
- 📋 Comment log: [link]
- 📝 MoM: [link]
- 🎥 Walkthrough video (2 min): [Loom link]

### Hero image
*One image that captures the work. Render, screenshot, or annotated drawing extract. Size: 1920×1080.*

---

**Process artefacts included:**
- [x] Designer Self-Check signed
- [x] Checker review with comment log
- [x] Review meeting MoM
- [x] IFC release sign-off
- [x] Master Release Register entry

---

> *Template version 1.0 · Replace italic guidance text with your content; delete sections that don't apply at your level.*
