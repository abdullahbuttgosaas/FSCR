# Manage Intercompany Customer Supplier Association (FUN_MANAGE_INTERCOMPANY_CUSTOMER_SUPPLIER_ASSOCIATION) - FSM CSV

## What it is and when to use
For intercompany invoicing, each legal entity is represented by a supplier (in Payables) and a customer account (in
Receivables). This association links a legal entity to that supplier and customer account. Use this skill to add an
association through the FSM setup task CSV import.
Status: WRITTEN, NOT LOADED (unsafe to test on a shared environment, see "Rules and limits"). File and columns are
VERIFIED from a live read-only export; the load steps are GUESS.

## Placeholders
| Placeholder | Meaning | Example |
|---|---|---|
| `<FSCR_ROOT>` | folder that holds AGENTS.md, core/, shared/ | `.` |
| `<PROJECT_ROOT>` | absolute path of an FSCR project with an active, bound Run Book that holds the task "Manage Intercompany Customer Supplier Association" | |
| `<RUN>` | absolute run folder OUTSIDE the FSCR root | |
| `<LE_ID>` | the legal entity's `LegalEntityIdentifier` (legalEntitiesLOV) | |
| `<SUPPLIER_NUMBER>` / `<SUPPLIER_NAME>` | the supplier that stands for the legal entity (must exist) | |
| `<ACCOUNT_NUMBER>` / `<ACCOUNT_NAME>` / `<PARTY_NAME>` | the customer account and its party (must exist) | |

Run every command from `<FSCR_ROOT>` with `python3` (on Windows: `python`). Helper scripts: `gaps-filled/common-features/scripts/`.
First create the run folder: `mkdir -p <RUN>`. One export ZIP per folder; its name holds the environment name: never share it.

## Sign-in
If a cached token still works (`--token-cache auto`), skip this. Otherwise:
`python3 core/auth/fusion-oauth-authentication/scripts/fusion_login.py --token-cache auto --open-browser` (own login; about one hour).

## Prerequisites
1. A legal entity you own (Prerequisite for safety, see Rules): `legalEntitiesLOV` `q=Name='<LE name>'` -> `"count": 1`,
   use `LegalEntityIdentifier`.
2. The supplier and the customer account exist (REST `suppliers` and `/crmRestApi/.../accounts`, read-only; GUESS for the exact
   resources). Create test ones with your prefix only through their own tasks.
3. The legal entity has no association yet: in the export below, `inspect_export.py <RUN>/before/*.zip --match <LE_ID>`
   prints no `row:` line. Otherwise the load would UPDATE it.
4. Import route: an FSCR project with an active Run Book that holds the task.

## Export (read-only)
`python3 shared/setup-export/fsm-csv-export/scripts/fsm_csv_export.py --scope task --task-code FUN_MANAGE_INTERCOMPANY_CUSTOMER_SUPPLIER_ASSOCIATION --token-cache auto --wait-seconds 400 --output-dir <RUN>/before --no-open-browser`
File (VERIFIED): `FUN_IC_CUST_SUPP_MAP.csv` with SupplierNumber, LegalEntityIdentifier, AccountNumber, AccountName,
PartyName, SupplierName, IntercoOrgName (the who-columns hold user names: `inspect_export.py` hides them).

## Build rows (GUESS)
```json
{"FUN_IC_CUST_SUPP_MAP.csv": [{"LegalEntityIdentifier": "<LE_ID>", "SupplierNumber": "<SUPPLIER_NUMBER>", "SupplierName": "<SUPPLIER_NAME>", "AccountNumber": "<ACCOUNT_NUMBER>", "AccountName": "<ACCOUNT_NAME>", "PartyName": "<PARTY_NAME>"}]}
```
Copy the column style of an existing row in the export. `build_fsm_package.py --export <RUN>/before/*.zip --rows <RUN>/rows.json --prefix <LE_ID> --stamp-now --out <RUN>/assoc.zip`

## Import (GUESS)
`python3 gaps-filled/common-features/scripts/gf_import.py --zip <RUN>/assoc.zip --project-root <PROJECT_ROOT> --task-name "Manage Intercompany Customer Supplier Association" --run-dir <RUN>/import`
Expected: status contains `Succeeded`, 1 loaded, 0 failed. Never import twice.

## Read back (GUESS)
Export to `<RUN>/after`; `compare_fsm_exports.py --before <RUN>/before/*.zip --after <RUN>/after/*.zip --prefix <LE_ID>` ends with `-> PASS`.

## Rules and limits
- Unsafe on a shared environment: the association belongs to a legal entity. On the test environment every legal entity
  belongs to someone's setup; adding (or replacing) its supplier and customer changes how that legal entity's intercompany
  invoices are created, and the CSV route cannot remove it.
- An intercompany organization created for a test (intercompany-organizations skill) does not help: the key is the legal
  entity, not the organization (VERIFIED from the export columns: no organization key is required).
- What would make it safe: a test-owned legal entity (with its own test supplier and customer account), all with your prefix.
- Keep `<RUN>` private; never print tokens, server addresses or user names.

## Worked example
None loaded. Read-only export: `FUN_IC_CUST_SUPP_MAP.csv` with 2 rows, each a legal entity with a supplier number and a
customer account number.
