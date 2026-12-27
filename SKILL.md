---
name: arl-ontology-terminology
description: Consolidated AKIJ Resource (ARL) business ontology and terminology reference built from the HR Terminology Standardization Master, the Akij Terminology Assessment (Duplication & Gap), and 1,709 policy/SOP/role/process documents from the ARL Drive library. Use when someone asks what an ARL/Akij term, acronym, role, process, SBU entity, governance instrument or document type means; when explaining organizational structure, job architecture, HR, performance, talent, rewards, finance, strategy, operations or governance concepts; when drafting/reviewing ARL policies, SOPs, JDs, reports or announcements that must use standard terms; when mapping old/legacy terms to standard terms; or when resolving conflicting terms and counts.
license: MIT
metadata:
  author: tanmoy-arl
  tags: ARL, Akij Resource, ontology, terminology, glossary, dictionary, HR, policy, SOP, governance, GCI, GCIS, IGS, process, role, SBU, finance, strategy, operations
---

# ARL Ontology & Terminology

A single, usable map of how AKIJ Resource (ARL) names things — its concepts, hierarchies, roles, processes, entities, acronyms and governance vocabulary — consolidated from three sources:

1. **HR Terminology Standardization Master** (8 sheets; 116 unique glossary terms, 29 conflicts/gaps, 40 legacy mappings)
2. **Akij Terminology Assessment — Duplication & Gap** (7 sheets; 27 documents, 165 term records, 34 duplication findings, 24 gap findings, 23 priorities)
3. **ARL Drive policy/SOP library** (1,709 files → 1,329 unique documents; 1,124 extracted terms: 60 already covered, 1,064 new)

Use this skill to understand any ARL term quickly, answer terminology questions consistently, decode documents and acronyms, and write in the organization's preferred language.

---

## Status discipline (read before citing anything)

Nothing in the source material is fully approved yet. Always state the status when it matters:

| Status | Meaning |
|---|---|
| `existing_canonical` | Canonical label in the HR glossary or Akij inventory. **HR glossary is Draft / Awaiting review**; Akij inventory is an assessment, not an approved dictionary. |
| `existing_inventory` / `legacy_mapped` | Term recorded in the inventory or old-to-new mapping (including retired/legacy labels). |
| `existing` (Drive match) | Term from the Drive corpus that matches an existing workbook term (canonical or alias/legacy). |
| `new_core` | Extracted from the Drive corpus as an explicit defined term, acronym, governance concept, role, process, department or SBU entity. Candidate to add — not yet ratified. |
| `new_review` | Supplementary concept auto-extracted from emphasised headings; validate before adding. |
| `OPEN` conflict | Competing definitions/counts exist. Do not silently pick one; present both and the recommended resolution. |

**Never invent a definition.** If a term is marked undefined or contested (e.g. DEC/EEC/SAA/SEA, Quality of Hire, leading/lagging indicator), say it is unresolved and point to the conflict register.

---

## Quick answer workflow

Copy this checklist for any terminology question:

```
Terminology task:
- [ ] 1. Extract the term(s), acronym(s), document title or domain from the request
- [ ] 2. Look up: python3 scripts/lookup.py "<term>" (or grep the data/ CSVs)
- [ ] 3. Check conflicts: python3 scripts/lookup.py --conflicts "<term>"
- [ ] 4. Decide the status: existing canonical / legacy / new core / new review / OPEN
- [ ] 5. Answer with: preferred term, definition, scope, status, source, and conflict note if any
```

### Lookup utility

Run from this skill folder:

```bash
python3 scripts/lookup.py "Designation"          # term lookup (exact, alias, acronym, fuzzy)
python3 scripts/lookup.py "P2P" --json           # machine-readable
python3 scripts/lookup.py --category Role --limit 30
python3 scripts/lookup.py --new --limit 50       # new terms only
python3 scripts/lookup.py --conflicts "SBU"      # search conflict register
python3 scripts/lookup.py --stats                # registry counts
```

If no exact match, search the data files directly:

```bash
grep -i "keyword" data/drive_registry.csv data/hr_glossary.csv data/akij_terms.csv data/conflicts.csv
```

---

## The ontology in one page

### 1. Organisation structure
Organization (Group/Enterprise, Akij Resource Ltd.) → Cluster → SBU → Function / Division → Department → Section → Unit / Team. Department owns a Cost Centre. Position reports upward via a Reporting Line. Head of Department (HOD) is an accountability role, **not a job title**. Organogram / Org Chart is the graphical representation.
- **Contested:** hierarchy order (HR: Function > Division > Department > Section; FR-1: Division > Function > Department > Section > Team; TOM: Department > Team), cluster count (5 vs 7), SBU count (42 vs 34 vs 56 vs 61 vs 81 vs 87 — see conflicts C-01).

### 2. Job architecture
Job Family → Job → Job Role (specific duty bundle) → Position (approved seat, position code) → Designation (job title). Position carries **Job Grade** (G-1…G-13 plus G-5A/G-7A/G-8A) → **Pay Band** (min-mid-max), and a **Job Level** (career band, e.g. Junior/Senior/Lead). **Job Description (JD)** = duties/accountabilities; **Role Profile** = competencies/proficiency; **Job Evaluation** = method of sizing jobs to grades.
- **Rules:** use Designation (retire Job Title); Position = seat, Role = duty bundle; Job Grade ≠ Job Level; Grade = pay band, Level = career progression.

### 3. Organisation design, process & operating model
Capability (organisational/team ability) → Process (core value-chain processes e.g. Procure-to-Pay, Order-to-Cash, Plan-to-Produce, Hire-to-Retire, Record-to-Report; management/governance; support/enabling) → Activity → Task. Workflow = system execution concept (not a process level). Process Owner owns end-to-end process with **Single Accountability**; **RACI** = Responsible / Accountable / Consulted / Informed; **DoA** = Delegation of Authority with decision classes **D1-D4**; **SoD** = Segregation of Duties; **Maker-Checker** = preparer cannot approve own transaction. **Span of Control** = direct reports; **Management Layer** = leadership level; **TOM** = Target Operating Model.

### 4. Workforce planning
**Headcount** = count of employees (filled positions). **FTE** = full-time equivalent (1.0 = one full-time employee; part-time/contract pro-rated). **Manpower** = legacy term; retire in favour of Headcount/FTE. **Workforce Capacity** = available productive hours/output capability; **Workforce Productivity** = output per employee/FTE. **Requisition** → **Vacancy / Open Position**. **Attrition / Turnover** = (exits / average headcount) × 100; **Early Attrition** = ≤5% within 60 days.

### 5. Performance management
Corporate Goal / Strategic Pillar / Corporate Initiative → **Objective** (SMART outcome) → **KRA** (Key Result Area) → **KPI** (quantified indicator) → **Measure/Metric** (unit/formula) → **Target** (numeric level) / **Threshold** (minimum acceptable) / **Actual** (realised). **Weightage** = % importance (sums to 100%). **Rating** → **Calibration** (moderation). Performance Cycle stages: Check-in → Self-Review → Manager Review → 360°/Multi-Rater Feedback → Calibration → PIP. **Goal Cascade** = Corporate → BSC → Function → Team → Individual.
- **KRA collision:** role register uses KRA = "Key Responsibilities & Accountabilities". Keep KRA = Key Result Area in performance context.

### 6. Talent & learning
**Competency** (individual observable behaviour) vs **Capability** (org/team) vs **Skill** (specific learnable proficiency) → **Competency Gap** → **Development Plan / IDP** and **Learning Path**. **Potential** → **Nine-Box Grid** (Performance × Potential) → **High Potential (HiPo)** → **Talent Pool**. **Succession Planning** → **Critical Position** → **Successor** → **Readiness** (Ready Now / Ready <2 years / Develop) → **Leadership Pipeline** / **Successor Coverage**. L&D terms: **L&D**, **TNA** (Training Needs Analysis), **Learning Hours**, **Training ROI**.

### 7. Compensation & rewards
**Compensation** = monetary package (base + variable + allowances). **Salary / Base Pay** = fixed guaranteed cash. **Allowance**, **Variable Pay / Incentive / Bonus**, **Gross Pay** (before deductions), **Net Pay** (after deductions), **Increment**, **Pay Band**, **Compa-Ratio** (salary / midpoint), **Internal Equity**, **Market Benchmark**. **CTC (Cost to Company)** = total annual employer cost (base + allowances + employer contributions + variable), split into **DEC / EEC / SAA / SEA** (definitions NOT ratified). **Total Rewards** = wider value proposition (compensation + benefits + development + recognition + experience).

### 8. Employee experience
**Onboarding** = end-to-end integration from offer to productivity; **Induction** = its orientation stage. **Employee Experience (EX)**, **Engagement**, **Retention**, **Employee Relations (ER)**, **Grievance**, **Exit Interview**, **Recognition**, **Offboarding / Separation** (including F&F settlement and access revocation).

### 9. HR governance & risk/compliance
**Policy** → **Standard** → **SOP** / Procedure → **Guideline**; **Framework** = reference architecture; **Process** has one accountable owner; **Control** = preventive/detective safeguard; **Compliance** = conformance; **Audit** = independent assurance; **Decision Class D1-D4**; **DoA**; **SoD**; **Maker-Checker**.

### 10. Governance & document/information governance (PRC standards)
**GCI** = Governance & Control Instrument (any controlled governance document). **GCIS** = Governance & Control Instrument Standard (how GCIs are created/classified/approved/controlled/reviewed/retired). **IGS** = Information Governance Standard (how every information object is governed). **PRC** = Review Committee (reviews, never approves); **Governance Committee** = institutional owner; **Competent Authority** = Board/Group CEO/Function Head; **Document Owner**; **Accountable Executive**.
- **Four organising concepts:** Category (C1–C12), Level (L0–L8), Type (POL, FWK, MAN, STD, GDL, MTH, SOP, WI, FRM, TMP, CHK, TRN, CHA, TOR, DOA), Classification (PUB, INT, CON, RES, CRIT).
- **Stewardship tiers:** Owner (accountable) → Steward (day-to-day governance/quality) → Custodian (technical guardian/systems). **Information Object** = anything ARL creates, receives, owns, uses, stores, transmits, processes, approves, relies on, publishes, archives or destroys.
- **Other concepts:** Provenance, Lineage, Legal Hold, Supersession, Shadow Authority, Precedence Ladder, Operational Subordinate, Authority Hierarchy, 12 information categories (see data).

### 11. Strategy & corporate governance
**Vision**, **Mission**, **Values** (Positivity, Ownership, Teamwork, Customer Orientation, Service Orientation), **Core Competencies**, **Strategic Thesis** (own, finance, connect and develop a diversified portfolio of 34 businesses across 7 clusters), **Corporate Goals G1-G3**, **Strategic Pillars P1-P4** (Operational Excellence, Build & Diversify, Good Governance, Strategic Alliance) vs HR pillars **5A-5F**, **Corporate Initiatives CI-01…CI-10**, **Balanced Scorecard (BSC)** with 4 perspectives (Financial, Customer/[Stakeholder], Internal Process, Learning & Growth vs People, L&G), **Cost-Growth Matrix** (Value Accelerator, Efficiency Protector, Growth at Risk, Recovery Required), **Business Mandate** (Start-up, Grow, Scale-up Vertical, Scale-up Horizontal), **Guiding Principle B.O.S.D.E.M.G.**

### 12. Finance & commercial
**Revenue** variants (Gross / Net / Group / Portfolio); **Net Profit** labels **NP / EAT / PAT / Net Income / EBITDA**; **Gross Margin (GM)**; **ROI**, **ROCE**, **WACC**; **CCC** (≤60 days), **DSO / DPO / DIO**, **Working Capital**, **Intercompany**, **LC (Letter of Credit)**, **Capex**, **CTC** people cost; **DEC / EEC / SAA / SEA** undefined.

### 13. Business operations, technology & data
Dealer, Distributor, Outlet, Showroom, Key Account (KAM); OEM, Greenfield, Utilisation (≥95% / ramp targets), SKU; Route-to-Market (RTM), B2B / B2C, G2G, S&OP, Turnaround; SBU-specific terms (LC, UPAS LC, BSA, CHA, GSA, DGDA, PPA, COD, MoU, MC/PCR/TBR, BOPP, WPP, FCW, C&I, IPP). Technology: ERP, HRMS, DWH (Data Warehouse), Master Data, System of Record, SaaS, AMC (Annual Maintenance Contract), Data Accuracy (≥98%).

### 14. Organisational instances
- **SBUs / legal entities:** 87 names in `data/sbu_entities.csv` (81 numbered in SBU list whose header says 61, plus 6 unmatched operational entities).
- **Processes:** 48 process names in `data/drive_registry.csv` (`category = Process`) — 39 Process-SOP drafts plus register variants.
- **Roles:** 180 clean role titles (`category = Role`), including COE-HR/L&D/OD/PMS/Reward/TA, HRBP, HRSS, Plant Head, Finance Controller, CISO, Data Engineer etc.
- **Departments / functions:** 26 (`category = Department / Function`).

---

## Resolution rules (use these defaults when writing or advising)

1. **Preferred vs retired terms:** Designation ✅ / Job Title ❌; Pay Band ✅ / Pay Scale & Salary Range ⚠ (still in some labels); Headcount + FTE ✅ / Manpower ❌ (legacy); Attrition ✅ / Turnover (merge to Attrition); Objective + Target ✅ / Goal (only qualitative aspiration); Compensation (package) vs Salary (base) vs CTC (cost) vs Total Rewards (value) — do not interchange; Onboarding (full journey) / Induction (stage).
2. **Position vs Role:** Position = approved seat; Role/Job Role = bundle of duties; Designation = title. Never use Position for a person.
3. **Grade vs Level:** Grade = pay grade G-1…G-13; Level = career progression (Junior/Senior/Lead). Sub-variants G-5A/G-7A/G-8A remain unreconciled.
4. **Function vs Department vs Division:** Function = enterprise discipline (spans SBUs); Department = formal unit within an entity/SBU owning activities and cost centre; Division = mid-level segment between function and department. **Hierarchy order is still contested** — flag it.
5. **Capability vs Competency vs Skill vs Capacity:** Capability = org/team ability; Competency = individual behaviour; Skill = specific proficiency; Capacity = productive volume/hours.
6. **Accountability vs Responsibility vs Authority:** One Accountable (cannot delegate); Responsibility can be shared; Authority is bounded by DoA. Use RACI.
7. **Process vs Activity vs Task vs Workflow:** Process → Activity → Task; Workflow is system execution.
8. **Document hierarchy:** follow PRC GCIS levels: Policy L3, Standard/Manual L4, SOP L5, Work Instruction L6 (plus L0-L8 full scale). Framework/Procedure positions need confirmation.
9. **Acronyms:** expand on first use in formal documents; verify auto-extracted acronym expansions (`data/drive_registry.csv`, category Acronym / source is auto-extracted).
10. **SBU/cluster counts:** do not state a single count as fact; give the competing counts (C-01/C-02) and say ratification is pending.
11. **Business-specific terms** (LC, CHA, DGDA, BOPP etc.) belong in SBU/domain glossaries, not the enterprise dictionary.
12. **Unresolved:** DEC, EEC, SAA, SEA; Quality of Hire formula; leading/lagging indicator; Initiative/Program/Workstream/Project taxonomy; Process Owner operationalisation; cluster mapping. Say so.

---

## How to respond to common requests

### A. "What does <term> mean?"
1. Lookup term + conflicts.
2. Answer:
   - **Preferred term** and status (canonical draft / legacy / new candidate / disputed)
   - **Definition** (one clear paragraph)
   - **Not the same as** (related terms it is confused with)
   - **Use it like this** (short example)
   - **Source** (sheet/file) and **caution** if contested.

### B. "Decode this document / acronym / SOP"
- Identify document type using GCIS ontology (Policy / Standard / SOP / WI / GCI etc.).
- Expand acronyms from `data/drive_registry.csv` (Acronym / Defined term) or PRC terms.
- Map role names, process names, SBU names, governance terms.
- Summarize the document in standard vocabulary and flag non-standard or contested terms.

### C. "Review or draft text in ARL standard terminology"
- Find legacy terms with `lookup.py` and replace with preferred terms from `data/hr_old_new_mapping.csv` and conflict rules.
- Apply the resolution rules above.
- Flag any term marked `new_core`/`new_review` that should be proposed through the governance change request rather than silently adopted.
- Output: corrected text + change list (old → new, reason, source) + unresolved items.

### D. "Which terms are already in the two workbooks, and what is new?"
- Counts: **1,124** unique ontology/terminology items extracted from Drive corpus; **60** already covered (33 canonical + 27 alias/legacy); **1,064** new (916 core + 148 review-needed); plus **802** lower-frequency candidates in review queue.
- Details in `data/drive_registry.csv`, `data/existing_vocabulary.csv`, and `references/sources.md`.

### E. "Explain the ARL organization / structure / roles / processes to a newcomer"
- Give the relevant chain from "The ontology in one page", then plain-language definitions, then note any contested point. Use `references/ontology.md` for deeper detail and `references/quick-reference.md` for a fast glossary.

---

## Files in this skill

| File | Use |
|---|---|
| `SKILL.md` | This guide — workflow, ontology at a glance, rules |
| `references/ontology.md` | Detailed domain ontology, chains, definitions and boundaries |
| `references/conflicts.md` | All open conflicts, competing versions, recommended rulings (C-01…C-45) |
| `references/quick-reference.md` | Fast lookup glossary of the most-used ARL terms by domain |
| `references/sources.md` | Provenance, source links, workbook sheet map, extraction method, counts and caveats |
| `references/examples.md` | Worked examples: term explanations, decoding, drafting, conflict handling |
| `scripts/lookup.py` | CLI lookup tool over the CSV registers |
| `data/drive_registry.csv` | 1,124 terms extracted from the Drive corpus with category/status/definition/source |
| `data/hr_glossary.csv` | HR Standard Glossary (120 rows, full definitions) |
| `data/hr_inventory.csv` | HR Terminology Inventory (98 rows with variants) |
| `data/hr_classification.csv` | HR classification (120 rows) |
| `data/hr_duplicates_gaps.csv` | HR duplicate & gap findings (29) |
| `data/hr_old_new_mapping.csv` | HR legacy → standard mapping (40) |
| `data/hr_stakeholder_validation.csv`, `hr_governance.csv`, `hr_implementation_tracker.csv` | HR governance and rollout status |
| `data/akij_terms.csv` | Akij terminology inventory (165 records) |
| `data/akij_duplication.csv` | Akij duplication findings D-01…D-34 |
| `data/akij_gaps.csv` | Akij gap findings G-01…G-24 |
| `data/akij_entity_comparison.csv` | Entity-wise comparison (14 rows) |
| `data/akij_priorities.csv` | Prioritisation (23) |
| `data/akij_document_inventory.csv` | Akij source documents (27) |
| `data/akij_dashboard.csv` | Akij summary dashboard (with known data-quality issues) |
| `data/existing_vocabulary.csv` | 400 existing vocabulary entries from the two workbooks (incl. synonyms/legacy keys) |
| `data/sbu_entities.csv` | 87 SBU / legal entity names |
| `data/conflicts.csv` | Master conflict register (45 rows; same as references/conflicts.md) |
| `data/drive_file_index.csv` | Index of all 1,709 source files with top-level area and extension |

---

## Source links

- HR Terminology Standardization Master: `https://docs.google.com/spreadsheets/d/1u9sVvdZDfG16HzAOkVbJ7sre7-lK5fCd/edit?gid=1912197545#gid=1912197545`
- Akij Terminology Assessment: `https://docs.google.com/spreadsheets/d/1lchYE8UVgJLDEMRxdjpe7azGjHPpEJ6v/edit?gid=277440028#gid=277440028`
- ARL Drive policy/SOP folder: `https://drive.google.com/drive/folders/1FzWx1tS8yyP7rIsShw1OYREU3dDOAzoR`
- Consolidated Google Sheet (interactive): `https://docs.google.com/spreadsheets/d/1zTUYP8ZvwPAK00828csAVCoCWDgy7rPFuVfaZUynVck/edit`

## Guardrails

- Distinguish **approved** from **draft/extracted**: the HR glossary is Draft/Awaiting review; all governance items are Proposed/Pending; Drive terms are candidates.
- Never merge or rename terms silently — propose changes through terminology change control (CoE Governance → CPO approval).
- Present conflicting counts as competing versions, not a single fact.
- When a definition is missing (many Akij terms have no definition; DEC/EEC/SAA/SEA undefined), say "definition not found" rather than inferring one.
- For business-specific/SBU technical terms, refer to SBU-level glossaries; do not force enterprise definitions.
- Verify auto-extracted acronym expansions before putting them in formal documents.
