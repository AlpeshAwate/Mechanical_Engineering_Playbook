# GD&T — End-to-End Application Process
**A practical guide for designers, checkers, and reviewers**
Companion to ENG-SOP-DR-001 · Reference: ASME Y14.5-2018 / ISO 1101 / ISO 5459 / ISO 2768

---

## TL;DR — Where does GD&T actually start?

**GD&T starts at the ASSEMBLY level, not the part level.**

It begins the moment you understand **how the product functions** and **how its parts mate, locate, and move relative to each other**. The component-level feature control frames are *the last 20% of the work*. The first 80% is functional analysis at the assembly.

> Rule of thumb: **"Datums flow down from function. Tolerances flow down from stack-up."**
> If you start drawing FCFs on a single part without knowing how it mates, you're guessing.

---

## The 10-Step End-to-End GD&T Process

```
                FUNCTIONAL                    DATUM                  TOLERANCE
                ANALYSIS         →            STRATEGY      →        ALLOCATION
              (assembly)                    (assembly→part)         (part)
                                                                         │
                                                                         ▼
                                                                    VERIFICATION
```

### STEP 1 — Define the Functional Requirements (assembly level)
**Who:** Systems Engineer + Design Lead + Customer
**When:** Concept / requirements freeze (before detailed design)
**Output:** Functional Requirements Document (FRD) / Key Characteristics list

Ask:
- What does this assembly **do**? (rotate, seal, locate, transmit load, dissipate heat?)
- What are the **Key Product Characteristics (KPCs)** the customer cares about?
- What **interfaces** does it have with adjacent assemblies? (mounting bolts, mating shaft, sealing face)
- What **motion**, **clearance**, or **alignment** must be preserved in worst-case?

**Deliverable:** A list like:
> *"Shaft must rotate freely within bushing with 0.05–0.15 mm radial clearance under all conditions. Mounting flange must seat flat on customer bracket within 0.1 mm. Output gear pitch line must align with input gear within 0.08 mm."*

These statements **become** your geometric tolerance budget. Without them, GD&T is just decoration.

---

### STEP 2 — Identify Mating & Locating Interfaces
**Who:** Designer + Mfg Engineer
**When:** Layout / preliminary design

For each part, identify:
1. **Primary locating surface** — what touches first when assembled? (usually the largest flat or a shoulder)
2. **Secondary locator** — what stops rotation/sliding? (a pin, a shoulder, an edge)
3. **Tertiary locator** — what fully constrains it? (a second pin, a bolt circle)
4. **Free surfaces** — those that don't touch anything (these get loose tolerances)

**This 3-2-1 logic IS your datum scheme.** The primary surface → Datum **A**, secondary → **B**, tertiary → **C**. *Function picks them, not aesthetics.*

---

### STEP 3 — Build the Tolerance Stack-Up FIRST
**Who:** Designer (with Stress / Systems review for critical stacks)
**When:** Before assigning any FCF values
**Tools:** 1D worst-case + RSS spreadsheet; for critical assemblies, Monte Carlo (CETOL, 3DCS, VSA, or free Python script)

Process:
1. Identify the **gap or alignment** you must control (from Step 1's KPC).
2. List every contributing dimension and tolerance from one end of the gap to the other.
3. Compute worst-case sum (WC) and statistical RSS.
4. Compare to the allowed range from Step 1.
5. If it doesn't close → tighten the highest contributors, OR change the design (add a shim, a slot, an adjustment feature).

**Only now do you know what tolerance numbers belong in each FCF.** Designers who skip this step end up with either over-tight (expensive) or over-loose (functional failure) GD&T.

---

### STEP 4 — Establish the Datum Reference Frame (DRF) at the Assembly
**Who:** Design Lead
**When:** Top assembly layout

Build a **Datum Cascade Diagram** for the whole assembly:

```
Assembly DRF [A|B|C]
   │
   ├── Part 1 (mounts to A,B,C of assy) → its own [A|B|C] aligned to assy
   │       └── Sub-feature uses Part 1's [A|B|C]
   └── Part 2 (mounts to Part 1) → its [A|B|C] derived from Part 1 mating faces
```

**Golden rule:** A part's datums should match the surfaces by which it is **located and clamped in the assembly**, not the surfaces that were convenient to model from.

If you can't draw a clean cascade, you don't yet know how the product is built.

---

### STEP 5 — Choose Datum Features at the Part Level
**Who:** Designer
**When:** During detailing

For each part, pick the 3 datum features using these tests:

| Test | A good datum feature… |
|---|---|
| Functional | …actually contacts a mating part, fixture, or seal |
| Accessible | …can be touched by inspection equipment (CMM probe, gauge) |
| Stable | …is large enough to provide a stable rest (not a knife edge) |
| Repeatable | …gives the same result every time the part is set up |
| Manufacturable | …is created early in the process, before features dependent on it |

**Datum hierarchy:**
- **Primary (A):** removes 3 DOF — usually a planar face. Min 3 points of contact.
- **Secondary (B):** removes 2 DOF — usually a hole, pin, or long edge. Min 2 points.
- **Tertiary (C):** removes 1 DOF — usually a hole, slot, or short edge. Min 1 point.

If a part is a **shaft** → primary is often the axis (cylindrical datum), secondary a face, tertiary a keyway.
If a part is a **bracket** → primary is the mounting face, secondary the dowel-pin hole, tertiary a second hole.

---

### STEP 6 — Apply Geometric Tolerances by Function (not by habit)

Use this **decision tree** for picking the right symbol:

```
Is the feature a SIZE feature (hole, slot, pin, width)?
├── YES → Is its LOCATION critical?
│   ├── YES → POSITION ⌖ (with MMC if assembly clearance)
│   └── NO  → just ± size tolerance
│        └── Is its ORIENTATION critical?
│             └── YES → PERPENDICULARITY / PARALLELISM / ANGULARITY
└── NO (it's a surface)
    ├── Form only (no datum)?    → FLATNESS / STRAIGHTNESS / CIRCULARITY / CYLINDRICITY
    ├── Orientation to a datum?  → PERPENDICULARITY / PARALLELISM / ANGULARITY
    ├── Location of a surface?   → PROFILE OF A SURFACE (with datums)
    └── Runout of a rotating sf? → CIRCULAR / TOTAL RUNOUT
```

**Symbol cheat sheet:**

| Type | Symbol | When to use | Datum needed? |
|---|---|---|---|
| **Form** | ⏤ Straightness, ⏥ Flatness, ○ Circularity, ⌭ Cylindricity | Free-standing form errors (sealing, bearing seats) | No |
| **Orientation** | ⟂ Perp, ∥ Parallel, ∠ Angularity | Orientation to a reference | Yes (1) |
| **Location** | ⌖ Position, ◎ Concentricity*, ⌯ Symmetry* | Where a feature lives | Yes (usually 3) |
| **Profile** | ⌓ Profile of line, ⌒ Profile of surface | Complex shapes, location of a face | Yes (mostly) |
| **Runout** | ↗ Circular, ⌰ Total | Rotating parts | Yes (axis) |

*\*Concentricity and Symmetry were deprecated/removed in ASME Y14.5-2018. Use Position or Profile instead.*

**Material condition modifiers:**
- **Ⓜ MMC (Maximum Material Condition):** use for **clearance fits** — gives a free bonus tolerance as features depart from MMC. Cheaper to inspect with a functional gauge.
- **Ⓛ LMC (Least Material Condition):** use to protect **minimum wall thickness** or **minimum engagement**.
- **RFS (default if no modifier):** use for **press fits, bearings, seals, alignment** — bonus tolerance not allowed.

---

### STEP 7 — Set the Numbers (the actual tolerance values)

Values come from **Step 3's stack-up**, not from a textbook table. But sanity-check against process capability:

| Process | Typical achievable tolerance (mm) on a 25 mm feature |
|---|---|
| Sand casting | ±0.8 |
| Investment casting | ±0.25 |
| Hot rolled steel | ±0.5 |
| Turning (rough) | ±0.1 |
| Turning (finish) | ±0.025 |
| Milling | ±0.05 |
| Grinding | ±0.005 |
| Lapping | ±0.002 |
| Sheet-metal bend | ±0.25 (location), ±1° (angle) |
| Plastic injection moulding | ±0.1 to ±0.3 |

**Avoid "tolerance creep":** don't tighten just because you can. Every halving of a tolerance roughly **doubles cost**.

---

### STEP 8 — Document on the Drawing per the Standard

ASME Y14.5 (or ISO 1101) rules to follow strictly:

1. **One general note** declares the standard: *"DIMENSIONS AND TOLERANCES PER ASME Y14.5-2018"*.
2. **General tolerance block** for unspecified dimensions (e.g., per ISO 2768-mK).
3. **Every datum letter** used in an FCF must be **defined** somewhere on the drawing (datum feature symbol on the actual feature).
4. **Datum sequence in FCFs matters** — `[A|B|C]` ≠ `[B|A|C]`.
5. **FCF format:** Symbol | Tolerance zone (with shape modifier ⌀ if cylindrical) | Material modifier | Datum(s) with their modifiers.
6. **Basic dimensions** (boxed numbers) define the **true theoretical** location/orientation; the FCF then gives the allowed variation about it.
7. **Don't mix** ± tolerances and position tolerances on the same feature without good reason.
8. **Refine, don't conflict:** a tighter form tolerance can be added INSIDE a profile or position tolerance, never larger.

---

### STEP 9 — Peer Check (the GD&T-specific checks)

Add these to your **Checker Independent Review** for any drawing with GD&T:

- [ ] Standard cited (ASME Y14.5-xxxx or ISO 1101 + supporting standards).
- [ ] Every datum letter in an FCF has a datum feature symbol on the drawing.
- [ ] No reused datum letters with different meanings on the same drawing.
- [ ] Datum sequence reflects how the part is actually fixtured / assembled.
- [ ] No floating tolerances (every FCF references the right datums for its function).
- [ ] No conflict between ± and GD&T tolerances on the same feature.
- [ ] Basic dimensions used for theoretical locations; toleranced dims removed.
- [ ] Material modifiers (Ⓜ/Ⓛ) used intentionally and consistent with fit type.
- [ ] Deprecated symbols (concentricity, symmetry) replaced with position/profile.
- [ ] Tolerance values **traceable** to a stack-up (ask: "Why this value?").
- [ ] Tolerances achievable on the chosen process (Step 7 capability table).
- [ ] Inspectable — Quality can measure each one with available metrology.
- [ ] No "TBD" or implied datums.

---

### STEP 10 — Verify the GD&T (4-layer verification)

| Layer | What you do | Who | When |
|---|---|---|---|
| **L1 — Design-time review** | Step 9 checklist; tolerance stack-up sign-off | Checker + Stress | Pre-IFR / IFR |
| **L2 — Functional Gauge / Soft Gauge** | Build virtual gauge in CAD; verify boundary conditions (MMB / VC) for MMC features | Mfg/Quality Eng | Pre-IFC |
| **L3 — First Article Inspection (FAI)** | Measure each FCF on the first physical part per AS9102 / customer FAI form; CMM program traceable back to datums in the drawing order | Quality + supplier | First part off tool |
| **L4 — Production verification** | SPC on KPCs; periodic CMM re-runs; gauge R&R for any new gauges | Quality / Production | Ongoing |

#### L1 — Design-time verification techniques
- **Walk the datum logic out loud** with another engineer: *"If I clamp this part on A, locate against B, and stop against C — does that match how it's installed in the assembly?"* If not, your datums are wrong.
- **Tolerance stack-up reconciliation:** every critical KPC must close in worst-case OR have a documented statistical justification.
- **CAD tolerance analysis tools:** SolidWorks TolAnalyst, Creo EZ Tolerance Analysis, Sigmetrix CETOL, 3DCS, Siemens VSA. Run BEFORE issuing for IFC.
- **Datum Reference Frame visualization:** sketch the 3-2-1 contact points in CAD; the simulated DRF should rest on real, contactable surfaces.

#### L2 — Pre-manufacture verification
- **Virtual / soft gauging** in CAD: model the worst-case MMC boundary as a solid, then check that it doesn't interfere with mating parts.
- **Paper gauge study:** can a fixed-limit gauge be designed to verify the position tolerance? If MMC was applied, the gauge pin size = MMC of hole minus position tolerance.
- **Process FMEA:** for each Cat-A GD&T, what's the failure mode if it drifts? What's the detection method?

#### L3 — First Article (the moment of truth)
- Inspection report follows the drawing **balloon-by-balloon**.
- CMM program uses the **same datum sequence and modifiers** as the drawing — if drawing says `[A|B Ⓜ |C]`, the CMM must datum-align in that order with that modifier.
- Discrepancies are routed back via the **NCR/Deviation** process from the SOP — never silently accepted.

#### L4 — Production
- **SPC** (Cp, Cpk ≥ 1.33 typically) on KPCs.
- **Gauge R&R** on any new gauge; total GR&R < 10% of tolerance is good, 10-30% acceptable, >30% redesign the measurement.
- **Periodic CMM re-validation** of supplier parts.

---

## Component-level vs Assembly-level — the deciding factors

| Factor | Start at ASSEMBLY level when… | Start at COMPONENT level when… |
|---|---|---|
| Mating complexity | Multi-part mating, motion, sealing, alignment | Single isolated part (rare in real products) |
| KPCs defined? | Yes — known assembly-level requirements | Only if part is standalone (e.g., a bushing sold as stock) |
| Tolerance stack risk | Multiple parts contribute to a critical gap | Single part defines the feature |
| Customer interface | Bolt pattern, datum reference frame given by customer | Internal-only part with no external interface |
| New design | **Always assembly-down (top-down)** | — |
| Reverse engineering / legacy part | Hybrid — capture function from existing assembly | If truly orphan |

**Bottom line:** **95% of the time, GD&T starts at the assembly level and flows down. Component-only GD&T is a special case.**

---

## Common Mistakes (and how to avoid them)

| ❌ Mistake | ✅ Do instead |
|---|---|
| Picking datums by "what's biggest" or "what's flat" | Pick by function — what mates, locates, and clamps |
| Defining datum A as the back face that nothing touches | Define datum A as the mounting face that actually contacts the mating part |
| Tightening tolerance to "be safe" | Run a stack-up; allocate per cost-weighted budget |
| Using Concentricity / Symmetry | Use Position or Profile (per ASME Y14.5-2018) |
| Mixing ± and GD&T on the same dimension | Choose one control method per characteristic |
| Position on a planar feature | Use Profile of a Surface |
| Forgetting Ⓜ on clearance holes | Apply Ⓜ MMC — gives free bonus tolerance |
| Using Ⓜ on press-fit / bearing seats | Stay RFS — bonus tolerance breaks the fit |
| Different datum letters meaning different things on different sheets | One letter = one datum, drawing-wide |
| Datum sequence inconsistent with assembly fixturing | Match drawing datum sequence to fixture clamp sequence |
| Inspection can't find the datum (e.g., on a draft surface) | Add a datum target (e.g., 6 mm circular target) on a stable spot |
| Tolerance zone shape wrong (cylindrical vs square) | Use ⌀ in the FCF for cylindrical zones (always for holes/pins) |
| "Implied 90°" — relying on title-block angle tolerance | Use Perpendicularity or Profile explicitly for functional 90° |
| Datums on the wrong side of a parting line (castings) | Datum surfaces should be machined, not as-cast, when precision matters |
| Over-constrained: 4 datums | Max 3 datums in a DRF (3-2-1) |
| Under-constrained: only 1 datum on a location FCF | Location needs full DRF (usually all 3) |

---

## Worked Mini-Example

**Assembly requirement (Step 1):** A bracket bolts to a customer's chassis using 4 M8 bolts; a shaft passes through a Ø20H7 bore in the bracket and must align with the chassis hole within 0.1 mm true position when assembled.

**Mating analysis (Step 2):**
- Primary contact: back face of bracket meets chassis face → **Datum A** = back face
- Secondary contact: dowel pin in lower-left hole locates the bracket → **Datum B** = Ø6 dowel hole
- Tertiary contact: lower-right bolt hole stops rotation → **Datum C** = Ø9 clearance hole

**Stack-up (Step 3):** chassis hole position tol = 0.05; bracket-to-chassis location budget = 0.1; allowable bracket bore position = 0.1 - 0.05 = **0.05 at MMC** (with bonus available).

**Datum strategy (Steps 4-5):** Datum A = primary planar (back face), Datum B = Ø6 dowel hole at MMC, Datum C = Ø9 clearance hole at MMC.

**FCFs (Step 6):**
- Back face: ⏥ Flatness 0.05 (free-standing form for sealing)
- Dowel hole Ø6 H7: ⌖ ⌀0.025 Ⓜ | A
- Clearance hole Ø9: ⌖ ⌀0.1 Ⓜ | A | B Ⓜ
- Bore Ø20 H7: ⌖ ⌀0.05 Ⓜ | A | B Ⓜ | C Ⓜ ← (this is the KPC)
- 4× M8 bolt holes: ⌖ ⌀0.3 Ⓜ | A | B Ⓜ | C Ⓜ (loose — clearance fit on bolts)

**Verify (Step 10):**
- L1: stack-up shows 0.05 + 0.05 = 0.10 ≤ requirement ✅
- L2: virtual gauge for Ø20 bore = MMC (20.000) − 0.05 = Ø19.95 boundary
- L3: FAI measures all 5 FCFs with CMM in order A → B → C
- L4: SPC on bore position (KPC), Cpk target 1.33

---

## Where this fits into the Design Review SOP

| SOP Stage | GD&T activity |
|---|---|
| **Concept / pre-IFR** | Steps 1–4 (functional analysis, datum cascade, first stack-up) |
| **IFR** | Steps 5–8 reviewed; Step 9 checker check; Step 10 L1 verification |
| **IFA** | Stack-up finalized; CMM strategy agreed with Quality; soft-gauge analysis |
| **IFC** | All FCFs locked, gauge designs released if applicable |
| **First Article / production** | Step 10 L3 and L4 |
| **As-Built** | Update FCFs only via ECN if NCR/deviation drove a change |

---

## Quick reference — the 8 questions to ask any FCF

For every feature control frame on a drawing, the checker should be able to answer:

1. **Why this symbol?** (form / orientation / location / profile / runout)
2. **Why these datums, in this order?** (matches assembly fixturing)
3. **Why this tolerance value?** (from a stack-up, not from habit)
4. **Why this material modifier?** (or why none?)
5. **Is the tolerance zone shape right?** (cylindrical ⌀ vs total-wide)
6. **Is it inspectable** with our metrology in the right datum order?
7. **Is it manufacturable** at this tolerance on the chosen process?
8. **What happens if it drifts to the limit?** (still functional? FMEA covered?)

If any answer is "I don't know" — fix the GD&T before release.

---

**End of guide.** Use alongside the Designer Self-Check and Checker checklists in `02_checklists/`.
