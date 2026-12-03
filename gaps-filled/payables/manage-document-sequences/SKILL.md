---
name: manage-document-sequences
task_code: AP_MANAGE_PAYABLES_DOCUMENT_SEQUENCES
task_name: Manage Payables Document Sequences
module: Payables
route: FSM setup CSV export/import (task level), FND_APP_DOCSEQ.csv; REST genericLookups (ModuleId) and documentSequences (read-back)
---

# Manage Payables Document Sequences (CSV)

## What it is and when to use

Creates a Payables document sequence (business object "Application Document Sequence") through the FSM
setup CSV import of task `AP_MANAGE_PAYABLES_DOCUMENT_SEQUENCES`. A document sequence gives invoices or
payments a gap-free voucher number once it is ASSIGNED to a document sequence category and a determinant
(ledger, legal entity or business unit).

This skill creates the SEQUENCE (header). The assignment (`ORA_FND_APP_DOCSEQ_ASSIGNMENT.csv`) is described
in step "Assignment" below but was NOT loaded live: assigning a sequence to an existing category and ledger
changes the numbering of everybody's invoices in that ledger. Do it only on purpose, never as a test.

## Placeholders

| Placeholder | Meaning |
| --- | --- |
| `<FSCR_ROOT>` | FSCR repository root (run every command from there) |
| `<RUN>` | a run folder OUTSIDE the repository and outside any git repo |
| `<SEQ_NAME>` | new sequence name, e.g. `<YOUR_TEST_PREFIX>DS1F` (names of 15 and 16 characters VERIFIED; the maximum was not tested) |
| `<APPLICATION_ID>` | the Payables application id, READ LIVE with `<MODULE_ID>` (Prerequisites step 2; 200 in Oracle's standard data) |
| `<TYPE>` | `A` = automatic numbering (VERIFIED); `M` = manual (GUESS); `G` (gapless) seen on other products |
| `<INITIAL>` | first number, e.g. `1` |
| `<START_DATE>` | `YYYY/MM/DD`, e.g. today |
| `<TABLE>` | `AP_INVOICES_ALL` for invoices (VERIFIED); `AP_CHECKS_ALL` for payments (GUESS) |
| `<MODULE_ID>` | the Payables module id, READ LIVE (Prerequisites step 2) |
| `<GF_SCRIPTS>` | `gaps-filled/payables/scripts` inside the pack (helper scripts, standard library only) |
| `<YOUR_TEST_PREFIX>` | the common start of your new names (safety check in the builder) |
| `<REST_VER>` | `11.13.18.05` |

Create `<RUN>` first (`mkdir -p <RUN>`). Do not share it: the raw export CSVs and logs in it hold user names.

## Sign-in

Use FSCR's `core/auth/fusion-oauth-authentication` (`fusion_login.py`, token cache `auto`). A sign-in lasts
about one hour. If you are not allowed to sign in yourself, stop and report on HTTP 401/403; otherwise sign
in again and continue. Never print tokens, server addresses or user names.

## Prerequisites

1. Signed in.
2. Read the Payables `ModuleId` live (it is REQUIRED, VERIFIED: without it the import fails with
   `JBO-27014: Attribute ModuleId in DocumentSequencesEO is required`). Any Payables lookup type carries it:
   ```bash
   python3 <GF_SCRIPTS>/rest_read.py --endpoint /fscmRestApi/resources/<REST_VER>/genericLookups \
     --q "LookupType='PAY GROUP';ApplicationShortName='AP'" --fields LookupType,ApplicationId,ModuleId \
     --out <RUN>/module.json
   ```
   Use `ApplicationId` (Payables = 200) and `ModuleId` from that one item. Never copy them from another
   environment.
3. The name must be new (`items: 0` = free):
   ```bash
   python3 <GF_SCRIPTS>/rest_read.py --endpoint /fscmRestApi/resources/<REST_VER>/documentSequences \
     --q "Name='<SEQ_NAME>'" --fields Name,ApplicationId --out <RUN>/name_check.json
   ```

## Export (read only)

```bash
python3 <GF_SCRIPTS>/gf_export.py --task-code AP_MANAGE_PAYABLES_DOCUMENT_SEQUENCES --run <RUN> --label before
python3 <GF_SCRIPTS>/inspect_export.py <RUN>/before.zip
```

Two CSVs (VERIFIED): `FND_APP_DOCSEQ.csv` (Name, ApplicationId, AuditTableName, EndDate, InitialValue,
MessageFlag, ModuleId, StartDate, TableName, Type, ValidateTransactionDate, who/date columns) and
`ORA_FND_APP_DOCSEQ_ASSIGNMENT.csv`. The export may be EMPTY (0 rows): the package still holds the headers,
which is all the builder needs. It may also hold earlier test sequences; the builder sends only the rows of
`rows.json`. "status (unknown)" after an export and "StatusCode: (no result yet)" / "(unknown)" during an
import are normal: only the process-log lines decide the result.

## Build rows

`<RUN>/rows.json` (values from step 2):

```json
{"FND_APP_DOCSEQ.csv": [{"Name": "<SEQ_NAME>", "ApplicationId": "<APPLICATION_ID>", "ModuleId": "<MODULE_ID>",
  "Type": "<TYPE>", "InitialValue": "<INITIAL>", "StartDate": "<START_DATE>", "MessageFlag": "N",
  "TableName": "<TABLE>", "AuditTableName": "AP_DOC_SEQUENCE_AUDIT", "ValidateTransactionDate": "N"}]}
```

- Leave `EndDate` and who/date columns empty (VERIFIED).
- `AuditTableName` `AP_DOC_SEQUENCE_AUDIT` is the Payables audit table (VERIFIED: accepted and read back).

```bash
python3 <GF_SCRIPTS>/build_fsm_package.py --export <RUN>/before.zip --rows <RUN>/rows.json \
  --prefix <YOUR_TEST_PREFIX> --out <RUN>/load.zip
```

## Import

```bash
python3 <GF_SCRIPTS>/gf_import.py --task-code AP_MANAGE_PAYABLES_DOCUMENT_SEQUENCES --zip <RUN>/load.zip --run <RUN> --label imp1
```

Look for (VERIFIED): "Detail Object: DocumentSequencesLoaderSD.xml ... 1 rows were processed. 0 rows of them
failed" and "Total Objects Failed: 0". A refusal shows "Completed with errors" and a JBO message. Keep the
ProcessId (`<RUN>/imp1_processid.txt`). If the connection drops after the import started, do NOT import
again: wait 2 minutes and run the REST check of Prerequisites step 3.

## Read back

```bash
python3 <GF_SCRIPTS>/gf_export.py --task-code AP_MANAGE_PAYABLES_DOCUMENT_SEQUENCES --run <RUN> --label after
python3 <GF_SCRIPTS>/compare_fsm_exports.py --before <RUN>/before.zip --after <RUN>/after.zip --prefix <YOUR_TEST_PREFIX>
python3 <GF_SCRIPTS>/rest_read.py --endpoint /fscmRestApi/resources/<REST_VER>/documentSequences \
  --q "Name='<SEQ_NAME>'" --fields Name,ApplicationId,Type,InitialValue,StartDate --out <RUN>/rest_readback.json
```

Pass (VERIFIED) = `FND_APP_DOCSEQ.csv ... added 1, removed/changed 0`, `RESULT: OK ...`, and REST returns
1 item with your name, ApplicationId 200, your Type and InitialValue.

## Assignment (not loaded live; GUESS)

`ORA_FND_APP_DOCSEQ_ASSIGNMENT.csv` columns: `FND_APP_DOCSEQ.Name` (= `<SEQ_NAME>`), `ApplicationId`,
`CategoryCode` (a Payables document sequence category, e.g. a standard invoice category), `DeterminantValue`
(the ledger/LE/BU id, read live), `MethodCode` (`A`/`M`), `StartDate`, `EndDate`. Load it in the same package
as (or after) the sequence. Only for a real implementation: it changes the voucher numbering of that category
for everyone using the determinant.

## Rules and limits

- New sequences only; never re-send an existing sequence; never load the full export.
- An unassigned sequence numbers nothing, so a new test sequence affects nobody.

## Worked example (sitting 2)

- `FSCRT_AK_GF_DS1` (Type A, initial 1, AP_INVOICES_ALL): try 1 without ModuleId refused, ProcessId
  100004743459633; try 2 ProcessId 100004743460416, 1 row processed, 0 failed; compare 0 -> 1, removed/changed
  0; REST documentSequences 1 item (VERIFIED).
