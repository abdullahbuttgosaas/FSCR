---
task_code: ORA_FOS_MANAGE_SYSTEM_OPTIONS
---
# Manage Supply Chain Financial Orchestration System Options (ORA_FOS_MANAGE_SYSTEM_OPTIONS): read and (owner only) change the global options

Added by GoSaaS, not part of official FSCR. Gap fill, Cost Management module, 2026-12-03. Version 1.0.0. 
**Status: written, NOT load-tested (unsafe to test on a shared environment).** Read steps are VERIFIED; the load step is GUESS.

## What it is and when to use
One global row of options for supply chain financial orchestration: payload size, item and organization for transfer pricing, and flags such as multiple financial routes, trade tax, ignore bill-only, process unreferenced RMA, GPO service item description, intercompany AP accrual on credit memo. Every flow and every orchestration run uses it.

Why unsafe here: the task holds exactly ONE row (VERIFIED, `NativeSystemCode` `NATIVE`). No new row with your own name can be added; any load updates the existing shared row, which this work may not do ("never edit an existing record"). What would make it safe: an environment you own, or the owner's written approval for a test-and-restore (load a changed value, prove it, load the old value back, prove it).

## Placeholders
| Placeholder | Meaning |
|---|---|
| `<FSCR>` | the FSCR copy whose `core/auth/fusionEnv.properties` is filled in; run FSCR commands from there |
| `<GF_SCRIPTS>` | the folder `gaps-filled/cost-management/scripts` (absolute path) |
| `<RUN>` | a new, empty run folder OUTSIDE any git repository (exports hold user names) |
| `<PREFIX>` | your test prefix, for example `GAPFILL_AB_` |

Use absolute paths. On Windows set `PYTHONUTF8=1` first and write `python` for `python3`; in Git Bash give paths as `E:/...`.

## Sign-in
FSCR's own sign-in (a person signs in in the browser; never type or print user names, passwords, tokens or server addresses):
```bash
cd "<FSCR>"
python3 core/auth/fusion-oauth-authentication/scripts/fusion_login.py --token-cache auto
```
A sign-in lasts about an hour; on HTTP 401/403 or a call that hangs, sign in again. Logs and export file names hold the environment and user names: quote only codes, counts and ProcessIds.

## Step 1: Read (VERIFIED)
```bash
cd "<FSCR>"
python3 shared/setup-export/task-level-export/scripts/export_setup_task_csv.py \
  --task-code ORA_FOS_MANAGE_SYSTEM_OPTIONS --data --wait-seconds 600 --poll-interval 15 \
  --output-dir "<RUN>/export_before" --token-cache auto --no-open-browser > "<RUN>/export_before.out" 2>&1
python3 "<GF_SCRIPTS>/inspect_export.py" "<RUN>/export_before/"*.zip --rows 20
```
Package: `ORA_FOS_SYSTEM_OPTION.csv` with 1 row (columns `NativeSystemCode, PayloadSize, ItemNumber, OrganizationCode, MultiFtrFlag, TraTaxFlag, IgnoreBillOnlyFlag, ProcessRmaAsUnrefFlag, DescGpoServiceItemFlag, InterApaccrAcctCmrFlag`).
REST read (VERIFIED, HTTP 200, 1 row): `python3 "<GF_SCRIPTS>/rest_read.py" "<FSCR>" financialOrchestrationSystemOptions limit=5 --fields NativeSystemCode,PayloadSize`.

## Step 2: Change (owner only; GUESS)
Write `<RUN>/rows.json` with the ONE row as exported (keep `NativeSystemCode` `NATIVE`) and only the option you must change, build with `build_fsm_package.py` (its `--prefix` check will stop: a system option has no name of yours; only the owner may decide to load it by hand), import with the task code above, then export again and compare: exactly one value changed. Save the old value first so it can be loaded back.

## Rules and limits
- Never change the options on a shared environment without the owner's written approval.
- Keep the before-export: it is the only record of the old values.
