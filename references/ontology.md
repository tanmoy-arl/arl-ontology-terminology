# ARL Domain Ontology — Detailed Reference

The ontology describes how AKIJ Resource organizes its concepts, relationships, hierarchies and boundaries. It consolidates the HR Terminology Standardization Master, the Akij Terminology Assessment, and the Drive policy/SOP/role/process corpus (PRC, Process-SOP, Function, SBU, Role and Process registers).

When using this reference, always check the **Status** of the knowledge:
- **Draft standard** = HR glossary or HR mapping (not yet ratified).
- **Assessment** = Akij inventory/findings (diagnostic, not approved definitions).
- **Extracted candidate** = Drive corpus term (definitions/generated from documents; new_core or new_review).
- **OPEN** = conflict unresolved; see `conflicts.md` and `data/conflicts.csv`.

---

## 1. Organisation Architecture

### 1.1 Structural hierarchy
The intended chain is:

```
Organization (Group / Enterprise)
  └── Cluster
        └── SBU (Strategic Business Unit)
              ├── Function
              │     └── Division
              │           └── Department
              │                 └── Section
              │                       └── Unit / Team
              └── Position ── Designation / Job Grade / Job Level / Pay Band
```

### 1.2 Definitions
- **Organization (Group / Enterprise)** — the entire legal and management entity (Akij Resource Ltd.) comprising all SBUs, corporate functions and support services.
- **Cluster** — grouping of SBUs for federated management and reporting; used for cluster-level governance and Cluster HR Head accountability.
- **Strategic Business Unit (SBU)** — distinct legal business entity within the Group with its own mandate, leadership, P&L and workforce.
- **Function** — horizontal grouping of work by discipline spanning SBUs (Finance, HR, Sales, Operations).
- **Division** — mid-level organisational segment between function and department; usually business/geographic (product division).
- **Department** — formal organisational unit within an entity/SBU owning defined activities and a Head of Department; owns a cost centre (e.g. Accounts & Finance, Software Development).
- **Section** — sub-unit of a department grouping closely related roles/tasks (e.g. Payroll Section); lowest structural label in common use.
- **Unit** — small operational team, often non-standardised (Factory Unit, Support Unit); use sparingly; prefer Section.
- **Team** — appears in TOM/FR-1 hierarchy (Department > Team); boundary with Section/Unit undefined.
- **Cost Centre** — accounting/reporting node to which employee cost and budget attach.
- **Head of Department (HOD)** — accountable role for a department; may or may not hold designation "Manager"; use for accountability, not as a job title.
- **Reporting Line** — chain through which a role reports upward; solid vs dotted (functional/matrix) lines must be flagged.
- **Organogram / Org Chart** — graphical representation of structure, roles and reporting relationships; maintained from role register/system of record.

### 1.3 Known conflicts (OPEN)
- **Hierarchy order:** HR glossary/recommendation = Function → Division → Department → Section; FR-1 = Division → Function → Department → Section → Team; TOM = Department → Team; HR Strategy domain list = Function/Department/Division/Unit/Section. Team has no HR glossary definition. See C-05.
- **Cluster taxonomy:** 5 clusters (Corporate, Building Solutions, Consumer, Trading, Logistics) vs 7 clusters (Building Materials, Essentials/FMCG, Healthcare, Technology, Mobility/Consumer, Logistics; only 6 named). See C-02/C-03/C-04.
- **SBU count:** 42 (HR Strategy) vs 34 businesses (Corporate Strategy) vs 56 (Business Requirements) vs 61 header / 81 rows + 6 unmatched (Drive SBU list). See C-01/C-38.
- **HR cluster arithmetic:** glossary states 42 SBUs across 5 clusters; listed counts 1+6+7+13+12 = 39. See C-35.

---

## 2. Organization Design & Work Architecture

### 2.1 Concepts
- **Organization Design** — deliberate arrangement of roles, structure, spans and layers to deliver strategy efficiently.
- **Capability** — proven ability of the organization or a person to deliver a required outcome, combining skills, knowledge, systems and behaviours. Distinguish organisational capability from individual Competency/Skill. HR glossary defines Capability in both Organization Design and Talent Management (duplicate definition — see C-16).
- **Process** — defined, repeatable set of activities converting inputs to outputs with an owner, controls and KPI. One accountable owner per end-to-end process.
- **Process Category** — Core/value-chain, Management/governance, Support/enabling.
- **Value-chain processes** (Process SOP catalogue): Procure-to-Pay, Order-to-Cash (Revenue Assurance / Fulfilment), Plan-to-Produce, Hire-to-Retire, Record-to-Report, S&OP / Plan-to-Replenish, Route-to-Market, plus 39 Process-SOP drafts: Source-to-Hire, Admin Service Management, Request-to-Resolve, Access-to-Audit, Plan-to-Deploy, Plan-to-Perform (FP&A), Plan-to-Configure, Transact-to-File, Audit-to-Optimize, Forecast-to-Fund, Source-to-Settle, Pay & Protect, Customer-to-Credit, Overdue-to-Recovery, Lead-to-Order, Scheme-to-Settlement, Forecast-to-Deliver, Source-to-Contract, Receipt-to-Issue, Count-to-Provision, Indent-to-Import, Request-to-Service, Dispatch-to-Delivery, Insight-to-Strategy, Brief-to-Campaign, Plan-to-Control, Cost-to-Insight, Issue-to-Resolution, Asset-to-Reliability, Breakdown-to-Recovery, Loss-to-Elimination / Idea-to-Improvement, Insights-to-Action.
- **Activity** — discrete piece of work within a process; assignable to a role.
- **Task** — smallest unit of work; instruction-level step within an activity.
- **Workflow** — system execution/approval flow (not a process level).
- **Accountability** — ownership of end result; cannot be delegated (single accountability).
- **Responsibility** — duty to perform assigned activities; can be shared/delegated.
- **Authority** — formal right to make decisions and commit resources within limits (see DoA).
- **RACI** — Responsible / Accountable / Consulted / Informed.
- **Process Owner** — role accountable for one end-to-end process; operationalisation still open (G-06/G-14).
- **Single Accountability** — every end-to-end process has one accountable owner.
- **Span of Control** — number of direct reports a manager oversees.
- **Management Layer** — leadership level (Executive, Senior Management, Middle Management, Frontline).
- **Target Operating Model (TOM)** — design blueprint for the future organisation/process model.
- **Delegation of Authority (DoA)** — matrix of who may prepare, review, approve, execute each decision with financial thresholds; decision classes D1-D4.
- **Decision Class (D1-D4)** — D1 auto-execute; D2 auto-recommend + oversight; D3 human approval; D4 senior authority. D3/D4 always require a human approver.
- **Segregation of Duties (SoD)** — control splitting incompatible duties (e.g. request vs approve); SOD-1..7 rules; maker-checker principle.
- **Maker-Checker** — person who prepares a transaction cannot approve it (RULE-GOV-002).

### 2.2 Chain
`Capability → Process → Activity → Task → Responsibility (RACI) → Authority (DoA D1-D4) → Control (SoD/Maker-Checker)`

The capability→process→activity→responsibility chain is not yet fully defined (G-15).

---

## 3. Job & Workforce Architecture

### 3.1 Job architecture
- **Job** — set of duties/responsibilities performed by one or more positions (Job ≠ Position ≠ Person).
- **Job Family** — grouping of jobs with related work/similar competencies (Sales, Engineering, HR); basis for competency mapping/career paths.
- **Job Role / Role** — specific bundle of responsibilities within a job family (e.g. Payroll Specialist); used for role-based competency profiles.
- **Position** — single approved seat in the structure with position code; can be filled or vacant; one position = one headcount slot.
- **Designation / Job Title** — named title assigned to a position (Senior Officer, AGM); preferred term is **Designation**; retire **Job Title**.
- **Job Grade / Grade** — level in job evaluation structure determining pay band: **G-1 … G-13** (plus sub-variants G-5A, G-7A, G-8A — unresolved). Grade = pay; not the same as Job Level.
- **Job Level** — career/level band within a job family (Junior, Senior, Lead); Level = progression; distinct from Grade.
- **Pay Band / Salary Range** — min-mid-max salary range attached to a grade (RULE-MAN-005; no offer outside band without CFO+CPO approval). Prefer **Pay Band**.
- **Job Description (JD)** — approved statement of a position's purpose, duties, accountabilities and requirements (RULE-MAN-004; required before recruitment).
- **Role Profile** — competency-based view of a role (competencies + proficiency levels) for assessment/development; distinct from JD.
- **Job Evaluation** — systematic method of sizing jobs to assign grades.
- **Designation register scale:** 162+ distinct designations in ERP masterDesignation.
- **Ladders (conflicted):** engineering (Engineer I/II vs Junior/Assistant/Senior vs Sub Assistant/Practical Engineer); field sales (Territory Officer/TSO, Area/Regional/Zonal/Divisional/National Manager); local workforce labels (Sukany → Helper, Loskor → Worker/Laborer, Greaser, Lighter Master).

### 3.2 Workforce planning
- **Workforce Planning** — structured process of forecasting number/type of people needed and closing gaps; quarterly reforecasting aligned to SBU plans.
- **Manpower** — legacy term for total people required/available; retire in formal documents; use Headcount or FTE.
- **Headcount** — count of employees (filled positions), regardless of part-time status; standard staffing-level measure.
- **FTE (Full-Time Equivalent)** — normalised labour measure: 1.0 FTE = one full-time employee; part-time/contract pro-rated; use for capacity/productivity, not payroll headcount.
- **Workforce Capacity** — available productive hours/output capability relative to demand.
- **Workforce Productivity** — output (revenue/profit/volume) per employee or FTE (Revenue per employee, profit per employee; KPI-01 input).
- **Requisition** — formal approved request to create or fill a position (new/backfill); seven-stage tracker; no recruitment without approved workforce plan and budget (RULE-MAN-001; E2).
- **Vacancy / Open Position** — approved position that is unfilled; gate condition for recruitment (RULE-MAN-002).
- **Attrition / Turnover** — rate at which employees leave over a period; formula (exits / average headcount) × 100; adopt Attrition.
- **Early Attrition** — employees leaving within short window of joining; target ≤5% within 60 days (ARL standard window).

---

## 4. Talent Management & Learning

### 4.1 Concepts
- **Talent Management** — integrated practices to attract, identify, develop, deploy and retain needed people.
- **Competency** — observable, measurable behaviour or skill driving effective performance in a role; role-based competency profiles (ARL Integrated Competency Framework).
- **Capability** — overall ability of organisation/team to deliver an outcome (aggregates skills, processes, tools); org/team level; Competency = individual.
- **Skill** — specific, learnable proficiency (Python, negotiation); sub-component of competency.
- **Potential** — assessed capacity to grow into larger/higher roles over time; input to Performance × Potential Nine-Box.
- **High Potential (HiPo)** — employees assessed with high potential for future leadership; enter Talent Pool.
- **Talent Pool** — curated group of high-potential/high-performing employees targeted for development; feeds succession coverage.
- **Successor** — named individual identified as able to fill a critical position; recorded in succession plans with readiness.
- **Succession Planning** — identifying critical positions and developing successors; Critical-Position Successor Coverage ≥80% FY27, ≥90% by 2030.
- **Readiness** — assessed time-to-ready of successor: Ready Now / Ready <2 years / Develop; feeds Leadership Readiness ≥75% → ≥85%.
- **Leadership Readiness** — aggregate readiness metric for leadership bench.
- **Critical Position / Critical Role** — role whose vacancy would materially disrupt strategy/operations or is hard to replace; requires named successor.
- **Nine-Box Grid / Talent Matrix** — 3×3 matrix Performance × Potential for talent segmentation; standard calibration output.
- **Leadership Pipeline** — bench of ready leaders for key roles, manager to C-suite; outcome of succession + readiness.
- **Successor Coverage** — Critical-Position Successor Coverage ≥80% FY27.

### 4.2 Learning & Development
- **Learning & Development (L&D)** — function/practices building employee skills and capabilities (Akij Learning Academy: functional, leadership, digital, business, governance).
- **Competency Gap / Skill Gap** — difference between required and current competency for a role; drives development plans.
- **Learning Path** — sequenced set of learning interventions to reach target competency/role; role-based.
- **Development Plan / Individual Development Plan (IDP)** — personal documented plan of development actions and timelines; IDP completion ≥90%.
- **Training Needs Analysis (TNA)** — systematic identification of skills gaps across a population; input to L&D plans.
- **Learning Hours / Training Hours** — hours of formal learning completed per employee per period.
- **Training ROI** — business return attributable to learning investment.

---

## 5. Performance Management

- **Performance Management (PMS)** — continuous process of setting objectives, tracking, reviewing and rewarding performance (goal setting, check-ins, reviews, calibration, reward linkage).
- **Objective** — specific, measurable result an individual/team is expected to achieve in a period; SMART; cascades Corporate → BSC → Function → Team → Individual.
- **Goal** — used interchangeably with Objective; better reserved for qualitative aspiration; Target = numeric value.
- **Key Result Area (KRA)** — broad area of responsibility for which a role is held accountable; use for responsibility areas, not measures. **Collision:** role register uses KRA = Key Responsibilities & Accountabilities.
- **Key Performance Indicator (KPI)** — quantified measure of progress toward an objective; every KPI has target, weight, owner, data source.
- **Target** — numeric level of a KPI to be achieved by a date; distinct from Actual and Threshold.
- **Threshold** — minimum acceptable value; distinct from Target/Actual.
- **Actual** — realised value.
- **Measure / Metric / Measure Definition** — unit and formula by which a KPI is computed (%, BDT mn, days); prefer "KPI definition".
- **Weightage / Weight** — relative importance (%) assigned to KPI/objective; weights sum to 100% per scorecard; adopt Weightage.
- **Rating** — assessed performance level on rating scale after review/calibration; rater cannot self-approve.
- **Calibration / Moderation** — moderation of ratings across managers/functions for consistency/fairness; calibration committee + documented decisions.
- **Performance Cycle** — defined period and stages of performance process (configurable in PMS).
- **Self-Review / Self-Appraisal** — employee's own assessment of achievements and evidence (Stage 03).
- **Manager Review / Supervisor Review** — manager's evaluation of performance and competency with feedback (Stage 04).
- **360° / Multi-Rater Feedback** — structured feedback from manager, peers, subordinates, stakeholders (Stage 05; requires rater rules + anonymity).
- **Check-in** — periodic continuous progress conversation between manager and employee (Stage 02; not once-a-year).
- **PIP (Performance Improvement Plan)** — time-bound plan to correct underperformance; triggered by low ratings/red flags.
- **Goal Cascade** — translation of corporate strategy into individual objectives via BSC and functional scorecards.
- **Leading / Lagging Indicator** — undefined in source (G-17).

---

## 6. Compensation & Benefits

- **Compensation** — all monetary elements of employment package (base + variable + allowances); umbrella term; Salary is a component.
- **Salary / Base Pay** — fixed, guaranteed monthly/annual cash component; excludes variable pay and one-off allowances.
- **Gross Pay** — earnings before statutory/voluntary deductions.
- **Net Pay** — take-home pay after deductions (tax, PF, etc.).
- **Allowance** — specific cash addition for a purpose (house, transport, TADA); defined per policy.
- **Variable Pay / Incentive / Bonus** — performance-linked pay above base (annual bonus, incentives); approved 30% performance-based component where applicable.
- **Increment** — periodic increase to base salary, usually merit-based; linked to performance & budget (RULE-MAN-003).
- **Total Rewards** — full value proposition: compensation + benefits + development + recognition + work experience; broader than CTC.
- **CTC (Cost to Company)** — total annual cost of employing a person (base + allowances + employer contributions + variable); standard cost measure; used in CTC analytics.
- **DEC / EEC / SAA / SEA** — ARL cost-component families in CTC model (DEC = Direct Employee Cost; EEC/SAA/SEA definitions NOT ratified — OPEN G-01/C-22).
- **Internal Equity** — fairness of pay for comparable roles/value within organisation.
- **Compa-Ratio** — employee salary relative to midpoint of pay band (salary / midpoint); used for internal equity review.
- **Market Benchmark** — comparison of ARL pay to external market (PayScale + survey).

---

## 7. Employee Experience

- **Employee Experience (EX)** — end-to-end perception of employee journey from attraction to alumni (engagement, culture, wellbeing, service).
- **Engagement** — emotional commitment and discretionary effort; Engagement & Culture Index ≥80%.
- **Retention** — ability to keep employees, especially critical talent; Critical Talent Retention ≥95% (KPI-04).
- **Turnover / Attrition** — employees leaving; standardise formula.
- **Employee Relations (ER)** — management of employer-employee relationship, discipline, grievances, compliance.
- **Grievance** — formal employee complaint about workplace matter; resolution within 7 working days.
- **Exit Interview** — structured conversation with departing employee to capture reasons/risks.
- **Recognition** — formal/informal acknowledgment of contribution; linked to contribution, not tenure.
- **Onboarding** — process integrating new employee from offer acceptance to productivity.
- **Induction** — orientation stage within onboarding (not the whole journey).
- **Offboarding / Separation** — employee leaving, including F&F settlement and access revocation; access revoked before final settlement (SoD).

---

## 8. HR Governance & Risk/Compliance

- **HR Governance** — framework of policy, decision rights, controls and assurance keeping HR decisions compliant/effective (owner CPO; P3 Good Governance).
- **Policy** — formal statement of principles/rules governing behaviour/decisions; mandatory; higher than SOP.
- **Process** — end-to-end activities with owner, controls, KPI; one accountable owner.
- **SOP (Standard Operating Procedure)** — step-by-step instructions to execute a process consistently; subordinate to Policy; task-level detail.
- **Guideline** — recommended (non-mandatory) practice; advisory.
- **Standard** — defined required specification/level of performance (data accuracy ≥98%); measurable and mandatory.
- **Framework** — structured set of concepts, components, rules organizing an area (e.g. Competency Framework).
- **Control** — specific preventive/detective safeguard ensuring process behaves as intended (RULE-MAN / RULE-GOV).
- **Compliance** — conformance to law, policy, standard and DoA; Governance & Compliance Score ≥95% (KPI-07).
- **Audit** — independent verification of conformance and control effectiveness; Internal Audit independent separator.
- **Decision Class (D1-D4)** — decision autonomy classification (see §2).
- **Maker-Checker** — preparer cannot approve own transaction.
- **DoA / SoD** — see §2.

---

## 9. Strategy & Corporate Governance

- **Vision** — "Be the benchmark of customer's choice".
- **Mission** — "Ensure the best quality products and services through continuous improvement that benefits society and the environment."
- **Values** — Positivity, Ownership, Teamwork, Customer Orientation, Service Orientation.
- **Core Competencies** — Process orientation, Quality focused, Compliance, Cost efficiency, Innovation.
- **Strategic Thesis** — "Own, finance, connect and develop a diversified portfolio of 34 businesses across 7 clusters."
- **Corporate Goal** — G1-G3 overarching goals (spread, market share, gross margin).
- **Strategic Pillar** — P1-P4: Operational Excellence, Build & Diversify, Good Governance, Strategic Alliance (HR has separate pillars 5A-5F).
- **Corporate Initiative** — CI-01..CI-10.
- **Balanced Scorecard (BSC)** — scorecard framework; perspectives Financial, Customer (or Customer/Stakeholder), Internal Process, Learning & Growth (or People, L&G).
- **BSC Perspective** — the four scorecard lenses; naming inconsistent across Group/HR.
- **Cost-Growth Matrix** — Value Accelerator, Efficiency Protector, Growth at Risk, Recovery Required.
- **Business Mandate** — Start-up, Grow, Scale-up Vertical, Scale-up Horizontal.
- **Guiding Principle** — B.O.S.D.E.M.G. (business outcome, one enterprise, single accountability, digital by design, evidence, manager ownership, governance).
- **Target Operating Model (TOM)** — see §2.

---

## 10. Finance & Commercial

- **Revenue** — top-line income; variants: Net Revenue, Gross Revenue, Group Revenue, Portfolio revenue (definitions need standardisation — D-07).
- **Net Profit (NP)** — bottom-line profit; labels NP, EAT (Earnings After Tax), PAT (Profit After Tax), Net Income, EBITDA used across SBUs (D-06).
- **Gross Margin (GM)** — gross profit margin.
- **EBITDA** — earnings before interest, tax, depreciation, amortisation.
- **ROI** — return on investment; **ROCE** — return on capital employed; **WACC** — weighted average cost of capital.
- **CCC (Cash Conversion Cycle)** — ≤60 days; **DSO / DPO / DIO** — days sales outstanding / days payable outstanding / days inventory outstanding.
- **Working Capital (WC)** — current assets minus current liabilities.
- **Intercompany (IC)** — transactions between group entities.
- **LC (Letter of Credit)** — trade finance instrument; variants: BTB LC (Back-to-Back LC), UPAS LC (Usance Payable at Sight), LC Lifecycle process.
- **Capex** — capital expenditure.
- **CTC / DEC / EEC / SAA / SEA / Compa-Ratio** — see §6.

---

## 11. Business Operations, Technology & Data

### 11.1 Business & operations
- **Dealer**, **Distributor**, **Outlet**, **Showroom**, **Key Account (KAM)** — distribution/sales entities.
- **OEM** — original equipment manufacturer; **Greenfield** — new facility/expansion; **Utilisation** — capacity utilisation (≥95% / ramp targets); **SKU** — stock keeping unit; **BOM** — bill of materials; **MRP** — material requirement planning; **MPS** — master production schedule; **S&OP** — sales & operations planning; **Route-to-Market (RTM)** — go-to-market/distribution model; **B2B/B2C** — business-to-business/consumer; **G2G** — government-to-government; **Turnaround** — recovery/restructuring strategy theme.
- **SBU-specific vocabulary** (keep in SBU glossaries): LC, UPAS LC, BSA, CHA (Custom House Agent), GSA, DGDA, PPA, COD, MoU, MC/PCR/TBR, BOPP, WPP, FCW, C&I, IPP, G2G.

### 11.2 Technology, digital & data
- **ERP** — Enterprise Resource Planning (iBOS / iBOSDDD ERP).
- **HRMS** — Human Resource Management System (PeopleDesk HRMS).
- **DWH** — Data Warehouse.
- **Master Data** — core reference data; **System of Record** — authoritative source; **Data Accuracy** — ≥98% target.
- **SaaS** — Software as a Service; **AMC** — Annual Maintenance Contract.
- **iBOS** — Akij iBOS ERP platform; PeopleDeskARL — HCM SaaS.
- **Other extracted acronyms** — see `data/drive_registry.csv` (`category = Acronym`).

---

## 12. Governance & Document/Information Governance (PRC standards)

Source: PRC folder — Governance & Control Instrument Standard (GCIS), Information Governance Standard (IGS), Terms of Reference of the Review Committee.

### 12.1 GCI framework
- **Governance & Control Instrument (GCI)** — any document governing authority, conduct, decisions, processes, controls, accountability, risk, compliance or operations.
- **GCIS (Governance & Control Instrument Standard)** — principle-based parent standard defining how every GCI is created, classified, approved, controlled, reviewed and retired.
- **Four organising concepts (never interchangeable):**
  1. **Category** — information family; GCIs are Category 1 (C1).
  2. **Level** — authority tier L0–L8 (e.g. Policy L3; charter L2; Standard/Manual L4; SOP L5; WI L6); lower-level never overrides higher.
  3. **Type** — instrument kind: Charter (CHA), Terms of Reference (TOR), Delegation of Authority (DOA), Policy (POL), Framework (FWK), Manual (MAN), Standard (STD), Guideline (GDL), Methodology (MTH), Standard Operating Procedure (SOP), Work Instruction (WI), Form (FRM), Template (TMP), Checklist (CHK), Training Material (TRN).
  4. **Classification** — security sensitivity: PUB, INT, CON, RES, CRIT (ISO/IEC 27001-aligned).
- **Roles in authorship/review/approval:** Drafted/Recommended by management; Reviewed by Governance Committee only (never a management position); Approved by competent authority (Board, Group CEO, Function Head per fixed route). Validity = committee clearance + competent-authority approval.
- **Other GCI rules:** one Document Owner and one Accountable Executive per GCI; Supersession (old version obsolete immediately on approval); no Shadow Authority; controls system-enabled where feasible.
- **Review Committee (PRC)** — reviews GCIs; never approves.
- **Governance Committee** — institutional owner; reviews/clears instruments.

### 12.2 Information governance framework
- **Information Governance Standard (IGS)** — principles by which every information object is governed across lifecycle (creation → disposal/preservation).
- **Information Object** — anything ARL creates, receives, owns, uses, stores, transmits, processes, approves, relies upon, publishes, archives or destroys in connection with business — any form, format, source, location or technology.
- **Classification** — mandatory based on what object is/does (not title/file name/creator); one primary category + secondary tags; hybrid objects.
- **12 Categories:**
  1. Governance & Control Instruments
  2. External Authority, Legal, Contractual & Compliance
  3. Communication & Direction
  4. Records, Evidence, Reports & Knowledge
  5. Data & Datasets
  6. Systems, Software, Platforms & Technology
  7. Access, Identity, Credentials & Secrets
  8. Digital Assets, Media, Content & IP
  9. Physical Originals & Tangible Assets
  10. Operational, Machine, IoT & Sensor Outputs
  11. Human-Generated Working Materials
  12. Unclassified, Hybrid, Emerging & AI-Generated
- **Lifecycle:** eight mandatory lifecycle stages (classification; capture; use; retention; disposal/preservation etc.) — detailed in IGS subordinate.
- **Stewardship tiers:** Tier 1 Owner (accountable for category and objects; approves instruments, accepts risk, authorises exceptions, reports to Committee) → Tier 2 Steward (day-to-day governance/quality; maintains registers, enforces classification, resolves routine disputes) → Tier 3 Custodian (technical guardian of systems/locations/controls).
- **Provenance** — source, creation context, transformation history, custody chain; **Lineage** — forward/backward traceability; **Legal Hold** — override of retention/disposal.
- **Precedence** — conflict ladder; unresolved → Governance Committee.
- **Non-compliance examples:** failure to classify, misclassification, governance evasion, unauthorised disposal, legal-hold breach, provenance falsification, stewardship failure.

---

## 13. Process catalogue (39 Process-SOP drafts + register variants)

Source: `[DRAFT]_Process-SOP` folder and Role & Process register. 48 unique process names; 43 new versus the two workbooks.

**Existing in two workbooks:** Hire-to-Retire, Order-to-Cash, Plan-to-Produce, Procure-to-Pay, Record-to-Report.

**New (examples):** Access-to-Audit, Admin Service Management, Asset-to-Reliability, Audit-to-Optimize, Breakdown-to-Recovery, Brief-to-Campaign, Cost-to-Insight, Count-to-Provision, Customer-to-Credit, Dispatch-to-Delivery, Energy-to-Efficiency, Engage-to-Reputation, Factory-to-Financial Value, Forecast-to-Deliver, Forecast-to-Fund, Incident-to-Prevention, Indent-to-Import, Insight-to-Strategy, Insights-to-Action, Issue-to-Resolution, Lead-to-Order, Loss-to-Elimination / Idea-to-Improvement, Material-to-Output, Overdue-to-Recovery, Pay & Protect, Plan-to-Configure, Plan-to-Control, Plan-to-Deploy, Plan-to-Perform, Plan-to-Replenish, Quality-to-Release, Receipt-to-Issue, Request-to-Resolve, Request-to-Service, Scheme-to-Settlement, Source-to-Contract, Source-to-Settle, Source-to-Hire, Source-to-Retire, Transact-to-File.

Full list in `data/drive_registry.csv` (category=Process).

---

## 14. Roles and organisational entities

- **Roles:** 180 clean role titles from `Role & Process` / `ARL Roles_Updated` registers (COE-HR, COE-L&D, COE-OD, COE-PMS, COE-Reward, COE-TA, HRBP, Cluster HR Lead, HRSS, HRSS-COE, HRSS-HRBP, Finance Controller, Finance Manager, Head of Tax, Head of Procurement, Head of Revenue, Plant Head, Category Sales Head, Territory Sales Manager, Data Engineer, BI Lead, CISO, CHRO, Technical Architect, etc.).
- **Departments / functions:** 26 (People & Culture, Administration, Finance, Accounts, Human Capital, Information Technology, Internal Audit, Inventory, Logistics, Logistic & Distribution, Maintenance, Marketing, Operation, Operational Excellence, Procurement, Production, Quality, R&D, Research & Insights, Sales, Supply Chain, Sustainability, Tax & VAT, Vat & Tax, Treasury, Admin & Legal).
- **SBU / legal entities:** 87 names in `data/sbu_entities.csv`; SBU list has 81 numbered rows despite header saying 61, plus 6 unmatched operational entities.

---

## 15. Document types / library structure (Drive corpus)

- **Top-level areas:** PRC (3), SBU (907), New For Function (326), Role and Process (4), Function (337), [DRAFT]_Process-SOP (132).
- **File types:** Policy 643, SOP 586, Other/Register/Handbook/misc 286, Procedure 117, Work Standard/WI 39, ToR 18, Manual 15, Guideline 5.
- **Unique documents:** 1,329 (380 duplicates removed). 32 SBU folders, 29 function folders, 28 New-For-Function folders.
- **PRC standards:** GCIS, IGS, Review Committee ToR — see §12.
- **Process-SOP pack:** 39 process SOPs + Global SOP Writing Standard + SOP template + Process Context Pack + PRC review files.

For provenance and full file index, see `sources.md` and `data/drive_file_index.csv`.
