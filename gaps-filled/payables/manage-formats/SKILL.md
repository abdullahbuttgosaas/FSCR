---
name: manage-formats
task_code: IBY_MANAGE_FORMATS
task_name: Manage Formats
module: Payables
route: FSM setup CSV export/import (task level), IBY_FORMAT.csv; no REST resource
---

# Manage Formats (CSV)

## What it is and when to use

Creates an Oracle Payments format (business object "Payment Process Format") through the FSM setup CSV
import of task `IBY_MANAGE_FORMATS`. A format links a format TYPE (payment file, positive pay, remittance
advice, bank statement ...) to an existing BI Publisher TEMPLATE; payment process profiles then use the
format. Validations can be attached to a format (child CSVs) but are optional.

Use it to create a NEW format that reuses an existing template. Creating or changing the BI Publisher
template itself is screen-only (task Manage BI Publisher Templates).

## Placeholders

| Placeholder | Meaning |
| --- | --- |
| `<FSCR_ROOT>` | FSCR repository root (run every command from there) |
| `<RUN>` | a run folder OUTSIDE the repository and outside any git repo |
| `<FORMAT_CODE>` | new format code, upper case, e.g. `<YOUR_TEST_PREFIX>FM1` (16 characters VERIFIED) |
| `<FORMAT_NAME>` | name shown to users (start it with your prefix for a test) |
| `<FORMAT_TYPE>` | a `FormatTypeCode` from the export, e.g. `IBY_FD_PAYMENT` (disbursement payment file, VERIFIED) |
| `<TEMPLATE>` | an existing `FormatTemplateCode` of the SAME format type, copied from an export row (read only) |
| `<START_DATE>` | `YYYY/MM/DD` |
| `<GF_SCRIPTS>` | `gaps-filled/payables/scripts` inside the pack (helper scripts, standard library only) |
| `<YOUR_TEST_PREFIX>` | the common start of your new codes (safety check in the builder) |

Create `<RUN>` first (`mkdir -p <RUN>`). Do not share it: the raw export CSVs and logs in it hold user names.

## Sign-in

Use FSCR's `core/auth/fusion-oauth-authentication` (`fusion_login.py`, token cache `auto`). A sign-in lasts
about one hour. If you are not allowed to sign in yourself, stop and report on HTTP 401/403; otherwise sign
in again and continue. Never print tokens, server addresses or user names.

## Prerequisites

1. Signed in.
2. An existing template of the chosen type (read only), from the export below:
   `inspect_export.py <RUN>/before.zip --file IBY_FORMAT.csv --grep <FORMAT_TYPE> --cols FormatCode,FormatTypeCode,FormatTemplateCode,TransformProgramType,SeededFlag --rows 10`.
   Take `FormatTemplateCode` and `TransformProgramType` (`XDO` = BI Publisher) from a SEEDED row
   (`SeededFlag` `Y`), never from another test format (earlier test formats may be listed first).
3. The code must be new: `inspect_export.py <RUN>/before.zip --file IBY_FORMAT.csv --grep <FORMAT_CODE> --cols FormatCode`
   must list no row whose `FormatCode` is EXACTLY `<FORMAT_CODE>` (the grep also matches longer codes that
   contain it; those do not matter). If the code exists, choose another suffix: the import merges by format
   code, so re-using a code would UPDATE an existing format. There is no REST resource for formats (VERIFIED: probes returned errors).

## Export (read only)

```bash
python3 <GF_SCRIPTS>/gf_export.py --task-code IBY_MANAGE_FORMATS --run <RUN> --label before
python3 <GF_SCRIPTS>/inspect_export.py <RUN>/before.zip
```

"status (unknown)" after an export and "StatusCode: (no result yet)" / "(unknown)" during an import are
normal: only the process-log lines decide the result. Four CSVs (VERIFIED): `IBY_FORMAT.csv` (37 columns: FormatCode, FormatName, FormatTypeCode,
FormatTemplateCode, ReferenceFormatCode, Attribute*, SeededFlag, CodeMapGroupCode, Transform*, StartDate,
EndDate, ShreddingHandledByParser, PayloadTypeCode ...), `IBY_FORMAT_TRANSLATION.csv`,
`ORA_IBY_VALIDATION_ASSIGN.csv`, `ORA_IBY_VALIDATION_VALUE.csv`.

## Build rows

`<RUN>/rows.json`, ONE format row and NO translation row (VERIFIED: Oracle creates the US translation):

```json
{"IBY_FORMAT.csv": [{"FormatCode": "<FORMAT_CODE>", "FormatName": "<FORMAT_NAME>",
  "FormatTypeCode": "<FORMAT_TYPE>", "FormatTemplateCode": "<TEMPLATE>", "SeededFlag": "N",
  "TransformProgramType": "XDO", "ShreddingHandledByParser": "N",
  "StartDate": "<START_DATE>", "EndDate": "4712/12/31"}]}
```

- `SeededFlag` must be `N` for your own format.
- Leave `ReferenceFormatCode`, `CodeMapGroupCode`, `Attribute*`, who/date columns empty (VERIFIED). To use a
  code map group, put its code in `CodeMapGroupCode` (GUESS; see skill manage-code-map-groups).
- Validations (optional, GUESS): rows in `ORA_IBY_VALIDATION_ASSIGN.csv` with `IBY_FORMAT.FormatCode` =
  `<FORMAT_CODE>`, `AssignmentEntityId` = `<FORMAT_CODE>`, `ValAssignmentEntityType` `FORMAT`, a seeded
  `ValidationSetCode`; in the same package as the format.

```bash
python3 <GF_SCRIPTS>/build_fsm_package.py --export <RUN>/before.zip --rows <RUN>/rows.json \
  --prefix <YOUR_TEST_PREFIX> --out <RUN>/load.zip
```

## Import

```bash
python3 <GF_SCRIPTS>/gf_import.py --task-code IBY_MANAGE_FORMATS --zip <RUN>/load.zip --run <RUN> --label imp1
```

Look for (VERIFIED): "Detail Object: Format ... 1 rows were processed. 0 rows of them failed" and
"Total Objects Failed: 0". Keep the ProcessId. If the connection drops after the import started, do NOT
import again: wait 2 minutes, then do the read-back export.

## Read back

```bash
python3 <GF_SCRIPTS>/gf_export.py --task-code IBY_MANAGE_FORMATS --run <RUN> --label after
python3 <GF_SCRIPTS>/compare_fsm_exports.py --before <RUN>/before.zip --after <RUN>/after.zip --prefix <YOUR_TEST_PREFIX>
```

Pass (VERIFIED) = `IBY_FORMAT.csv` and `IBY_FORMAT_TRANSLATION.csv` each `added 1, removed/changed 0`,
validation CSVs `added 0, removed/changed 0`, and `RESULT: OK - only prefix rows added, nothing removed or changed`.

## Rules and limits

- New formats only; never re-send seeded formats (the import merges by format code); never load the full export.
- A format is used only when a payment process profile points to it, so a new test format affects nobody.

## Worked example (sitting 2)

- `FSCRT_AK_GF_FM1`, type `IBY_FD_PAYMENT`, an existing wire template: ProcessId 100004743460387, 1 row
  processed, 0 failed; compare formats 213 -> 214, translations 213 -> 214, validations unchanged (VERIFIED).
