---
name: manage-idr-options
task_code: ORA_MANAGE_INTELLIGENT_DOCUMENT_RECOGNITION_OPTIONS
task_name: Manage Intelligent Document Recognition Options
module: Payables
route: FSM setup CSV export/import (task level), ORA_INTELLIGENT_DOCUMENT_RECOGNITION_OPTIONS.csv (one global options row) + ORA_INTELLIGENT_DOCUMENT_RECOGNITION_OPTION_EXTENSIONS.csv (option code/value rows); no REST resource found
status_note: written, NOT tested (header unsafe on a shared environment; a new extension row is refused by Oracle - see Rules and limits)
---

# Manage Intelligent Document Recognition Options (CSV) - written, not tested

## What it is and when to use

Sets the Payables Intelligent Document Recognition (IDR) options: how invoices that arrive by e-mail are
read and imported. These are the business unit derivation basis (`BuDerivationBasisCode`, `BuEmailMapping`),
the IDR e-mail address (`IdrEmail`), which attachment types are processed
(`ProcessPdf/Png/Jpeg/Tiff/Doc/DocxAttachmentFlag`), how lines are imported (`ImportLinesMatchedFlag`,
`ImportLinesUnmatchedFlag`, `ImportPairedLinesOnlyFlag`, `SingleLineAmountPoFlag`,
`ImportFreightAmountFlag`), tax calculation during import (`CalcTaxDuringImportFlag`) and
`EnforceIncompleteStatusFlag`.

Two independent business objects (VERIFIED from the export metadata):

| CSV | Object (XML path) | Content |
| --- | --- | --- |
| `ORA_INTELLIGENT_DOCUMENT_RECOGNITION_OPTIONS.csv` | IdrSetupOptionVO | ONE options row for the whole environment (no BU or name column), plus Attribute/GlobalAttribute columns and ReferenceKey1-5 |
| `ORA_INTELLIGENT_DOCUMENT_RECOGNITION_OPTION_EXTENSIONS.csv` | IdrOptionExtensionsVO | rows of `OptionCode`, `OptionValue`, `EnabledFlag`, ReferenceKey1-2 |

Both were EMPTY in the environment where this was written (2026-12-07): IDR runs on its defaults there.

## Placeholders

| Placeholder | Meaning |
| --- | --- |
| `<FSCR_ROOT>` | FSCR repository root (run every command from there) |
| `<RUN>` | a run folder OUTSIDE the repository and outside any git repo |
| `<GF_SCRIPTS>` | `gaps-filled/payables/scripts` inside the pack |
| `<YOUR_TEST_PREFIX>` | the common start of your test codes |

## Sign-in

Use FSCR's `core/auth/fusion-oauth-authentication` (`fusion_login.py`, token cache `auto`). A sign-in lasts
about one hour; on HTTP 401/403 sign in again. Never print tokens, server addresses or user names.

## Prerequisites

1. Signed in.
2. For the options row: the business units named in `BuEmailMapping` and a mailbox for `IdrEmail` (GUESS;
   values are set up with Oracle when IDR is enabled).
3. Approval of the environment owner (see Rules and limits).

## Export (read only)

```bash
python3 <GF_SCRIPTS>/gf_export.py --task-code ORA_MANAGE_INTELLIGENT_DOCUMENT_RECOGNITION_OPTIONS --run <RUN> --label before
python3 <GF_SCRIPTS>/inspect_export.py <RUN>/before.zip
```

"status (unknown)" is normal. Two CSVs (VERIFIED).

## Build rows (GUESS - the options row was never loaded)

- If the export HAS an options row: change it with a test-and-restore, as in the gap skill
  `manage-disbursement-system-options` (helper `<GF_SCRIPTS>/test_restore_rows.py --file
  ORA_INTELLIGENT_DOCUMENT_RECOGNITION_OPTIONS.csv --match ... --column <FLAG> --new <VALUE>`; there is no
  key column, so match on a column whose value is unique, GUESS).
- If the export is EMPTY: the first options row would be created; write it in full with the flags above
  (`Y`/`N`) and `BuDerivationBasisCode` from the screen's choices (GUESS). Do this only with the owner's
  approval: it cannot be removed afterwards.

```bash
python3 <GF_SCRIPTS>/build_fsm_package.py --export <RUN>/before.zip --rows <RUN>/rows.json \
  --prefix <YOUR_TEST_PREFIX> --prefix-exempt ORA_INTELLIGENT_DOCUMENT_RECOGNITION_OPTIONS.csv --out <RUN>/load.zip
python3 <GF_SCRIPTS>/gf_import.py --task-code ORA_MANAGE_INTELLIGENT_DOCUMENT_RECOGNITION_OPTIONS --zip <RUN>/load.zip --run <RUN> --label imp1
```

Read back: a second export and `compare_fsm_exports.py` (plus `--prefix-exempt` for the options CSV).

## Rules and limits

- UNSAFE ON A SHARED ENVIRONMENT (why this skill was not tested): the options row is ONE global record with
  no name. When it is absent (as here), creating it replaces the IDR defaults for every business unit's
  e-mailed invoices, and an import cannot delete it, so the old state ("absent") cannot be put back
  (test-and-restore impossible). When it exists, a test-and-restore of one flag would be safe.
- A NEW extension row with your own code (the safe way that was tried) is REFUSED by Oracle (VERIFIED, 3
  tries, 2026-12-07): `JBO-27041: Value <19-digit number> for field ExtensionOptionId exceeds the number of
  decimal places allowed` (with `JBO-25026` / `JBO-27024`). The import derives the surrogate key from the row
  (the same code gave the same number twice; a different code gave a different 19-digit number), and the
  number is longer than the column allows. Who-columns (@SUBMITTER) did not change it. Nothing was created
  (export after: 0 rows). Possible cause: the extension needs an existing options row (GUESS), which is the
  unsafe step above.
- Safe when: a private test environment, or the environment owner approves creating the options row (then
  retry an extension row), or an environment where the options row already exists (test-and-restore).

## Worked example

- Export before: ProcessId 100004744567003, both CSVs 0 rows.
- Extension tries (all refused, nothing created): `FSCRT_AK_GF_IDR1` ProcessId 100004743596797; same with
  who-columns ProcessId 100004744567645; `FSCRT_AK_GF_I3` ProcessId 100004743597915.
