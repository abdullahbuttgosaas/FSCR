task_code: OKC_MANAGE_CONTRACT_TYPES
task_name: Manage Contract Types
module: Project Financial Management
status: tested
filled_by: AA
date: 2026-12-03
minutes_to_write: 6
minutes_to_test: 12
waiting_minutes: 9
fresh_claude_pass: yes (fresh F PASS v1.0.0, no wrong sentence)
route: FSM CSV (OKC_CONTRACT_TYPE + 4 child CSVs, header row only); set name read by REST setIdSets; read-back by second export
depends_on: a reference data set (COMMON) and its name, read live
test_records: FSCRT_AA_GF_CT1 try 1 (100004744500884): JBO-27014 Attribute SetId in ContractTypeEO is required (no SetCode); try 2 (100004744508992): OKC_SETUP_INVALID_SETID 'You must enter a valid contract types set' (SetCode COMMON only); both refused, nothing created (export 0 rows); try 3 (100004744520099): SetCode + SetNameTrans accepted; FSCRT_AA_GF_CT1 (100004744520099, own test); FSCRT_AA_GF_CTF (100004744523061, fresh F (v1.0.0))
notes: PFM batch 10 (sitting 5, AA). Tries 1 and 2 refused (cause proven, see notes); try 3 accepted. Rows written in full (export 0 rows on a clean environment): Intent S, ContractClass CONTRACT, set COMMON with its name read live by REST setIdSets, InterCompany N, InterProject N, other options N. Read-back: second export added 1, removed 0, changed 0 (RESULT PASS) and the row shows the values sent. REST contractTypes returns 0 rows for every query (GUESS: business-unit data access), so the export is the proof. The three contract-type tasks share the package and export scope: tests ran one after the other. Fresh F PASS on v1.0.0, no wrong sentence. Own read-back of all 6 contract-type test records in a new export: all present with the right flags.
