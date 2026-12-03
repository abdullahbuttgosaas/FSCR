# Cost Management, batch 04 result (AB, sitting 2)

Prefix `GAPFILL_AB_CM4_`. Five tasks that need a prerequisite I could make myself with prefix names: an own cost organization (on the own test legal entity from Cash Management), own project types, own project-tracked inventory organizations, own test users. One task has no safe way (written, unsafe).

## Time log (2026-12-03, PC)

| Step | Start | Finish | Minutes |
|---|---|---|---|
| Exports (made with batch 03, 04:31 to 04:34); project types and inventory organization exports | 04:42 | 04:44 | 1 working + 1 waiting |
| Own tests: project type + exclusion, cost organization, test user + role | 04:43 | 04:47 | 4 working + 2 waiting |
| (stopped by the usage limit 04:47 to 06:30; sign-in again 06:30 to 06:35, not counted) | | | |
| Skills: cost organizations, exclusions, default expenditure types (written) | 06:32 | 06:34 | 6 working |
| Data access grant (REST), project attribute defaults (2 tries), helper `project_plant_row.py` + live check | 06:35 | 06:41 | 6 working + 3 waiting |
| Fresh tests F (4), fixes and R / R2 re-tests | 06:36 | 06:53 | 10 working + 10 waiting |
| Cards, evidence, tracker, reports | 06:41 | 06:58 | 6 working |

## Table

| Task | Status | Route | Working min | Waiting min | Test records / ProcessIds |
|---|---|---|---:|---:|---|
| ORA_RCS_MANAGE_PROJECT_TYPE_COST_EXCLUSIONS | tested | FSM CSV (+ own project type by CSV) | 9 | 5 | PT1 (type 100004743560358, row 100004744527009); F PT2F (100004743560430 / 100004744526571) PASS; R PT3R v1.0.1 (100004743560489 / 100004744525600) PASS, broken command found; R2 PT4R v1.0.2 (100004744527347 / 100004744526625) PASS |
| CST_MANAGE_COST_ORGANIZATIONS | tested | FSM CSV + REST | 8 | 4 | CO1 (100004744527018); F CO2F FAIL as written (19-character code refused 100004744525432, 100004743560456; tester passed with 18 characters, C2F 100004744526580); R C3R v1.0.1 (100004743560499) PASS |
| ORA_CST_MANAGE_COST_ORG_DATA_ACCESS | tested | REST dataSecurities | 6 | 2 | user U1 + Cost Accountant, grant on own CO1 (HTTP 201); F user U2F, grant on CO1 (HTTP 201) PASS |
| ORA_RCS_MANAGE_PROJECT_ATTRIBUTE_DEFAULTS | tested | FSM CSV (+ own organization by CSV) | 10 | 5 | try 1 refused (100004744527038); row on own plant MF_O3F (100004744526554); helper check CM4_O1 (100004743560476 / 100004744525524); F O2F (100004744525588 / 100004743560516) PASS; R O3R v1.0.1 (100004744527397 / 100004743560563) PASS |
| ORA_RCS_MANAGE_DEFAULT_EXPENDITURE_TYPES | written (unsafe) | FSM CSV (export only) | 4 | 1 | none (no load) |
| Total | 4 tested, 1 written | | 37 | 17 | |

Minutes are batch shares; sign-in and the usage-limit stop are not counted. All names start with `GAPFILL_AB_`.

## Problems and findings
- **Cost organization code: 18 characters at most.** A 19-character `OrgInformation2` is refused with a misleading `FND_CMN_REQ_ATTRIB_API_SERV` "You must provide a value for the Cost Organization Code attribute" (nothing created). The first skill guessed 30; the fresh test proved 18; fixed in v1.0.1, R PASS. `OrganizationCode` (the import key) may be the prefix name; the exported keys of other cost organizations are long generated values.
- **Project attribute defaults need a project-tracked organization** (`ProjectReferenceEnabled` 1). Otherwise `FND_CMN_INVALID_ATTRB_API_SERV` "The value of the attribute Organization isn't valid". New helper `scripts/project_plant_row.py` copies a project-tracked self-master organization row (`--prefix` prefers an own one); REST `inventoryOrganizations` does not show the flag.
- **Cost organization data access** is REST `dataSecurities` with context `Cost organization`, role Cost Accountant (same pattern as Manufacturing plant data access). A cost organization made by CSV appears in the context value list at once by name. The account now has an own cost organization (`GAPFILL_AB_CM4_CO1`) that own test users are granted; the next cost organization tasks can use it.
- **Default expenditure types: written (unsafe).** The task holds only the 4 seeded SCM transaction type rows (all empty). A test would set a shared default for every project-tracked transaction of that type, and a CSV import is not known to clear a value back to empty, so it cannot be put back. Safe on an environment we own, or once an empty-value import is proved to clear the value.
- **Wording defects found by testers, all fixed and re-tested in this sitting:** cost organizations (code limit), exclusions (missing prerequisite commands, then literal `\n` in two commands from my generator), project attribute defaults (undefined `<NAME>`, template choice). No retest pending.
- **Helper quirk:** `inspect_export.py --grep` prints at most 3 matching rows per file; use `--rows N` to see all (two checks of mine looked short because of this).
- **Sign-in expired** during the usage-limit stop; a stuck read held port 8765 until its listener timed out (30 s), then the sign-in was repeated.

## What is left
Nothing in this batch. 10 tasks of the module are left for later sittings (see `MODULE_RESULT.md`).
