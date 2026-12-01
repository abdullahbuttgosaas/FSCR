# Manage Supporting References (XLA_MANAGE_SUPPORTING_REFERENCE) - FSM CSV

## What it is and when to use
A supporting reference is a Subledger Accounting (SLA) object that carries a source value (for example the accounting
date or a payment method) onto subledger journal entry lines, optionally keeping balances by that value. It is defined
once (code, name, flags) and then linked per subledger application, entity and event class to a source. Use this skill
to create a NEW supporting reference through the FSM setup task CSV import. It never updates an existing reference.
A new reference that no journal line rule uses changes no accounting. VERIFIED (loaded and read back live).

## Placeholders
| Placeholder | Meaning | Example |
|---|---|---|
| `<FSCR_ROOT>` | folder that holds AGENTS.md, core/, shared/ | `.` |
| `<PROJECT_ROOT>` | absolute path of an FSCR project with an active, bound Run Book that holds the task "Manage Supporting References" | |
| `<RUN>` | absolute run folder OUTSIDE the FSCR root | |
| `<CODE>` | new supporting reference code, upper case, max 30 characters (GUESS for the limit; 15 used and VERIFIED) | `FSCRT_XX_SR1` |
| `<SOURCE_APP>` | application of the source, copied from the source row you copy (often the same as `<APP>`) | |
| `<NAME>` | display name | `FSCRT_XX_SR1 Test Reference` |
| `<APP>` / `<ENTITY>` / `<EVENT_CLASS>` / `<SOURCE>` | subledger application short name, entity, event class and source code of the detail row; copy them from a working reference | `FA` / `TRANSACTIONS` / `ADDITIONS` / `ACCOUNTING_DATE` |

Run every command from `<FSCR_ROOT>` with `python3` (on Windows: `python`). Helper scripts: `gaps-filled/common-features/scripts/`.
First create the run folder: `mkdir -p <RUN>`. One export ZIP per folder (`<RUN>/before/*.zip`, `<RUN>/after/*.zip`);
its file name holds the environment name, which the export command also prints: never share either.

## Sign-in
If a cached token still works (`--token-cache auto`), skip this. Otherwise:
`python3 core/auth/fusion-oauth-authentication/scripts/fusion_login.py --token-cache auto --open-browser` (own login; about one hour).

## Prerequisites
1. At least one working supporting reference in the before export to copy the detail row from (application, entity,
   event class, source). Easiest: copy the VALUES of an existing reference's detail row (application, entity, event class, source) into rows for your NEW code. Never re-send the existing reference's own rows (that would update it). VERIFIED.
2. Import route: an FSCR project with an active Run Book that holds the task "Manage Supporting References".
No other setup is needed: the source (`SourceCode`) and event class are seeded subledger objects.

## Export (read-only)
`python3 shared/setup-export/fsm-csv-export/scripts/fsm_csv_export.py --scope task --task-code XLA_MANAGE_SUPPORTING_REFERENCE --token-cache auto --wait-seconds 400 --output-dir <RUN>/before --no-open-browser`
Files (VERIFIED):
- `XLA_SR_DEFINITION_HEADER.csv`: one row per reference. Key `SupportingReferenceCode` + `AmbContextCode` (`DEFAULT`).
  Flags: `EnabledFlag`, `BalancingFlag` (= maintain balances), `YearEndCarryForwardCode`; `SupportingReferenceTypeCode` `C`.
- `XLA_SR_DEFINITION_HEADER_TRANSLATION.csv`: one row per reference and language (`Language` / `SourceLang` `US`).
- `XLA_SR_DEFINITION_DETAIL.csv`: one row per reference + application + entity + event class, with the source
  (`SourceCode`, `SourceTypeCode` `S`, `SourceApplicationShortName`). Parent column `XLA_SR_DEFINITION_HEADER.SupportingReferenceCode`.
Show rows with `python3 gaps-filled/common-features/scripts/inspect_export.py <RUN>/before/*.zip --rows 3` (hides CreatedBy/LastUpdatedBy).

## Name check (right after the export)
`python3 gaps-filled/common-features/scripts/inspect_export.py <RUN>/before/*.zip --match <CODE>` prints no `row:` line.
If it does, the code exists: pick another one (a row with an existing key would update that reference).

## Build rows (JSON)
Copy one working reference with its detail row(s); change only the code, name and description; keep application,
entity, event class and source. Set `BalancingFlag` = `N` (no balances maintained) and `EnabledFlag` = `N` (a disabled
test reference; VERIFIED accepted). Leave who-columns empty. `<RUN>/rows.json`:
```json
{
 "XLA_SR_DEFINITION_HEADER.csv": [
  {"SupportingReferenceCode": "<CODE>", "AmbContextCode": "DEFAULT", "BalancingFlag": "N", "Description": "<NAME>",
   "DisplayOrder": "1", "EnabledFlag": "N", "Name": "<NAME>", "SupportingReferenceTypeCode": "C", "YearEndCarryForwardCode": "N"}
 ],
 "XLA_SR_DEFINITION_HEADER_TRANSLATION.csv": [
  {"XLA_SR_DEFINITION_HEADER.SupportingReferenceCode": "<CODE>", "AmbContextCode": "DEFAULT", "Description": "<NAME>",
   "Language": "US", "Name": "<NAME>", "SourceLang": "US", "SupportingReferenceCode": "<CODE>", "SupportingReferenceTypeCode": "C"}
 ],
 "XLA_SR_DEFINITION_DETAIL.csv": [
  {"XLA_SR_DEFINITION_HEADER.SupportingReferenceCode": "<CODE>", "EntityCode": "<ENTITY>", "EventClassCode": "<EVENT_CLASS>",
   "SupportingReferenceCode": "<CODE>", "ApplicationShortName": "<APP>", "AmbContextCode": "DEFAULT", "SourceCode": "<SOURCE>",
   "SourceTypeCode": "S", "SourceOriginCode": "", "SupportingReferenceTypeCode": "C", "SourceApplicationShortName": "<SOURCE_APP>"}
 ]
}
```
Copy every detail row of the reference you copy (one per event class), each with `<CODE>`.
`python3 gaps-filled/common-features/scripts/build_fsm_package.py --export <RUN>/before/*.zip --rows <RUN>/rows.json --prefix <CODE> --stamp-now --max-len 30 --out <RUN>/sr.zip`
Expected: `WROTE ...: XLA_SR_DEFINITION_HEADER.csv=1 rows, XLA_SR_DEFINITION_HEADER_TRANSLATION.csv=1 rows, XLA_SR_DEFINITION_DETAIL.csv=1 rows`.

## Import
Check the ZIP: `python3 gaps-filled/common-features/scripts/inspect_export.py <RUN>/sr.zip --match <CODE>` shows only your rows
(one per CSV; no existing code).
`python3 gaps-filled/common-features/scripts/gf_import.py --zip <RUN>/sr.zip --project-root <PROJECT_ROOT> --task-name "Manage Supporting References" --run-dir <RUN>/import`
No typing needed. Expected (VERIFIED): status contains `Succeeded` (written with an icon), `total` 2, `loaded` 2, `failed` 0,
log `Detail Object: SupportingReference. Status: Completed successfully ... 1 rows were processed. 0 rows of them failed`.
Keep `fsm_process_id`. Never import the same ZIP twice; if the connection drops after the upload, wait 2 minutes and
check with a new export.

## Read back
1. `python3 shared/setup-export/fsm-csv-export/scripts/fsm_csv_export.py --scope task --task-code XLA_MANAGE_SUPPORTING_REFERENCE --token-cache auto --wait-seconds 400 --output-dir <RUN>/after --no-open-browser`
2. `python3 gaps-filled/common-features/scripts/compare_fsm_exports.py --before <RUN>/before/*.zip --after <RUN>/after/*.zip --prefix <CODE>`
   The last line must be `SUMMARY added_prefix_rows=3 removed_or_changed_existing_rows=0 -> PASS`
   (1 header + 1 translation + 1 detail; add one per extra detail row).
3. `python3 gaps-filled/common-features/scripts/inspect_export.py <RUN>/after/*.zip --match <CODE>` shows `EnabledFlag` `N`,
   `BalancingFlag` `N`. VERIFIED.
No REST resource for supporting references was used (none known; GUESS); the export is the proof.

## Rules and limits
- New references only, never re-send an existing reference's rows (FSM merges by key = update).
- Keep `BalancingFlag` = `N`: maintaining balances by supporting reference creates balances once a journal line rule uses
  it and cannot be cleanly undone. Keep the reference disabled and unused by any journal line rule: then it changes nothing.
- Codes: upper case, no spaces; 30 characters maximum is GUESS (Oracle limit not tested), checked by `--max-len 30`.
- No delete through this route.
- Keep `<RUN>` private; never print tokens, server addresses or user names.

## Worked example
Copied a working FA reference (TRANSACTIONS / ADDITIONS / ACCOUNTING_DATE), code `FSCRT_SS_GF_SR1`, BalancingFlag N,
EnabledFlag N -> FSM ProcessId 4503428, Succeeded 2/2 (first try); compare
`SUMMARY added_prefix_rows=3 removed_or_changed_existing_rows=0 -> PASS`.
