# Manage Upstream and Fulfillment Source Systems (DOO_ORCHESTRATION_MANAGE_SOURCE_SYSTEMS) - FSM CSV cannot create a source system (FAILED, read this first)

## What it is and when to use
Order Management setup task **Manage Upstream and Fulfillment Source Systems**. A source system is an upstream
(order capture) or fulfillment system that sends or receives orders. **Status: failed.** The task-level CSV import does
NOT create a new source system (VERIFIED twice). Use this skill only to read the setup (export) and to know why the
import route fails. Create a test source system in the Setup and Maintenance page instead (see "Next step").

Route tried: FSM CSV. No public REST resource found for source systems.

## Placeholders
| Placeholder | Meaning | Rule |
|---|---|---|
| `<FSCR>` | FSCR repository root (run every command from here) | |
| `<RUN>` | new, empty run folder outside any git repo and outside shared folders (exports hold user names) | |
| `<PREFIX>` | your test prefix, e.g. `FSCRT_XX_GF_` | upper case |
| `<SS>` | the source system code you would create, e.g. `<PREFIX>SS1` | |

## Notes for every run (VERIFIED)
- Use separate empty folders for every export; the compare step expects exactly one ZIP in each. FSCR names its output
  files after the environment, and the package metadata names it too: never list or print file names or the metadata
  file; quote only ProcessIds, codes and counts.
- If a sign-in is still valid (token cache), do not sign in again; sign in only on 401/403.
- `inspect_export.py` hides audit (user-name) columns. Do not print sample rows of this task: instance names and
  descriptions can name real systems; use `--samples 0` and `--find`.

## Sign-in
`python3 core/auth/fusion-oauth-authentication/scripts/fusion_login.py --token-cache auto --open-browser`
(the person signs in in the browser; never type or print a password or token).

## Export (read only, works)
```bash
bash gaps-filled/common-features/scripts/export_task.sh <FSCR> DOO_ORCHESTRATION_MANAGE_SOURCE_SYSTEMS <RUN>/before
python3 gaps-filled/common-features/scripts/inspect_export.py <RUN>/before/*.zip --samples 0
python3 gaps-filled/common-features/scripts/inspect_export.py <RUN>/before/*.zip --find <SS>
```
CSVs (VERIFIED): `ORA_MSC_APPS_DEST_INSTANCE.csv` (the one planning destination system, seeded), `ORA_MSC_APPS_INSTANCE.csv`
(source systems), `ORA_MSC_INSTANCE_ORG.csv` (source system organizations), `ORA_MSC_FLEX_FIELD_MAPPING.csv`.

## Why the import fails (VERIFIED, two tries)
1. Package with only a new `ORA_MSC_APPS_INSTANCE.csv` row: import "Completed successfully", 0 failed, but detail
   `AppsDestInstance` "0 rows were processed" and the after-export shows 0 new rows.
2. Same row plus the seeded destination row copied unchanged as parent (`_copy_parents` on
   `ORA_MSC_APPS_DEST_INSTANCE.csv`): detail `AppsDestInstance` "1 rows were processed. 0 rows of them failed", the
   destination row is unchanged (compare: existing changed or missing 0), and still 0 new source system rows.
3. Both import logs: business object **"Planning Instance": "Data Load Pending ... You must load the data for this
   business object"** and "Total Objects for External Loading: 1"; the source system objects say only "This object was
   already processed". So source system rows need an external data load that the task-level CSV import does not run.
4. The new row was compared column by column with the 8 existing source systems: every column filled in all of them
   is filled in it, and its flags use values that existing rows use. The row content is not the cause.

Do not retry the import: it changes nothing. Never re-send an existing source system or the destination row with any
change.

## Next step (GUESS, not tried)
Create the test source system `<SS>` in Setup and Maintenance > task **Manage Upstream and Fulfillment Source Systems**
(Add row: code `<SS>`, name `<SS> test`, version Other, not enabled for orchestration unless needed), then read it
back with the export above (`--find <SS>` 1 row in `ORA_MSC_APPS_INSTANCE.csv`, compare: existing changed or missing 0).

## Rules and limits
- New records only, with your prefix; never change the destination system or an existing source system.
- Never print tokens, server addresses, environment names or user names; keep exports and logs in `<RUN>`.

## Worked example (VERIFIED live)
`FSCRT_AK_GF_SS1`: try 1 export 100004743513566, import 100004743516265, after-export 100004743514488 (0 new rows).
Try 2 export 100004744482804, import 100004744482857 (AppsDestInstance 1 row, 0 failed), after-export 100004744482874:
0 new rows, existing changed or missing 0.
