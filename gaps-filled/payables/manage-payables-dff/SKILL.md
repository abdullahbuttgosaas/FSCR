---
name: manage-payables-dff
task_code: AP_MANAGE_PAYABLES_DESCRIPTIVE_FLEXFIELDS
task_name: Manage Payables Descriptive Flexfields
module: Payables
route: FSM setup CSV export/import (task level), new context (+ optional segments) with the flexfield row copied unchanged; no REST resource
---

# Manage Payables Descriptive Flexfields (CSV)

## What it is and when to use

Adds a new CONTEXT (and, optionally, context-sensitive segments) to a Payables descriptive flexfield (DFF)
through the FSM setup CSV import of task `AP_MANAGE_PAYABLES_DESCRIPTIVE_FLEXFIELDS` (business object
"Descriptive Flexfield", loader DescriptiveFlexfieldSD.xml). A context is a group of extra fields that shows
on a Payables page (for example on invoices, flexfield `AP_INVOICES`) when a user picks that context value.

The FSM import DEPLOYS the flexfield by itself (VERIFIED: on three flexfields the DeploymentDate read by
REST `descriptiveFlexfields` changed to the minute of each import, status DEPLOYED). Deployment publishes
every pending change of that flexfield, also other people's, and makes an ENABLED context selectable for
users at once. So, for a TEST, load the context with `EnabledFlag` `N` (VERIFIED accepted; then it is not
offered to users, GUESS from Oracle's docs), and check with the environment owner before importing into a
flexfield that someone is still editing on the screen.

## Placeholders

| Placeholder | Meaning |
| --- | --- |
| `<FSCR_ROOT>` | FSCR repository root (run every command from there) |
| `<RUN>` | a run folder OUTSIDE the repository and outside any git repo |
| `<DFF_CODE>` | a flexfield code present in the export, e.g. `AP_INVOICES` (VERIFIED) |
| `<APP_ID>` | its `ApplicationId` from the same export row (`200` for Payables, VERIFIED) |
| `<CONTEXT_CODE>` | new context code, e.g. `<YOUR_TEST_PREFIX>CTX1` (16 and 17 characters VERIFIED; maximum not tested) |
| `<CONTEXT_ID>` | the context identifier: letters and digits only, starting with a letter, e.g. `FscrtAkGfCtx1` (VERIFIED) |
| `<ENABLED>` | `N` for a test context (not offered to users after the automatic deployment); `Y` for a real one |
| `<GF_SCRIPTS>` | `gaps-filled/payables/scripts` inside the pack (helper scripts, standard library only) |
| `<YOUR_TEST_PREFIX>` | the common start of your new codes (safety check in the builder) |

Create `<RUN>` first (`mkdir -p <RUN>`). Do not share it: the raw export CSVs and logs in it hold user names.
"status (unknown)" after an export and "StatusCode: (no result yet)" / "(unknown)" during an import are
normal: only the process-log lines and the export compare decide the result.

## Sign-in

Use FSCR's `core/auth/fusion-oauth-authentication` (`fusion_login.py`, token cache `auto`). A sign-in lasts
about one hour. If you are not allowed to sign in yourself, stop and report on HTTP 401/403; otherwise sign
in again and continue. Never print tokens, server addresses or user names.

## Export (read only) - do this first

```bash
python3 <GF_SCRIPTS>/gf_export.py --task-code AP_MANAGE_PAYABLES_DESCRIPTIVE_FLEXFIELDS --run <RUN> --label before
python3 <GF_SCRIPTS>/inspect_export.py <RUN>/before.zip
```

13 CSVs (VERIFIED). The export holds only flexfields that already have configuration (here one:
`AP_INVOICES`). The ones used here: `FND_APP_DESCRIPTIVE_FLEXFIELD.csv` (the flexfield = PARENT),
`ORA_FND_APP_DESCRIPTIVE_FLEXFIELD_CONTEXT.csv` (contexts), `ORA_FND_APP_DESCRIPTIVE_FLEXFIELD_SEGMENT.csv`
(context-sensitive segments), `..._GLOBAL_SEGMENT.csv`, `..._CONTEXT_SEGMENT.csv` (the context prompt).

## Prerequisites

1. Signed in (the export above worked).
2. The flexfield row exists in the export:
   `inspect_export.py <RUN>/before.zip --file FND_APP_DESCRIPTIVE_FLEXFIELD.csv --cols DescriptiveFlexfieldCode,ApplicationId,Name`.
   If the flexfield you need is not listed, this route cannot add a context to it (its parent row cannot be
   copied unchanged; GUESS: configure it once on the screen first).
3. The context code is new: `inspect_export.py <RUN>/before.zip --file ORA_FND_APP_DESCRIPTIVE_FLEXFIELD_CONTEXT.csv --cols ContextCode`
   lists no row with exactly `<CONTEXT_CODE>`.

## Build rows

`<RUN>/rows.json` (one context; NO flexfield row - it is copied by the builder):

```json
{"ORA_FND_APP_DESCRIPTIVE_FLEXFIELD_CONTEXT.csv": [{
   "FND_APP_DESCRIPTIVE_FLEXFIELD.DescriptiveFlexfieldCode": "<DFF_CODE>",
   "FND_APP_DESCRIPTIVE_FLEXFIELD.ApplicationId": "<APP_ID>",
   "ContextCode": "<CONTEXT_CODE>", "ContextIdentifier": "<CONTEXT_ID>", "Name": "<CONTEXT_CODE>",
   "Description": "<CONTEXT_CODE> test context", "EnabledFlag": "<ENABLED>"}]}
```

Optional segment (GUESS: not loaded live; columns as in the export rows of
`ORA_FND_APP_DESCRIPTIVE_FLEXFIELD_SEGMENT.csv`): parent keys `FND_APP_DESCRIPTIVE_FLEXFIELD.*` and
`ORA_FND_APP_DESCRIPTIVE_FLEXFIELD_CONTEXT.ContextCode` = `<CONTEXT_CODE>`, `SegmentCode`, `SegmentIdentifier`,
a FREE `ColumnName` (an `ATTRIBUTEn` not used by the global segments or this context), `Name`, `Prompt`,
`ShortPrompt`, `SequenceNumber`, `EnabledFlag` Y, `DisplayType` TEXT_BOX, `RequiredFlag` N, `ReadOnlyFlag` N,
`BIEnabledFlag` N, `IndexedFlag` N, `ShowValueDescription` N, `ValueSetCode` (an existing value set).

Build with the flexfield PARENT row copied unchanged (children are processed only with their parent in the
same ZIP):

```bash
python3 <GF_SCRIPTS>/build_fsm_package.py --export <RUN>/before.zip --rows <RUN>/rows.json \
  --prefix <YOUR_TEST_PREFIX> --out <RUN>/load.zip \
  --parent-rows FND_APP_DESCRIPTIVE_FLEXFIELD.csv=DescriptiveFlexfieldCode=<DFF_CODE>
```

Expected: `wrote package: FND_APP_DESCRIPTIVE_FLEXFIELD.csv 1 row(s), ORA_FND_APP_DESCRIPTIVE_FLEXFIELD_CONTEXT.csv 1 row(s) ; all other CSVs header only`.

## Import

```bash
python3 <GF_SCRIPTS>/gf_import.py --task-code AP_MANAGE_PAYABLES_DESCRIPTIVE_FLEXFIELDS --zip <RUN>/load.zip --run <RUN> --label imp1
```

Look for (VERIFIED): "Detail Object: DescriptiveFlexfieldSD.xml ... A total of 2 rows were processed. 0 rows
of them failed" (the flexfield + your context) and "Total Objects Failed: 0". Keep the ProcessId. If the
connection drops after the import started, do NOT import again: wait 2 minutes, then do the read-back export.

## Read back

```bash
python3 <GF_SCRIPTS>/gf_export.py --task-code AP_MANAGE_PAYABLES_DESCRIPTIVE_FLEXFIELDS --run <RUN> --label after
python3 <GF_SCRIPTS>/compare_fsm_exports.py --before <RUN>/before.zip --after <RUN>/after.zip --prefix <YOUR_TEST_PREFIX>
```

Pass (VERIFIED) = `ORA_FND_APP_DESCRIPTIVE_FLEXFIELD_CONTEXT.csv ... added 1, removed/changed 0`,
`FND_APP_DESCRIPTIVE_FLEXFIELD.csv ... added 0, removed/changed 0` (the copied parent did not change), every
other CSV unchanged, and `RESULT: OK - only prefix rows added, nothing removed or changed`.

## Rules and limits

- New contexts only; the flexfield row goes in only unchanged; never re-send other contexts or segments;
  never load the full export.
- The import deploys the flexfield (see above); load test contexts with `EnabledFlag` `N`.

## Worked example (sitting 2)

- `AP_INVOICES` / `FSCRT_AK_GF_CTX1` (identifier `FscrtAkGfCtx1`): ProcessId 100004743457478, 2 rows processed,
  0 failed; compare contexts 3 -> 4, flexfield and segments changed 0 (VERIFIED).
