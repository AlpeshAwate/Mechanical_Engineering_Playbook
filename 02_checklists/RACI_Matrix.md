# RACI Matrix — Design Review Process

**R** = Responsible (does the work) · **A** = Accountable (one only, final owner) · **C** = Consulted · **I** = Informed

| Activity | Originator | Checker | Design Lead | Discipline Reviewers | Project Mgr | Eng. Mgr | Doc Control | Client/Vendor |
|---|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|
| Run designer self-check | **R/A** | I | I | – | – | – | – | – |
| Issue package for IFR | R | C | **A** | I | I | I | R | – |
| Submit comments at IFR | – | R | I | **R** | C | I | – | – |
| Consolidate & disposition comments | C | C | **R/A** | C | I | I | – | – |
| Chair review meeting | I | C | **R/A** | C | I | I | I | – |
| Capture MoM | – | – | R | – | – | – | **A** | – |
| Implement accepted comments | **R/A** | C | I | I | – | – | – | – |
| Back-check implementation | I | **R/A** | C | I | – | – | – | – |
| Sign IFR gate | I | R | **A** | I | I | I | I | – |
| Issue package for IFA | R | C | R | I | **A** | C | R | I |
| Obtain client approval | I | – | C | – | **R/A** | C | R | R |
| Sign IFA gate | I | I | C | – | **A** | C | I | C |
| Issue package for IFC | R | R | R | C | R | **A** | R | I |
| Sign IFC gate (final) | I | I | C | I | C | **R/A** | I | I |
| Lock revision in PDM, distribute | I | I | I | I | I | I | **R/A** | I |
| Update Master Register | – | – | I | – | I | I | **R/A** | – |
| Raise ECN for post-IFC change | R | C | **A** | C | C | C | I | I |
| Collect As-Built redlines | I | – | C | C | R | I | I | C |
| Issue As-Built package | R | R | C | I | **A** | C | R | I |
| Audit compliance (quarterly) | I | I | I | I | I | C | I | – |

**Notes:**
- Originator and Checker must be different people.
- Design Lead and Project Manager may be the same role on small projects, but the IFC gate is always the Engineering Manager.
- Document Control owns the official "issued" record; if it isn't in the register, it isn't released.
