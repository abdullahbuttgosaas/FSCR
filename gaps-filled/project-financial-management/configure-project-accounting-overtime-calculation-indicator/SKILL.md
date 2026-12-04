---
skill_id: "gosaas.gap-fills.project-financial-management.configure-project-accounting-overtime-calculation-indicator"
name: "Configure Project Accounting Business Function: Overtime Calculation Indicator (GoSaaS gap fill)"
description: "Route notes for Configure Project Accounting Business Function: Overtime Calculation Indicator through FSCR's setup-task CSV export and import. NOT TESTED TO SUCCESS: the load was refused (see Rules and limits). Added by GoSaaS, not part of official FSCR."
origin: "GoSaaS gap fill, Project Financial Management batch 23, 2026-12-05. Status failed with a proven cause. NOT official FSCR."
task_code: "PJF_ENABLE_OVERTIME_CALCULATION_ON_BU_IMPLEMENTATION_OPT"
task_name: "Configure Project Accounting Business Function: Overtime Calculation Indicator"
offering: "Project Financial Management"
dataloader_import_mode: "FSM"
owner_team: "GoSaaS"
version: "0.1.0"
depends_on:
  - "core.auth.fusion-oauth-authentication"
  - "shared.setup-export.task-level-export"
  - "shared.setup-import.task-level-import"
side_effects:
  - "Read-only exports. The import is refused today; if it works after the next step it creates one new row for an own test business unit."
---

# Configure Project Accounting Business Function: Overtime Calculation Indicator (GoSaaS gap fill)

> **Added by GoSaaS, not part of official FSCR.** Status **failed** (proven cause below). Labels: **VERIFIED** = seen live (2026-12-05) · **GUESS** = judgment, not tested.

## What it is and when to use
The task has an FSM CSV route (package: the same package as the Borrowed and Lent Options task: PJF_INSTALLATION.csv and PJF_BU_PU_RELATIONSHIP.csv; VERIFIED by read-only export). It sets project accounting options per business unit (or project numbering per unit). Use this skill only after the blocker below is removed.

## Placeholders
```text
FSCR = the FSCR root folder. Read only.
GAPS = the gaps-filled folder that holds project-financial-management\scripts\
RUN  = a NEW empty work folder OUTSIDE FSCR and outside any git repo; no folder in its path named exactly "project"
BU   = an own test business unit: name = a test prefix + short name (e.g. GAPFILL_<INITIALS>_X1) that is a real business unit (test-business-unit skill in common-features)
```

## Sign-in
Run FSCR scripts with their full path and `python -B`. On HTTP 401/403 or a hang, sign in with `core/auth/fusion-oauth-authentication` (a person signs in in the browser; an hour). Never print tokens, the server address or user names.

## Prerequisites (numbered)
1. A business unit of your own (common-features `test-business-unit`, VERIFIED to exist for our units BU1 and BU3).
2. **Blocker, not yet solved:** the unit must carry a legal entity and the Project Accounting business function in a way Oracle accepts for this task. GUESS: assign both on the Manage Business Units page (a screen step, which is why this is not automated).

## Step 1. Read-only export
Export the task with FSCR `shared/setup-export/task-level-export` (`--task-code PJF_ENABLE_OVERTIME_CALCULATION_ON_BU_IMPLEMENTATION_OPT --data`), unzip, and count rows. VERIFIED: the package is the same package as the Borrowed and Lent Options task: PJF_INSTALLATION.csv and PJF_BU_PU_RELATIONSHIP.csv.

## Step 2. Build the row (new record only)
Use `scripts/build_csv_package.py` with `--key PJF_INSTALLATION.csv=Name` and one `--row` for BU copied from a seeded row of the export (all columns of the export header; audit columns empty), plus `--copy-row` for any parent file unchanged. Never reuse a seeded row's key (it would update it).

## Step 3. Import
`shared/setup-import/task-level-import` with the same task code, then read the log only with `scripts/read_import_log.py`.

## Step 4. Read back
A second export compared with the first by `scripts/compare_exports.py --key PJF_INSTALLATION.csv=Name`: only your row added.

## Rules and limits
- **Why this skill is not tested (VERIFIED):** Oracle refuses the new business unit row with: "You must assign a valid legal entity to the business unit before you can configure this project accounting business function." It did so for our own test units GAPFILL_AB_B15_BU1 (no legal entity) and GAPFILL_AB_B15_BU3 (legal entity associated by the Associated Business Entities task). Nothing was created.
- Tries: 1 try (BU3, ProcessId 100004743578268), refused with the same text as the sibling task; the first export of this task made no ZIP and was repeated.
- Next step (GUESS, not tested): on the Manage Business Units page give the own test unit a default legal entity and the Project Accounting business function (Assign Business Functions), then send the same row again. If that works, the tested route is: new PJF_INSTALLATION row copied from a seeded row with Name = the own unit; the three PJF_INSTALLATION tasks share this package.
- Do not retry with the same unit before the blocker is removed; every refused row creates nothing.

## Worked example
None (no successful load). The refused tries are in the CHANGELOG.
