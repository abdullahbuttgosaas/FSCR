---
name: manage-interest-rates
task_code: AP_MANAGE_INTEREST_RATES
task_name: Manage Interest Rates
module: Payables
route: FSM setup CSV export/import (task level), AP_INTEREST_PERIOD.csv; no REST resource
status_note: written, NOT loaded live (unsafe to test: see "Why it was not tested")
---

# Manage Interest Rates (CSV)

## What it is and when to use

Adds an interest rate period (business object "Interest Period", table AP_INTEREST_PERIODS) through the FSM
setup CSV import of task `AP_MANAGE_INTEREST_RATES`. Payables uses the rate of the period that contains the
payment date to calculate late-payment interest invoices (when "Create interest invoices" is enabled for the
business unit and the supplier site). There is ONE global rate table: a period applies to every business unit.

Use it in a real implementation to load the official rate periods. It is not a test-friendly task (see below).

## Placeholders

| Placeholder | Meaning |
| --- | --- |
| `<FSCR_ROOT>` | FSCR repository root (run every command from there) |
| `<RUN>` | a run folder OUTSIDE the repository and outside any git repo |
| `<FROM>` / `<TO>` | period start and end, `YYYY/MM/DD`; must not overlap an existing period (GUESS from Oracle's docs) |
| `<RATE>` | annual interest rate in percent, e.g. `12` |
| `<GF_SCRIPTS>` | `gaps-filled/payables/scripts` inside the pack (helper scripts, standard library only) |

Create `<RUN>` first (`mkdir -p <RUN>`). Do not share it: the raw export CSVs and logs in it hold user names.

## Sign-in

Use FSCR's `core/auth/fusion-oauth-authentication` (`fusion_login.py`, token cache `auto`). A sign-in lasts
about one hour. If you are not allowed to sign in yourself, stop and report on HTTP 401/403; otherwise sign
in again and continue. Never print tokens, server addresses or user names.

## Prerequisites

1. Signed in. No parent record is needed.
2. Approval from the environment owner to add a GLOBAL rate period (it affects every business unit's
   interest invoices for payments made inside the period).
3. Existing periods (read only, from the export below): pick `<FROM>`/`<TO>` that do not overlap any row.

## Export (read only)

```bash
python3 <GF_SCRIPTS>/gf_export.py --task-code AP_MANAGE_INTEREST_RATES --run <RUN> --label before
python3 <GF_SCRIPTS>/inspect_export.py <RUN>/before.zip --file AP_INTEREST_PERIOD.csv --cols StartDate,EndDate,AnnualInterestRate
```

One CSV (VERIFIED): `AP_INTEREST_PERIOD.csv` with columns StartDate, EndDate, AnnualInterestRate and
who/date columns. There is NO name or code column: the key is the date range.

## Build rows (GUESS: not loaded live)

`<RUN>/rows.json`:

```json
{"AP_INTEREST_PERIOD.csv": [{"StartDate": "<FROM>", "EndDate": "<TO>", "AnnualInterestRate": "<RATE>"}]}
```

`build_fsm_package.py` requires a test prefix in every row and this object has no text column, so it will
refuse the row on purpose. For an approved real load, build the ZIP by hand: copy the export ZIP, keep
`ASM_SETUP_CSV_METADATA.xml`, and write `AP_INTEREST_PERIOD.csv` with the header and ONLY the new period
row(s) (never re-send existing periods). If Oracle raises a generic insert error (JBO-26041), fill
`CreatedBy`/`LastUpdatedBy` with the export metadata's `SubmittedBy` value read at run time (GUESS, lesson
from other Payables objects).

## Import (GUESS)

```bash
python3 <GF_SCRIPTS>/gf_import.py --task-code AP_MANAGE_INTEREST_RATES --zip <RUN>/load.zip --run <RUN> --label imp1
```

Expect "1 rows were processed. 0 rows of them failed" and "Total Objects Failed: 0". An overlapping period
should be refused (GUESS). Keep the ProcessId. If the connection drops after the import started, do NOT
import again: wait 2 minutes and export again.

## Read back (GUESS)

```bash
python3 <GF_SCRIPTS>/gf_export.py --task-code AP_MANAGE_INTEREST_RATES --run <RUN> --label after
python3 <GF_SCRIPTS>/compare_fsm_exports.py --before <RUN>/before.zip --after <RUN>/after.zip --prefix <ANY_TEXT_OF_THE_ROW>
```

There is no REST resource (VERIFIED: probe `payablesInterestRates` returned an error). The compare's
prefix check needs a text that is in the new row, e.g. the start date `<FROM>`.

## Why it was not tested

- The record has no name or code column, so it cannot carry the `FSCRT_<initials>_` name the pack requires
  for every test record (pack CLAUDE.md rule 2).
- It is a row in the single global rate table that every business unit uses for interest invoices; a test
  period stays there for good, because test records may not be deleted (no delete through CSV, and the pack
  forbids deleting data). So the change cannot be put back.
- Test-and-restore is not possible: it would add a period, not change an existing value that could be set
  back.
- What would make it safe: written approval from the environment owner for one far-future, non-overlapping
  test period (e.g. a single month in the year 2099) with the rate recorded in the test notes, or a private
  test environment.

## Rules and limits

- Never re-send or change an existing period; never load the full export.
- Periods must not overlap (GUESS from Oracle's docs).

## Worked example

None live. Export only (sitting 2): ProcessId 100004743460346, `AP_INTEREST_PERIOD.csv` 1 row (VERIFIED).
