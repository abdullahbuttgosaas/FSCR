# Manage Accepted Credit Card Brands (IBY_MANAGE_ACCEPTED_CREDIT_CARD_BRANDS): create a credit card brand by FSM CSV import

## What it is and when to use
A credit card brand (card issuer) is one of the card types Oracle Payments can accept for funds capture, with its
authorization validity period and check-digit setting. Use this skill to create a NEW brand through the setup task's
FSM CSV import, with no screen work. It never changes an existing brand. Oracle has no public REST resource for card
brands: the FSM export is the read-back. VERIFIED

## Placeholders
| Placeholder | Meaning |
|---|---|
| `<FSCR_ROOT>` | the FSCR folder (it holds `core/`, `shared/`) |
| `<SKILL_DIR>` | this skill's folder (it holds `scripts/`) |
| `<RUN>` | an empty run folder OUTSIDE any git repository (exports and logs contain user names) |
| `<PREFIX>` | your test prefix, for example `FSCRT_AB_GF_` |
| `<CODE>` | the new brand code (CardIssuerCode), starting with `<PREFIX>`, upper case and underscores, at most 15 characters (only 15 was tried) |
| `<NAME>` | the brand name (CardIssuerName), for example `<CODE> test brand` |

Run every command from `<FSCR_ROOT>`. `python` below means your Python 3 command (`python` on Windows, `python3` on
Linux and Mac). On Windows set `PYTHONUTF8=1` first. Never print tokens, server addresses or user names; keep every
export and log inside `<RUN>`, and filter command output that shows file paths before you share it.

## Sign-in
Use FSCR's PKCE sign-in (`core/getting-started/onboarding/SKILL.md`):
`python core/auth/fusion-oauth-authentication/scripts/fusion_login.py --token-cache auto --open-browser`.
The person signs in with their own login. A sign-in lasts about an hour; on 401/403 sign in again and continue.

## Prerequisites
1. None to create. A brand is stand-alone. VERIFIED
2. Card number ranges (`ORA_IBY_CREDIT_CARD__ISSUER_RANGE.csv`, prefix and length per brand) are optional; this
   skill sends none. GUESS (ranges were not tested)

## Export (read only, first)
```
python shared/setup-export/task-level-export/scripts/export_setup_task_csv.py --task-code IBY_MANAGE_ACCEPTED_CREDIT_CARD_BRANDS --data --wait-seconds 900 --output-dir <RUN>/before --no-open-browser
python <SKILL_DIR>/scripts/inspect_export.py <RUN>/before/<zip> --rows 3
```
`<zip>` is the file named on the export's "Wrote ... .zip" line (the only .zip in `<RUN>/before`). The ZIP also holds
`ASM_SETUP_CSV_METADATA.xml`, which the build step copies unchanged.
The package has 3 CSVs: `IBY_CREDIT_CARD_BRAND.csv` (CardIssuerCode, CardIssuerName, AuthorizationValidityPeriod,
CardIssuerAcceptedFlag, DigitCheckFlag, Description, Code), `IBY_CREDIT_CARD_BRAND_TRANSLATION.csv` (keyed by the
brand's code, validity period and name) and `ORA_IBY_CREDIT_CARD__ISSUER_RANGE.csv`. VERIFIED Check that `<CODE>` is
not already in `IBY_CREDIT_CARD_BRAND.csv`.

## Build rows
Write `<RUN>/rows.json`:
```json
{"IBY_CREDIT_CARD_BRAND.csv": [{"CardIssuerCode": "<CODE>", "AuthorizationValidityPeriod": "21",
   "CardIssuerName": "<NAME>", "CardIssuerAcceptedFlag": "N", "DigitCheckFlag": "Y"}],
 "IBY_CREDIT_CARD_BRAND_TRANSLATION.csv": [{"IBY_CREDIT_CARD_BRAND.CardIssuerCode": "<CODE>",
   "IBY_CREDIT_CARD_BRAND.AuthorizationValidityPeriod": "21", "IBY_CREDIT_CARD_BRAND.CardIssuerName": "<NAME>",
   "CardIssuerCode": "<CODE>", "CardIssuerName": "<NAME>", "Language": "US", "SourceLang": "US"}]}
```
- The translation row repeats the parent's code, validity period and name in its three `IBY_CREDIT_CARD_BRAND.`
  columns; they must match the brand row exactly. VERIFIED
- `CardIssuerAcceptedFlag` `N` creates the brand as not accepted, so no payment process offers it. VERIFIED (N)
- 21 days is the validity period seen on the seeded brands. VERIFIED
- Leave audit columns (whichever of CreatedBy, CreationDate, LastUpdatedBy, LastUpdateDate, LastUpdateLogin the CSV
  has) out; the builder leaves them empty and Oracle fills them. VERIFIED

Build the package (it keeps Oracle's metadata file and every CSV header, and holds only your rows; every other CSV
is header only):
```
python <SKILL_DIR>/scripts/build_fsm_package.py --export <RUN>/before/<zip> --rows <RUN>/rows.json --prefix <PREFIX> --out <RUN>/new.zip --max-len CardIssuerCode=15
```
Never import the full export: an FSM import merges by key and would re-send (and could change) every existing record.

## Import
```
python shared/setup-import/task-level-import/scripts/import_setup_task_csv.py --task-code IBY_MANAGE_ACCEPTED_CREDIT_CARD_BRANDS --zip-file <RUN>/new.zip --wait-seconds 900 --output-dir <RUN>/import --no-open-browser
python <SKILL_DIR>/scripts/log_summary.py <RUN>/import/<..._process_log.txt>
```
Write down the ProcessId it prints ("Started setup task CSV import process: <ProcessId>"); it is the key to the full
process log saved in `<RUN>/import`. That log also holds the submitter's user name, so never print it whole: read it
only with `log_summary.py`, which shows row counts, totals and row error messages (an early "In progress" line is
normal). Success reads "CreditCardBrand ... A total of 1 rows were processed. 0 rows of them failed" and "Total Objects
Failed: 0". VERIFIED
If the connection drops after the import started, do NOT import again: wait 2 minutes and go to Read back.

## Read back
```
python shared/setup-export/task-level-export/scripts/export_setup_task_csv.py --task-code IBY_MANAGE_ACCEPTED_CREDIT_CARD_BRANDS --data --wait-seconds 900 --output-dir <RUN>/after --no-open-browser
python <SKILL_DIR>/scripts/compare_fsm_exports.py <RUN>/before/<zip> <RUN>/after/<zip> --prefix <PREFIX>
```
Pass = `IBY_CREDIT_CARD_BRAND.csv ... added 1` and the translation file `added 1`, both with `<CODE>`, nothing
removed or changed. VERIFIED The compare exits 0 and its last line reads "only prefix rows added, nothing removed or changed". If no
row was added it prints "no rows were added" and "CHECK FAILED": read the failed row's message with `log_summary.py`,
fix one thing, and try again with a new name (a refused row creates nothing).

## Rules and limits
- Create only. A row whose key already exists would update that record: never send one.
- Code length: 15 characters loaded; longer codes were not tried (`--max-len CardIssuerCode=15`). GUESS for longer codes.

## Worked example
Created `FSCRT_AM_GF_CB1` (not accepted, 21 days): import ProcessId 100004743538513; after-export: 1 brand and 1
translation added, 0 removed or changed. VERIFIED
