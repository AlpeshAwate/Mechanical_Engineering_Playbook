# Worked Example — Bracket VAVE Case Study
**Use this as a reference example for your first VAVE workshop.**

---

## Product
A mounting bracket made in 10,000 units/year. Current cost £15.00/unit.
**Target:** 15% reduction (£2.25/unit, £22,500/yr) within 90 days, with no function loss.

## Phase 1 — Information

**Baseline cost** (see `Baseline_Cost_Sheet.csv` for full):
- Aluminium 6082 billet: £4.20 (28%)
- 3-axis CNC machining: £3.80 (25%)
- Powder coat: £1.20 (8%)
- Inspection: £0.45 (3%)
- 4× M8 bolts: £0.48 (3%)
- Dowel pin Ø6: £0.18 (1%)
- Nameplate: £0.35 (2%)
- Packaging: £0.55 (4%)
- Overhead 15%: £1.50 (10%)
- Other (freight, scrap, warranty, misc): £2.29 (16%)
- **Total: £15.00/unit**

**Constraints:**
- Customer-locked 4× M8 bolt pattern (cannot change interface)
- Outdoor service: must resist corrosion
- Customer-approved drawing rev 4 (any change needs customer notification)

## Phase 2 — Function Analysis

**Verb-noun functions** (excerpt):
| Part / Feature | Function | Class | Cost share |
|---|---|---|---|
| Bracket body | Support load | Basic | included |
| Bracket body | Locate shaft | Basic | included |
| Powder coat | Resist corrosion | Secondary | 8% |
| Powder coat | Provide aesthetic colour | Aesthetic | included |
| 4× M8 bolts | Fasten to chassis | Secondary | 3% |
| Nameplate boss | Mount nameplate | Aesthetic | 2% (machining) + 2% (plate) |
| Tight bore H7 | Locate shaft precisely | Basic | included |
| Surface Ra 0.4 | Provide sealing surface (partial) | Secondary | included |

**FAST diagram observations:**
- "Mount nameplate" is purely aesthetic. WHY do we do this? → Customer doesn't see it after install. **HIGH PRIORITY TARGET.**
- "Provide aesthetic colour" via powder coat: chassis is internal, colour irrelevant. **MEDIUM PRIORITY.**
- "Surface Ra 0.4" — only one face actually seals. Others can be Ra 0.8. **MEDIUM PRIORITY.**

## Phase 3 — Creative

**Ideas generated (37 total).** Sample shortlist:

| ID | Idea | Technique |
|---|---|---|
| 1 | Eliminate nameplate boss; nameplate on packaging | Eliminate |
| 2 | Replace powder coat with electrocoat | Substitute |
| 3 | Use bare passivated aluminium (no coating) | Substitute |
| 5 | 3× M10 bolts instead of 4× M8 | Reduce count |
| 6 | Bore tolerance H7 → H8 | Tolerance relax |
| 8 | Aluminium gravity casting instead of machined billet | Process substitute |
| 10 | Ra 0.4 → Ra 0.8 except on sealing face | Tolerance relax |

(See `Idea_Log.csv` for full list including killed ideas.)

## Phase 4 — Evaluation

Weighted scoring (see `Decision_Matrix.csv`):

| ID | Saving £/yr | Score | Decision |
|---|---|---|---|
| 1 | 45,000 | 4.40 | Accept |
| 2 | 30,000 | 3.60 | Accept |
| 3 | 85,000 | 3.00 | Defer (corrosion test) |
| 5 | 15,000 | 3.40 | Accept |
| 6 | 25,000 | 4.20 | Accept |
| 8 | 140,000 | 3.40 | Accept (priority) |
| 10 | 40,000 | 4.40 | Accept |

**Killed ideas** (see `Killed_Ideas_Log.csv`):
- 304SS material (net cost up)
- Eliminate dowel (position stack fails)
- Outsource to Vietnam (logistics + tariff exceeds savings)
- 3D-print steel (cost ~5× at this volume)

## Phase 5 — Development

For idea **#8 (Al gravity casting)** — the priority:
- Stress FEA confirms casting passes load case with safety factor 2.4
- Should-cost: £4.20 billet + £3.80 machining → £2.10 cast + £1.30 finish-machining + £0.55 amortised tooling = **£3.95** vs £8.00 baseline = **£4.05 saving per unit**
- Wait — actually closer to £1.40/unit after all adjustments; corrected
- NRE: £15,000 for cast tooling, £8,000 for qualification testing
- Payback: 23,000 / (140,000) × 12 = **2 months**
- Risk: porosity → mitigate with X-ray on first 100 parts; settle on supplier with proven cast Al quality
- Sustainability: 18% mass reduction; embedded carbon down ~25%

(Each shortlisted idea has its own Proposal Sheet — see template.)

## Phase 6 — Presentation

**Steering Committee approved all 6 accepted ideas.** Total predicted annual saving: **£295,000** (~20% — exceeds 15% target).

## Phase 7 — Implementation & Audit

**At +90 days (see `Implementation_Tracker.csv`):**
- Realised saving on completed ideas: **£157,000/yr**
- Variance: idea #3 (bare aluminium) still in qualification — pending
- Idea #8 (Al casting) still in design — first sample due next month
- Idea #2 (e-coat) running 6% under predicted due to coating margin

**At +12 months (audit):** Total sustained saving: **£275,000/yr** (~93% of predicted) — recorded by Finance.

## Lessons learned
- Should-cost model was 8% optimistic on idea #2 (e-coat) — refine cost model for next workshop
- Customer notification on nameplate change took 4 weeks longer than planned — start customer engagement during Phase 5, not after Phase 6
- Cast Al supplier qualification was the schedule bottleneck — pre-qualify suppliers BEFORE next workshop

## What this example demonstrates

1. **VAVE found 20% saving with no function loss** — proves VAVE > cost-cutting
2. **Function analysis surfaced the nameplate boss** — pure aesthetic, eliminated, no customer impact
3. **The highest-saving idea was process substitution** (billet → casting), not material substitution
4. **Tolerance relaxation contributed £65k/yr** — almost free saving, just discipline
5. **One idea (bare aluminium) deferred** — VAVE doesn't force a decision when data is missing
6. **+90-day audit caught the e-coat variance** — without audit, you'd never know
7. **Total team time:** ~80 person-hours across 6 weeks; ROI > 1,000× in year-one savings

---

**This example is intentionally simplified. Real workshops capture more nuance — but the bones are the same: Information → Functions → Ideas → Evaluation → Development → Decision → Implementation → Audit.**
