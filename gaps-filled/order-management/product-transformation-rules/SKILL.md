# Manage Product Transformation Rules (DOO_MANAGE_TRANSFORMATION_RULES) - FSM CSV route for the shared rule dictionary (WRITTEN, NOT TESTED: unsafe)

## What it is and when to use
Order Management (Orders) setup task **Manage Product Transformation Rules**. Product transformation rules (and,
in the same package, pretransformation, process assignment, external interface and approval rules) are Oracle
Business Rules kept in **one shared rule dictionary**. This skill describes how the dictionary moves through FSCR's
task-level CSV export/import. **It was not loaded**: an import overwrites the shared dictionary that every order of
every user goes through (see "Why it is unsafe"). Use it to read the rules (export) and, only in an environment of your
own, to move a dictionary.

Route: FSM CSV. No public REST resource found.

## Placeholders
| Placeholder | Meaning | Rule |
|---|---|---|
| `<FSCR>` | FSCR repository root (run every command from here) | |
| `<RUN>` | new, empty run folder outside any git repo and outside shared folders (exports hold user names) | |
| `<PREFIX>` | your test prefix, e.g. `FSCRT_XX_GF_` | upper case |

## Notes for every run (VERIFIED)
- Use separate empty folders for every export; the compare step expects exactly one ZIP in each. Never list or print
  the file names in `<RUN>` or the metadata XML (they name the environment); quote only ProcessIds, codes and counts.
- Never print the `RuleDictionary` cell: it is a long XML document (7452 characters in the worked example).

## Sign-in
`python3 core/auth/fusion-oauth-authentication/scripts/fusion_login.py --token-cache auto --open-browser`
(the person signs in in the browser; never type or print a password or token). On 401/403 sign in again.

## Export (read only, VERIFIED)
```bash
bash gaps-filled/common-features/scripts/export_task.sh <FSCR> DOO_MANAGE_TRANSFORMATION_RULES <RUN>/before
python3 gaps-filled/common-features/scripts/inspect_export.py <RUN>/before/*.zip --samples 0
```
Four CSVs (VERIFIED), each with one row and the same columns `RuleDictionaryName, RuleDictionaryVersion,
RuleDictionaryId, RuleDictionary, RuleDictionaryOwner`: `DOO_TRANSFORMATION_RULES.csv`,
`DOO_PROCESS_ASSIGNMENT_RULES.csv`, `ORA_DOO_EXTERNAL_INTERFACE.csv`, `ORA_FOM_ORDER_APPROVAL_RULE.csv`. In the worked
example all four rows held dictionary `ProdTransform` version 1. A rule is not a row: it lives inside the XML of the
`RuleDictionary` cell, so there is no record of your own to add.

## Load (NOT RUN; GUESS from the package layout)
1. Copy the exported row of the dictionary, edit its `RuleDictionary` XML (add a rule whose condition can only match
   your own test data, e.g. an item named with `<PREFIX>`), and keep name, version and id unchanged.
2. Build a package with that one row (`build_fsm_package.py` refuses it: the row holds no `<PREFIX>` value, by design).
3. Import with `import_task.sh <FSCR> DOO_MANAGE_TRANSFORMATION_RULES ...`, read the log with `read_import_log.py`.
4. Read back by export and compare; the dictionary row will show as changed.
5. Restore: import the first export's row unchanged, export again and prove it equals the first export.

## Why it is unsafe (reason for status written)
- The load **overwrites an existing shared record** (the one dictionary row; rule (a) of the unsafe rule). The
  dictionary is used by the transformation, pretransformation, process assignment and approval rules of every order
  in the environment.
- Test-and-restore is not proven possible: it is unknown whether the import keeps the dictionary version and id or
  creates a new version (GUESS), so the restore may not give back an identical record; and between load and restore,
  other people's orders would run through the changed dictionary.
- No new `<PREFIX>` record can be created: rules are not rows.

## What would make it safe
An environment (or pod) used only by you, or the agreement of the dictionary's owner for a short test-and-restore
window, plus one round trip first (re-import the exported row unchanged and prove the after-export equals the before
export) to show that a restore gives back an identical record.

## Rules and limits
- Never import this package in a shared environment without that agreement. Never print the dictionary XML.
- Never print tokens, server addresses or user names; keep exports and logs in `<RUN>`.

## Worked example (export only, VERIFIED live)
Export ProcessId 100004744484648: 4 CSVs, one `ProdTransform` version 1 row each. Nothing was imported.
