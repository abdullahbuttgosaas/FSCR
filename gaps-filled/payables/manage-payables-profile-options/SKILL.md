---
name: manage-payables-profile-options
task_code: AP_MANAGE_PAYABLES_PROFILE_OPTIONS
task_name: Manage Payables Profile Options
module: Payables
route: FSM setup CSV export/import (task level), option + level + value in one package; REST genericLookups (ModuleId) and profileOptions (read-back)
---

# Manage Payables Profile Options (CSV)

## What it is and when to use

Creates a NEW Payables profile option with its enabled level(s) and a value (business object "Profile
Option", loader ProfileOptionSD.xml) through the FSM setup CSV import of task
`AP_MANAGE_PAYABLES_PROFILE_OPTIONS`. Profile options are named settings that code, reports or
personalizations read (for example a site-level switch).

Use it to define a new profile option and its site value. Do NOT use it to change the value of an existing
or seeded option: that changes behaviour for everyone (the import merges by option name + level). Changing
an existing value is only allowed as test-and-restore (old value exported first, set back at once, proven by
a second export) and is not covered here.

## Placeholders

| Placeholder | Meaning |
| --- | --- |
| `<FSCR_ROOT>` | FSCR repository root (run every command from there) |
| `<RUN>` | a run folder OUTSIDE the repository and outside any git repo |
| `<OPTION>` | new profile option code, upper case, e.g. `<YOUR_TEST_PREFIX>PO1` (15 characters VERIFIED; maximum not tested) |
| `<USER_NAME_OF_OPTION>` | the display name, e.g. `<YOUR_TEST_PREFIX> test profile 1` |
| `<APPLICATION_ID>` / `<MODULE_ID>` | Payables application and module id, READ LIVE (Prerequisites step 2) |
| `<START_DATE>` | `YYYY/MM/DD` |
| `<VALUE>` | the site value, e.g. `Y` |
| `<GF_SCRIPTS>` | `gaps-filled/payables/scripts` inside the pack (helper scripts, standard library only) |
| `<YOUR_TEST_PREFIX>` | the common start of your new codes (safety check in the builder) |
| `<REST_VER>` | `11.13.18.05` |

Create `<RUN>` first (`mkdir -p <RUN>`). Do not share it: the raw export CSVs and logs in it hold user names.
"status (unknown)" after an export and "StatusCode: (no result yet)" / "(unknown)" during an import are
normal: only the process-log lines and the export compare decide the result.

## Sign-in

Use FSCR's `core/auth/fusion-oauth-authentication` (`fusion_login.py`, token cache `auto`). A sign-in lasts
about one hour. If you are not allowed to sign in yourself, stop and report on HTTP 401/403; otherwise sign
in again and continue. Never print tokens, server addresses or user names.

## Prerequisites

1. Signed in.
2. Payables application and module id (read live; any Payables lookup type carries them):
   ```bash
   python3 <GF_SCRIPTS>/rest_read.py --endpoint /fscmRestApi/resources/<REST_VER>/genericLookups \
     --q "LookupType='PAY GROUP';ApplicationShortName='AP'" --fields LookupType,ApplicationId,ModuleId \
     --out <RUN>/module.json
   ```
3. The option code must be new (`items: 0` = free):
   ```bash
   python3 <GF_SCRIPTS>/rest_read.py --endpoint /fscmRestApi/resources/<REST_VER>/profileOptions \
     --q "ProfileOptionName='<OPTION>'" --fields ProfileOptionName,ApplicationShortName --out <RUN>/name_check.json
   ```

## Export (read only)

```bash
python3 <GF_SCRIPTS>/gf_export.py --task-code AP_MANAGE_PAYABLES_PROFILE_OPTIONS --run <RUN> --label before
python3 <GF_SCRIPTS>/inspect_export.py <RUN>/before.zip
```

Three CSVs (VERIFIED): `FND_APP_PROFILE_OPTION.csv` (ProfileOptionName, ApplicationId, ModuleId, Description,
SqlValidation, StartDateActive, EndDateActive, UserProfileOptionName, who/date),
`ORA_FND_APP_PROFILE_OPTION_LEVEL.csv` (one row per level: PRODUCT, SITE, USER) and `FND_APP_PROFILE_VALUE.csv`
(LevelName, LevelValue, ProfileOptionValue). The export holds only user-defined Payables options (few rows).

## Build rows

`<RUN>/rows.json` (values of step 2):

```json
{"FND_APP_PROFILE_OPTION.csv": [{"ProfileOptionName": "<OPTION>", "ApplicationId": "<APPLICATION_ID>",
   "ModuleId": "<MODULE_ID>", "Description": "<USER_NAME_OF_OPTION>", "StartDateActive": "<START_DATE>",
   "UserProfileOptionName": "<USER_NAME_OF_OPTION>"}],
 "ORA_FND_APP_PROFILE_OPTION_LEVEL.csv": [{"FND_APP_PROFILE_OPTION.ProfileOptionName": "<OPTION>",
   "FND_APP_PROFILE_OPTION.ApplicationId": "<APPLICATION_ID>", "LevelName": "SITE",
   "UpdateableFlag": "Y", "EnabledFlag": "Y"}],
 "FND_APP_PROFILE_VALUE.csv": [{"FND_APP_PROFILE_OPTION.ProfileOptionName": "<OPTION>",
   "FND_APP_PROFILE_OPTION.ApplicationId": "<APPLICATION_ID>", "LevelName": "SITE", "LevelValue": "SITE",
   "ProfileOptionValue": "<VALUE>"}]}
```

- All three in the SAME package (level and value are children of the option).
- Leave `SqlValidation`, `EndDateActive` and who/date columns empty (VERIFIED; no list of values).
- Oracle adds the PRODUCT and USER level rows itself, disabled (VERIFIED).

```bash
python3 <GF_SCRIPTS>/build_fsm_package.py --export <RUN>/before.zip --rows <RUN>/rows.json \
  --prefix <YOUR_TEST_PREFIX> --out <RUN>/load.zip
```

## Import

```bash
python3 <GF_SCRIPTS>/gf_import.py --task-code AP_MANAGE_PAYABLES_PROFILE_OPTIONS --zip <RUN>/load.zip --run <RUN> --label imp1
```

Look for (VERIFIED): "Detail Object: ProfileOptionSD.xml ... A total of 3 rows were processed. 0 rows of them
failed" and "Total Objects Failed: 0". Keep the ProcessId. If the connection drops after the import started,
do NOT import again: wait 2 minutes and run the REST check of step 3.

## Read back

```bash
python3 <GF_SCRIPTS>/gf_export.py --task-code AP_MANAGE_PAYABLES_PROFILE_OPTIONS --run <RUN> --label after
python3 <GF_SCRIPTS>/compare_fsm_exports.py --before <RUN>/before.zip --after <RUN>/after.zip --prefix <YOUR_TEST_PREFIX>
python3 <GF_SCRIPTS>/rest_read.py --endpoint /fscmRestApi/resources/<REST_VER>/profileOptions \
  --q "ProfileOptionName='<OPTION>'" --fields ProfileOptionName,ApplicationShortName,UserProfileOptionName \
  --out <RUN>/rest_readback.json
```

Pass (VERIFIED) = option `added 1`, value `added 1`, level `added 3` (SITE yours, PRODUCT and USER by Oracle),
all `removed/changed 0`, `RESULT: OK - only prefix rows added, nothing removed or changed`, and REST
`profileOptions` returns 1 item (ApplicationShortName AP).

## Rules and limits

- New options only; never re-send or change an existing option, level or value; never load the full export.
- A new option is read by nothing unless someone codes against it, so a test option affects nobody.

## Worked example (sitting 2)

- `FSCRT_AK_GF_PO1`, SITE value `Y`: ProcessId 100004743457728, 3 rows processed, 0 failed; compare option
  1 -> 2, value 1 -> 2, level 3 -> 6, removed/changed 0; REST profileOptions 1 item (VERIFIED).
