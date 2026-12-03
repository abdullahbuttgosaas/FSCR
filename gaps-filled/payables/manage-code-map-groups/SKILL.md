---
name: manage-code-map-groups
task_code: IBY_MANAGE_CODE_MAP_GROUPS
task_name: Manage Code Map Groups
module: Payables
route: FSM setup CSV export/import (task level), group + field + field value in one package; no REST resource
---

# Manage Code Map Groups (CSV)

## What it is and when to use

Creates an Oracle Payments code map group (business object "Payment Format Code Map Group") through the FSM
setup CSV import of task `IBY_MANAGE_CODE_MAP_GROUPS`. A code map group translates codes that arrive in a
file (for example bank statement balance codes such as BAI2 `010`) into the codes Oracle uses (for example
`OPBD`). A format can then point to the group (column `CodeMapGroupCode` of task Manage Formats).

Use it to create a NEW group with its field(s) and value pairs. Do not use it to change a seeded group.

## Placeholders

| Placeholder | Meaning |
| --- | --- |
| `<FSCR_ROOT>` | FSCR repository root (run every command from there) |
| `<RUN>` | a run folder OUTSIDE the repository and outside any git repo |
| `<GROUP_CODE>` | new group code, upper case, e.g. `<YOUR_TEST_PREFIX>CM1` (16 characters VERIFIED; seeded codes have 14) |
| `<GROUP_NAME>` | group name shown to users (start it with your prefix for a test) |
| `<FIELD>` | the mapped field, e.g. `CE_BALANCE_CODE` (the only field used by the seeded groups, VERIFIED) |
| `<IN>` / `<OUT>` | one input value and the Oracle value it maps to, e.g. `010` / `OPBD` |
| `<GF_SCRIPTS>` | `gaps-filled/payables/scripts` inside the pack (helper scripts, standard library only) |
| `<YOUR_TEST_PREFIX>` | the common start of your new codes (safety check in the builder) |

Create `<RUN>` first (`mkdir -p <RUN>`). Do not share it: the raw export CSVs and logs in it hold user names.

## Sign-in

Use FSCR's `core/auth/fusion-oauth-authentication` (`fusion_login.py`, token cache `auto`). A sign-in lasts
about one hour. If you are not allowed to sign in yourself, stop and report on HTTP 401/403; otherwise sign
in again and continue. Never print tokens, server addresses or user names.

## Prerequisites

1. Signed in. A code map group is stand-alone (no parent record needed).
2. The group code must be new: after the export below, run
   `python3 <GF_SCRIPTS>/inspect_export.py <RUN>/before.zip --file IBY_CODE_MAP_GROUP.csv --grep <GROUP_CODE>`
   and expect `showing 0`. There is no REST resource for code map groups (VERIFIED: probes returned errors).

## Export (read only)

```bash
python3 <GF_SCRIPTS>/gf_export.py --task-code IBY_MANAGE_CODE_MAP_GROUPS --run <RUN> --label before
python3 <GF_SCRIPTS>/inspect_export.py <RUN>/before.zip
```

"status (unknown)" is normal. Four CSVs (VERIFIED): `IBY_CODE_MAP_GROUP.csv`, `ORA_IBY_CODE_MAP_FIELD.csv`,
`IBY_CODE_MAP_GROUP_TRANSLATION.csv`, `ORA_IBY_CODE_MAP_FIELD_VALUE.csv`. Child CSVs carry the parent key in
columns named `IBY_CODE_MAP_GROUP.<column>` and `ORA_IBY_CODE_MAP_FIELD.<column>`.

## Build rows

`<RUN>/rows.json`: one group row, one field row, one value row, and NO translation row (VERIFIED: Oracle
creates the US translation):

```json
{"IBY_CODE_MAP_GROUP.csv": [{"CodeMapGroupCode": "<GROUP_CODE>", "CodeMapGroupName": "<GROUP_NAME>",
   "Description": "<GROUP_NAME>"}],
 "ORA_IBY_CODE_MAP_FIELD.csv": [{"IBY_CODE_MAP_GROUP.CodeMapGroupCode": "<GROUP_CODE>",
   "IBY_CODE_MAP_GROUP.CodeMapGroupName": "<GROUP_NAME>", "CodeMapFieldName": "<FIELD>",
   "CodeMapGroupCode": "<GROUP_CODE>", "ReturnInputFlag": "N"}],
 "ORA_IBY_CODE_MAP_FIELD_VALUE.csv": [{"IBY_CODE_MAP_GROUP.CodeMapGroupCode": "<GROUP_CODE>",
   "IBY_CODE_MAP_GROUP.CodeMapGroupName": "<GROUP_NAME>", "ORA_IBY_CODE_MAP_FIELD.CodeMapFieldName": "<FIELD>",
   "ORA_IBY_CODE_MAP_FIELD.CodeMapGroupCode": "<GROUP_CODE>", "InputValue": "<IN>", "OutputValue": "<OUT>"}]}
```

- The three rows must be in the SAME package (the field and value objects are processed under the group).
- Leave who/date columns empty. `DefaultValue`, `InputValueSet`, `OutputValueSet` may stay empty (VERIFIED).
- More value pairs = more rows in `ORA_IBY_CODE_MAP_FIELD_VALUE.csv` (GUESS: same columns).

```bash
python3 <GF_SCRIPTS>/build_fsm_package.py --export <RUN>/before.zip --rows <RUN>/rows.json \
  --prefix <YOUR_TEST_PREFIX> --out <RUN>/load.zip
```

## Import

```bash
python3 <GF_SCRIPTS>/gf_import.py --task-code IBY_MANAGE_CODE_MAP_GROUPS --zip <RUN>/load.zip --run <RUN> --label imp1
```

"StatusCode: (no result yet)" / "(unknown)" lines are normal. Look for (VERIFIED): "Detail Object:
CodeMapGroup ... 1 rows were processed. 0 rows of them failed" and "Total Objects Failed: 0". The log counts
only the group; the export compare proves the field and value rows. Keep the ProcessId
(`<RUN>/imp1_processid.txt`). If the connection drops after the import started, do NOT import again: wait 2
minutes, then do the read-back export.

## Read back

```bash
python3 <GF_SCRIPTS>/gf_export.py --task-code IBY_MANAGE_CODE_MAP_GROUPS --run <RUN> --label after
python3 <GF_SCRIPTS>/compare_fsm_exports.py --before <RUN>/before.zip --after <RUN>/after.zip --prefix <YOUR_TEST_PREFIX>
```

Pass (VERIFIED) = each of the four CSVs `added 1, removed/changed 0` (translation added by Oracle) and
`RESULT: OK - only prefix rows added, nothing removed or changed`.

## Rules and limits

- New groups only; never re-send a seeded group (the import merges by group code); never load the full export.
- A group does nothing until a format points to it, so a new test group affects nobody.

## Worked example (sitting 2)

- `FSCRT_AK_GF_CM1`, field `CE_BALANCE_CODE`, `010` -> `OPBD`: ProcessId 100004744435709, 1 row processed,
  0 failed; compare group 2 -> 3, field 2 -> 3, value 4 -> 5, translation 2 -> 3, removed/changed 0 (VERIFIED).
  Row counts depend on the environment.
