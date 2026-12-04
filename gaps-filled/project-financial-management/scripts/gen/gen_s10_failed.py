"""GoSaaS helper, offline (sitting 10). Writes SKILL.md + STATUS.md + CHANGELOG.md for the 4 tasks that failed (proven cause)."""
import os

INST_CAUSE = ("Oracle refuses the new business unit row with: \"You must assign a valid legal entity to the business unit before you can "
              "configure this project accounting business function.\" It did so for our own test units GAPFILL_AB_B15_BU1 (no legal entity) and "
              "GAPFILL_AB_B15_BU3 (legal entity associated by the Associated Business Entities task). Nothing was created.")
INST_NEXT = ("Next step (GUESS, not tested): on the Manage Business Units page give the own test unit a default legal entity and the Project Accounting "
             "business function (Assign Business Functions), then send the same row again. If that works, the tested route is: new "
             "PJF_INSTALLATION row copied from a seeded row with Name = the own unit; the three PJF_INSTALLATION tasks share this package.")

T = [
    dict(folder='configure-project-accounting-borrowed-lent-options', code='PJF_UPDATE_PROJECT_BU_CROSS_CHARGE_IMPLEMENTATION_OPT',
         name='Configure Project Accounting Business Function: Borrowed and Lent Options', file='PJF_INSTALLATION.csv', key='Name',
         tries='2 tries (BU1 ProcessId 100004744550150, BU3 100004744550165), both refused with the same text', cause=INST_CAUSE, nxt=INST_NEXT,
         pkg='PJF_INSTALLATION.csv (one row per business unit, 24 columns, 5 seeded rows) and PJF_BU_PU_RELATIONSHIP.csv (unit to project unit; 1 seeded row)'),
    dict(folder='configure-project-accounting-overtime-calculation-indicator', code='PJF_ENABLE_OVERTIME_CALCULATION_ON_BU_IMPLEMENTATION_OPT',
         name='Configure Project Accounting Business Function: Overtime Calculation Indicator', file='PJF_INSTALLATION.csv', key='Name',
         tries='1 try (BU3, ProcessId 100004743578268), refused with the same text as the sibling task; the first export of this task made no ZIP and was repeated', cause=INST_CAUSE, nxt=INST_NEXT,
         pkg='the same package as the Borrowed and Lent Options task: PJF_INSTALLATION.csv and PJF_BU_PU_RELATIONSHIP.csv'),
    dict(folder='configure-project-accounting-retirement-processing-indicator', code='PJF_ENABLE_RETIREMENT_PROCESSING_BU_IMPLEMENTATION_OPT',
         name='Configure Project Accounting Business Function: Retirement Processing Indicator', file='PJF_INSTALLATION.csv', key='Name',
         tries='1 try (BU3, ProcessId 100004743578253), refused with the same text as the sibling task', cause=INST_CAUSE, nxt=INST_NEXT,
         pkg='the same package as the Borrowed and Lent Options task: PJF_INSTALLATION.csv and PJF_BU_PU_RELATIONSHIP.csv'),
    dict(folder='configure-project-numbering', code='ORA_PJF_CONFIGURE_PROJECT_NUMBERING', name='Configure Project Numbering',
         file='ORA_PJF_PROJECT_AUTO_NUMBERING_DETAIL.csv', key='DeterminantName',
         tries='6 tries on own unit GAPFILL_AB_B15_BU1 (ProcessIds 100004744550103, 100004743577205, 100004744547508, 100004743579134, 100004743577216, 100004744550130); the parent row ORA_PJF_PROJECT_AUTO_NUMBERING.csv (TableName PA_PROJECTS) was copied unchanged each time',
         cause=("With NumberType NUMERIC, N, Numeric or NUM Oracle says \"The value of the attribute Type isn't valid\" (the coded values are not the meanings). "
                "With MethodCode A and NumberType N the type error is gone and Oracle names two required attributes: SourceCode and DeterminantValueId (JBO-27014), "
                "i.e. it cannot resolve the unit name to a project business unit. Nothing was created. The unit has no project accounting business function (the three "
                "Configure Project Accounting tasks show Oracle refuses that function for our own units until a legal entity is assigned)."),
         nxt=("Next step: first give the own test unit the Project Accounting function (see the Borrowed and Lent Options task), then retry with MethodCode A, NumberType N "
              "and DeterminantName = the unit; read the SourceCode value from a row the screen makes (export after one row is made on the Configure Project Numbering page)."),
         pkg='ORA_PJF_PROJECT_AUTO_NUMBERING.csv (parent, 1 row: TableName PA_PROJECTS) and ORA_PJF_PROJECT_AUTO_NUMBERING_DETAIL.csv (header only: no detail row exists)'),
]

for d in T:
    f = d['folder']
    os.makedirs(f, exist_ok=True)
    skill = f'''---
skill_id: "gosaas.gap-fills.project-financial-management.{f}"
name: "{d['name']} (GoSaaS gap fill)"
description: "Route notes for {d['name']} through FSCR's setup-task CSV export and import. NOT TESTED TO SUCCESS: the load was refused (see Rules and limits). Added by GoSaaS, not part of official FSCR."
origin: "GoSaaS gap fill, Project Financial Management batch 23, 2026-12-05. Status failed with a proven cause. NOT official FSCR."
task_code: "{d['code']}"
task_name: "{d['name']}"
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

# {d['name']} (GoSaaS gap fill)

> **Added by GoSaaS, not part of official FSCR.** Status **failed** (proven cause below). Labels: **VERIFIED** = seen live (2026-12-05) · **GUESS** = judgment, not tested.

## What it is and when to use
The task has an FSM CSV route (package: {d['pkg']}; VERIFIED by read-only export). It sets project accounting options per business unit (or project numbering per unit). Use this skill only after the blocker below is removed.

## Placeholders
```text
FSCR = the FSCR root folder. Read only.
GAPS = the gaps-filled folder that holds project-financial-management\\scripts\\
RUN  = a NEW empty work folder OUTSIDE FSCR and outside any git repo; no folder in its path named exactly "project"
BU   = an own test business unit: name = a test prefix + short name (e.g. GAPFILL_<INITIALS>_X1) that is a real business unit (test-business-unit skill in common-features)
```

## Sign-in
Run FSCR scripts with their full path and `python -B`. On HTTP 401/403 or a hang, sign in with `core/auth/fusion-oauth-authentication` (a person signs in in the browser; an hour). Never print tokens, the server address or user names.

## Prerequisites (numbered)
1. A business unit of your own (common-features `test-business-unit`, VERIFIED to exist for our units BU1 and BU3).
2. **Blocker, not yet solved:** the unit must carry a legal entity and the Project Accounting business function in a way Oracle accepts for this task. GUESS: assign both on the Manage Business Units page (a screen step, which is why this is not automated).

## Step 1. Read-only export
Export the task with FSCR `shared/setup-export/task-level-export` (`--task-code {d['code']} --data`), unzip, and count rows. VERIFIED: the package is {d['pkg']}.

## Step 2. Build the row (new record only)
Use `scripts/build_csv_package.py` with `--key {d['file']}={d['key']}` and one `--row` for BU copied from a seeded row of the export (all columns of the export header; audit columns empty), plus `--copy-row` for any parent file unchanged. Never reuse a seeded row's key (it would update it).

## Step 3. Import
`shared/setup-import/task-level-import` with the same task code, then read the log only with `scripts/read_import_log.py`.

## Step 4. Read back
A second export compared with the first by `scripts/compare_exports.py --key {d['file']}={d['key']}`: only your row added.

## Rules and limits
- **Why this skill is not tested (VERIFIED):** {d['cause']}
- Tries: {d['tries']}.
- {d['nxt']}
- Do not retry with the same unit before the blocker is removed; every refused row creates nothing.

## Worked example
None (no successful load). The refused tries are in the CHANGELOG.
'''
    open(f + '/SKILL.md', 'w', encoding='utf-8').write(skill)
    status = f'''task_code: {d['code']}
task_name: {d['name']}
module: Project Financial Management
status: failed
filled_by: AB
date: 2026-12-05
minutes_to_write: 5
minutes_to_test: 5
waiting_minutes: 8
fresh_claude_pass: not run (the own test failed; a fresh test needs a working load)
route: FSM CSV ({d['file']}); no REST resource tried
depends_on: an own test business unit with a legal entity and the Project Accounting business function (screen step, GUESS)
test_records: none created (refused): {d['tries']}
notes: Proven cause: {d['cause']} {d['nxt']}
'''
    open(f + '/STATUS.md', 'w', encoding='utf-8').write(status)
    open(f + '/CHANGELOG.md', 'w', encoding='utf-8').write(f"# Changelog\n\n- 2026-12-05 (AB, sitting 10, batch 23): v0.1.0 written. Own test failed: {d['tries']}. Cause: {d['cause']}\n  {d['nxt']}\n")
    print('wrote', f)
