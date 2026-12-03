# Manage Pricing Process Assignments (ORA_QP_MANAGE_PRICING_PROCESS_ASSIGNMENTS) - assign a pricing algorithm to a pricing operation by FSM CSV (WRITTEN, NOT TESTED: unsafe)

## What it is and when to use
Order Management (Pricing) setup task **Manage Pricing Process Assignments**. An assignment says which pricing
algorithm runs for a pricing operation (for example pricing a sales order). **It was not loaded**: an assignment
changes the algorithm used for that operation by everyone in the environment, and the import cannot remove it again
(see "Why it is unsafe"). Use it only in an environment of your own.

Route: FSM CSV. REST resource `pricingProcessAssignments` exists for reading (VERIFIED, sitting 3):
```bash
python3 gaps-filled/common-features/scripts/rest_read.py /fscmRestApi/resources/11.13.18.05/pricingProcessAssignments --fields PricingOperationCode,AlgorithmName,SeededFlag --limit 100
```
In the worked example it returned 8 rows, **one seeded assignment for each of the 8 pricing operations**
(SeededFlag true), e.g. PRICE_SALES_TRANSACTIONS -> Price Sales Transactions. Its describe lists no custom actions.

## Placeholders
| Placeholder | Meaning | Rule |
|---|---|---|
| `<FSCR>` | FSCR repository root (run every command from here) | |
| `<RUN>` | new, empty run folder outside any git repo and outside shared folders | |
| `<PREFIX>` | your test prefix, e.g. `FSCRT_XX_GF_` | upper case |
| `<OPERATION>` | pricing operation code | one of the 8 seeded codes the REST GET returns (VERIFIED); every one already has a seeded assignment |
| `<ALGORITHM>` | name of an algorithm of your own, e.g. `<PREFIX>ALG1` (made in the pricing administrator work area, Manage Algorithms) | must exist and be published (GUESS) |

## Notes for every run (VERIFIED)
- Use separate empty folders for every export. Never list or print the file names in `<RUN>` or the metadata XML;
  quote only ProcessIds, codes and counts.

## Sign-in
`python3 core/auth/fusion-oauth-authentication/scripts/fusion_login.py --token-cache auto --open-browser`
(the person signs in in the browser; never type or print a password or token). On 401/403 sign in again.

## Export (read only, VERIFIED)
```bash
bash gaps-filled/common-features/scripts/export_task.sh <FSCR> ORA_QP_MANAGE_PRICING_PROCESS_ASSIGNMENTS <RUN>/before
python3 gaps-filled/common-features/scripts/inspect_export.py <RUN>/before/*.zip --samples 0
```
One CSV (VERIFIED): `ORA_QP_PRICING_PROCESS_ASSIGNMENT.csv` (PricingOperationCode, AlgorithmName, SeededFlag). In the
worked example it had **0 rows**: no custom assignment exists, so every operation uses Oracle's seeded algorithm
(the seeded assignments are not exported; VERIFIED by the REST GET above, which shows 8 seeded rows).

## Load (NOT RUN; GUESS)
```json
{"ORA_QP_PRICING_PROCESS_ASSIGNMENT.csv": [{"PricingOperationCode": "<OPERATION>", "AlgorithmName": "<ALGORITHM>",
  "SeededFlag": "N"}]}
```
Build with `build_fsm_package.py --export <RUN>/before/*.zip --rows <RUN>/rows.json --prefix <PREFIX> --out ...`,
import with `import_task.sh <FSCR> ORA_QP_MANAGE_PRICING_PROCESS_ASSIGNMENTS ...`, read the log with
`read_import_log.py`, read back with a second export and `compare_fsm_exports.py` (expect 1 new row).

## Why it is unsafe (reason for status written)
- The row is new, but it **changes a setting other people's work uses** (rule (b)): pricing operations are shared and
  seeded, there is no `<PREFIX>` operation of your own, and while the assignment exists every price calculation of
  that operation, for every user, runs your algorithm instead of the seeded one.
- Every operation already has a seeded assignment (VERIFIED by REST), so a new row either replaces the seeded
  algorithm of a shared operation or adds a second one for it; there is no free operation of your own.
- An algorithm of your own is needed first, and none can be created here: no CSV task in this module and no REST
  resource (VERIFIED: `pricingAlgorithms` and `algorithms` return 404).
- It **cannot be put back** by the CSV import: an import adds or updates rows and has no delete (GUESS from every
  import seen in this module), and the export holds no old value to restore (0 rows). Removing it needs the setup page.

## What would make it safe
An environment used only by you; or a pricing operation that only your own test transactions use (none known); or a
proven way to remove the assignment again (for example a page delete, tried and then proven by an export with 0 rows).

## Rules and limits
- Never load an assignment in a shared environment. Never point an operation at someone else's algorithm.
- Never print tokens, server addresses or user names; keep exports and logs in `<RUN>`.

## Worked example (export only, VERIFIED live)
Export ProcessId 100004743528063: `ORA_QP_PRICING_PROCESS_ASSIGNMENT.csv` 0 rows. Nothing was imported.
