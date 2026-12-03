---
name: manage-distribution-sets
task_code: AP_MANAGE_DISTRIBUTION_SETS
task_name: Manage Distribution Sets
module: Payables
route: FSM setup CSV export/import (task level), AP_DISTRIBUTION_SET.csv + AP_DISTRIBUTION_SET_LINE.csv in one package; REST read-back payablesDistributionSets
---

# Manage Distribution Sets (CSV)

## What it is and when to use

Creates a Payables distribution set (business object "Distribution Set", lines = "Distribution Set Member")
through the FSM setup CSV import of task `AP_MANAGE_DISTRIBUTION_SETS`. A distribution set splits an invoice
amount over one or more charge accounts by percentage; it belongs to ONE business unit. A 100% set fills
invoice distributions automatically; a 0% ("skeleton") set only proposes the accounts.

Use it to create a NEW set. Never re-send an existing set.

## Placeholders

| Placeholder | Meaning |
| --- | --- |
| `<FSCR_ROOT>` | FSCR repository root (run every command from there) |
| `<RUN>` | a run folder OUTSIDE the repository and outside any git repo |
| `<SET_NAME>` | new set name, e.g. `<YOUR_TEST_PREFIX>DSET1` (17 characters VERIFIED; maximum not tested) |
| `<BU_NAME>` | an existing business unit name (read live, Prerequisites step 2) |
| `<LEDGER_NAME>` | the name of that BU's primary ledger (read live, step 2) |
| `<ACCOUNT>` | a valid, enabled charge account of that ledger, in the export's `DistCcidSegments` form (step 3) |
| `<ENTERPRISE_ID>` | the `EnterpriseId` value of the existing header rows in your before-export (step 4) |
| `<GF_SCRIPTS>` | `gaps-filled/payables/scripts` inside the pack (helper scripts, standard library only) |
| `<YOUR_TEST_PREFIX>` | the common start of your new names (safety check in the builder) |
| `<REST_VER>` | `11.13.18.05` |

Create `<RUN>` first (`mkdir -p <RUN>`). Do not share it: the raw export CSVs and logs in it hold user names.
"status (unknown)" after an export and "StatusCode: (no result yet)" / "(unknown)" during an import are
normal: only the process-log lines and the export compare decide the result.

## Sign-in

Use FSCR's `core/auth/fusion-oauth-authentication` (`fusion_login.py`, token cache `auto`). A sign-in lasts
about one hour. If you are not allowed to sign in yourself, stop and report on HTTP 401/403; otherwise sign
in again and continue. Never print tokens, server addresses or user names.

## Export (read only) - do this first

```bash
python3 <GF_SCRIPTS>/gf_export.py --task-code AP_MANAGE_DISTRIBUTION_SETS --run <RUN> --label before
python3 <GF_SCRIPTS>/inspect_export.py <RUN>/before.zip
```

Two CSVs (VERIFIED): `AP_DISTRIBUTION_SET.csv` (BuName, DistributionSetName, Description,
TotalPercentDistribution, InactiveDate, Attribute*, EnterpriseId, who/date columns) and
`AP_DISTRIBUTION_SET_LINE.csv` (parent keys `AP_DISTRIBUTION_SET.BuName` / `.DistributionSetName`, SOBName,
DistCcidSegments, DistributionSetLineNumber, PercentDistribution, Type1099, Description, project columns ...).

## Prerequisites

1. Signed in (the export above worked).
2. A business unit and its ledger (read live):
   ```bash
   python3 <GF_SCRIPTS>/rest_read.py --endpoint /fscmRestApi/resources/<REST_VER>/finBusinessUnitsLOV \
     --q "BusinessUnitName='<BU_NAME>'" --fields BusinessUnitId,BusinessUnitName,PrimaryLedgerId --out <RUN>/bu.json
   python3 <GF_SCRIPTS>/rest_read.py --endpoint /fscmRestApi/resources/<REST_VER>/ledgersLOV \
     --q "LedgerId=<PRIMARY_LEDGER_ID>" --fields LedgerId,Name --out <RUN>/ledger.json
   ```
   `<LEDGER_NAME>` = `Name`. Choose a BU that Payables uses (it has distribution sets in the export, or
   invoices).
3. A charge account of that ledger: take `DistCcidSegments` from an existing line whose `SOBName` is
   `<LEDGER_NAME>`:
   `inspect_export.py <RUN>/before.zip --file AP_DISTRIBUTION_SET_LINE.csv --grep "<LEDGER_NAME>" --cols SOBName,DistCcidSegments --rows 3`.
   The value has 30 slots, and EACH slot is followed by a line break (so 30 line breaks, the last one at the
   end; unused slots are empty) (VERIFIED). Copy it exactly with a small script that reads the CSV cell
   (do not retype it); in JSON it is a string with `\n` after every slot. These are business values of the
   chart of accounts, not internal ids. If no line of that ledger exists, write the segment values of a valid
   enabled account yourself in the same form: each segment value followed by `\n`, 30 slots in total (GUESS).
4. `<ENTERPRISE_ID>`: `inspect_export.py <RUN>/before.zip --file AP_DISTRIBUTION_SET.csv --cols EnterpriseId --rows 3`
   (all rows carry the same value; `1` in Oracle Cloud, VERIFIED here). It is REQUIRED: without it the
   header is loaded alone and Oracle refuses it with `AP_AT_LEAST_ONE_CHILD` "You must define at least 1
   detail record" (VERIFIED).
5. The name must be new in that BU (`items: 0` = free):
   ```bash
   python3 <GF_SCRIPTS>/rest_read.py --endpoint /fscmRestApi/resources/<REST_VER>/payablesDistributionSets \
     --q "name='<SET_NAME>'" --fields name,businessUnit --out <RUN>/name_check.json
   ```

## Build rows

`<RUN>/rows.json`: one header and one line (more lines = more rows; percentages must add up to 100, or all be
0 for a skeleton set):

```json
{"AP_DISTRIBUTION_SET.csv": [{"BuName": "<BU_NAME>", "DistributionSetName": "<SET_NAME>",
   "Description": "<SET_NAME> test set", "TotalPercentDistribution": "100", "EnterpriseId": "<ENTERPRISE_ID>"}],
 "AP_DISTRIBUTION_SET_LINE.csv": [{"AP_DISTRIBUTION_SET.BuName": "<BU_NAME>",
   "AP_DISTRIBUTION_SET.DistributionSetName": "<SET_NAME>", "SOBName": "<LEDGER_NAME>",
   "DistCcidSegments": "<ACCOUNT>", "DistributionSetLineNumber": "1", "PercentDistribution": "100",
   "Description": "<SET_NAME> line 1"}]}
```

Leave who/date columns, `InactiveDate`, `Type1099`, `Attribute*` and the project columns empty (VERIFIED).

```bash
python3 <GF_SCRIPTS>/build_fsm_package.py --export <RUN>/before.zip --rows <RUN>/rows.json \
  --prefix <YOUR_TEST_PREFIX> --out <RUN>/load.zip
```

## Import

```bash
python3 <GF_SCRIPTS>/gf_import.py --task-code AP_MANAGE_DISTRIBUTION_SETS --zip <RUN>/load.zip --run <RUN> --label imp1
```

Look for (VERIFIED): "Detail Object: DistributionSetHeader ... 1 rows were processed. 0 rows of them failed"
and "Total Objects Failed: 0". The log counts only the header; the export compare proves the line. Keep the
ProcessId. A refused set creates nothing. If the connection drops after the import started, do NOT import
again: wait 2 minutes and run the REST check of step 5.

## Read back

```bash
python3 <GF_SCRIPTS>/gf_export.py --task-code AP_MANAGE_DISTRIBUTION_SETS --run <RUN> --label after
python3 <GF_SCRIPTS>/compare_fsm_exports.py --before <RUN>/before.zip --after <RUN>/after.zip --prefix <YOUR_TEST_PREFIX>
python3 <GF_SCRIPTS>/rest_read.py --endpoint /fscmRestApi/resources/<REST_VER>/payablesDistributionSets \
  --q "name='<SET_NAME>'" --fields name,percentage,businessUnit --out <RUN>/rest_readback.json
```

Pass (VERIFIED) = both CSVs `added 1, removed/changed 0` (one per line), `RESULT: OK ...`, and REST returns
1 item with your name, percentage 100 and your BU.

## Rules and limits

- New sets only; the import merges by BU + name, so an existing name would UPDATE that set. Never load the
  full export.
- A set is used only when an invoice or supplier site points to it, so a new test set affects nobody.

## Worked example (sitting 2)

- Try 1 `FSCRT_AK_GF_DSET1` (no EnterpriseId): refused, ProcessId 100004743461156, `AP_AT_LEAST_ONE_CHILD`.
- Try 2 round trip of an existing one-line skeleton set as `FSCRT_AK_GF_DSET2` (EnterpriseId kept): ProcessId
  100004743461178, 0 failed, set +1, line +1.
- Try 3 `FSCRT_AK_GF_DSET3` (try 1 plus EnterpriseId, 100% line): ProcessId 100004743461221, 0 failed;
  compare set 20 -> 21, line 41 -> 42, removed/changed 0; REST percentage 100 (VERIFIED).
