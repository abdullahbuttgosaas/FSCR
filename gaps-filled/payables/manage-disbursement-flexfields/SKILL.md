---
name: manage-disbursement-flexfields
task_code: IBY_MANAGE_FLEXFIELDS:_DISBURSEMENTS
task_name: Manage Disbursement Flexfields
module: Payables
route: FSM setup CSV export/import (task level), new context on an Oracle Payments (IBY) descriptive flexfield; parent row from the export or, if absent, from REST descriptiveFlexfields
---

# Manage Disbursement Flexfields (CSV)

## What it is and when to use

Adds a new CONTEXT to an Oracle Payments descriptive flexfield (DFF) through the FSM setup CSV import of task
`IBY_MANAGE_FLEXFIELDS:_DISBURSEMENTS` (loader DescriptiveFlexfieldSD.xml). Disbursement flexfields add fields
to Payments pages such as disbursement payment methods (`IBY_PAYMENT_METHODS`), payment process profiles
(`IBY_SYS_PMT_PROFILES`), formats (`IBY_FORMATS`) and payments (`IBY_PAYMENTS_ALL`).

The FSM import DEPLOYS the flexfield by itself (VERIFIED: on three flexfields the DeploymentDate read by
REST `descriptiveFlexfields` changed to the minute of each import, status DEPLOYED). Deployment publishes
every pending change of that flexfield, also other people's, and makes an ENABLED context selectable for
users at once. So, for a TEST, load the context with `EnabledFlag` `N` (VERIFIED accepted; then it is not
offered to users, GUESS from Oracle's docs), and check with the environment owner before importing into a
flexfield that someone is still editing on the screen.

Note (VERIFIED): this task and "Manage Payment System Connectivity Flexfields" export the SAME scope (all
configured IBY flexfields). Do not run both at the same time.

## Placeholders

| Placeholder | Meaning |
| --- | --- |
| `<FSCR_ROOT>` | FSCR repository root (run every command from there) |
| `<RUN>` | a run folder OUTSIDE the repository and outside any git repo |
| `<DFF_CODE>` | an IBY flexfield code, e.g. `IBY_PAYMENT_METHODS` (VERIFIED) |
| `<APP_ID>` | its ApplicationId (`673` = Oracle Payments, VERIFIED; read it in step 2) |
| `<CONTEXT_CODE>` | new context code, e.g. `<YOUR_TEST_PREFIX>CTX2` (16 and 17 characters VERIFIED; maximum not tested) |
| `<CONTEXT_ID>` | context identifier: letters and digits only, starting with a letter, e.g. `FscrtAkGfCtx2` (VERIFIED) |
| `<ENABLED>` | `N` for a test context (not offered to users after the automatic deployment); `Y` for a real one |
| `<GF_SCRIPTS>` | `gaps-filled/payables/scripts` inside the pack (helper scripts, standard library only) |
| `<YOUR_TEST_PREFIX>` | the common start of your new codes (safety check in the builder) |
| `<TASK>` | `IBY_MANAGE_FLEXFIELDS:_DISBURSEMENTS` (quote it in the shell: it contains a colon) |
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
python3 <GF_SCRIPTS>/gf_export.py --task-code "<TASK>" --run <RUN> --label before
python3 <GF_SCRIPTS>/inspect_export.py <RUN>/before.zip
```

13 CSVs (VERIFIED). The export holds only IBY flexfields that already have configuration; it can be EMPTY
(0 rows everywhere), which is normal.

## Prerequisites

1. Signed in (the export above worked).
2. The flexfield (read live; also lists all IBY flexfields):
   ```bash
   python3 <GF_SCRIPTS>/rest_read.py --endpoint /fscmRestApi/resources/<REST_VER>/descriptiveFlexfields \
     --q "DescriptiveFlexfieldCode LIKE 'IBY%'" --fields DescriptiveFlexfieldCode,ApplicationId,Name,DeploymentStatus \
     --limit 50 --out <RUN>/iby_dffs.json
   ```
3. Is `<DFF_CODE>` in the export?
   `inspect_export.py <RUN>/before.zip --file FND_APP_DESCRIPTIVE_FLEXFIELD.csv --cols DescriptiveFlexfieldCode,ApplicationId,Name`.
   YES -> path A below. NO -> path B.
4. The context code is new: `inspect_export.py <RUN>/before.zip --file ORA_FND_APP_DESCRIPTIVE_FLEXFIELD_CONTEXT.csv --cols FND_APP_DESCRIPTIVE_FLEXFIELD.DescriptiveFlexfieldCode,ContextCode`
   lists no row with exactly `<CONTEXT_CODE>`.

## Build rows

`<RUN>/rows.json` (one context; NO flexfield row):

```json
{"ORA_FND_APP_DESCRIPTIVE_FLEXFIELD_CONTEXT.csv": [{
   "FND_APP_DESCRIPTIVE_FLEXFIELD.DescriptiveFlexfieldCode": "<DFF_CODE>",
   "FND_APP_DESCRIPTIVE_FLEXFIELD.ApplicationId": "<APP_ID>",
   "ContextCode": "<CONTEXT_CODE>", "ContextIdentifier": "<CONTEXT_ID>", "Name": "<CONTEXT_CODE>",
   "Description": "<CONTEXT_CODE> test context", "EnabledFlag": "<ENABLED>"}]}
```

The flexfield PARENT row must be in the same ZIP, unchanged (children are processed only with their parent).

Path A (flexfield in the export): copy its row from the export.

```bash
python3 <GF_SCRIPTS>/build_fsm_package.py --export <RUN>/before.zip --rows <RUN>/rows.json \
  --prefix <YOUR_TEST_PREFIX> --out <RUN>/load.zip \
  --parent-rows FND_APP_DESCRIPTIVE_FLEXFIELD.csv=DescriptiveFlexfieldCode=<DFF_CODE>
```

Path B (flexfield NOT in the export): build without parent, then add the parent row with the values Oracle
holds, read live by REST (code, application id, name, description, delimiter; who/date empty):

```bash
python3 <GF_SCRIPTS>/build_fsm_package.py --export <RUN>/before.zip --rows <RUN>/rows.json \
  --prefix <YOUR_TEST_PREFIX> --out <RUN>/load_ctx.zip
python3 <GF_SCRIPTS>/dff_parent_from_rest.py --dff <DFF_CODE> --zip-in <RUN>/load_ctx.zip --zip-out <RUN>/load.zip --run <RUN>
```

It saves the REST values (incl. `LastUpdateDate`) to `<RUN>/dff_parent_before.json` for the proof below.

## Import

```bash
python3 <GF_SCRIPTS>/gf_import.py --task-code "<TASK>" --zip <RUN>/load.zip --run <RUN> --label imp1
```

Look for (VERIFIED): "Detail Object: DescriptiveFlexfieldSD.xml ... A total of 2 rows were processed. 0 rows
of them failed" (flexfield + context) and "Total Objects Failed: 0". Keep the ProcessId. If the connection
drops after the import started, do NOT import again: wait 2 minutes, then do the read-back export.

## Read back

```bash
python3 <GF_SCRIPTS>/gf_export.py --task-code "<TASK>" --run <RUN> --label after
python3 <GF_SCRIPTS>/compare_fsm_exports.py --before <RUN>/before.zip --after <RUN>/after.zip --prefix <YOUR_TEST_PREFIX>
```

Path A pass (VERIFIED with the AP flexfield, same loader): context CSV `added 1`, every other CSV `added 0,
removed/changed 0`, `RESULT: OK - only prefix rows added, nothing removed or changed`.

Path B pass (VERIFIED): `RESULT: DIFFERENCES FOUND` is EXPECTED, because the flexfield now enters the export
scope. Accept it only when ALL of these hold:
- every CSV shows `removed/changed 0`;
- the context CSV adds your context;
- the only added rows without the prefix are the flexfield row of `<DFF_CODE>` and its
  `Context Data Element` row in `ORA_FND_APP_DESCRIPTIVE_FLEXFIELD_CONTEXT_SEGMENT.csv`, and both are OLD:
  `inspect_export.py <RUN>/after.zip --file FND_APP_DESCRIPTIVE_FLEXFIELD.csv --cols DescriptiveFlexfieldCode,CreationDate,LastUpdateDate`
  and the same for the context-segment CSV show dates before your import (seeded rows, VERIFIED 2021);
- REST shows the parent unchanged: run the step-2 command with
  `--q "DescriptiveFlexfieldCode='<DFF_CODE>'" --fields Name,Description,Delimiter,LastUpdateDate` and compare
  with `<RUN>/dff_parent_before.json`: same values, same `LastUpdateDate` (VERIFIED).

## Rules and limits

- New contexts only; the flexfield row goes in only unchanged; never load the full export.
- The import deploys the flexfield (see above); load test contexts with `EnabledFlag` `N`.
- Segments (GUESS, not loaded): same columns as in `ORA_FND_APP_DESCRIPTIVE_FLEXFIELD_SEGMENT.csv` of the
  Payables flexfield skill (manage-payables-dff), with a free `ATTRIBUTEn` column.

## Worked example (sitting 2)

- Path B, `IBY_PAYMENT_METHODS` / `FSCRT_AK_GF_CTX2`: ProcessId 100004743463047, 2 rows processed, 0 failed;
  compare: context +1, parent and Context Data Element rows appear (created 2021, unchanged), removed/changed
  0; REST name, description, delimiter and LastUpdateDate identical before and after (VERIFIED).
