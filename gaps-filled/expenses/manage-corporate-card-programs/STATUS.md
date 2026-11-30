task_code: EXM_MANAGE_CORPORATE_CARD_PROGRAMS
task_name: Manage Corporate Card Programs
module: Expenses
status: failed
filled_by: AB
date: 2026-11-30
minutes_to_write: 5
minutes_to_test: 12
waiting_minutes: 5
fresh_claude_pass: no (failed: nothing to test)
route: FSM CSV (EXM_CARD_PROGRAM + EXM_CC_COMPANY_ACCOUNT + EXM_CARD_UPLOAD_RULE, issuer as ORA_EXM_SETUP_PARTY_REFERENCE)
depends_on: EXM_MANAGE_CORPORATE_CARD_ISSUERS (screen-only), EXM_MANAGE_CORPORATE_CARD_EXPENSE_TYPE_MAPPING_RULES
test_records: GAPFILL_AB_E4_CP1 try 2 (no issuer reference) (100004743494834, own try); GAPFILL_AB_E4_CP1 try 3 (issuer reference copied) (100004743492710, own try); GAPFILL_AB_E4_CP2 try 4 (round trip of a working program) (100004743494903, own try)
notes: Expenses batch 04 (sitting 2). FAILED, nothing created. Try 1: package from the issuer task's export -> HTTP 400, no ProcessId. Try 2: 'You must provide a value for the Card Issuer attribute'. Try 3 (issuer reference row copied unchanged): 'You must provide a value for the Card Issuer Site attribute' (FND_CMN_REQ_ATTRIB_API_SERV). Try 4 (round trip: a working program's 4 rows copied unchanged under a new name): same refusal. Export after: every file added 0, removed 0, changed 0. Prerequisites checked: issuer, payables BU, terms, own mapping rule exist. Column compare: the only issuer's site name ends in a space (GUESS: trimmed by the import, then not found). Next step: a person creates one test issuer on the page (PREFIX name, site without trailing space), then rerun the skill. No fresh test (failed). Suggestions: none.
