# Manage Funds Capture Payment Methods (IBY_MANAGE_FUNDS_CAPTURE_PAYMENT_METHODS): create a funds capture payment method by FSM CSV import

## What it is and when to use
A funds capture payment method (payment channel) is a way customers pay you, such as cash, check or bank transfer,
with the attributes that apply to it. Use this skill to create a NEW, user-defined payment method through the setup
task's FSM CSV import, with no screen work. It never changes a seeded method. Oracle has no public REST resource for
funds capture payment methods: the FSM export is the read-back. VERIFIED

## Placeholders
| Placeholder | Meaning |
|---|---|
| `<FSCR_ROOT>` | the FSCR folder (it holds `core/`, `shared/`) |
| `<SKILL_DIR>` | this skill's folder (it holds `scripts/`) |
| `<RUN>` | an empty run folder OUTSIDE any git repository (exports and logs contain user names) |
| `<PREFIX>` | your test prefix, for example `FSCRT_AB_GF_` |
| `<CODE>` | the new method code (PaymentChannelCode), starting with `<PREFIX>`, upper case and underscores, at most 15 characters (only 15 was tried) |
| `<NAME>` | the method name, for example `<CODE> test method` |
| `<MODEL>` | an existing method to copy the instrument type and attributes from, for example `CASH` |
| `<START>` | start date, `YYYY-MM-DD` |

Run every command from `<FSCR_ROOT>`. `python` below means your Python 3 command (`python` on Windows, `python3` on
Linux and Mac). On Windows set `PYTHONUTF8=1` first. Never print tokens, server addresses or user names; keep every
export and log inside `<RUN>`, and filter command output that shows file paths before you share it.

## Sign-in
Use FSCR's PKCE sign-in (`core/getting-started/onboarding/SKILL.md`):
`python core/auth/fusion-oauth-authentication/scripts/fusion_login.py --token-cache auto --open-browser`.
The person signs in with their own login. A sign-in lasts about an hour; on 401/403 sign in again and continue.

## Prerequisites
1. None to create. Copy InstrumentType, InstrBillingAddress, InstrSecurityCode and the attribute rows from `<MODEL>`.
   VERIFIED (CASH: instrument MANUAL, 9 attribute rows)

## Export (read only, first)
```
python shared/setup-export/task-level-export/scripts/export_setup_task_csv.py --task-code IBY_MANAGE_FUNDS_CAPTURE_PAYMENT_METHODS --data --wait-seconds 900 --output-dir <RUN>/before --no-open-browser
python <SKILL_DIR>/scripts/inspect_export.py <RUN>/before/<zip> --rows 3
```
`<zip>` is the file named on the export's "Wrote ... .zip" line (the only .zip in `<RUN>/before`). The ZIP also holds
`ASM_SETUP_CSV_METADATA.xml`, which the build step copies unchanged.
The package has 3 CSVs: `IBY_FC_PAYMENT_METHOD.csv` (PaymentChannelCode, PaymentChannelName, StartDate, EndDate,
InstrumentType, SeededFlag ...), `ORA_IBY_FC_PAYMENT_METH_ATTR.csv` (9 attribute rows per method: AttributeCode,
PaymentFlow, PaymentMethodCode, AttributeApplicability, plus the parent's code, name, dates) and
`IBY_FC_PAYMENT_METHOD_TRANSLATION.csv`. VERIFIED Check that `<CODE>` is not already in `IBY_FC_PAYMENT_METHOD.csv`.

## Build rows
Write `<RUN>/rows.json`:
```json
{"IBY_FC_PAYMENT_METHOD.csv": [{"PaymentChannelCode": "<CODE>", "PaymentChannelName": "<NAME>", "StartDate": "<START>",
   "EndDate": "4712-12-31", "InstrumentType": "MANUAL", "SeededFlag": "N", "InstrBillingAddress": "OPTIONAL",
   "InstrSecurityCode": "DISABLED"}],
 "ORA_IBY_FC_PAYMENT_METH_ATTR.csv": [ one row per attribute row of <MODEL>:
   {"IBY_FC_PAYMENT_METHOD.PaymentChannelCode": "<CODE>", "IBY_FC_PAYMENT_METHOD.PaymentChannelName": "<NAME>",
    "IBY_FC_PAYMENT_METHOD.StartDate": "<START>", "IBY_FC_PAYMENT_METHOD.EndDate": "4712-12-31",
    "AttributeCode": "<from MODEL>", "PaymentFlow": "<from MODEL>", "PaymentMethodCode": "<CODE>",
    "AttributeApplicability": "<from MODEL>"} ],
 "IBY_FC_PAYMENT_METHOD_TRANSLATION.csv": [{"IBY_FC_PAYMENT_METHOD.PaymentChannelCode": "<CODE>",
   "IBY_FC_PAYMENT_METHOD.PaymentChannelName": "<NAME>", "IBY_FC_PAYMENT_METHOD.StartDate": "<START>",
   "IBY_FC_PAYMENT_METHOD.EndDate": "4712-12-31", "PaymentChannelCode": "<CODE>", "Language": "US",
   "PaymentChannelName": "<NAME>", "SourceLang": "US"}]}
```
- Write the attribute rows with a small script that reads `<MODEL>`'s rows from `ORA_IBY_FC_PAYMENT_METH_ATTR.csv`
  (filter on `IBY_FC_PAYMENT_METHOD.PaymentChannelCode`) and replaces the parent columns and PaymentMethodCode with
  your values. The parent columns in every child row must equal the method row exactly (code, name, start, end).
  VERIFIED (9 rows from CASH)
- `SeededFlag` `N` marks the method as user-defined. VERIFIED
- Leave audit columns (whichever of CreatedBy, CreationDate, LastUpdatedBy, LastUpdateDate, LastUpdateLogin the CSV
  has) out; the builder leaves them empty and Oracle fills them. VERIFIED

Build the package (it keeps Oracle's metadata file and every CSV header, and holds only your rows; every other CSV
is header only):
```
python <SKILL_DIR>/scripts/build_fsm_package.py --export <RUN>/before/<zip> --rows <RUN>/rows.json --prefix <PREFIX> --out <RUN>/new.zip --max-len PaymentChannelCode=15
```
Never import the full export: an FSM import merges by key and would re-send (and could change) every existing record.

## Import
```
python shared/setup-import/task-level-import/scripts/import_setup_task_csv.py --task-code IBY_MANAGE_FUNDS_CAPTURE_PAYMENT_METHODS --zip-file <RUN>/new.zip --wait-seconds 900 --output-dir <RUN>/import --no-open-browser
python <SKILL_DIR>/scripts/log_summary.py <RUN>/import/<..._process_log.txt>
```
Write down the ProcessId it prints ("Started setup task CSV import process: <ProcessId>"); it is the key to the full
process log saved in `<RUN>/import`. That log also holds the submitter's user name, so never print it whole: read it
only with `log_summary.py`, which shows row counts, totals and row error messages (an early "In progress" line is
normal). Success reads "FundsCapturePaymentMethod ... A total of 1 rows were processed. 0 rows of them failed" and "Total
Objects Failed: 0". VERIFIED
If the connection drops after the import started, do NOT import again: wait 2 minutes and go to Read back.

## Read back
```
python shared/setup-export/task-level-export/scripts/export_setup_task_csv.py --task-code IBY_MANAGE_FUNDS_CAPTURE_PAYMENT_METHODS --data --wait-seconds 900 --output-dir <RUN>/after --no-open-browser
python <SKILL_DIR>/scripts/compare_fsm_exports.py <RUN>/before/<zip> <RUN>/after/<zip> --prefix <PREFIX>
```
Pass = `IBY_FC_PAYMENT_METHOD.csv ... added 1`, `ORA_IBY_FC_PAYMENT_METH_ATTR.csv ... added 9` (for CASH) and the
translation `added 1`, all with `<CODE>`, nothing removed or changed. VERIFIED The compare exits 0 and its last line reads "only prefix rows added, nothing removed or changed". If no
row was added it prints "no rows were added" and "CHECK FAILED": read the failed row's message with `log_summary.py`,
fix one thing, and try again with a new name (a refused row creates nothing).

## Rules and limits
- Create only. A row whose key already exists would update that record: never send one.
- Code length: 15 characters loaded; longer codes were not tried (`--max-len PaymentChannelCode=15`). GUESS for longer codes.
- A new method may appear in payment method lists; end-dating it is an update and is outside this skill. GUESS

## Worked example
Created `FSCRT_AM_GF_PM1` (copy of CASH, MANUAL, 9 attributes): import ProcessId 100004744496329; after-export:
1 method, 9 attributes and 1 translation added, 0 removed or changed. VERIFIED
