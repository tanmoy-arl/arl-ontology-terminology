# Worked Examples

Use these patterns for consistent answers. Always check `data/conflicts.csv` or `scripts/lookup.py --conflicts "<term>"` before answering a contested term.

---

## Example 1 — Explain a single term: "What is a Designation?"

**Lookup:** `python3 scripts/lookup.py "Designation"`

**Good answer:**

> **Designation** is the named title assigned to a position (e.g. Senior Officer, AGM). It is the single preferred term; **Job Title** is a duplicate synonym and should be retired. A Designation is different from **Position** (the approved seat in the structure, identified by a position code) and from **Job Grade** (the pay grade G-1…G-13 determining the pay band).
> - Status: HR glossary term — **Draft, awaiting ratification**.
> - Source: HR Standard Glossary (Job Architecture; masterDesignation); HR Old vs New Mapping says rename Job Title → Designation.
> - Related conflict: Position/Role/Designation/Job Title mapping with ERP and role register is still partially open (C-07).

---

## Example 2 — Explain a contested concept: "What is our SBU count?"

**Good answer:**

> There is **no single agreed SBU count yet**:
> - HR Strategy / HR glossary: **42 SBUs across 5 clusters** (note the listed cluster counts 1+6+7+13+12 actually sum to 39 — C-35).
> - Corporate Strategy: **34 businesses across 7 clusters**.
> - Business Requirements: **56 SBUs**.
> - Drive `SBU_List_Akij_Resource.xlsx`: header says **61**, but the table lists **81 numbered SBUs**, plus **6 unmatched operational SBUs** = **87 entity names** (C-38).
>
> Recommended action: use the 81-row named SBU list as the working register, validate it, and ratify one authoritative count and cluster mapping (C-01/C-02/C-38). Do not quote a single count as final.

---

## Example 3 — Decode a governance term: "What is GCIS and how does it differ from GCI?"

**Good answer:**

> **GCI (Governance & Control Instrument)** is any controlled document that governs authority, conduct, decisions, processes, controls, accountability, risk, compliance or operations. **GCIS (Governance & Control Instrument Standard)** is the principle-based parent standard that defines how every GCI is created, classified, approved, controlled, reviewed and retired. GCIS is itself one of the five committee-exclusive GCIs.
> - GCIS organises every GCI by four concepts: **Category** (C1 Governance & Control Instruments), **Level** (L0–L8; Policy L3, Standard/Manual L4, SOP L5, WI L6), **Type** (POL, SOP, MAN, STD, GDL, MTH, WI, FRM, TMP, CHK, TRN, CHA, TOR, DOA), and **Classification** (PUB, INT, CON, RES, CRIT).
> - Authority descends from L0 to L8; lower-level never overrides higher.
> - Roles: drafted/recommended by management; reviewed by Governance Committee only; approved by competent authority; validity = committee clearance + approval.
> - Source: `PRC/GOVERNANCE & CONTROL INSTRUMENT STANDARD.md` (extracted new governance ontology, not in the two workbooks).

---

## Example 4 — Draft/review text in standard terminology

**Input:** "The Job Title and Pay Scale will be revised. Manpower planning uses turnover and headcount."

**Good response:**

> Revised: "The **Designation** and **Pay Band** will be revised. **Workforce planning** uses **Attrition** and **Headcount** (or FTE where capacity is meant)."
>
> Change list:
> - Job Title → **Designation** (retire Job Title; HR Old vs New Mapping)
> - Pay Scale → **Pay Band** (Rename; HR Old vs New Mapping)
> - Manpower → **Headcount / FTE** (retire Manpower; use Headcount for count, FTE for capacity)
> - Turnover → **Attrition** (merge; standard formula exits / avg headcount × 100)
> - Note: HR glossary itself still uses canonical labels "Designation / Job Title" and "Attrition / Turnover" — flag for cleanup (C-34).

---

## Example 5 — Performance vocabulary: Objective vs KPI vs Target

**Good answer:**

> - **Objective** = the specific, measurable outcome an individual/team must achieve in the period (SMART; cascades Corporate → BSC → Function → Team → Individual).
> - **KRA** = broad area of responsibility for which the role is accountable (not a measure). KRA in the role register means "Key Responsibilities & Accountabilities" — a separate meaning (C-10).
> - **KPI** = the quantified indicator used to measure progress toward the objective.
> - **Measure / Metric** = the unit and formula by which the KPI is calculated.
> - **Target** = the numeric level of the KPI to be achieved by a date; **Threshold** = minimum acceptable; **Actual** = realised value.
> - **Weightage** = relative importance (%) of the KPI/objective; weights sum to 100%.
> - Source: HR Standard Glossary (Performance Management) — Draft.

---

## Example 6 — Which terms does the Drive corpus add? (gap question)

**Good answer:**

> Across 1,709 files (1,329 unique documents), **1,124** unique ontology/terminology items were extracted. **60** are already in the two workbooks (33 canonical + 27 alias/legacy) and **1,064** are new (916 core governed terms + 148 supplementary review-needed). Main new clusters: 409 defined terms (381 new), 168 standalone acronyms (163 new), 42 governance/information-governance concepts (all new), 180 roles (176 new), 48 processes (43 new), 26 departments/functions (25 new), 87 SBU entities (86 new). In addition, 802 lower-frequency emphasised candidates are in the review queue and not counted in 1,124.
> - Full detail: `data/drive_registry.csv`; summary: `references/sources.md`.

---

## Example 7 — Writing an SOP or policy reference

When writing ARL documents, apply this order:
1. Use PRC GCIS document types and levels: Policy L3, Standard/Manual L4, SOP L5, Work Instruction L6; state Document Owner, Accountable Executive, Review Cycle, Classification (PUB/INT/CON/RES/CRIT).
2. Use HR canonical terms where they exist (Designation, Position, Pay Band, Headcount, FTE, Attrition, Objective, KRA, KPI, Target, Weightage, Rating, Calibration, Onboarding, Separation).
3. For Approval/DoA/SoD use Decision Class D1-D4, Maker-Checker, single accountability, RACI.
4. Use process names from the 48-process register (e.g. Procure-to-Pay, Order-to-Cash, Hire-to-Retire, Record-to-Report, Source-to-Hire, Plan-to-Perform, Forecast-to-Fund).
5. Do not invent definitions for unresolved terms (DEC/EEC/SAA/SEA, Quality of Hire, leading/lagging indicators); mark as "definition to be ratified".
6. Flag any new term proposed through terminology change control (CoE Governance → CPO approval).

---

## Example 8 — Giving a newcomer the big picture

> AKIJ Resource Ltd. is the **Organization (Group/Enterprise)**. It operates through **Strategic Business Units (SBUs)** grouped into **Clusters**, with corporate and SBU **Functions/Departments/Sections**. Work is organised as **Processes → Activities → Tasks**, each with one **Accountable** owner and **RACI/DoA/SoD** controls. People sit in approved **Positions** with a **Designation**, **Job Grade** (G-1…G-13) and **Pay Band**; performance runs through **Objective → KRA → KPI → Target** with **Weightage/Rating/Calibration**; talent runs through **Competency/Potential → Nine-Box → Talent Pool → Successor → Readiness**. Total cost is **CTC** (with DEC/EEC/SAA/SEA still undefined) and the employee value proposition is **Total Rewards**. Governance documents are **GCIs** classified by **Category/Level/Type/Classification** under **GCIS/IGS**, reviewed by **PRC/Governance Committee** and approved by the **Competent Authority**. Several counts and definitions (SBU count, cluster taxonomy, hierarchy order, DEC/EEC/SAA/SEA) are still awaiting ratification — always check `conflicts.md`.
