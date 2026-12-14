---
name: manage-reporting-entities
task_code: AP_MANAGE_REPORTING_ENTITIES
task_name: Manage Reporting Entities
module: Payables
route: FSM setup CSV export/import (task level), AP_REPORTING_ENTITY.csv + AP_REPORTING_ENTITY_LINE.csv; no REST resource
---

# Manage Reporting Entities (CSV)

## What it is and when to use

Creates a Payables reporting entity (US 1099 reporting; business objects "Payables Reporting Entity" and
"Payables Reporting Entity Member") through the FSM setup CSV import of task `AP_MANAGE_REPORTING_ENTITIES`.
A reporting entity belongs to one business unit, has a location, a taxpayer id and one or more balancing
segment values; 1099 reports group invoices of those balancing segment values under the entity.

There is no REST resource (GET `payablesReportingEntities` / `reportingEntities` fail, VERIFIED).
Read-back is an export compare.

## Placeholders

| Placeholder | Meaning |
| --- | --- |
| `<FSCR_ROOT>` | FSCR repository root (run every command from there) |
| `<RUN>` | a run folder OUTSIDE the repository and outside any git repo |
| `<ENTITY_NAME>` | the new entity name, e.g. your test prefix + `RE1` (tested with 15-16 characters) |
| `<BU_NAME>` | the business unit (prerequisite 2) |
| `<LOCATION_CODE>` | an HR location code (prerequisite 3) |
| `<TIN>` | the entity's taxpayer id; for a test, a neutral number such as `990000001` |
| `<BSV>` | a balancing segment value of the BU's ledger (prerequisite 4) |
| `<GF_SCRIPTS>` | `gaps-filled/payables/scripts` inside the pack (helper scripts, standard library only) |
| `<YOUR_TEST_PREFIX>` | the common start of your new names (a safety check in the builder) |
| `<REST_VER>` | `11.13.18.05` |

Create `<RUN>` first (`mkdir -p <RUN>`). Do not share it: the raw export CSVs and logs in it hold user names.

## Sign-in

Use FSCR's `core/auth/fusion-oauth-authentication` (`fusion_login.py`, token cache `auto`). A sign-in lasts
about one hour. If you are not allowed to sign in yourself, stop and report on HTTP 401/403; otherwise
sign in again and continue. Never print tokens, server addresses or user names.

## Export (read only)

```bash
python3 <GF_SCRIPTS>/gf_export.py --task-code AP_MANAGE_REPORTING_ENTITIES --run <RUN> --label before
python3 <GF_SCRIPTS>/inspect_export.py <RUN>/before.zip --file AP_REPORTING_ENTITY.csv --cols BuName,InternalLocationCode,EntityName,SetCode,EnterpriseId,EffectiveStartDate,EffectiveEndDate --rows 50
python3 <GF_SCRIPTS>/inspect_export.py <RUN>/before.zip --file AP_REPORTING_ENTITY_LINE.csv --rows 100
```

"status (unknown)" is normal. Two CSVs (VERIFIED):

- `AP_REPORTING_ENTITY.csv` - BuName, InternalLocationCode (the HR location CODE), TaxIdentificationNum,
  EntityName, GlobalAttribute1-20 (country extras, empty), SysEffectiveDate, EffectiveStartDate,
  EffectiveEndDate, SetCode, EnterpriseId.
- `AP_REPORTING_ENTITY_LINE.csv` - the balancing segment values; each row points to its entity by
  `AP_REPORTING_ENTITY.BuName` + `AP_REPORTING_ENTITY.InternalLocationCode` (there is no name column).

IMPORTANT: the entity's key in the CSV is BU + location. A row with a BU + location pair that already exists
in the export would update that entity. Always use a pair that is NOT in the export.

## Prerequisites

1. Signed in (the export above worked).
2. A business unit with a primary ledger (read live):
   ```bash
   python3 <GF_SCRIPTS>/rest_read.py --endpoint /fscmRestApi/resources/<REST_VER>/finBusinessUnitsLOV \
     --q "BusinessUnitName='<BU_NAME>'" --fields BusinessUnitName,PrimaryLedgerId --out <RUN>/bu.json
   python3 <GF_SCRIPTS>/rest_read.py --endpoint /fscmRestApi/resources/<REST_VER>/ledgersLOV \
     --q "LedgerId=<PRIMARY_LEDGER_ID>" --fields LedgerId,Name,ChartOfAccountsId --out <RUN>/ledger.json
   ```
3. An active location (read live; the entity only refers to it, the location is not changed). For 1099, a
   US location:
   ```bash
   python3 <GF_SCRIPTS>/rest_read.py --endpoint /hcmRestApi/resources/<REST_VER>/locations \
     --q "LocationCode LIKE 'US%'" --fields LocationCode,Country,ActiveStatus --limit 50 --out <RUN>/loc.json
   ```
   Choose a `LocationCode` whose pair (`<BU_NAME>`, `<LOCATION_CODE>`) is NOT in the export.
4. A balancing segment value of the ledger's chart of accounts, read live from existing account combinations:
   ```bash
   python3 <GF_SCRIPTS>/rest_read.py --endpoint /fscmRestApi/resources/<REST_VER>/accountCombinationsLOV \
     --q "_CHART_OF_ACCOUNTS_ID=<CHART_OF_ACCOUNTS_ID>" --limit 300 --out <RUN>/acc.json
   ```
   Each item has one field per segment, named after the chart's segment codes (e.g. a company segment;
   VERIFIED). The balancing segment is usually the first (company) segment: count its values with a small
   script. Choose a value that is NOT already a line of another entity of the SAME BU in the export
   (one value per entity, GUESS: reuse was not tried).
5. `SetCode`, `EnterpriseId`, `EffectiveStartDate`, `EffectiveEndDate`: copy them from an existing header
   row in the export (VERIFIED: `COMMON`, `1`, `1951/01/01`, `4712/12/31`). If the export is empty, use
   those values (GUESS).

## Build rows

`<RUN>/rows.json`:

```json
{"AP_REPORTING_ENTITY.csv": [
  {"BuName": "<BU_NAME>", "InternalLocationCode": "<LOCATION_CODE>", "TaxIdentificationNum": "<TIN>",
   "EntityName": "<ENTITY_NAME>", "EffectiveStartDate": "1951/01/01", "EffectiveEndDate": "4712/12/31",
   "SetCode": "COMMON", "EnterpriseId": "1"}],
 "AP_REPORTING_ENTITY_LINE.csv": [
  {"AP_REPORTING_ENTITY.BuName": "<BU_NAME>", "AP_REPORTING_ENTITY.InternalLocationCode": "<LOCATION_CODE>",
   "BalancingSegmentValue": "<BSV>"}]}
```

(Use the step 5 values.) Leave who/date columns, GlobalAttribute* and SysEffectiveDate out. More balancing
values = more line rows. The line row has no name, so tell the builder it may lack the prefix:

```bash
python3 <GF_SCRIPTS>/build_fsm_package.py --export <RUN>/before.zip --rows <RUN>/rows.json \
  --prefix <YOUR_TEST_PREFIX> --prefix-exempt AP_REPORTING_ENTITY_LINE.csv --out <RUN>/load.zip
```

## Import

```bash
python3 <GF_SCRIPTS>/gf_import.py --task-code AP_MANAGE_REPORTING_ENTITIES --zip <RUN>/load.zip --run <RUN> --label imp1
```

Keep the printed ProcessId. "StatusCode: (no result yet)" / "(unknown)" lines are normal; the redacted log
decides. Pass: "Payables Reporting Entity ... ReportingEntityHeader ... A total of 1 rows were processed. 0
rows of them failed" (the log counts only the header; VERIFIED). If the connection drops after the import
started, never import again: wait 2 minutes and do the read-back.

## Read back

```bash
python3 <GF_SCRIPTS>/gf_export.py --task-code AP_MANAGE_REPORTING_ENTITIES --run <RUN> --label after
python3 <GF_SCRIPTS>/compare_fsm_exports.py --before <RUN>/before.zip --after <RUN>/after.zip \
  --prefix <YOUR_TEST_PREFIX> --prefix-exempt AP_REPORTING_ENTITY_LINE.csv
python3 <GF_SCRIPTS>/inspect_export.py <RUN>/after.zip --file AP_REPORTING_ENTITY.csv --grep "<ENTITY_NAME>"
```

Pass: headers +1 and lines +1 (one per balancing value), "removed/changed 0", `RESULT: OK`; the added line
shows your `<BU_NAME>` + `<LOCATION_CODE>` + `<BSV>`.

## Rules and limits

- New entities only: a BU + location pair that is not in the export (else the row updates that entity).
- The location and the balancing value are only referenced; nothing else is changed.
- Records cannot be deleted by import; only the environment owner can remove a test entity on the screen.

## Worked example (VERIFIED, 2026-12-07)

- Export before: 1 entity, 2 lines.
- `FSCRT_AK_GF_RE1` (US location, 1 balancing value): ProcessId 100004744564854, 1 row processed, 0 failed.
  Compare: entities 1 -> 2, lines 2 -> 3, removed/changed 0, RESULT OK.
