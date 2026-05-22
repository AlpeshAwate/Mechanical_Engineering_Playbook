# Model-Based Definition (MBD) in Creo — Best-Practice Guide
**Companion to ENG-SOP-DR-001 and the GD&T End-to-End Process guide**
**Standards:** ASME Y14.41-2019 (Digital Product Definition Data Practices) · ISO 16792 · ASME Y14.5-2018

---

## TL;DR

**MBD = the 3D model is the master.** All Product Manufacturing Information (PMI) — dimensions, GD&T, notes, surface finishes, materials, BOM data — lives inside the 3D model, not on a 2D sheet.

In Creo this is done with the **MBD module** (formerly "Creo Parametric MBD Extension") using **3D Annotations**, **Annotation Features**, **Combined States**, and **Semantic PMI**.

**The right level of MBD adoption is rarely "100% drawingless on day one."** Most successful teams run a **hybrid model**: full PMI in the 3D model + a much simpler 2D drawing for human reference. Move the legal authority to the 3D model first, simplify the drawing second.

---

## 1. What MBD actually delivers (and what it doesn't)

### Benefits — when done right
- **Single source of truth.** No drift between model geometry and the dimensions on a sheet.
- **Downstream automation:** CMM (PC-DMIS, Calypso), CAM (Mastercam, NX CAM), additive, robotic inspection, and supplier portals can **read** semantic PMI directly.
- **Fewer drawing errors:** ~40-60% of drawing change traffic disappears once dims are model-derived.
- **Faster reviews:** reviewers walk the 3D, not 18 sheets.
- **Better for complex geometry:** surfaces, organic shapes, weldments — much clearer in 3D.
- **Better supplier interface:** STEP AP242 / 3D PDF carries PMI to anyone, no Creo licence required.

### Limitations / what MBD does NOT fix
- A bad GD&T scheme is still bad in 3D. **MBD amplifies GD&T discipline — it doesn't replace it.**
- Shop floors without large monitors / tablets still need a printable view.
- Some customer contracts and certification regimes still require a signed 2D drawing.
- Legacy ERP, PLM, and supplier systems may not consume STEP AP242 yet.
- Older Creo versions (<Creo 4) have weaker semantic PMI — verify your release.

---

## 2. Creo's MBD toolset — what to actually use

| Creo capability | What it's for | When to use |
|---|---|---|
| **Annotation Feature** | Group related PMI (a dim + tol + datum + note) into one editable feature in the model tree | Always — the foundation of clean MBD |
| **Annotation Plane / Orientation** | Plane on which an annotation lives and the view direction it faces | One per logical viewing direction; reuse aggressively |
| **3D Annotations (Dimension, GTOL, Datum, Surface Finish, Note)** | The actual PMI symbols | Apply per the GD&T process |
| **Semantic Reference (vs cosmetic)** | Links the PMI to the actual face/edge/axis (machine-readable) | **Always semantic** — never cosmetic-only for released MBD |
| **Combined State** | Saved view: orientation + simplified rep + cross-section + visible annotations + explode | One per FCF or per logical inspection view |
| **Annotation Feature in Assemblies** | PMI that lives in the assembly (not the part) | Assembly-level GD&T, fastener torque, build sequence notes |
| **Driven / Driving Dimensions** | Distinguish auto-derived from manually placed | Use driven for stack-up snapshots; driving for design intent |
| **Note Placeholders / Parameters** | Inject part number, rev, material, mass from model parameters into notes | Title-block-equivalent info in the 3D |
| **Mass Properties on PMI** | Show mass / CoG as model annotation | When PMI delivery requires it |
| **3D PDF Publish** (Creo View / Adobe) | Lightweight, royalty-free PMI-carrying file for shop / supplier / customer | Standard distribution format |
| **STEP AP242 export** | Open-standard PMI carrier — machine-readable | For CMM, CAM, and supplier kits |
| **JT export with PMI** | Lightweight for visualization & some downstream tools | When customer/supplier standard is JT |

> **Avoid:** Cosmetic-only annotations (text floating without a semantic reference). They look fine to a human but are invisible to a CMM/CAM consumer — so you lose the whole point of MBD.

---

## 3. Creo MBD setup — do this once, per project

### 3.1 Configuration (config.pro / config.dtl)
Set these so every designer produces consistent MBD:

| Option | Recommended value | Why |
|---|---|---|
| `mbd_default` | `yes` | New parts/assemblies start in MBD mode |
| `default_annotation_orientation` | `as_oriented` | Annotations stay readable in saved views |
| `tol_mode` | `nominal` (and use GTOLs) | Forces explicit GD&T rather than implicit ± |
| `tolerance_standard` | `ansi` or `iso` | Match your drafting standard |
| `gtol_datums` | `std_asme` | ASME Y14.5 datum behavior |
| `model_grid_spacing` | per company std | Consistent annotation grid |
| `iso_ordinate_delta_format` | `yes` (if ISO) | ISO-conformant ordinate dims |
| `display_annotations` | `yes` | Annotations visible by default |
| `set_active_annotation_feat_first` | `yes` | New PMI goes into the active annotation feature |
| `export_3dpdf_template` | path to company template | Branded PDF output |

### 3.2 Start parts / assembly templates
- Build a **company MBD start part** with:
  - Default datum planes named (FRONT/TOP/RIGHT, or DTM_A/B/C if you map to ASME datums).
  - Default annotation planes (one per cardinal view + an isometric for general notes).
  - Empty "General Notes", "Title Block", "Datum Definitions" annotation features.
  - Required model parameters (PART_NO, DESCRIPTION, MATERIAL, FINISH, MASS, REV, PROJECT, STANDARD).
  - A note that auto-reads those parameters → acts as the digital title block.
  - Default mass properties units, accuracy, and tolerance class.

### 3.3 Naming conventions (critical for traceability)
| Item | Convention | Example |
|---|---|---|
| Annotation Feature | `AF_<purpose>` | `AF_DATUM_A`, `AF_BORE_POSITION`, `AF_GEN_NOTES` |
| Datum Feature | `<LETTER>` (single letter only) | `A`, `B`, `C` (not `DTM5`) |
| Annotation Plane | `AP_<view>` | `AP_FRONT`, `AP_ISO`, `AP_SECTION_A` |
| Combined State | `CS_<purpose>` | `CS_GEN_VIEW`, `CS_BORE_INSPECTION`, `CS_FAI_VIEW` |

---

## 4. End-to-end MBD workflow in Creo (mirrors the GD&T process)

This is the **practical sequence** a designer follows for every MBD-released part.

### Step 1 — Set up the part for MBD
1. Use the company MBD start part.
2. Populate model parameters (PART_NO, REV, MATERIAL, FINISH).
3. Confirm units, tolerance class, mass accuracy.

### Step 2 — Build geometry with named, functional datums
1. Rename default datum planes to match your assembly DRF (Datum A, B, C) **only** if those planes are the actual functional datums. Otherwise leave them and create new datum features on real geometry.
2. Use **Datum Feature symbols** placed on the actual face/axis — not on default planes — for any functional datum.
3. Create features in the order they will be machined (helps both manufacturing and FAI).

### Step 3 — Create Annotation Planes by logical view
- One per cardinal direction (Front, Top, Right, Iso).
- Extra planes for section/detail views (e.g., `AP_SEC_A_A`).
- All PMI for a given direction lives on that plane.
- **Avoid:** placing PMI on default planes — they may rotate or hide unexpectedly in viewers.

### Step 4 — Group PMI into Annotation Features
- One Annotation Feature per logical group:
  - `AF_DATUM_A`, `AF_DATUM_B`, `AF_DATUM_C` — datum definitions
  - `AF_BORE_PRINCIPAL` — the KPC bore: ⌀ dim + position tol + form refinement
  - `AF_MOUNTING_PATTERN` — 4 bolt holes + their pattern position
  - `AF_GEN_NOTES`, `AF_TITLE_BLOCK`
- Why: when you edit / revise, you can suppress/show whole groups, and the model tree tells the reviewer **what the PMI is for**.

### Step 5 — Apply Semantic PMI (in the GD&T process order)
Per the GD&T guide, after the assembly-level functional analysis & stack-up:
1. Place **Datum Features** first (semantic — pick the actual surface/axis).
2. Place **basic dimensions** for theoretical locations.
3. Place **GTOLs (Feature Control Frames)** — Creo's GTOL dialog enforces:
   - Symbol selection
   - Tolerance value
   - Material modifier (Ⓜ / Ⓛ)
   - Datum references in correct order with their modifiers
4. Place **size dimensions** with ± where needed (limits, fits).
5. Place **surface finish, notes, weld symbols, thread callouts**.
6. **Verify each PMI is SEMANTIC**, not cosmetic:
   - In Creo, semantic references show coloured highlights on the referenced geometry.
   - Use **Tools → Investigate → Annotation References** to audit.

### Step 6 — Create Combined States (the "drawing views" of MBD)
Combined State = saved orientation + visibility of annotations + simplified rep + cross-section + explode + layer state.

Recommended minimum set:
| Combined State | Shows |
|---|---|
| `CS_DEFAULT` | Iso view, title block + general notes only |
| `CS_DATUMS` | All datum features visible, others suppressed |
| `CS_FRONT_PMI` | Front orientation, PMI on FRONT annotation plane only |
| `CS_TOP_PMI` | Top orientation, PMI on TOP plane |
| `CS_RIGHT_PMI` | Right orientation, PMI on RIGHT plane |
| `CS_KPC_<feature>` | Per KPC: zoom + cross-section + only that FCF visible |
| `CS_FAI_VIEW` | Inspector's view — all measurable PMI + balloons |

Combined States are what a **3D PDF viewer / customer / inspector** clicks through. They replace drawing sheets.

### Step 7 — Validate the MBD model
Run Creo's built-in checks **before** publishing:
- **Tools → Annotation → Annotation Feature Verification**: confirms every annotation has a valid semantic reference.
- **Tools → Investigate → Geometry Check**: no bad geometry.
- **Analysis → Mass Properties**: matches expectation; updates parameter.
- **Tools → Auditor / ModelCHECK** (if licensed): enforce company MBD rules automatically (datum naming, missing PMI, cosmetic-only annotations, parameter completeness).

### Step 8 — Publish the deliverables
For each release, generate from the SAME revision:
1. **Native Creo .prt / .asm** (PDM master).
2. **STEP AP242** with PMI — machine-readable, the new gold standard for supplier exchange.
3. **3D PDF** (PRC or U3D) — universally viewable, carries Combined States as bookmarks.
4. **JT with PMI** — if customer/supplier requires it.
5. **(Hybrid only)** a minimal 2D drawing referencing the 3D model as authority (see §6).

### Step 9 — Tie into the Design Review SOP
- IFR: PMI roughed in, datums and KPCs locked, Combined States created.
- IFA: PMI complete, customer reviews 3D PDF.
- IFC: All PMI semantic-verified by ModelCHECK / annotation audit, signed, locked in PDM.
- As-Built: Update Annotation Features per redlines & ECNs.

---

## 5. Where to put PMI — part vs assembly

| PMI item | Lives in the PART | Lives in the ASSEMBLY |
|---|---|---|
| Feature sizes (holes, slots, fillets) | ✅ | — |
| Form tolerances (flatness, cylindricity) | ✅ | — |
| Component datums (A, B, C of the part) | ✅ | — |
| Surface finish | ✅ | — |
| Material, finish, coating notes | ✅ | — |
| Inter-part position / orientation (e.g., shaft to bushing concentricity in operation) | — | ✅ |
| Bolt torques, sequence | — | ✅ |
| Assembly-level KPCs (gap, alignment, parallelism between sub-assemblies) | — | ✅ |
| Build / assembly notes | — | ✅ |
| Customer interface datums (assembly DRF) | — | ✅ |

> Assembly-level PMI uses **Creo Assembly Annotations**, often with **Note Component** and **Annotation Feature in Assembly**.

---

## 6. Hybrid MBD — the realistic transition path

Few organisations go drawingless overnight. Use this 3-stage roadmap:

### Stage 1 — "Drawing master + 3D supporting" (today, most teams)
- Drawing is legal authority.
- 3D has visualisation, maybe basic 3D PDF for review.

### Stage 2 — "MBD master + Simplified drawing" (the sweet spot)
- **3D model with full PMI is the legal authority** (title block in the model + Combined States).
- Drawing sheet exists but is minimal: title block, key views, table of contents pointing to Combined States, notes that don't fit in 3D. Marked **"FOR REFERENCE ONLY — SEE 3D MODEL FOR AUTHORITATIVE PMI"** per ASME Y14.41.
- All FCFs, sizes, datums on the 3D — drawing does not duplicate them.
- This is what 90% of MBD-adopting teams do for the first 2–3 years.

### Stage 3 — "Drawingless" (full MBD)
- No 2D sheet released. STEP AP242 + 3D PDF only.
- Title block, revision history, ECN list — all model annotations.
- Requires customer contractual buy-in, downstream tool readiness, and shop-floor 3D viewers.

**Pick a target stage** for your team and put it on the roadmap. Don't be ashamed to stay at Stage 2 — it captures most of the benefit with low risk.

---

## 7. Creo-specific best practices (the "what to do")

### Modelling
- Build features in **machining order** when feasible — datum-defining features first, then features that depend on them. This makes the model self-documenting.
- Name every feature you would call out in PMI (e.g., `Bore_Principal_Ø20H7`).
- Use **Skeleton models** in assemblies to carry the assembly DRF and interface PMI into all parts.
- Use **Family Tables / Configurations**: each instance must inherit MBD correctly — verify before release.

### PMI placement
- **Always semantic** — pick the actual referenced geometry, never a stray edge.
- One annotation plane per logical view direction; **never** one plane with everything on it.
- Group related PMI into one Annotation Feature.
- Use **Note Placeholders** that read model parameters — never type "Rev 2" as static text.
- Put **datum feature symbols on the feature itself**, not on an extension line where possible.

### Combined States
- Make Combined States **reviewer-friendly**: short, focused, one job each.
- Always include a `CS_DEFAULT` startup state — the viewer should land somewhere readable.
- Use **layer states** inside Combined States to hide construction geometry / sketches.

### Publishing
- Publish STEP AP242 and 3D PDF in the SAME release transmittal as the .prt.
- Test the 3D PDF in Adobe Reader (not just Creo View) — that's what the customer will use.
- For STEP AP242, validate the export with a free viewer (CADIQ, Theorem, or your CMM software) — confirm PMI is semantic and readable.

### Assemblies
- Place assembly PMI on **assembly-level annotation planes**.
- Use **Component Display** + **Simplified Reps** to keep MBD assemblies light.
- Mass-properties, CoG, envelope annotations belong on the assembly, not in the parts.

---

## 8. What to avoid (the "what NOT to do")

| ❌ Don't | ✅ Do instead |
|---|---|
| Place PMI as cosmetic-only text "to make the screenshot look right" | Always semantic, references the real geometry |
| Dump every dimension you'd put on a drawing into one annotation plane | Group by view, by feature, by function into Annotation Features + planes |
| Put datum letters on default datum planes | Place datum feature symbols on the actual functional surface |
| Use Concentricity / Symmetry GTOLs | Per Y14.5-2018, use Position or Profile |
| Hard-type the revision into a note | Use a parameter-driven note (`&REV`) |
| Skip Combined States ("the user can rotate it themselves") | Combined States ARE your drawing views; reviewers shouldn't have to hunt |
| Release a Creo .prt and a STEP without PMI | STEP AP242 with semantic PMI; verify after export |
| Use the 2D drawing as the legal authority while also putting full PMI in the 3D (duplication risk) | Pick ONE authority (the model) and minimise the drawing |
| Use cosmetic GTOLs (no semantic reference) | Always semantic GTOL — CMM software won't see cosmetic ones |
| Forget to update Combined States after a geometry change | Audit Combined States as part of the IFA → IFC checklist |
| Apply MBD without a clean GD&T strategy upstream | Run the full 10-step GD&T process FIRST; MBD is the delivery, not the design |
| Release MBD without ModelCHECK / Annotation verification | Make verification a hard gate before IFC |
| Different designers using different annotation planes / naming | Lock down config.pro + start parts + ModelCHECK rules |

---

## 9. How to verify an MBD release (4-layer model, Creo-flavoured)

| Layer | Activity | Creo tool / artefact |
|---|---|---|
| **L1 Designer self-check** | Every annotation is semantic; every Combined State opens correctly; ModelCHECK passes; mass properties match expectation | Annotation Feature Verification · ModelCHECK · Mass Props |
| **L2 Independent Checker** | Walk every Combined State in Creo; cross-check PMI against the GD&T stack-up; verify Datum cascade matches assembly | Combined State playback · Annotation Investigate |
| **L3 Pre-release MBD audit** | Open the exported STEP AP242 in a neutral viewer and confirm PMI is readable + correct + semantic. Open the 3D PDF in Adobe — Combined States must work, parameters must populate | Creo View · CADIQ · Adobe Reader · Supplier CMM software |
| **L4 Downstream consumption test** | CMM team imports STEP AP242 and auto-extracts measurement plan; CAM team imports and auto-extracts tolerances; supplier confirms 3D PDF opens with PMI | PC-DMIS / Calypso / NX CAM / Mastercam · Supplier portal |

Add this **MBD-specific checklist** to your IFC release gate (next section).

---

## 10. IFC Gate — additional checks for MBD releases

Add these to the existing IFC gate checklist when the release is MBD:

- [ ] All Annotation Features named per convention; none orphaned.
- [ ] All datum feature symbols are semantic and reference functional geometry.
- [ ] All GTOLs are semantic (verified via Annotation Feature Verification).
- [ ] No deprecated symbols (Concentricity, Symmetry per Y14.5-2018).
- [ ] No cosmetic-only PMI in any released annotation feature.
- [ ] Combined States: `CS_DEFAULT` opens cleanly, every required CS exists and is up to date.
- [ ] Model parameters (PART_NO, REV, MATERIAL, MASS, etc.) populated; title-block note reads them.
- [ ] Mass properties calculated, matches BOM roll-up within 1%.
- [ ] STEP AP242 exported, verified in neutral viewer — PMI present and readable.
- [ ] 3D PDF exported, opens in Adobe Reader, Combined States navigable, parameters populated.
- [ ] ModelCHECK report attached, no critical errors.
- [ ] If hybrid release: drawing carries the "FOR REFERENCE — 3D MODEL IS AUTHORITY" note per ASME Y14.41.
- [ ] Downstream consumer (CMM / CAM / supplier) sign-off that the MBD package is consumable.

---

## 11. Rolling MBD into your existing Design Review SOP

| SOP Stage | MBD activity |
|---|---|
| Concept | Decide MBD target stage (1/2/3) for this project. Confirm customer accepts MBD deliverables. |
| Pre-IFR | Set up MBD start parts, datum cascade in skeleton, annotation planes. |
| IFR | PMI roughed in; reviewers use Combined States in Creo View / 3D PDF; comments logged against Annotation Features (use the comment-log "Drawing/Model #" field for the AF name). |
| IFA | Customer review via 3D PDF; PMI complete and semantic; ModelCHECK clean. |
| IFC | All §10 gate criteria met. Released package = .prt/.asm + STEP AP242 + 3D PDF (+ minimal drawing if hybrid). |
| As-Built | Update Annotation Features per redlines / ECNs; re-publish all three formats; new revision in title-block parameter. |

---

## 12. Tools, formats, and consumers — quick reference

| Format | Carries PMI? | Consumer | Notes |
|---|---|---|---|
| Creo .prt / .asm | ✅ Native | Creo users | Master in PDM |
| STEP AP242 | ✅ Semantic | CMM, CAM, suppliers, neutral viewers | Modern gold standard (vs AP203/214 — no PMI) |
| 3D PDF (PRC) | ✅ Visual + some semantic | Customers, shop, vendors | Free Adobe Reader; great for hybrid review |
| JT (with PMI) | ✅ | Some automotive / aero supply chains | Customer-dependent |
| IGES | ❌ | Legacy only | Avoid for MBD |
| STEP AP203 / AP214 | ❌ (geometry only) | Legacy CAM/CAE | Use only for geometry exchange, not PMI |
| 2D PDF from drawing | ❌ (drawing) | Shop floor, archive | Hybrid use only |

---

## 13. Common rollout traps (and how to avoid them)

1. **"We'll just put GD&T in 3D and we're done."** — No. MBD success requires the upstream GD&T discipline. Run the 10-step GD&T process first. MBD is delivery, not design.
2. **No company MBD start part** — every designer invents their own annotation plane scheme; chaos. Build a start part on day 1.
3. **No ModelCHECK / audit rules** — semantic vs cosmetic PMI gets mixed; downstream consumers see holes. Make verification automated and a gate.
4. **Skipping Combined States** — reviewers can't navigate. Treat Combined States as your drawing sheets.
5. **No supplier readiness check** — you release a 3D PDF and the supplier still asks for a PDF drawing. Survey your top suppliers BEFORE going Stage 2.
6. **Trying Stage 3 too soon** — go to Stage 2 first; live with it for 6-12 months; metrics will tell you when (and if) to go drawingless.
7. **No training** — designers need a half-day on Creo MBD; checkers need a half-day on Combined State review and semantic verification; reviewers need to learn 3D PDF navigation.

---

## 14. Suggested rollout plan (90 days)

| Week | Activity | Owner |
|---|---|---|
| 1 | Decide target stage (1/2/3). Survey suppliers + customers. | Eng. Manager |
| 2 | Build company MBD start part + annotation plane standard + naming convention | CAD Admin |
| 3 | Configure config.pro / ModelCHECK rules | CAD Admin |
| 4 | Pilot: pick 1 part + 1 assembly. Apply full MBD. | Lead designer |
| 5 | Designer training (half-day) | CAD Admin + Lead |
| 6 | Checker training + verification process | Design Quality |
| 7 | Pilot release with STEP AP242 + 3D PDF | Lead designer + Doc Control |
| 8 | Supplier and CMM consumption test on pilot | Procurement + Quality |
| 9-10 | Capture lessons; refine start part, ModelCHECK rules, Combined State standard | CAD Admin |
| 11 | Add MBD gate items to IFC checklist | Design Quality |
| 12 | Roll to all new projects at chosen stage | Eng. Manager |

---

## 15. KPIs to track MBD adoption

| KPI | Target |
|---|---|
| % new releases with semantic PMI in 3D | Stage 2: 100% of MBD-flagged projects |
| Average # of drawing sheets per package | Trend down (Stage 2 should halve it) |
| % FCFs that are semantic (vs cosmetic) | 100% (hard rule) |
| ModelCHECK pass rate at IFC | ≥ 95% |
| Supplier RFI count on MBD packages | Trend down vs drawing-only baseline |
| CMM programming time per part | Trend down as STEP AP242 ingestion improves |
| Time from IFA → IFC for MBD vs drawing | Should trend down after 6 months |

---

## 16. References

- **ASME Y14.41-2019** — Digital Product Definition Data Practices (the MBD standard)
- **ISO 16792** — Technical product documentation — Digital product definition data practices
- **ASME Y14.5-2018** — Dimensioning and Tolerancing (the GD&T standard MBD delivers)
- **ISO 10303-242 (STEP AP242)** — Managed model-based 3D engineering
- **PTC Creo MBD documentation** — Creo Help → Detailed Drawing → 3D Annotations / Combined States
- Companion: `06_guides/GDT_End_to_End_Process.md` (in this kit)
- Companion: `01_procedure/Design_Review_Procedure.md` (in this kit)

---

**End of guide.** Use alongside the GD&T process and the IFC release gate. MBD is the delivery mechanism; the design quality still comes from the upstream functional/datum/stack-up discipline.
