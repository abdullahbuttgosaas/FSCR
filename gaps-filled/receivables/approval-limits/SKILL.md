---
skill_id: "gosaas.gap-fills.receivables.approval-limits"
name: "Manage Approval Limits: add an approval limit for a test user by FSM CSV (GoSaaS gap fill, FAILED: create path not proven)"
description: "Tries to add ONE Receivables approval limit (document type, currency, amount range) for one test user through the task's FSM CSV import. Status failed: 2 tries refused with a generic database error (JBO-26041), cause not shown in the log. Added by GoSaaS, not part of official FSCR."
origin: "GoSaaS gap fill, Receivables batch 12, 2026-12-07. Tried live on one test environment; nothing was created. NOT official FSCR."
layer: "pillar"
pillar: "ERP"
offering: "Financials (Receivables)"
task_code: "AR_MANAGE_APPROVAL_LIMITS"
task_name: "Manage Approval Limits"
dataloader_import_mode: "FSM"
type: "import"
owner_team: "GoSaaS"
version: "1.0.0"
status_note: "failed (2 tries, cause not shown; next step below)"
depends_on:
  - "core.auth.fusion-oauth-authentication"
  - "shared.setup-export.task-level-export"
  - "shared.setup-import.task-level-import"
side_effects:
  - "If it worked: one CSV import that lets one TEST user approve adjustments in a tiny amount range. Never for a real person. In the tries nothing was created (proved by export)."
---

# Manage Approval Limits (GoSaaS gap fill, FAILED)

> **Added by GoSaaS, not part of official FSCR.** Labels: **VERIFIED** = seen live (2026-12-07) · **GUESS** = not run live.
> **Status: failed.** Use this page for what is known and the next step.

## What it is
Approval limits say how large an adjustment, credit memo request or write-off a user may approve, per document type and currency. VERIFIED: one CSV `AR_APPROVAL_LIMIT.csv` (24 columns: `CurrencyCode, DocumentType, Username, AmountTo, AmountFrom, ReasonCode, PrimaryFlag`, attributes), 0 rows in the test environment.

## What was learned (VERIFIED)
1. Row sent (both tries): `Username` = an existing active test user of our own (checked by SCIM `/hcmRestApi/scim/Users`, filter on the user name, printing only that name and `active`), `DocumentType ADJ`, `CurrencyCode USD`, `AmountFrom 0`, `AmountTo 1`, `PrimaryFlag N`.
2. Result both times: `JBO-56012: SQLException ... original Jbo error code JBO-26041` on business object Receivables Approval Limits; the full process log adds no detail. Try 2 filled the audit columns (`build_fsm_package.py --fill-audit`, the usual fix for JBO-26041): same error.
3. Nothing was created: the export after both tries shows `no rows were added`.
4. The document type lookup is not visible by REST `standardLookups` (no lookup type matching `%APPROVAL%TYPE%` for Receivables).

## Likely causes (GUESS) and next step
- `ADJ` may not be the stored document type code, or the user may need a person record / a Receivables role before a limit can be saved (the user was made without one).
- Next step: create one approval limit on the page (Setup and Maintenance > Manage Approval Limits) for the same test user, export the task, and copy that row's `DocumentType`, `Username` form and other filled columns; then try once more with a new amount range. One try is left under the 3-try rule.

## Commands used (safe parts)
```bash
export PYTHONUTF8=1 MSYS_NO_PATHCONV=1
cd "<FSCR>"; python -B shared/setup-export/task-level-export/scripts/export_setup_task_csv.py --task-code AR_MANAGE_APPROVAL_LIMITS --data --token-cache auto --wait-seconds 400 --poll-interval 15 --no-open-browser --output-dir "<RUN>/exp1" > "<RUN>/exp1.out" 2>&1
```
Build with `<GAPS>/receivables/scripts/build_fsm_package.py --export exp1/*.zip --rows rows.json --prefix <PREFIX> --out "<RUN>/new.zip" [--fill-audit]`; import once with FSCR's `import_setup_task_csv.py --task-code AR_MANAGE_APPROVAL_LIMITS --task-name "Manage Approval Limits"`; read the log only with `<GAPS>/revenue-management/scripts/read_import_log.py`. Never put a real person's user name in the row.

## Tries (VERIFIED, 2026-12-07; ProcessIds only)
| Try | Change | Result |
|---|---|---|
| 1 | row as above | refused JBO-26041 (ProcessId 100004743592950) |
| 2 | same row, audit columns filled | refused JBO-26041 (ProcessId 100004743595487) |
| Proof | export after | `no rows were added` |
