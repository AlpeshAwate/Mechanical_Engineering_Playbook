# FAST Diagram Template (Function Analysis System Technique)

> A FAST diagram organises functions logically: **HOW** moves you left → right; **WHY** moves you right → left. Built originally by Charles Bytheway (1965), still the gold standard for VAVE function analysis.

---

## How to build a FAST diagram

1. List all functions from the Function-Cost Matrix.
2. Identify the **task function** (the highest-level user-perceived purpose). This goes at the **far right**.
3. Identify the **basic function** (the engineering essence of what the product does). Goes just left of the task.
4. For each function, ask **"HOW is this accomplished?"** — the answer goes one column to the left.
5. For each function, ask **"WHY do we do this?"** — the answer should be the function one column to the right.
6. The far-left functions are the **lowest-level enabling functions** (often individual parts / features).
7. Add **all-the-time** functions above the main line (constraints that must always be true: "Withstand temperature", "Resist corrosion").
8. Add **one-time** functions below (occur only during specific events: "Allow assembly", "Permit service").

---

## Template structure

```
   HOW ←—————————————————————————————————————————— WHY


   [Lowest-level     [Lower function]    [Basic function]    [Task function]
    feature/part]    

   e.g.              e.g.                e.g.                e.g.
   Provide bore  →   Locate shaft    →   Transmit torque →   Drive output


                       (above the line: all-the-time functions)
                       — Withstand temperature 80-200°C
                       — Resist outdoor corrosion
                       — Support own weight

                       (below the line: one-time functions)
                       — Permit factory assembly
                       — Allow service replacement
```

---

## Worked text example — Bracket sub-assembly

**Task function (far right):** *Mount equipment to chassis*
**Basic function:** *Locate shaft & transmit load*

| Column 1 (lowest) | Column 2 | Column 3 (basic) | Column 4 (task) |
|---|---|---|---|
| Provide planar contact face | Resist movement | Locate shaft | Mount equipment to chassis |
| Provide bore Ø20H7 | Constrain shaft radially | Transmit load |  |
| Provide 4× clearance holes | Fasten to chassis |  |  |
| Provide dowel hole | Locate bracket precisely |  |  |
| Apply powder coat | Resist corrosion (all-the-time) |  |  |
| Provide nameplate boss | Identify product (aesthetic) |  |  |

**Reading the diagram:**
- HOW do we mount equipment to chassis? → By locating shaft & transmitting load.
- HOW do we locate the shaft? → By constraining it radially (via the bore).
- HOW do we constrain it radially? → By providing a Ø20H7 bore.
- WHY do we provide a Ø20H7 bore? → To constrain the shaft → to locate it → to transmit load → to mount equipment.

**Spotting VAVE targets:**
- *Provide nameplate boss* → WHY? → To identify product → which is aesthetic, not basic → and customer doesn't see it. **HIGH VAVE PRIORITY (eliminate).**
- *Apply powder coat* → WHY? → To resist corrosion → which is required (all-the-time). But HOW could it be done differently? **MEDIUM PRIORITY (alternative finishes).**
- *Provide Ø20H7 bore* → WHY? → All the way to "mount equipment" — fully justified at every step. **LOW PRIORITY.**

---

## Build your FAST diagram

Use Miro / Mural / Lucidchart / paper-on-wall. **Don't try to do it in a list** — the visual layout is the whole point.

For each function, mark it with:
- Cost (from Function-Cost Matrix)
- Customer-Value score (1–5)

**VAVE target = high cost + low value + can be re-engineered without breaking the basic function chain.**

---

## Tips

- Resist the urge to write "Be strong" or "Look nice" — re-state as verb-measurable-noun ("Withstand 500 N", "Match brand standard").
- The chain must be testable: every WHY answer must be a real function to its right.
- If you can't connect a function back to the basic/task functions through HOW/WHY, it's likely **unnecessary** — VAVE target.
- The most powerful VAVE moves usually emerge from looking at **aesthetic** and **secondary** functions, not the basic function chain.

---

**Save the final diagram as PDF/PNG in the workshop folder and reference it from the VAVE Report.**
