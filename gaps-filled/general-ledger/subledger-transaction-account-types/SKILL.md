# Manage Transaction Account Types (XLA_MANAGE_TRANSACTION_ACCOUNT_TYPES) - FSM CSV: NOT LOADABLE

## What it is and when to use
A transaction account type (TAT) is a kind of account (for example "Expense", "Receivable") that the Transaction Account
Builder derives for a subledger transaction; transaction account definitions then say which account rule fills each TAT.
Result of the live check: the FSM CSV package of this task does NOT hold transaction account types, so a TAT cannot be
created through the CSV import. VERIFIED (export read, package metadata read, no load made). Create TATs in the UI
(Setup and Maintenance > Manage Transaction Account Types) for a subledger application that uses the Transaction Account
Builder. Use this skill to recognise the case and not to write rows into this package.

## Placeholders
| Placeholder | Meaning |
|---|---|
| `<FSCR_ROOT>` | folder that holds AGENTS.md, core/, shared/ |
| `<RUN>` | absolute run folder OUTSIDE the FSCR root |

Run every command from `<FSCR_ROOT>` with `python3` (on Windows: `python`). First create the run folder: `mkdir -p <RUN>`.
One export ZIP per folder; its name holds the environment name, which the export command also prints: never share either.

## Sign-in
If a cached token still works (`--token-cache auto`), skip this. Otherwise:
`python3 core/auth/fusion-oauth-authentication/scripts/fusion_login.py --token-cache auto --open-browser` (own login).

## Prerequisites
1. None for the check. For a real TAT: a subledger application that uses the Transaction Account Builder. GUESS.

## Export (read-only)
`python3 shared/setup-export/fsm-csv-export/scripts/fsm_csv_export.py --scope task --task-code XLA_MANAGE_TRANSACTION_ACCOUNT_TYPES --token-cache auto --wait-seconds 400 --output-dir <RUN>/before --no-open-browser`
What it holds (VERIFIED): exactly the same package as "Manage Mapping Sets" (XLA_MANAGE_MAPPING_SET): every CSV byte for
byte equal, and all four import batches (MappingSet, PreProcessingBatch, MappingSetValueBatch, CleanUpBatch) go to the
mapping-sets service. `XLA_TAB_ACCT_TYPE.csv` (0 rows) is NOT a TAT table: its only columns are `AeHeaderId, LedgerId,
BalanceTypeCode, GlTransferStatusCode, HeaderNum` (journal entry header attributes) and it feeds the mapping-sets
pre-processing batch (`PreProcessMSChildBatch`). There is no column for a TAT code, name, application or flag.
`inspect_export.py <RUN>/before/*.zip --rows 0` shows these headers without printing the metadata XML.

## Name check (right after the export)
Not applicable: the export has no TAT rows or columns to check.

## Build rows (JSON)
Do not. A row in `XLA_TAB_ACCT_TYPE.csv` needs an existing journal entry header id (`AeHeaderId`), which must never be
invented, and it would be processed against existing accounting data, not create a TAT. Rows in the mapping-set CSVs
create mapping sets (see the subledger-mapping-sets skill), not TATs.

## Import
Not done (UNSAFE / not possible through this route). The import of the mapping-sets skill showed the object
`PreProcessMSChildBatch` processing 0 rows when the file is empty (VERIFIED), which confirms the CSV is a technical batch.

## Read back
For the UI route: re-export with the command above shows no change (TATs are not exported by this task). GUESS: read a
TAT back in the UI only.

## Rules and limits
- Never write rows into `XLA_TAB_ACCT_TYPE.csv`.
- Transaction account definitions (task XLA_MANAGE_TRANSACTION_ACCOUNT_DEFINITION, files `XLA_TAB_ACCT_DEF*.csv`) reference
  TATs but also do not create them (VERIFIED: no TAT CSV in that package either).
- Keep `<RUN>` private; never print tokens, server addresses or user names.

## Worked example
Planned TAT `FSCRT_SS_GF_TT1` for the subledger application of a test mapping set: not loaded. Export of the task =
mapping-sets package; `XLA_TAB_ACCT_TYPE.csv` columns AeHeaderId/LedgerId/BalanceTypeCode/GlTransferStatusCode/HeaderNum,
0 rows. No ProcessId.
