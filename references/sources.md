# Sources, Provenance, Method and Counts

## 1. Source inventory

### 1.1 HR Terminology Standardization Master
- Drive ID: `1u9sVvdZDfG16HzAOkVbJ7sre7-lK5fCd` (tab gid `1912197545`)
- Link: https://docs.google.com/spreadsheets/d/1u9sVvdZDfG16HzAOkVbJ7sre7-lK5fCd/edit?gid=1912197545#gid=1912197545
- Type: Office .xlsx (8 sheets)
- Sheet map:
  1. `01 HR Terminology Inventory` — 98 rows / 97 unique terms, 10 HR domains, variants/synonyms/source/scope/notes. → `data/hr_inventory.csv`
  2. `02 Terminology Classification` — 120 rows / 116 unique; all labelled "Standard glossary term", all Draft. → `data/hr_classification.csv`
  3. `03 Duplicate & Gap Analysis` — 29 findings (14 Overlap, 5 Synonyms, 5 Conflict, 4 Gap, 1 Inconsistent; 13 High, 13 Medium, 3 Low). → `data/hr_duplicates_gaps.csv`
  4. `04 Standard HR Glossary` — 120 rows / 116 unique; all definitions/scope/source; identical term set to sheet 02. → `data/hr_glossary.csv`
  5. `05 Old vs New Mapping` — 40 mappings (24 Rename, 7 Merge, 5 Map, 2 Keep, 1 Retire, 1 Split). → `data/hr_old_new_mapping.csv`
  6. `06 Stakeholder Validation` — 15 items, all Awaiting review. → `data/hr_stakeholder_validation.csv`
  7. `07 Approval & Governance` — 11 items (8 Proposed, 2 Pending, 1 Draft; revision history dated 2026-12-17). → `data/hr_governance.csv`
  8. `08 Implementation Tracker` — 20 actions, all Not started, due date TBD. → `data/hr_implementation_tracker.csv`

**HR glossary duplicate canonical labels (known issue):** Capability, Process, Pay Band / Salary Range, Skill each appear in two domains with different definitions. See conflict C-33.

### 1.2 Akij Terminology Assessment — Duplication & Gap
- Drive ID: `1lchYE8UVgJLDEMRxdjpe7azGjHPpEJ6v` (tab gid `277440028`)
- Link: https://docs.google.com/spreadsheets/d/1lchYE8UVgJLDEMRxdjpe7azGjHPpEJ6v/edit?gid=277440028#gid=277440028
- Type: Office .xlsx (7 sheets)
- Sheet map:
  1. `01 Document Inventory` — 27 documents; 12 Reviewed, 2 sample, 3 partial, 10 Not reviewed (incl. Drive policy/SOP library coverage gap). → `data/akij_document_inventory.csv`
  2. `02 Terminology Inventory` — 165 records / 161 unique labels, 10 domains; only 44 defined (26.7%), 121 undefined. → `data/akij_terms.csv`
  3. `03 Duplication Analysis` — 34 findings D-01…D-34 (16 Overlapping, 10 Potential Duplicate, 6 Definition Conflict, 1 Exact Duplicate, 1 Terminology Inconsistency). → `data/akij_duplication.csv`
  4. `04 Gap Analysis` — 24 findings G-01…G-24 (6 Undefined, 5 Missing, 4 Definition Conflict, 4 Terminology Inconsistency, 4 Overlapping, 1 Business-Specific). → `data/akij_gaps.csv`
  5. `05 Entity-wise Comparison` — 14 cross-entity inconsistencies. → `data/akij_entity_comparison.csv`
  6. `06 Summary Dashboard` — 24 metrics; contains contradictions (Undefined 0 vs 6; Missing 0 vs 5; Business-specific 0 vs 1; "domain-wise findings" = term counts). → `data/akij_dashboard.csv`
  7. `07 Prioritization` — 23 priorities (4 Critical, 7 High, 9 Medium, 3 Low); 4 mis-referenced IDs. → `data/akij_priorities.csv`

### 1.3 ARL Drive policy/SOP library
- Folder ID: `1FzWx1tS8yyP7rIsShw1OYREU3dDOAzoR`
- Link: https://drive.google.com/drive/folders/1FzWx1tS8yyP7rIsShw1OYREU3dDOAzoR
- Contents: 6 top-level areas — PRC (3), SBU (907), New For Function (326), Role and Process (4), Function (337), [DRAFT]_Process-SOP (132). 229 folders total (incl. sub-folders).
- Files: 1,709 markdown files, 25.8 MB; 1,329 unique documents after removing 380 exact duplicate copies; 1,336 unique titles.
- By filename: Policy 643, SOP 586, Other/Register/Handbook/misc 286, Procedure 117, Work Standard/WI 39, ToR 18, Manual 15, Guideline 5.
- SBU folders: 32 SBUs represented via 164 folders.
- Function folders: 29; New For Function folders: 28.
- Full file index: `data/drive_file_index.csv` (1,709 paths).

## 2. Drive-folder extraction results

- **Unique ontology/terminology items extracted: 1,124**
- **Already covered in the two workbooks: 60** (33 canonical + 27 alias/legacy/synonym)
- **New to add: 1,064** (916 core + 148 supplementary review-needed)
- **Separate review queue:** 802 lower-frequency emphasised candidates (appearing in 2 documents only) — **not** included in 1,124.

| Category | Extracted | Already covered | New |
|---|---:|---:|---:|
| Defined term | 409 | 28 | 381 |
| Acronym | 168 | 5 | 163 |
| Governance & document ontology | 42 | 0 | 42 |
| Supplementary concept (bold, ≥3 docs) | 164 | 16 | 148 |
| Role | 180 | 4 | 176 |
| Process | 48 | 5 | 43 |
| Department / Function | 26 | 1 | 25 |
| SBU / Legal entity | 87 | 1 | 86 |
| **Total** | **1,124** | **60** | **1,064** |

Notes:
- 132 additional acronyms are embedded inside defined terms (e.g. "Work Instruction (WI)") and are counted under Defined term.
- SBU list has 81 numbered rows though its header says "Total SBUs Identified: 61", plus 6 unmatched operational SBUs = 87 entity names.
- The 39 Process-SOP drafts produce 48 process names including register variants; only 5 existed in the two workbooks.

## 3. Extraction method

1. Recursively listed all 229 folders and downloaded all 1,709 markdown files via Drive API.
2. Deduplicated cleaned text (1,329 unique documents; 380 exact duplicate copies set aside for frequency analysis).
3. Extracted:
   - explicit definitions/glossary/abbreviation sections (409 terms after cleanup);
   - acronym expansions from parenthetical patterns and definition entries (168 standalone new/mapped acronym entries);
   - bold/emphasised concept terms repeated in ≥3 unique documents after noise filtering (164 supplementary);
   - roles from Role & Process / ARL Roles_Updated registers (234 raw → 180 clean role titles);
   - process names from 39 Process-SOP drafts + process register (48 unique);
   - departments/functions from Role & Process register (26 unique);
   - SBU / legal entities from SBU_List_Akij_Resource.xlsx (87 names);
   - governance & information-governance terms from the PRC GCIS / IGS / Review Committee ToR standards (42 added).
4. Normalised terms and matched against all 400 existing vocabulary entries (195 canonical + synonyms/legacy/duplication terms) using exact, acronym, compound-label and alias matching; documented canonical vs alias/legacy matches.
5. Constructed the conflict register (45 items) from the HR findings, Akij D/G findings, entity comparison and corpus inconsistencies.

## 4. Known caveats

- HR glossary, classification, governance and implementation are all **Draft / Awaiting review / Proposed / Not started** — not approved.
- Akij inventory has definitions for only 44 of 165 records; absence of a definition in the workbook is not proof a definition does not exist in documents.
- Acronym expansions and supplementary concepts are auto-extracted and should be validated before formal adoption.
- Drive corpus has many duplicate copies (380) and inconsistent naming (Policy/SOP vs Procedure vs Guideline; file names vs content).
- SBU list itself is internally inconsistent (61 header vs 81 rows vs 6 unmatched).
- Cluster taxonomy, org hierarchy order, SBU count, Grade sub-variants, DEC/EEC/SAA/SEA and several PM terms remain unresolved — see `conflicts.md`.

## 5. Related deliverables (outside skill)

- `data/hr_*.csv`, `data/akij_*.csv` — full workbook extracts.
- `data/drive_registry.csv` — all 1,124 terms extracted from the Drive corpus.
- `data/conflicts.csv` — 45-item conflict register.
- Google Sheet (interactive register): https://docs.google.com/spreadsheets/d/1zTUYP8ZvwPAK00828csAVCoCWDgy7rPFuVfaZUynVck/edit
