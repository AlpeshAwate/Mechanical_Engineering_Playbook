# Gap Analysis — What's Missing from the Kit
**An honest reflection on what we have vs. what a complete engineering operating system needs.**

---

## What we've built (the strong centre)

A complete **engineering design quality system**:
- Design Review SOP with gates, checklists, templates
- GD&T end-to-end process
- MBD-in-Creo practice
- Engineering Excellence model (8 pillars)
- Tools catalogue
- Mastery Reading List
- 6-level Mastery Roadmap with assignments
- VAVE universal procedure

**This is the centre.** Everything below is what surrounds the centre to make it a complete engineering operating system.

---

## The honest gap map (5 categories)

```
                  ┌─────────────────────────────────────────┐
                  │   CATEGORY A — LIFECYCLE SCOPE          │
                  │   (Before, after, and around design)    │
                  └─────────────────────────────────────────┘
                                     │
                  ┌──────────────────┴──────────────────┐
                  ▼                                     ▼
        Upstream of design                    Downstream of design
        ─ Requirements engineering            ─ V&V / Test plans
        ─ Stage-Gate / NPI framework          ─ Production launch (APQP/PPAP)
        ─ Concept selection                   ─ Field feedback (FRACAS)
        ─ Architecture / system design        ─ Service & sustainment

                  ┌─────────────────────────────────────────┐
                  │   CATEGORY B — CROSS-CUTTING DISCIPLINES│
                  └─────────────────────────────────────────┘
        Risk management (broader than DFMEA)
        Configuration management & variants
        Documentation & technical publications
        Functional safety & regulatory compliance
        Supplier / vendor management

                  ┌─────────────────────────────────────────┐
                  │   CATEGORY C — PEOPLE & OPERATING SYSTEM│
                  └─────────────────────────────────────────┘
        Onboarding playbook (first 30/60/90 days)
        Operating rhythm / meeting cadence
        Communication & writing skills
        Engineering metrics & live dashboards
        Hiring & interview process

                  ┌─────────────────────────────────────────┐
                  │   CATEGORY D — META                     │
                  └─────────────────────────────────────────┘
        Adoption strategy (how to get the team to use this)
        Kit ownership & maintenance
        Audit & compliance to our own SOP

                  ┌─────────────────────────────────────────┐
                  │   CATEGORY E — DOMAIN DEEPENING (later) │
                  └─────────────────────────────────────────┘
        Reliability engineering
        Human factors / ergonomics
        Thermal / EMC / environmental engineering
        Packaging / transport / logistics engineering
```

---

## The genuinely high-impact gaps (in priority order)

These are the ones that, if filled, would compound everything else we've built.

### 🥇 1. Stage-Gate / NPI framework (the umbrella over our SOP)
**Why it matters:** Our Design Review SOP is brilliant within a project. But who decides which projects start? When do they exit Concept → Development → Validation → Launch? Without an NPI framework, design teams optimise locally inside chaos globally.
**Industry standards:** PACE, Stage-Gate (Cooper), NPDI / NPI gate models, ISO 16355.

### 🥇 2. Requirements Engineering (the INPUT to design)
**Why it matters:** Our SOP assumes "a brief exists." Real engineering starts from customer needs → product requirements → engineering requirements → component specs → interface control documents (ICDs). Without this discipline, GD&T is built on shifting sand.
**Tools:** Jama, DOORS, Polarion. **Books:** Robertson — *Mastering the Requirements Process*.

### 🥇 3. Verification & Validation (V&V) plan — the PROOF design works
**Why it matters:** We have FEA. We don't have: DVP&R (Design Verification Plan & Report), qualification test plans, environmental tests, accelerated life tests, certification testing. **A design without a test plan is half a design.**
**Standards:** IEEE 1012 V&V, ISO 9001 §8.3.

### 🥇 4. Production Launch — APQP / PPAP / Control Plans
**Why it matters:** Our SOP ends at IFC + As-Built. But getting to mass production cleanly is its own discipline: production part approval, control plans, process FMEA at depth, supplier qualification, run-at-rate, first-article through to PPAP submission. **The "valley of death" for hardware companies.**
**Frameworks:** APQP (AIAG), PPAP, IATF 16949 for auto; AS9100/AS9145 for aero.

### 🥇 5. Field Feedback Loop / FRACAS
**Why it matters:** Without a closed loop from field → engineering, you keep making the same mistakes for years. FRACAS (Failure Reporting, Analysis, Corrective Action System), warranty analytics, service engineering — these turn field pain into design improvement.

### 🥈 6. Risk Management as a Discipline (broader than DFMEA)
**Why it matters:** DFMEA is product risk. There's also: project risk register, technical risk burn-down, supply chain risk, schedule risk, business risk. Today, our kit's only formal risk artefact is the IFC gate.
**Standards:** ISO 31000, INCOSE risk practices.

### 🥈 7. Configuration Management & Variants
**Why it matters:** "What's in serial number 4127?" is the question every mature engineering org answers in seconds and every immature one panics about. Variants, options, effectivity, baselines, as-built vs as-designed vs as-maintained — none of this is in our kit yet.
**Standards:** EIA-649, ISO 10007.

### 🥈 8. Functional Safety & Regulatory Compliance
**Why it matters:** If your products are machinery, medical, automotive, or anywhere life can be lost, you need formal safety lifecycle: hazard analysis, SIL/PL determination, safety case, technical file, CE/UL/FDA dossier. We mention these — we haven't proceduralised them.
**Standards:** ISO 12100, ISO 13849, IEC 61508, ISO 26262, IEC 62061, ISO 14971 (medical), CE Machinery Directive.

### 🥈 9. Documentation & Technical Publications
**Why it matters:** The product doesn't end at the drawing. Users need manuals. Service techs need procedures. Regulators need technical files. This whole discipline (S1000D for aero, DITA, structured authoring) is invisible in our kit.

### 🥈 10. Supplier / Vendor Management
**Why it matters:** Procurement appears as a *reviewer* in our SOP. But supplier selection, qualification, audits, scorecards, dual-sourcing strategy, supplier development — that's an entire engineering discipline.

### 🥉 11. Onboarding Playbook (first 30/60/90 days)
**Why it matters:** A new hire's first 90 days set their trajectory. We have a roadmap (L0–L5) and a Self-Check checklist. We don't have a concrete "Day 1 / Week 1 / Month 1 / Quarter 1" plan.

### 🥉 12. Operating Rhythm / Meeting Cadence
**Why it matters:** Daily stand-ups? Weekly engineering syncs? Monthly portfolio reviews? Quarterly tech roadmap? The cadence and meeting structure that makes everything else run isn't defined. Everything we've built lives or dies by whether there's a meeting where it happens.

### 🥉 13. Communication & Writing Skills
**Why it matters:** Senior engineers are paid largely for their ability to write specs that don't get misinterpreted, present to executives who don't care about FEA, and negotiate with customers without giving away the margin. Almost nothing in our kit develops this.

### 🥉 14. Engineering Metrics & Live Dashboards (operationalised)
**Why it matters:** We list KPIs in the Excellence guide and in VAVE. We haven't built a real dashboard schema, the data pipeline, or the review cadence that turns metrics into action.

### 🥉 15. Hiring & Interview Process
**Why it matters:** The fastest way to improve a team is to hire well and fire fast. We have promotion criteria (L0–L5 graduation tests) but no equivalent hiring rubric, interview structure, or scorecard.

---

## Category D — Meta (the most easily forgotten)

### 16. Adoption strategy
**The brutal truth:** an unread procedure is worse than no procedure (it creates legal exposure with no benefit). We need a deliberate rollout plan: who owns it, how it's introduced, how compliance is measured, what happens to non-compliers, how it stays alive.

### 17. Kit ownership & maintenance
Who owns this folder? Who reviews it annually? Who proposes updates? Without a single owner, the kit drifts into staleness in 18 months.

### 18. Internal audit & compliance to our own SOP
"Trust but verify" — quarterly audit of N released packages against the SOP, with findings reported to the Engineering Manager. We haven't built this yet.

---

## Category E — Domain-specific deepening (later, project by project)

These are deep enough to be their own kits — only build when you have a project demanding them:
- **Reliability engineering** (Weibull, accelerated life, reliability block diagrams, Highly Accelerated Life Testing)
- **Human factors / ergonomics** (anthropometrics, control reach, display readability)
- **Thermal engineering** (junction-to-ambient, derating, cooling strategy)
- **EMC / environmental testing**
- **Packaging / transport / logistics engineering**
- **Test rig / fixture design** (often a forgotten engineering discipline)
- **Tribology / lubrication** (for moving systems)
- **Acoustics / NVH**

---

## The honest meta-observation

We've built **excellent content**. The real question for your team is no longer *"what else should we write?"* — it's:

1. **Do people use it?** (Adoption)
2. **Does it stay alive?** (Maintenance)
3. **Does it connect to the broader product lifecycle?** (Lifecycle scope — Category A)
4. **Does it survive the gaps in disciplines around it?** (Cross-cutting — Category B)
5. **Does it survive the people and culture around it?** (Operating system — Category C)

Adding more content without these is putting a roof on a house with no walls.

---

## What I'd build next — recommended order

If I were prioritising for genuine impact rather than "more content":

| # | Build | Why now |
|---|---|---|
| **1** | **Adoption & Rollout Plan + Kit Ownership Charter** | If the team doesn't use what's already built, everything else is wasted |
| **2** | **Stage-Gate / NPI Framework** | The umbrella the SOP sits under — biggest scope expansion for least incremental effort |
| **3** | **Requirements Engineering procedure (with ICD template)** | Locks the input to design; biggest "garbage-in" prevention |
| **4** | **V&V / DVP&R Process** | Locks the proof side; pairs naturally with the SOP |
| **5** | **Production Launch (APQP/PPAP) Procedure** | Closes the back end; pairs with as-built |
| **6** | **Field Feedback / FRACAS** | Closes the loop; turns warranty into design improvement |
| **7** | **Configuration Management & Variants** | Becomes critical as soon as you have a product family |
| **8** | **Onboarding Playbook + Operating Rhythm** | Operating system — makes everything actually run |
| **9** | **Risk Management procedure** | Pairs with everything above |
| **10** | **Hiring & Interview rubric** | Multiplies team quality over time |

Anything beyond that (Category E) should be **demand-driven** — build it when a project demands it, not speculatively.

---

## The unflattering truth about engineering "kits"

I've watched many companies build comprehensive engineering kits like this one. **The successful ones share three traits the unsuccessful ones lack:**

1. **One owner.** Not a committee. A single named accountable person whose job depends on this kit being current and used.
2. **A weekly forcing function.** A 30-minute weekly meeting (called "Engineering Standards" or "Design Quality") where one item from the kit is reviewed, audited, or improved. Forever.
3. **Linked to promotion.** Engineers know that using the kit's process is part of how they get promoted. Not just rewarded — *required*.

Without those three, even the best kit becomes a shelf-ware archive within 18 months.

---

## Recommendation

Before adding more content (Categories A/B), I'd genuinely recommend:

1. **Spend a month** rolling out what you already have to your team.
2. **Appoint the kit owner.**
3. **Set the weekly cadence.**
4. **Run your first quarterly self-audit.**

*Then* — once it's actually in the bloodstream — build the Stage-Gate framework, Requirements Engineering, V&V, and Production Launch in that order over the following 6 months.

The kit doesn't fail by being incomplete. It fails by being unused.

---

**End of gap analysis.**
Version 1.0 · 2026-05-21
