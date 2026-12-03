---
task_code: CST_MANAGE_COST_ORGANIZATION_RELATIONSHIPS
---
# Manage Cost Organization Relationships (CST_MANAGE_COST_ORGANIZATION_RELATIONSHIPS): give a cost organization its books and inventory organizations by FSM CSV

Added by GoSaaS, not part of official FSCR. Gap fill, Cost Management module, 2026-12-03. Version 1.0.0. 
**Status: FAILED in test (3 tries, 2026-12-03); not a working recipe yet.** Export, row layout and the three refusals below are VERIFIED; the full working load is NOT.

## What it is and when to use
A cost organization becomes usable for costing only after this task: it gets one or more cost books (with calendar, currency, first period and period-close checks), its inventory organizations, and its reference set. Every other cost setup that names a cost organization and book (valuation units, cost profiles, default cost profiles) needs this first. Use it for a NEW cost organization of your own (skill `manage-cost-organizations`), never to change a real one: adding a book or an inventory organization to a real cost organization changes how its transactions are costed.

## Placeholders
| Placeholder | Meaning |
|---|---|
| `<FSCR>` | the FSCR copy whose `core/auth/fusionEnv.properties` is filled in; run FSCR commands from there |
| `<GF_SCRIPTS>` | the folder `gaps-filled/cost-management/scripts` (absolute path) |
| `<RUN>` | a new, empty run folder OUTSIDE any git repository (exports hold user names) |
| `<PREFIX>` | your test prefix, for example `GAPFILL_AB_` |
| `<CO>` | your own cost organization CODE (18 characters at most) and its start date `<CO_START>` (REST `costOrganizations`, field `EffectiveStartDate`) |
| `<BOOK>` | your own cost book code (skill `manage-cost-books`) |
| `<INV>` | your own inventory organization (see Prerequisites) |

Use absolute paths. On Windows set `PYTHONUTF8=1` first and write `python` for `python3`; in Git Bash give paths as `E:/...`.

## Sign-in
FSCR's own sign-in (a person signs in in the browser; never type or print user names, passwords, tokens or server addresses):
```bash
cd "<FSCR>"
python3 core/auth/fusion-oauth-authentication/scripts/fusion_login.py --token-cache auto
```
A sign-in lasts about an hour; on HTTP 401/403 or a call that hangs, sign in again. Logs and export file names hold the environment and user names: quote only codes, counts and ProcessIds.

## Prerequisites
1. Own cost organization `<CO>`: `python3 "<GF_SCRIPTS>/rest_read.py" "<FSCR>" costOrganizations "q=CostOrganizationName LIKE '<PREFIX>%'" --fields CostOrganizationCode,CostOrganizationName,EffectiveStartDate`.
2. Own cost book `<BOOK>` (not attached anywhere yet).
3. Own inventory organization `<INV>` that is ACTIVE and belongs to a PROFIT CENTER business unit of the same legal entity as `<CO>` (VERIFIED refusal `CST-2385837`: "inventory organization can't be associated with the cost organization ... must ensure that the inventory organization is active and associated with a profit center business unit"). An own organization copied from a real one (`scripts/project_plant_row.py`) keeps the real business unit and is refused. How to make an own profit center business unit with the right functions is NOT known yet (GUESS: Manage Business Unit with the Materials Management and Cost Management functions, on the own legal entity).

## Step 1: Read-only export (before)
```bash
cd "<FSCR>"
python3 shared/setup-export/task-level-export/scripts/export_setup_task_csv.py \
  --task-code CST_MANAGE_COST_ORGANIZATION_RELATIONSHIPS --data --wait-seconds 600 --poll-interval 15 \
  --output-dir "<RUN>/export_before" --token-cache auto --no-open-browser > "<RUN>/export_before.out" 2>&1
python3 "<GF_SCRIPTS>/inspect_export.py" "<RUN>/export_before/"*.zip --rows 20
```
Package (VERIFIED): `ORA_CST_ACCT_COST_ORG.csv` (cost organization, set, master organization), `ORA_CST_COST_ORG_SET_ASSIGN.csv`, `CST_COST_ORG_BOOK.csv` (book, calendar `UserPeriodSetName`, currency, first period, flags), `ORA_CST_COST_ORG_INV.csv`, `ORA_CST_COST_ORG_PERIOD.csv` (9 period-close checks per book). Only cost organizations that already have a book are in it; a new one is not.

## Step 2: Rows (layout VERIFIED from the export; load NOT proved)
Copy one existing cost organization's rows (a book without ledger, like a row with empty `Name`) and change the keys to `<CO>`, `<BOOK>`, `<INV>`. Dates: `EffectiveStartDate` / `FromDate` must not be before `<CO_START>` (VERIFIED refusal `CST_ORG_FROM_DATE_E` "The from date must be between the cost organization's start and end dates" with `0001/01/01`). Period checks: the 9 `ValidationType` rows of an existing book with `ValidationActionCode` ERROR.

## Step 3: Import and read back
```bash
python3 "<GF_SCRIPTS>/build_fsm_package.py" --export "<RUN>/export_before/"*.zip --rows "<RUN>/rows.json" \
  --prefix <PREFIX> --out "<RUN>/load.zip"
cd "<FSCR>"
python3 shared/setup-import/task-level-import/scripts/import_setup_task_csv.py \
  --task-code CST_MANAGE_COST_ORGANIZATION_RELATIONSHIPS --zip-file "<RUN>/load.zip" --wait-seconds 900 --poll-interval 15 \
  --output-dir "<RUN>/import" --token-cache auto --no-open-browser > "<RUN>/import.out" 2>&1
grep -o "process: [0-9]*" "<RUN>/import.out" | head -1
python3 "<GF_SCRIPTS>/check_import_log.py" "<RUN>/import/"*process_log.txt
```
Then export again into `<RUN>/export_after` and run `python3 "<GF_SCRIPTS>/compare_fsm_exports.py" --before "<RUN>/export_before/"*.zip --after "<RUN>/export_after/"*.zip --prefix <PREFIX>`. Trust only the compare: an import can say `IMPORT RESULT: OK` and still add nothing (VERIFIED in this module).

## What happened in the test (2026-12-03)
| Try | ProcessId | Change | Result |
|---|---|---|---|
| 1 | 100004744527530 | own cost organization + own book + own project-tracked organization, dates 0001/01/01 | refused `CST_ORG_FROM_DATE_E`; nothing created (compare) |
| 2 | 100004743561172 | dates = cost organization start | refused `CST-2385837` (inventory organization not in a profit center business unit) |
| 3 | 100004744525859 | without the inventory organization row | `IMPORT RESULT: OK`, but the compare shows 0 rows added: a book is only taken together with an inventory organization (GUESS from this result) |

REST: `costOrganizationRelationships` answers a GET (HTTP 200, VERIFIED); a write by REST was not tried.

## Rules and limits
- New records only, with your prefix. Never edit, re-send or delete an existing record; never import the full export.
- A dropped connection after an import started: do NOT import again; export and compare first.
- At most 3 tries per task, each after reading the refusal; write down what you changed.
- Never add a book or inventory organization to a real cost organization.
