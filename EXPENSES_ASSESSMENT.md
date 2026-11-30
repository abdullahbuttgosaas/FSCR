# Expenses: gap assessment (read only)

Date: 2026-11-30. Read only on Oracle: 33 task exports (FSM CSV, export only) and REST GETs. Nothing was loaded, imported, created, changed or deleted. Nothing in `gaps-filled\` was changed. Raw exports and REST reads are in a work folder outside the repo (they hold user names).

## Summary

| Class | Tasks |
|---|---|
| EASY | 11 |
| MEDIUM | 17 |
| WRITTEN ONLY | 1 |
| NEEDS OUTSIDE INPUT | 2 |
| SCREEN-ONLY | 2 |
| **Total** | **33** |

- **Can be written and tested properly (EASY + MEDIUM): 28 of 33.**
- **Sittings:** about **3** sittings of 10 tasks (60 to 90 min each) for the 28 + the 1 written-only; plan a short 4th sitting for retries, because 17 are MEDIUM and the first business-unit task must prove that an own test business unit accepts Expenses settings.
- All 28 "route only" tasks gave a CSV package (ZIP with files). All 5 "neither" tasks have `CSVExportImportSupportedFlag = N`.

### First batch of 10 (easiest first, grouped by package)

| # | Task | Package (group) |
|---|---|---|
| 1 | Manage Corporate Card Expense Types (`EXM_CARD_EXPENSE_TYPE`) | lookups (FUN_APP_GENERIC_LOOKUP) |
| 2 | Manage Merchant Category Codes (`EXM_MERCHANT_CATEGORY_CODE`) | lookups |
| 3 | Manage MIS Industry Codes (`EXM_MIS_INDUSTRY_CODE`) | lookups |
| 4 | Manage Standard Industrial Classification Codes (`EXM_SIC_CODE`) | lookups |
| 5 | Manage Employee Matching Rules (`EXM_EMP_MATCH_RULE`) | lookups |
| 6 | Manage Travel Policy Lookup Types (fuel / vehicle types) | lookups |
| 7 | Manage Expense Report Audit Rules (new rule, no assignment) | audit rules (EXM_AUDIT_RULE) |
| 8 | Manage Expense Audit List Rules (new rule, no assignment) | audit list rules |
| 9 | Manage Expense Report Receipt and Notification Rules (new rule, no assignment) | receipt rules |
| 10 | Manage Descriptive Flexfields for Expense Reports (disabled context) | flexfield |

Tasks 1 to 6 share one package type: run their imports and fresh tests one after the other. Lookup pattern already tested in Procurement and Sourcing (seeded type row unchanged + new code, `lookup_type_row.py`). Flexfield pattern tested in Common Features (`dff_context_package.py`).

Suggested batch 2: Travel Itinerary Validation Rules, the other 2 lookup tasks (audit lookup types, issuer product codes), Personal Expense Categorization, card expense type mapping rules, card issuers, card programs, Policies by Expense Category, Delegations, Travel Partner Integrations (written only). Batch 3: the business-unit tasks (cash advance, card submission and usage policies, terms and conditions, audit selection rules, audit rules by templates and types, rule assignments, card expense types mapping, cumulative mileage determinants).

### Surprises

1. **Terms and Conditions of Expense Reimbursement** is "neither" (flag N), but its data is in the business-unit settings package (`EXM_ORG_SETTING` codes `TERMS_AGREEMENTS_MSG`, `TERMS_AGREEMENTS_URL`; `EXM_SETUP_OPTION` `ENABLE_TERMS_AGREEMENTS`; lookup `ORA_EXM_TERMS_AGRMT`), which other Expenses tasks export. So it has a route: MEDIUM, not screen-only.
2. **Expense approval rules are not in REST `approvalRules`:** `approvalTasks` lists 13 tasks (supplier, requisition, PO, negotiation, work confirmation, etc.), none for Expenses. The method used in Procurement and Sourcing does not work here.
3. **Delegations** has both a CSV and a documented REST `expenseDelegations` with POST.
4. Three gap tasks (Cash Advance Policies, Card Transaction Submission Policies, Terms and Conditions) use the same business-unit settings files (`EXM_SETUP_OPTION`, `EXM_CASH_ADV_SETUP_AND_POLICY`, `EXM_ORG_SETTING`) as FSCR's own `manage-expenses-system-options` skill. Test them on an own test business unit, never on an existing one.
5. Three audit tasks export the exact same 5-file package: run them one after the other.

## Method

- **CSV:** FSCR `export_setup_task_csv.py --data` for each of the 33 task codes (read only), then file, column and row counts of each ZIP.
- **REST docs:** Oracle Financials REST 26D "All REST Endpoints" list, Expenses section (A to E read in full). Expenses resources that allow POST: `expenses`, `expenseReports`, `expenseCashAdvances`, `expenseDelegations`, `expenseDistributions`, `expenseTravelItineraries`, `expenseTemplates` (+ child `expenseTypes`), `expensePreferences`, `expensePerDiemCalculations` (calculate only). GET only: all policy resources (meals, mileage, misc, accommodations, airfare, entertainment, per diem), `expenseTypes`, `expenseSetupOptions`, `expenseOrganizationSettings`, `expenseConversionRateOptions`, `expenseDffContexts/Segments`, `expensePersons`, `expenseProfileAttributes`, `expenseCreditCardTransactions`. No card issuer, card program, corporate card, audit rule, audit list or approval resource is listed.
- **REST live:** 21 documented names GET → all HTTP 200. 37 guessed names GET → all HTTP 404 (list in the table proofs). `approvalTasks` GET → 13 tasks, none for Expenses. Version-level `describe` lists only 149 resources (none for Expenses), so it proves nothing (rule from 2026-11-26).
- **Oracle Implementing Expenses guide:** topic pages could not be reached from the index (26C and 26D index pages are stubs), so the 4 "neither" questions below rely on the export flag and REST only. A saved 26C page ("Modify Terms and Agreements") confirms the terms text is the corporate policy compliance message.

## Tasks

| # | Task | Level | Class | Route found | Prerequisite or reason | Proof for screen-only |
|---|---|---|---|---|---|---|
| 1 | Manage Corporate Card Expense Types (EXM_MANAGE_CORPORATE_CARD_EXPENSE_TYPES) | route only | EASY | CSV lookups; scope type `EXM_CARD_EXPENSE_TYPE` (seeded, 0 rows exported) | none; seeded type row unchanged + own code | |
| 2 | Manage Merchant Category Codes (EXM_MANAGE_MERCHANT_CATEGORY_CODES) | route only | EASY | CSV lookups; `EXM_MERCHANT_CATEGORY_CODE` | none | |
| 3 | Manage MIS Industry Codes (EXM_MANAGE_MIS_INDUSTRY_CODES) | route only | EASY | CSV lookups; `EXM_MIS_INDUSTRY_CODE` (1 customer code exists) | none | |
| 4 | Manage Standard Industrial Classification Codes (EXM_MANAGE_STANDARD_INDUSTRIAL_CLASSIFICATION_CODES) | route only | EASY | CSV lookups; `EXM_SIC_CODE` (1 customer code exists) | none | |
| 5 | Manage Employee Matching Rules (EXM_MANAGE_EMPLOYEE_MATCHING_RULES) | route only | EASY | CSV lookups; `EXM_EMP_MATCH_RULE` (seeded, 0 rows) | none; a new code is not used by any card program | |
| 6 | Manage Travel Policy Lookup Types (ORA_EXM_MANAGE_TRAVEL_POLICY_LOOKUP_TYPES) | route only | EASY | CSV lookups, scope = all EXM lookups (fuel and vehicle types have customer codes) | none | |
| 7 | Manage Expense Report Audit Rules (ORA_EXM_MANAGE_EXPENSE_REPORT_AUDIT_RULES) | route only | EASY | CSV `EXM_AUDIT_RULE` (5 rows, 56 columns) | none; new own rule copied from an existing row, no assignment | |
| 8 | Manage Expense Audit List Rules (EXM_MANAGE_EXPENSE_AUDIT_LIST_RULES) | route only | EASY | CSV `EXM_AUDIT_LIST_RULE` (5 rows, 15 fields) + assign file | none; new own rule, no assignment | |
| 9 | Manage Expense Report Receipt and Notification Rules (EXM_MANAGE_RECEIPT_AND_NOTIFICATION_RULES) | route only | EASY | CSV `EXM_RCPT_MANAGEMENT_RULE` (4 rows) + assign file | none; new own rule, no assignment | |
| 10 | Manage Descriptive Flexfields for Expense Reports (EXM_MANAGE_DESCRIPTIVE_FLEXFIELDS_FOR_EXPENSE_REPORTS) | route only | EASY | CSV flexfield package (13 files) | new context DISABLED, parent row unchanged, no deploy (Common Features pattern) | |
| 11 | Manage Travel Itinerary Validation Rules (ORA_EXM_MANAGE_TRAVEL_ITINERARY_VALIDATION_RULES) | route only | EASY | CSV `ORA_EXM_TRAVEL_VAL_RULE_SET` (2) + `ORA_EXM_TRAVEL_DATA_VAL_RULE` (14) | none; own rule set not linked to a partner | |
| 12 | Manage Expense Report Auditing Lookup Types (EXM_MANAGE_AUDIT_LOOKUP_TYPES) | route only | MEDIUM | CSV lookups, scope = all EXM lookups | the task's own lookup type is not named in the export scope; read the right type live first | |
| 13 | Manage Corporate Card Issuer Product Codes (EXM_MANAGE_DETAIL_TRANSACTION_CODES) | route only | MEDIUM | CSV lookups, scope = all EXM lookups | same: product-code lookup type must be read live first | |
| 14 | Manage Personal Expense Categorization (ORA_EXM_MANAGE_PERSONAL_EXPENSE) | route only | MEDIUM | CSV `ORA_EXM_PERSONAL_EXPENSE` (93 seeded rows: card expense types, MCC codes) | own row needs an own card expense type code first (task 1); never change seeded flags | |
| 15 | Manage Corporate Card Expense Type Mapping Rules (EXM_MANAGE_CORPORATE_CARD_EXPENSE_TYPE_MAPPING_RULES) | route only | MEDIUM | CSV `EXM_MAP_TYPE` (5) + translation + `ORA_EXM_MAP_CODE` (1,910 rows) | large package; new own map type + a few code rows | |
| 16 | Manage Corporate Card Issuers (EXM_MANAGE_CORPORATE_CARD_ISSUERS) | route only | MEDIUM | CSV `EXM_CORPORATE_CARD_ISSUER` (party, site, address, usages; 35 columns), same 6-file package as programs | new own issuer party; many fields | |
| 17 | Manage Corporate Card Programs (EXM_MANAGE_CORPORATE_CARD_PROGRAMS) | route only | MEDIUM | CSV `EXM_CARD_PROGRAM` + company account + upload rule (+ optional download parameters) | needs own issuer (task 16), payables BU, payment terms, own map type (task 15), card administrator person; leave the download file (user, password, server) empty | |
| 18 | Manage Policies by Expense Category (ORA_EXM_MANAGE_POLICIES_BY_EXPENSE_CATEGORY) | route only | MEDIUM | CSV, 19 files (accommodations, airfare, car rental, entertainment, meals, mileage, misc, per diem) | large package; new own policy (for example misc or airfare), not linked to any expense type | |
| 19 | Manage Delegations (ORA_EXM_MANAGE_DELEGATIONS) | route only | MEDIUM | CSV `ORA_EXM_DELEGATIONS`; REST `expenseDelegations` (GET 200, POST in docs) | two own test workers with email (delegate and owner); never between real people | |
| 20 | Manage Cash Advance and Authorization Policies (EXM_MANAGE_CASH_ADVANCE_POLICIES) | route only | MEDIUM | CSV `EXM_SETUP_OPTION`, `EXM_CASH_ADV_SETUP_AND_POLICY`, `EXM_ORG_SETTING` (rows per business unit) | own test business unit; first prove it accepts Expenses rows | |
| 21 | Manage Corporate Card Transaction Submission Policies (EXM_MANAGE_CORPORATE_CARD_TRANSACTION_SUBMISSION_POLICIES) | route only | MEDIUM | CSV `EXM_ORG_SETTING` (for example `CC_TRX_AGE_LIMIT`) | own test business unit | |
| 22 | Manage Corporate Card Usage Policies (EXM_MANAGE_CORPORATE_CARD_USAGE_POLICIES) | route only | MEDIUM | CSV `EXM_SUBMISSION_LIMIT` (per BU and category) | own test business unit | |
| 23 | Manage Terms and Conditions of Expense Reimbursement (EXM_MANAGE_TERMS_AND_CONDITIONS_OF_EXPENSE_REIMBURSEMENT) | neither | MEDIUM | own task flag N, but data is in `EXM_ORG_SETTING` (`TERMS_AGREEMENTS_MSG`, `TERMS_AGREEMENTS_URL`) + `EXM_SETUP_OPTION` `ENABLE_TERMS_AGREEMENTS` + lookup `ORA_EXM_TERMS_AGRMT`, loaded through another Expenses task's package | own test business unit; the route goes through another task's package | |
| 24 | Manage Expense Report Audit Selection Rules (EXM_MANAGE_EXPENSE_REPORT_AUDIT_RULES) | route only | MEDIUM | same 5-file audit package; `ORA_EXM_AUDIT_RULE_ASSIGN` | own rule (task 7) assigned to own test business unit | |
| 25 | Manage Expense Report Audit Rules by Expense Templates and Types (EXM_MANAGE_AUDIT_RULES_BY_TEMPLATES_AND_TYPES) | route only | MEDIUM | same audit package; `ORA_EXM_EXPENSE_TYPE_RULE_SET`, `EXM_EXPENSE_TYPE_RULE`, set assign | own test business unit + own expense template and type (FSCR `manage-expense-report-templates`) | |
| 26 | Manage Expense Report Audit and Receipt Rule Assignments (EXM_MANAGE_EXPENSE_AUDIT_RULE_ASSIGNMENTS) | route only | MEDIUM | CSV `ORA_EXM_RCPT_MANAGEMENT_RULE_ASSIGN` (with rule file) | own rule (task 9) assigned to own test business unit | |
| 27 | Manage Corporate Card Expense Types Mapping (EXM_MANAGE_CORPORATE_CARD_EXPENSE_TYPES_MAPPING) | route only | MEDIUM | CSV `EXM_CARD_EXP_TYPE_MAP` inside the expense template package (10 files) | own expense template on own test business unit + own card expense type code (task 1) | |
| 28 | Manage Cumulative Mileage Determinants (ORA_EXM_MANAGE_CUMULATIVE_MILEAGE_DETERMINANTS) | route only | MEDIUM | CSV `ORA_EXM_CUMULATIVE_MILEAGE_DETERMINANT` (0 rows; keyed by BU + legal entity) + mileage policy files | own test business unit + own test legal entity; rows written in full (empty export) | |
| 29 | Manage Travel Partner Integrations (ORA_EXM_MANAGE_TRAVEL_PARTNER_INTEGRATIONS) | route only | WRITTEN ONLY | CSV `ORA_EXM_TRAVEL_PARTNER_INTEGRATION` (1 row) + booking site, country, employment files | the row needs a real travel partner's web-service endpoints, customer account and SSO link (partner credentials rule); partner code comes from a fixed list and 1 live partner row exists | |
| 30 | Manage Corporate Cards (EXM_MANAGE_CORPORATE_CARDS) | neither | NEEDS OUTSIDE INPUT | CSV flag N; REST `expenseCreditCardTransactions` is GET only. Possible route (GUESS): cards are made when a card issuer transaction file is processed with employee matching | needs a card program (task 17) and a file uploaded to the Expenses import account; `uploadFileToUcm` is refused for the test user (known blocker) and the issuer file format is not an FBDI. Needs the admin to allow the upload, or a person to upload one test file. Not screen-only: route cannot be ruled out | REST tried, all 404: `expenseCorporateCards`, `corporateCards`, `expenseCreditCards`, `creditCards` |
| 31 | Link Corporate Expense Policies (EXM_LINK_CORPORATE_EXPENSE_POLICIES) | neither | NEEDS OUTSIDE INPUT | CSV flag N; no REST name found; no EXM profile option for it (10 EXM profile options read) | where the policy link is stored is unknown; it may be a business-unit setting code not set on this pod (the settings export shows only set codes). A consultant or the pod owner sets it once on the page (or names the setting), then a new export shows the route. Not screen-only: route cannot be ruled out | REST tried, all 404: `expenseCategoryPolicies`, `expenseTermsAndConditions`; policy resources are GET only |
| 32 | Manage Expense Audit List Membership (EXM_MANAGE_EXPENSE_AUDIT_LIST_MEMBERS) | neither | SCREEN-ONLY | none | | export refused: `CSVExportImportSupportedFlag = N`, no ZIP. REST GET 404: `expenseAuditListMembers`, `expenseAuditList`, `expenseAuditListRules`, `expenseAuditRules`, `expenseAuditSelectionRules`. `expensePersons` is GET only. Oracle 26D REST list has no audit list resource |
| 33 | Manage Expense Approval Rules (EXM_MANAGE_EXPENSE_REPORT_APPROVAL_RULES) | neither | SCREEN-ONLY | none | | export refused: flag N, no ZIP. REST `approvalTasks` lists 13 tasks, none for Expenses, so `approvalRules` cannot hold them. REST GET 404: `expenseApprovalRules`. Oracle 26D REST list has no expense approval resource |

Other guessed REST names tried (all HTTP 404): `expenseCardPrograms`, `expenseCorporateCardPrograms`, `corporateCardPrograms`, `cardPrograms`, `expenseCardIssuers`, `expenseCorporateCardIssuers`, `corporateCardIssuers`, `cardIssuers`, `expenseCardExpenseTypes`, `expenseCardExpenseTypeMappings`, `expenseCardMappingRules`, `expenseCashAdvancePolicies`, `cashAdvancePolicies`, `expenseReceiptRules`, `expenseNotificationRules`, `expenseMerchantCategoryCodes`, `merchantCategoryCodes`, `expenseEmployeeMatchingRules`, `expenseItineraryValidationRules`, `expenseTravelPartners`, `expenseTravelPartnerIntegrations`, `expensePersonalExpenses`, `expenseMileageDeterminants`, `expenseCumulativeMileage`, `expenseDetailTransactionCodes`. These do not change any class: those tasks have a CSV route.

## Time log

| Step | Start | Finish | Minutes |
|---|---|---|---|
| Read context, list tasks | 16:30 | 16:38 | 8 |
| Sign-in (waiting) | 16:38 | 16:39 | 1 |
| 33 exports (waiting) + REST probes + docs | 16:39 | 16:55 | 16 |
| Classify and write | 16:55 | 17:05 | 10 |
| **Total** | 16:30 | 17:05 | 35 |
