# Manage User-Defined Formulas (ORA_XLA_MANAGE_FORMULA) - FSM CSV

## What it is and when to use
A user-defined formula (Subledger Accounting) computes a value from sources, constants and functions, for example
"IF Invoice Amount >= 10000 THEN 'High Value Invoice' ELSE 'Low Value Invoice'". Formulas are used in account rules,
description rules, mapping sets and journal line rules of a subledger application (AP, AR, CJM ...). Use this skill to
create a NEW formula through the FSM setup task CSV import, by copying a working formula (round trip). It never updates
an existing formula. A new formula that no rule uses changes no accounting. VERIFIED (loaded and read back live).

## Placeholders
| Placeholder | Meaning | Example |
|---|---|---|
| `<FSCR_ROOT>` | folder that holds AGENTS.md, core/, shared/ | `.` |
| `<PROJECT_ROOT>` | absolute path of an FSCR project with an active, bound Run Book that holds the task "Manage User-Defined Formulas" | |
| `<RUN>` | absolute run folder OUTSIDE the FSCR root | |
| `<SRC_CODE>` | FormulaCode of a working formula in the before export (copy source) | `INVOICE_VALUE_CLASS` |
| `<NEW_CODE>` | your new formula code: upper case, letters/digits/underscore, at most 30 characters | `MYCO_FO1` |

Run every command from `<FSCR_ROOT>` with `python3` (on Windows: `python`). Helper scripts: `gaps-filled/common-features/scripts/`.
First create the run folder: `mkdir -p <RUN>`. One export ZIP per folder (`<RUN>/before/*.zip`, `<RUN>/after/*.zip`); its
name holds the environment name, which the export command also prints: never share either.

## Sign-in
If a cached token still works (`--token-cache auto`), skip this. Otherwise:
`python3 core/auth/fusion-oauth-authentication/scripts/fusion_login.py --token-cache auto --open-browser` (own login; about one hour).

## Prerequisites
1. A working formula to copy, in the before export (next section). Its application (`ApplicationShortName`), entity
   (`EntityCode`), event class (`EventClassCode`) and any sources it reads (`ORA_SUBLEDGER_FORMULA_SOURCE.csv`) already
   exist and are valid, so the copy needs no new IDs. Keep the application, entity, event class and sources unchanged. VERIFIED.
2. Import route: an FSCR project with an active Run Book that holds the task "Manage User-Defined Formulas".
No REST resource for user-defined formulas was found; the export is the read path. GUESS (not searched exhaustively).

## Export (read-only)
`python3 shared/setup-export/fsm-csv-export/scripts/fsm_csv_export.py --scope task --task-code ORA_XLA_MANAGE_FORMULA --token-cache auto --wait-seconds 400 --output-dir <RUN>/before --no-open-browser`
Files (VERIFIED), all keyed by `ApplicationShortName` + `FormulaOriginCode` + `FormulaCode`:
| CSV | One row per | Key columns |
|---|---|---|
| `ORA_XLA_FORMULA.csv` | formula (header: name, data type, entity, event class, `FormulaString`) | `ApplicationShortName`, `FormulaOriginCode`, `FormulaCode` |
| `ORA_XLA_FORMULA_TRANSLATION.csv` | formula and language | `ORA_XLA_FORMULA.*` + `Language` |
| `ORA_SUBLEDGER_FORMULA_DETAIL.csv` | expression line (IF / THEN / ELSE ...) | `ORA_XLA_FORMULA.*` + `UserSequence` |
| `ORA_SUBLEDGER_FORMULA_SOURCE.csv` | source the formula reads | `ORA_XLA_FORMULA.*` + source columns |
Show rows with `python3 gaps-filled/common-features/scripts/inspect_export.py <RUN>/before/*.zip --rows 3` (hides CreatedBy/LastUpdatedBy/LastUpdateLogin).
`FormulaOriginCode` = `C` (customer) on user formulas.

## Name check (right after the export)
`python3 gaps-filled/common-features/scripts/inspect_export.py <RUN>/before/*.zip --match <NEW_CODE>` prints no `row:` line.
If it prints one, the code is taken: pick another (a second row with the same key would UPDATE that formula).

## Build rows (copy a working formula, rename it)
Copy every row of `<SRC_CODE>` from all four CSVs, empty the who-columns, and change only the formula code (in all four
CSVs, so the child rows hang under the new formula), Name and Description. Keep application, entity, event class,
data type, `FormulaString`, `PostfixExpr`/`InfixExpr` and sources unchanged.
```python
import zipfile, glob, csv, io, json
R, OLD, NEW = "<RUN>", "<SRC_CODE>", "<NEW_CODE>"
z = zipfile.ZipFile(glob.glob(R + "/before/*.zip")[0])
def rd(n): return list(csv.DictReader(io.StringIO(z.read(n).decode("utf-8-sig"))))
WHO = ("CreatedBy", "LastUpdatedBy", "LastUpdateLogin", "CreationDate", "LastUpdateDate")
out = {}
for n, key in (("ORA_XLA_FORMULA.csv", "FormulaCode"),
               ("ORA_XLA_FORMULA_TRANSLATION.csv", "ORA_XLA_FORMULA.FormulaCode"),
               ("ORA_SUBLEDGER_FORMULA_DETAIL.csv", "ORA_XLA_FORMULA.FormulaCode"),
               ("ORA_SUBLEDGER_FORMULA_SOURCE.csv", "ORA_XLA_FORMULA.FormulaCode")):
    out[n] = []
    for r in rd(n):
        if r[key] != OLD:
            continue
        r = dict(r)
        for k in WHO: r[k] = ""
        r[key] = NEW
        if "Name" in r: r["Name"] = NEW
        if "Description" in r: r["Description"] = NEW + " test formula, not used by any rule"
        out[n].append(r)
json.dump(out, open(R + "/rows.json", "w"), indent=1)
```
If the copied formula has no source rows (a formula of constants only), `ORA_SUBLEDGER_FORMULA_SOURCE.csv` stays empty: fine.
`python3 gaps-filled/common-features/scripts/build_fsm_package.py --export <RUN>/before/*.zip --rows <RUN>/rows.json --prefix <NEW_CODE> --stamp-now --max-len 30 --out <RUN>/formula.zip`

## Import
Check the ZIP: `python3 gaps-filled/common-features/scripts/inspect_export.py <RUN>/formula.zip --rows 5` shows only rows
with `<NEW_CODE>` (1 formula, 1 translation, the detail lines, the source lines).
`python3 gaps-filled/common-features/scripts/gf_import.py --zip <RUN>/formula.zip --project-root <PROJECT_ROOT> --task-name "Manage User-Defined Formulas" --run-dir <RUN>/import`
No typing needed. Expected (VERIFIED): status contains `Succeeded` (written with an icon), failed `0`; the log says
"Detail Object: Formula ... A total of 1 rows were processed. 0 rows of them failed" (the formula is counted once, child
rows load with it; `total`/`loaded` showed 3 objects). Keep `fsm_process_id`. Never import the same ZIP twice.

## Read back
1. `python3 shared/setup-export/fsm-csv-export/scripts/fsm_csv_export.py --scope task --task-code ORA_XLA_MANAGE_FORMULA --token-cache auto --wait-seconds 400 --output-dir <RUN>/after --no-open-browser`
2. `python3 gaps-filled/common-features/scripts/compare_fsm_exports.py --before <RUN>/before/*.zip --after <RUN>/after/*.zip --prefix <NEW_CODE>`
   The last line must be `SUMMARY added_prefix_rows=<N> removed_or_changed_existing_rows=0 -> PASS`, where `<N>` = all
   rows in rows.json (VERIFIED: 1 formula + 1 translation + 3 detail + 1 source = `added_prefix_rows=6`).
3. `python3 gaps-filled/common-features/scripts/inspect_export.py <RUN>/after/*.zip --match <NEW_CODE>` shows the rows.

## Rules and limits
- New formulas only. Never put an existing formula's rows in the ZIP (the import merges by key = update).
- Code: upper case, at most 30 characters (Subledger Accounting code limit; `--max-len 30` enforces it). A 15-character
  code loaded fine (VERIFIED); longer codes are GUESS.
- `EnabledFlag` = `N` in the load was stored as `Y` (VERIFIED): the import enables the formula. That is harmless as long as
  no account, description or mapping rule uses it (`AssignedToJers` = `N`, keep it so).
- To change the logic, edit `FormulaString` and the matching detail rows together (`PostfixExpr` is Oracle's compiled
  form, `InfixExpr` the readable form). Only an exact copy was tested; edited expressions are GUESS.
- No delete through this route. Keep `<RUN>` private; never print tokens, server addresses or user names.

## Worked example
Copied AP formula `INVOICE_VALUE_CLASS` (character, entity AP_INVOICES, event class INVOICES, source AI_INVOICE_AMOUNT)
as `FSCRT_SS_GF_FO1` -> FSM ProcessId 4503429, Succeeded, 0 failed; compare PASS (`added_prefix_rows=6`, 0 changed).
