# VA / VE — Universal Procedure for Performing Value Analysis & Value Engineering
**Companion to the Design Review SOP, GD&T, MBD, Engineering Excellence, Tools, and Mastery Roadmap guides**

---

## 1. What VA and VE actually are (and aren't)

| Term | When | Focus |
|---|---|---|
| **Value Engineering (VE)** | Applied during **new product design** (before production) | Designing-in value from the start |
| **Value Analysis (VA)** | Applied on **existing products** in production | Removing cost from what you already make |
| **VAVE** | Common umbrella term | The combined practice |

**Originated by:** Lawrence D. Miles at General Electric, 1947.
**Governing standard:** SAVE International — Value Methodology Standard.
**Certifications:** AVS, CVS (Associate / Certified Value Specialist).

### The fundamental equation

```
            Function
Value  =  ─────────────
              Cost
```

> **VAVE is NOT cost-cutting.** Cost-cutting reduces the denominator. VAVE *maintains or improves the function* while reducing the cost. Anything that drops the function below customer-acceptable is **not** a valid VAVE outcome — it's a quality erosion.

### What VAVE attacks
- Over-specification (tolerances tighter than function needs)
- Over-engineering (features customers don't value)
- Over-processing (unnecessary operations / finishes)
- Over-sourcing (premium materials where standard works)
- Hidden cost (assembly time, scrap, inspection, packaging, warranty)
- Legacy choices (decisions inherited from earlier programs, never re-examined)

---

## 2. When to run VAVE (the trigger map)

| Trigger | Type | Usually drives |
|---|---|---|
| New product entering detailed design | VE | Design-in optimisation |
| Cost target gap at IFA/IFC | VE | Targeted cost-down before release |
| Annual cost-down program | VA | Production-line redesign |
| Margin erosion / commodity cycle | VA | Material substitution / re-sourcing |
| Customer-imposed price reduction | VA | Defensive VAVE |
| New competitor at lower price | VA | Re-architecture |
| Material / part obsolescence | VA | Forced redesign — leverage it |
| New manufacturing capability | VA | Process-substitution VAVE |
| Field issue / warranty cost spike | VA + DFR | Combine VAVE with reliability fix |
| ESG / sustainability target | VA | Sustainability-led VAVE |

---

## 3. The Universal 6-Phase VAVE Procedure (per SAVE International)

The SAVE Job Plan is the recognised universal procedure. Every company adapts it — but the bones are these six phases:

```
1. INFORMATION → 2. FUNCTION ANALYSIS → 3. CREATIVE
       ↓
6. PRESENTATION ← 5. DEVELOPMENT ← 4. EVALUATION
```

Plus an **Implementation / Audit** wrap-around. Total cycle typically **3–12 weeks** depending on product complexity.

### Phase 1 — INFORMATION (Define the scope and baseline)
**Duration:** 5–15% of effort

**Activities:**
- Define the **product scope** (single part, assembly, full product, family).
- Build the **baseline cost model** (should-cost): material + labour + overhead + tooling amortisation + scrap + warranty.
- Gather **drawings, BOM, routings, supplier prices, volumes, lifecycle data, warranty data, customer feedback, specifications**.
- Identify **stakeholders** (Mfg, Quality, Procurement, Service, Sales, Customer).
- Define the **target** (e.g., 15% cost reduction with zero function loss in 90 days).
- Capture **constraints** (regulatory, customer specs, interfaces that can't change).

**Outputs:**
- Scope statement
- Baseline cost breakdown (per part, per process, per category)
- Constraints list
- Quantified VAVE target

**Tools/templates:** aPriori / Boothroyd should-cost · `08_vave/templates/Baseline_Cost_Sheet.csv` · `Scope_Charter.md`

### Phase 2 — FUNCTION ANALYSIS (the heart of VAVE — what makes it different from cost-cutting)
**Duration:** 15–25% of effort

This is the phase most "cost-cutting workshops" skip — which is why most fail.

**Activities:**
- For every part / sub-assembly, identify its **functions** using the **two-word rule**: *active verb + measurable noun*.
  - ✅ "Transmit torque", "Resist corrosion", "Locate shaft", "Dissipate heat"
  - ❌ "Be strong", "Look nice", "Work well"
- Classify each function:
  - **Basic function** — the reason the product exists (the customer pays for this)
  - **Secondary function** — supports the basic function (necessary)
  - **Aesthetic / sell function** — perceived value (often debatable)
  - **Unwanted function** — side-effects (noise, heat, weight)
- Build a **FAST diagram** (Function Analysis System Technique) — a tree showing How? (left) and Why? (right) for every function.
- Allocate **baseline cost to each function** (function-cost matrix).
- Identify **mismatches:** high cost on low-value function → prime VAVE target.

**Outputs:**
- Function list (verb-noun, classified)
- **FAST diagram**
- **Function-Cost Matrix** (functions × cost)
- Ranked VAVE targets ("Function X consumes 38% of cost but is secondary — top candidate")

**Tools/templates:** Whiteboard / Miro for FAST · `Function_Cost_Matrix.csv` · `FAST_Diagram_Template.md`

> **The defining VAVE question:** *"Does this function justify this cost?"* If the answer isn't an obvious "yes", the function is a VAVE target.

### Phase 3 — CREATIVE / SPECULATION (Generate alternatives)
**Duration:** 10–15% of effort

**Activities:**
- For each ranked target function, brainstorm **alternative ways to perform that function** at lower cost.
- **Rules:**
  - Quantity first, quality second (defer judgement)
  - No criticism during brainstorming
  - Build on others' ideas
  - Wild ideas welcome — they often inspire workable ones
- Techniques to use:
  - SCAMPER (Substitute / Combine / Adapt / Modify / Put to other use / Eliminate / Reverse)
  - TRIZ inventive principles (40 principles for engineering contradictions)
  - Analogy from other industries
  - Standard-part substitution
  - Process substitution (machining → casting; welded → cast; assembly → integrated)
  - Material substitution (alloy → engineering plastic; steel → aluminium)
  - Tolerance relaxation where function allows
  - Make/Buy reversal
  - Eliminate (the highest-value VAVE outcome — remove the part entirely)

**Outputs:**
- Idea log (target: 30–100 ideas per target function — quantity matters)

**Tools/templates:** `Idea_Log.csv` · Miro brainstorm board

### Phase 4 — EVALUATION / JUDGEMENT (Filter the ideas)
**Duration:** 10–15% of effort

**Activities:**
- Group similar ideas (affinity diagram)
- Quick **feasibility scoring** (1–5) on: technical feasibility, cost saving, risk, time to implement, regulatory impact.
- Use a **weighted decision matrix** to rank ideas.
- Shortlist top 5–15 ideas for development.
- Kill the rest with a brief rationale (so they're not re-proposed in 6 months).

**Outputs:**
- Decision matrix (Excel)
- Shortlist of ideas to develop
- Killed-ideas log with rationale

**Tools/templates:** `Decision_Matrix.csv` · `Killed_Ideas_Log.csv`

### Phase 5 — DEVELOPMENT (Engineer the shortlisted ideas)
**Duration:** 30–40% of effort

For each shortlisted idea, develop:
- **Engineering analysis:** does it meet function, stress, life, regulatory?
- **Should-cost:** new cost vs baseline cost — net saving
- **Investment required:** tooling, qualification, FAI, NRE
- **Payback period** (NRE ÷ annual saving)
- **Risk assessment:** technical, schedule, supply, customer acceptance
- **Implementation path:** ECN, qualification testing, customer notification
- **Sustainability impact:** embedded carbon, end-of-life

This is where most VAVE programs need real engineering hours — don't shortcut it.

**Outputs:**
- Per-idea **VAVE Proposal Sheet** (1 page each)
- Engineering analysis attachments
- Updated business case

**Tools/templates:** `VAVE_Proposal_Sheet.md` · CAD redesigns · FEA / DFMEA where applicable

### Phase 6 — PRESENTATION / RECOMMENDATION (Decision)
**Duration:** 5–10% of effort

**Activities:**
- Compile the **VAVE Report**: baseline, functions, top ideas, business cases, recommendations.
- Present to **VAVE Steering Committee** (Eng Mgr + Procurement + Operations + Finance + Sales + Customer if applicable).
- For each recommendation, get a decision: **Accept / Reject / Defer / Combine with another**.
- Accepted ideas → enter the **ECN process** via the Design Review SOP.

**Outputs:**
- VAVE Report (deck + spreadsheet)
- Decision log with owner + due dates
- ECN registrations for accepted ideas

**Tools/templates:** `VAVE_Report_Template.md` · ECN form from `03_templates/`

### Phase 7 — IMPLEMENTATION & AUDIT (the unglamorous part that determines success)
**Duration:** weeks to months after decision

**Activities:**
- Each accepted idea runs through the **mini Design Review** loop (from the SOP):
  - ECN raised
  - Mini multi-discipline review
  - Drawing/model updated
  - Qualification testing (where required)
  - Customer notification (where required)
  - Tooling change
  - First-article inspection (FAI)
  - Use-up plan for legacy stock
- Track each idea to **realised savings** (not predicted).
- Audit at +90 days and +12 months to confirm the saving stuck.

**Outputs:**
- Implementation tracker
- Realised vs predicted savings report
- Lessons-learned for next VAVE cycle

---

## 4. VAVE Team Composition (cross-functional is non-negotiable)

| Role | Why critical |
|---|---|
| **VAVE Facilitator (Lead)** | Drives the methodology; preferably CVS-certified |
| **Design Engineering** | Knows the function, can redesign |
| **Manufacturing Engineering** | Knows the cost drivers in production |
| **Quality** | Defends inspectability and customer specs |
| **Procurement** | Knows supply markets, prices, AVL |
| **Industrial / Process Engineering** | Knows assembly, throughput, labour |
| **Service / Field** | Knows what fails, what's hard to maintain |
| **Sales / Product Management** | Speaks for the customer/market |
| **Finance** | Validates the cost model and savings |
| **Customer rep (when applicable)** | For customer-imposed VAVE or aerospace/auto |

**Team size:** 6–10 ideal. Below 6, you miss perspectives. Above 10, the workshop becomes inefficient.

---

## 5. Where the savings actually come from (the empirical heat map)

Across hundreds of published VAVE case studies, savings cluster here:

| Savings source | Typical share |
|---|---|
| **Part / feature elimination** | 20–30% |
| **Material substitution** | 15–25% |
| **Tolerance relaxation** | 10–20% |
| **Standardisation** (fasteners, vendor parts) | 10–15% |
| **Process substitution** (cast vs machined etc.) | 10–15% |
| **Make-vs-buy reversal** | 5–10% |
| **Packaging / logistics** | 5–10% |
| **Assembly time reduction (DFA)** | 5–10% |

> **The single highest-leverage VAVE move is to eliminate a part entirely.** Apply the Boothroyd 3-question test (does it move? must it be different material? must it be separate for assembly/service?) — if "no" to all three, it's a candidate to eliminate.

---

## 6. Common pitfalls (and how to avoid them)

| ❌ Pitfall | ✅ Counter-move |
|---|---|
| Skipping Function Analysis ("we know what it does") | Force the verb-noun discipline. Without it, you're cost-cutting, not VAVE. |
| Only Engineering in the room | Cross-functional team is the whole point |
| Predicted savings vs realised savings drift | Audit at +90 and +12 months |
| Customer approval surprise | Identify customer-touch features early; involve customer or sales rep |
| Tolerance relaxation breaks downstream assembly | Re-do tolerance stack-up after every change |
| Material substitution breaks regulatory compliance | Compliance matrix updated for every change |
| Ideas killed without rationale (re-proposed in 6 months) | Killed-ideas log with brief why |
| VAVE done once and never repeated | Annual VA cadence on top SKUs; VE built into every NPI |
| "Cost-cut" disguised as VAVE | Function-value test: any change that drops function below customer-acceptable is rejected |
| Savings reported but never landed in P&L | Finance signs off realised savings, not predicted |
| Treating VAVE as "Procurement's job" | Procurement runs commercial negotiation; VAVE is engineering value re-creation |

---

## 7. VAVE governance (the operating model)

### Per-product cadence
- **VE built into NPI:** mandatory VAVE step between IFR and IFA on every new product.
- **VA cycle:** annual on Top-20 SKUs by volume or cost contribution.
- **Reactive VA:** triggered by margin erosion, competitor price, customer demand.

### Committee structure
- **VAVE Steering Committee** — meets monthly; approves charters, releases NRE budget, signs off realised savings. Eng Mgr + Procurement + Operations + Finance + Sales.
- **VAVE Workshops** — chartered per product, 3–12 weeks, 6–10 people.
- **Implementation Tracker** — owned by Project Management Office (PMO).

### KPIs to track
| KPI | Target |
|---|---|
| % new products with VE step before IFA | 100% |
| Annual VAVE saving as % of COGS | 1–3% (sustained) |
| Realised vs predicted savings | ≥ 80% |
| Average payback period | < 12 months |
| Number of ideas generated per workshop | 30–100 |
| Idea-to-implementation cycle time | < 6 months |
| Saving sustained at +12 months | ≥ 90% of landed |

---

## 8. How VAVE fits into the Design Review SOP

| SOP Stage | VAVE activity |
|---|---|
| Concept | Function analysis at architecture level (early VE) |
| IFR | Should-cost baseline established; quick VE pass |
| **Between IFR and IFA** | **Formal VE workshop** for any product missing cost target |
| IFA | Cost target confirmed; VAVE-driven changes incorporated |
| IFC | Locked baseline; no further VAVE until production stable |
| As-Built | Production cost validated vs forecast |
| **Annual** | **Formal VA cycle** on Top-20 SKUs by COGS contribution |
| Post-ECN | Audit savings landed; update Master Register |

VAVE-driven changes are **always implemented via the standard ECN process** from `03_templates/ECN_ECO.md` — no shortcuts.

---

## 9. VAVE vs adjacent practices — clear the confusion

| Practice | What it is | How it differs from VAVE |
|---|---|---|
| **VAVE** | Function-based value optimisation | Function comes first, cost second |
| **Cost reduction / cost-cutting** | Drop cost by any means | Often drops function — different mindset |
| **DFM / DFA** | Design for ease of manufacture / assembly | A subset of VAVE techniques |
| **Should-cost** | Bottom-up cost modelling | A tool used within VAVE, not VAVE itself |
| **Lean / waste elimination** | Removes process waste | Process-focused; VAVE is product-focused |
| **Six Sigma** | Reduces variation | Quality-focused; complementary to VAVE |
| **TRIZ** | Innovation methodology | A creativity tool used in VAVE Phase 3 |
| **Strategic sourcing** | Procurement-driven cost negotiation | Negotiation; VAVE re-engineers the spec |
| **Tear-down analysis** | Reverse engineering competitors | Input to VAVE, not VAVE itself |

---

## 10. Tools used at each phase

| Phase | Tools |
|---|---|
| Information | aPriori, DFMA Concurrent Costing, ERP cost extracts, supplier quotes, sales/warranty data |
| Function Analysis | Whiteboard / Miro / Mural for FAST, Excel function-cost matrix |
| Creative | Brainstorming, SCAMPER, TRIZ, idea-management software (Brightidea, IdeaScale) |
| Evaluation | Weighted decision matrix (Excel), Pugh matrix |
| Development | CAD, FEA (Ansys, Creo Simulate), aPriori, Mathcad, DFMEA tools |
| Presentation | PowerPoint / Pitch / Notion; the Steering Committee deck |
| Implementation | ECN process (from this kit), PLM (Windchill), MES, tracker (Jira/Smartsheet) |
| Audit | PowerBI / Tableau dashboards; Finance reports |

---

## 11. Quick-start templates included

In `08_vave/templates/`:
- `Scope_Charter.md` — defines the workshop
- `Baseline_Cost_Sheet.csv` — per-part / per-feature cost breakdown
- `Function_Cost_Matrix.csv` — functions × cost allocation
- `FAST_Diagram_Template.md` — function-tree template
- `Idea_Log.csv` — Phase 3 brainstorm capture
- `Decision_Matrix.csv` — Phase 4 weighted scoring
- `VAVE_Proposal_Sheet.md` — 1-page per shortlisted idea
- `VAVE_Report_Template.md` — final deck/report structure
- `Implementation_Tracker.csv` — accepted-idea tracking to realised savings
- `Killed_Ideas_Log.csv` — rejected ideas with rationale

In `08_vave/examples/`:
- `Example_Bracket_VAVE.md` — worked example end-to-end

---

## 12. A 6-week VAVE workshop timeline (template)

| Week | Phase | Activities | Time commitment |
|---|---|---|---|
| 1 | Information | Kickoff, scope charter, baseline cost gathering | 4 hrs team + 8 hrs Lead solo |
| 2 | Function Analysis | Verb-noun list, FAST diagram, cost allocation | Full-day workshop |
| 3 | Creative | Idea generation across all targets | 1.5-day workshop |
| 4 | Evaluation | Affinity, scoring, shortlist | Half-day workshop |
| 5 | Development | Each shortlisted idea developed (parallel work) | 6–8 hrs / idea (engineering) |
| 6 | Presentation | Compile report; Steering Committee review | Half-day Lead + 2-hr Steering Committee |
| 7+ | Implementation | ECN, redesign, qualification, tooling, FAI | Per change; usually 1–6 months |
| +90d | Audit | Realised savings check | 2 hrs Finance + Lead |
| +12mo | Audit | Sustained savings check | 2 hrs Finance + Lead |

---

## 13. The defining test — is what you did actually VAVE?

After every change, ask:
1. **Function:** does the product still perform every basic and secondary function?
2. **Customer:** would the customer accept this if they knew?
3. **Cost:** did the realised cost go down?
4. **Audit:** is Finance reporting the saving?

If all four are YES → it was VAVE.
If function dropped → it was cost-cutting (re-classify).
If cost didn't actually land → it was theatre (do better next time).

---

## 14. References

- **SAVE International — Value Methodology Standard** (the authoritative source)
- **Lawrence D. Miles — Techniques of Value Analysis and Engineering** (the founding text)
- **Thomas Snodgrass / Theodore Fowlke — Function Analysis** (FAST methodology)
- **Stuart Pugh — Total Design** (Pugh decision matrix)
- **Genrich Altshuller — TRIZ-related works** (40 principles of invention)
- **Boothroyd, Dewhurst, Knight — Product Design for M&A** (DFA — overlaps heavily with VAVE)
- ISO 9001 / IATF 16949 / AS9100 — quality systems with VAVE alignment
- AVS / CVS certification — SAVE International

---

## 15. Final word

> *"VAVE is not a workshop you run once. It is a discipline you build into your engineering culture."*

The companies that win on VAVE do three things:
1. **They make VE mandatory on every new product** (built into NPI gate criteria)
2. **They run VA annually on every Top-N SKU** (a cadence, not an event)
3. **They audit realised savings, not predictions** (and Finance owns the number)

Companies that "do a VAVE workshop" once a year tend to deliver 30–50% of predicted savings. Companies that **operationalise VAVE** sustain 1–3% of COGS in savings *year on year* — which compounds into a structural cost advantage no competitor can copy with a single workshop.

---

**End of guide.**

Maintained alongside: `Design_Review_Procedure.md`, `GDT_End_to_End_Process.md`, `MBD_in_Creo_Best_Practice.md`, `Engineering_Excellence_Beyond_Basics.md`, `Useful_Tools_for_Mechanical_Engineers.md`, `Mastery_Reading_List.md`, `00_Mastery_Roadmap.md`.

Version 1.0 · Reviewed: 2026-05-21
