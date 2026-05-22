# Level 3 / 4 / 5 — Engagement Briefs

> At L3+ assignments become "engagements" — they're real projects, lasting months, with real stakeholders and real consequences. The briefs below are templates; pick projects in your workplace that match the spirit of each.

---

# LEVEL 3 — Senior Designer Engagements

## E3.1 — Own a Full Product Through IFR → IFA → IFC (the big one)

**Duration:** 3–6 months · **Difficulty:** ★★★★★

### Brief
You are the **Design Lead** for a complete product or major sub-assembly. You own it from concept freeze through IFC release. Use the full SOP. Lead all reviews. Manage discipline reviewers. Negotiate with PM and customer.

### What "complete product" means
Choose one (real project preferred; if simulated, brief should specify):
- Portable winch / hoist
- Robotic gripper / end-effector
- Battery pack housing for an EV / drone
- Industrial pump skid
- Small medical device subsystem
- Test rig / dyno setup
- Consumer product enclosure (with internal mechanism)

### Process to follow — the complete SOP
1. Project plan (timeline with IFR/IFA/IFC gate dates)
2. Functional Requirements Document
3. Concept review (with sketches, options, recommendation)
4. **Set-Based Concurrent Engineering option:** carry 2 candidate concepts to IFR
5. Detailed design with applied GD&T process
6. Tolerance stack-up for all Cat-A KPCs
7. DFMEA (you facilitate)
8. FEA where structural performance critical
9. Should-cost analysis (aPriori or Boothroyd Concurrent Costing)
10. IFR → IFA → IFC reviews per SOP
11. Lessons-learned + project retrospective

### Deliverables
- Project plan (Gantt or Jira board)
- FRD
- Concept review pack
- DFMEA document
- Tolerance stack-ups (Excel + 3D if available)
- FEA report(s)
- Should-cost report
- All IFR/IFA/IFC packages
- All MoMs and comment logs
- Final IFC release package
- Lessons-learned 2-pager
- Project retrospective (blameless)

### Acceptance criteria
- [ ] All gates passed cleanly
- [ ] Customer (or stakeholder) signed off at IFA
- [ ] Discipline reviewers (Mfg, Quality, Procurement, Service) all sign at IFC
- [ ] Cost target met (or variance explained)
- [ ] Schedule met (or variance explained)
- [ ] Engineering Manager approves IFC

---

## E3.2 — Facilitate a DFMEA Workshop

**Duration:** 2–3 weeks · **Difficulty:** ★★★★☆

### Brief
Facilitate a DFMEA on a product (yours or someone else's). Invite cross-functional team. Capture in standard template. Drive actions to closure.

### Process
1. Define scope (one sub-system, not the whole product — keep it focused)
2. Build the function tree first
3. For each function: brainstorm failure modes
4. Severity / Occurrence / Detection scoring per company scale
5. Risk Priority Number ranking
6. Recommended actions for top-quartile RPN items
7. Action owners + due dates
8. Follow-up review at +30 days

### Required reading
- Carlson — Effective FMEAs (entire book)
- AIAG-VDA FMEA Handbook (the modern reference)

### Deliverables
- Scope statement
- Function tree
- FMEA worksheet (full)
- Action log
- Pre-action and post-action RPN comparison after 90 days
- 1-page facilitation reflection

### Acceptance criteria
- [ ] All participants engaged (you drew out the quiet voices)
- [ ] At least 80% of recommended actions implemented within 90 days
- [ ] Demonstrable risk reduction in re-scored RPNs

---

## E3.3 — DoE / Robust Design Study

**Duration:** 3–4 weeks · **Difficulty:** ★★★★☆

### Brief
Identify a design parameter with measurable performance variation. Design and execute a DoE (Taguchi or factorial) to find robust setpoints.

**Examples:**
- O-ring groove dimensions for consistent sealing
- Press-fit interference for consistent retention without cracking
- Snap-fit cantilever for consistent insertion force and life
- Weld parameters for consistent strength (with welding team)
- Plastic moulding gate location for warpage minimisation

### Required reading
- Phillip Ross — Taguchi Techniques for Quality Engineering
- Montgomery — Design and Analysis of Experiments (Ch. 1–6)

### Tools
- Minitab or JMP for DoE planning + ANOVA
- Excel as backup

### Deliverables
- Problem statement + response variable definition
- DoE plan (L8 / L16 / 2³ factorial — your choice with rationale)
- Execution log (real test results OR simulated via FEA / Monte Carlo)
- ANOVA / S/N ratio analysis
- Recommended robust setpoints
- Verification run results
- 4-page technical report

### Acceptance criteria
- [ ] DoE design appropriate for the question
- [ ] Statistical analysis correct (significant factors identified)
- [ ] Recommendation is robust (insensitive to noise)
- [ ] Verification confirms prediction within 10%

---

## E3.4 — Cost-Down Project

**Duration:** 1–2 months · **Difficulty:** ★★★★☆

### Brief
Take an existing product (in production or recently released). Apply should-cost analysis. Identify top-5 cost drivers. Propose redesigns. Present a business case.

### Process
1. Build should-cost model (aPriori or Boothroyd Concurrent Costing)
2. Identify cost drivers per part / process
3. Rank by ROI of change
4. Detailed redesign of top 3
5. Verify function preserved (FEA + spec compliance)
6. Cost-benefit business case (savings vs investment to change tooling/process)
7. Present to Engineering Manager + Procurement + PM

### Deliverables
- Should-cost report (per-part breakdown)
- Top-5 cost driver analysis
- Three redesign proposals (with CAD + cost projection)
- Business case slide deck (10 slides)
- Implementation plan if approved
- 1-page rationale per change

### Acceptance criteria
- [ ] ≥ 15% cost reduction proposed across the package
- [ ] No function compromised
- [ ] Business case includes payback period
- [ ] Procurement and Mfg endorse the proposals

---

## E3.5 — Author a Technical Paper / Whitepaper

**Duration:** 1–2 months (background) · **Difficulty:** ★★★★☆

### Brief
Write a 4–8 page technical paper on a design challenge you've solved or a methodology you've developed. Publish internally + submit to one external venue:
- IMechE / ASME / SAE conference
- Vendor blog (PTC, SolidWorks, Ansys frequently accept guest posts)
- LinkedIn long-form
- Medium engineering blog

### Why this matters
This is the **single most career-changing thing you can do as a senior**. Writing forces you to clarify your thinking. Publishing creates a permanent record. Citations build your industry name.

### Suggested topics
- A novel application of GD&T
- An MBD adoption case study
- A material selection methodology you applied
- A simulation correlation with physical test
- A DFM case study with measurable cost impact
- A lessons-learned from a project failure (with permission)

### Required reading
- *On Writing Well* — William Zinsser
- *Writing for Engineers* — Anthony Wagner
- Read 5 recent papers in your target venue (study the style)

### Deliverables
- Outline (1 page)
- Draft (peer-reviewed by 2 colleagues)
- Final paper
- Submission record (internal + external)
- Reflection on the experience

### Acceptance criteria
- [ ] Internally published (knowledge base) within 60 days
- [ ] External submission within 90 days (accepted or rejected — both count)
- [ ] Manager reviewed and endorsed

---

## E3.6 — Mentor an L1 to Promotion

**Duration:** 6–12 months · **Difficulty:** ★★★★☆

### Brief
Formally mentor a Junior Designer through their L1 development plan toward L2 promotion. You're their nominated mentor.

### Cadence
- Weekly 30-min 1-on-1
- Sign off as Checker on at least 6 of their packages over the year
- Review their portfolio quarterly
- Co-present them at promotion calibration

### Deliverables
- Development plan (jointly authored)
- 1-on-1 meeting notes (light — bullet points)
- Their progression record
- Promotion case (if you nominate)
- Reflection on what worked / didn't in your mentorship

### Acceptance criteria
- [ ] Mentee completes L1 graduation tests
- [ ] You actively championed them at calibration
- [ ] You'd mentor again (and they'd want you to)

---

# LEVEL 4 — Lead Designer Engagements

## E4.1 — Stand Up the Design Decision Log for a Product Family

**Duration:** 2–3 months

### Brief
Implement the Design Decision Log practice across one product family in Confluence / Notion. Backfill from past 2 projects. Train team. Establish weekly cadence.

### Deliverables
- Template designed (one-page DDL entry format)
- Backfilled entries for 2 past projects (~30 entries)
- Team training session delivered
- Monthly compliance audit
- Quarterly review of "most-referenced" decisions

### Acceptance criteria
- [ ] DDL adopted by entire team
- [ ] New project starts with DDL on day 1
- [ ] DDL is consulted, not just written

---

## E4.2 — Set-Based Concurrent Engineering Pilot

**Duration:** 4–6 months (one project lifecycle)

### Brief
Pick a complex sub-system on a new project. Instead of converging to one concept early, carry 2–3 design options through IFR. Use data (cost, FEA, prototype) to eliminate options before IFA.

### Required reading
- Allen Ward — Lean Product and Process Development
- Toyota Product Development System (Liker & Morgan)

### Deliverables
- SBCE plan vs traditional plan comparison
- 2–3 carried concepts with full IFR documentation each
- Data-driven elimination logic
- Final concept moves to IFA
- Project retrospective: SBCE benefits/costs vs traditional

### Acceptance criteria
- [ ] Late-stage rework measurably reduced vs comparable past project
- [ ] Team buys into the approach (survey)
- [ ] Captured as a case study for future projects

---

## E4.3 — Improve an Internal Standard

**Duration:** 2–3 months

### Brief
Pick a corporate standard (drafting std, MBD start part, fastener torque table, materials AML, drawing template). Lead its annual review. Gather inputs from discipline leads. Issue updated revision.

### Deliverables
- Audit of current standard's usage and gaps
- Comment-collection email to discipline leads
- Review meeting + MoM
- Revised standard
- Training to team
- Rollout date and adoption monitoring

### Acceptance criteria
- [ ] Standard updated with measurable improvements
- [ ] All discipline leads sign off
- [ ] Adoption tracked and audited

---

## E4.4 — Audit + Improve Compliance with the Design Review SOP

**Duration:** 2–3 months

### Brief
Audit 5 recent IFC releases against the SOP. Identify compliance gaps. Propose 3 high-impact changes. Champion adoption.

### Deliverables
- Audit report (per package, with findings)
- Top-3 recommendations
- Engineering Manager presentation
- Implementation plan
- Re-audit at +90 days to confirm improvements

### Acceptance criteria
- [ ] Compliance improves at re-audit
- [ ] At least 2 of 3 recommendations adopted

---

## E4.5 — Engineering KPI Dashboard

**Duration:** 1–2 months

### Brief
Define engineering KPIs (comment trends, cycle times, ECN counts, FAI pass rates, embedded carbon, cost variance). Build a live PowerBI/Tableau dashboard. Present monthly to management.

### Deliverables
- KPI definition document
- Data pipeline (PDM/PLM → data warehouse → BI)
- Dashboard
- Monthly review cadence established

### Acceptance criteria
- [ ] Dashboard refreshes automatically
- [ ] At least one management decision made from a dashboard insight
- [ ] Team finds the dashboard useful (survey)

---

## E4.6 — Customer-Facing Technical Lead

**Duration:** one project lifecycle (6–12 months)

### Brief
Be the technical face to a customer on a meaningful project. Negotiate requirements. Defend design decisions. Manage scope creep. Hold the line on quality.

### Skills built
- Active listening
- Saying "no" professionally
- Translating customer needs into engineering requirements
- Building long-term technical credibility

### Deliverables
- Customer requirements document (jointly authored with customer)
- Regular technical-status meetings with MoMs
- Successful IFA approval from customer
- Customer reference / testimonial (informal is fine)

### Acceptance criteria
- [ ] Customer signed at IFA without major rework
- [ ] No scope creep made it through without proper ECN
- [ ] Customer would work with you again

---

## E4.7 — Develop an L2 → L3 Engineer

**Duration:** 12 months

### Brief
Formally develop a Designer through a full year toward Senior Designer promotion. Define development plan. Weekly 1-on-1s. Champion at calibration.

### Acceptance criteria
- [ ] Mentee passes L3 graduation criteria
- [ ] Mentee owns a product to IFC under your support
- [ ] Mentee publishes a paper or whitepaper
- [ ] Promotion approved

---

# LEVEL 5 — Principal / Sr. Mech Designer Engagements

At L5, "assignments" become **strategic initiatives** spanning months to years.

## E5.1 — Define the 3-Year Mechanical Engineering Technology Roadmap

Outline:
- Which CAD platform (now and target)
- MBD adoption target stage by year
- Simulation strategy (which tools, who has access, what we'll do in-house vs outsource)
- AI / automation bets (which 2–3 pilots, which we'll scale)
- Skills strategy (what hires, what training, what retention)
- Tooling budget by year

Present to executive leadership. Iterate. Champion through to funding approval.

## E5.2 — Lead a Moonshot Project

Take on a project the company isn't sure is possible. Use your full toolkit: prior art, decomposition, prototyping, simulation, recruiting the right team, knowing when to stop. Deliver a working proof.

This is the engagement that **defines L5**. It can't be assigned — you have to claim it.

## E5.3 — Patent a Meaningful Invention

Identify a novel solution your team has developed (or you have). Work with IP counsel to file. Defend prosecution. Land at least one patent that protects a real business position.

## E5.4 — Found / Lead an Internal Community of Practice

Choose: MBD guild, materials community, simulation community, GD&T forum. Run monthly sessions, drive cross-project learning, become the institutional curator for that topic.

## E5.5 — Represent the Company Externally

Join an ASME / ISO / SAE / IMechE working group. Or speak at a major industry conference. Or sit on a customer technical board. Be the company's face in the industry.

## E5.6 — Identify and Develop Your Successor — by Name, by Plan

Without this, L5 is not sustainable. The mark of a Principal Engineer is the bench of Senior Engineers they leave behind.

---

# What "graduation" looks like at each level — summary

| Level | Graduation evidence |
|---|---|
| L0 → L1 | 4 clean assignments + can read any drawing |
| L1 → L2 | 4 packages through full SOP + drafting standards mastered |
| L2 → L3 | 5 packages + GD&T mastery + first MBD release + chaired a review |
| L3 → L4 | Owned a full product + published a paper + mentored a promotion |
| L4 → L5 | Multiple shipped products + authored a standard + developed a Senior |
| L5 (ongoing) | Industry recognition + roadmap delivery + named successor |

---

# Final note

These assignments and engagements **work** only if:
1. You actually use the full SOP for each (not just "do the CAD")
2. You have a real reviewer / mentor / stakeholder (not just self-evaluation)
3. You write the reflection (the learning happens in the writing)
4. You update the portfolio + resume within 30 days

**The roadmap is yours. The work is on you.**
