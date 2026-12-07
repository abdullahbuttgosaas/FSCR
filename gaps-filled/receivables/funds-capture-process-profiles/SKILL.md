---
skill_id: "gosaas.gap-fills.receivables.funds-capture-process-profiles"
name: "Manage Funds Capture Process Profiles: add a user EFT profile by FSM CSV (GoSaaS gap fill, FAILED: create path not proven)"
description: "Tries to add ONE new user bank-account-transfer (EFT) funds capture process profile under a seeded system profile through the task's FSM CSV import. Status failed: 3 tries refused (payment system account, then transmission configuration). Added by GoSaaS, not part of official FSCR."
origin: "GoSaaS gap fill, Receivables batch 11, 2026-12-07. Tried live on one test environment; nothing was created. NOT official FSCR."
layer: "pillar"
pillar: "ERP"
offering: "Financials (Receivables / Payments)"
task_code: "IBY_MANAGE_FUNDS_CAPTURE_PROCESS_PROFILES"
task_name: "Manage Funds Capture Process Profiles"
dataloader_import_mode: "FSM"
type: "import"
owner_team: "GoSaaS"
version: "1.0.0"
status_note: "failed (3 tries, cause known, next step below)"
depends_on:
  - "core.auth.fusion-oauth-authentication"
  - "shared.setup-export.task-level-export"
  - "shared.setup-import.task-level-import"
  - "tasks IBY_MANAGE_PAYMENT_SYSTEMS and IBY_MANAGE_TRANSMISSION_CONFIGURATIONS (read only)"
side_effects:
  - "If it worked: one CSV import that adds one user EFT profile; the seeded system profile row goes in unchanged. In the 3 tries nothing was created (proved by export)."
---

# Manage Funds Capture Process Profiles (GoSaaS gap fill, FAILED)

> **Added by GoSaaS, not part of official FSCR.** Labels: **VERIFIED** = seen live (2026-12-07) · **GUESS** = not run live.
> **Status: failed.** Use this page for what is known and the next step; do not expect an import to pass.

## What it is
A funds capture process profile tells Oracle Payments how to send credit card, debit card or bank-account (EFT) settlements to a payment system: formats, transmission and grouping. Oracle ships system profiles; a **user** profile ties a system profile to one payment system account and its transmission configurations. The package (VERIFIED) has 12 CSVs: system profiles (`IBY_FC_PROCESS_PROFILE.csv` credit card 7 rows, `ORA_IBY_FC_SYS_EFT_PROFILE.csv` 17 rows, `ORA_IBY_FC_SYS_DEBIT_CARD_PROFILE.csv` 2 rows) and their user children (`ORA_IBY_FC_USER_EFT_PROFILE.csv`, `ORA_IBY_FC_CREDIT_CARD_PROFILE.csv`, `ORA_IBY_FC_USER_DEBIT_CARD_PROFILE.csv`, 0 rows each) plus translations. User EFT columns: `ORA_IBY_FC_SYS_EFT_PROFILE.SysEftProfileCode, UserEftProfileName, UserEftProfileCode, SysEftProfileCode, StartDate, EndDate, InactiveDate, TransmitConfigurationName, TransmitConfigurationName1, TransmitConfigurationName2, Key1, Suffix`.

## What was learned (VERIFIED)
1. `Key1` + `Suffix` name the **payment system account** (`Suffix` = payment system code, `Key1` = an account key of that payment system, as in `ORA_IBY_PAYMENT_SYSTEM_KEY.csv` of task `IBY_MANAGE_PAYMENT_SYSTEMS`). Without them: `JBO-27014: Attribute BepAccountId in UserEFTProfileEO is required`.
2. The user profile must use a system profile whose `Suffix` has an account. Seeded system profiles sit on Oracle's seeded payment systems, which had no accounts here; only one system EFT profile sat on a payment system with accounts.
3. With an account: `IBY_FCPP_TRANS_INCOMPLETE: You must provide a transmission configuration for all required transaction types`, reported on the (unchanged) system profile row. Setting `TransmitConfigurationName` to an active configuration of the payment system's outbound protocol and `TransmitConfigurationName1` to one of its inbound protocol gave the same message. Which transaction types are required, and which of the 3 columns maps to which type, is not known.
4. A refused import creates nothing: all 6 business objects show "Completed with errors", and the export after shows `no rows were added`.

## Next step (GUESS)
Make one user EFT profile on the page (Setup and Maintenance > Manage Funds Capture Process Profiles) on the same system profile, export the task, and copy the three `TransmitConfigurationName*` columns of that row: they show which configuration goes in which column. Then build a new row the same way (new code with your PREFIX, parent system profile row unchanged).

## Commands used (safe, read only)
```bash
export PYTHONUTF8=1 MSYS_NO_PATHCONV=1
cd "<FSCR>"; python -B shared/setup-export/task-level-export/scripts/export_setup_task_csv.py --task-code IBY_MANAGE_FUNDS_CAPTURE_PROCESS_PROFILES --data --token-cache auto --wait-seconds 400 --poll-interval 15 --no-open-browser --output-dir "<RUN>/exp1" > "<RUN>/exp1.out" 2>&1
```
Same command with `IBY_MANAGE_PAYMENT_SYSTEMS` and `IBY_MANAGE_TRANSMISSION_CONFIGURATIONS` for the accounts and configurations. Build with `<GAPS>/receivables/scripts/build_fsm_package.py` (parent row marked `"_parent_unchanged": true`, audit columns left out) and import once with FSCR's `import_setup_task_csv.py`; read the log only with `<GAPS>/revenue-management/scripts/read_import_log.py`. A dropped connection (`found 0 process logs`) is recovered with FSCR's `get_setup_task_csv_import_result.py --task-code ... --process-id ... --output <file>`; that file is plain text that holds the environment name and the submitting user: print only the result lines, never the header.

## Tries (VERIFIED, 2026-12-07; codes and ProcessIds only)
| Try | Row | Result |
|---|---|---|
| 1 | `GAPFILL_AB_AR11_FCP1` under `Global Settlements`, no account | refused `BepAccountId required` (ProcessId 100004744564280) |
| 2 | `GAPFILL_AB_AR11_FCP2` under the one system EFT profile whose payment system has accounts, `Key1` + `Suffix` set | refused `IBY_FCPP_TRANS_INCOMPLETE` (ProcessId 100004743595201; log recovered after a dropped connection) |
| 3 | `GAPFILL_AB_AR11_FCP3` as try 2 + outbound and inbound transmission configurations | refused `IBY_FCPP_TRANS_INCOMPLETE` (ProcessId 100004744565194) |
| Proof | export after tries 1-2 and after try 3 | `no rows were added` both times |
