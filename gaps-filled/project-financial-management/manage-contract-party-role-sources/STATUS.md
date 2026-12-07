task_code: OKC_MANAGE_CONTRACTS_PARTY_ROLE_AND_CONTACT_SOURCES
task_name: Manage Contract Party Role and Contact Sources
module: Project Financial Management
status: tested
filled_by: AA
date: 2026-12-07
minutes_to_write: 3
minutes_to_test: 9
waiting_minutes: 6
fresh_claude_pass: yes (fresh F PASS on v1.0.0, no wrong sentence)
route: FSM CSV (OKC_PARTY_ROLE_SOURCE + ORA_OKC_PARTY_CONTACT_SOURCE), row written in full for an own party role, sources as the seeded THIRD_PARTY role; read-back by second export
depends_on: OKC_MANAGE_CONTRACTS_PARTY_ROLES (own party role code, made first: FSCRT_AA_GF_PR1, ProcessId 100004744568829)
test_records: FSCRT_AA_GF_PR1 (100004743601696, own test); FSCRT_AA_GF_PRF (100004744570016, fresh F (v1.0.0))
notes: PFM batch 20 (sitting 10, AA). Own test IMPORT PASS; second export: only the new rows added, removed 0, changed 0 (RESULT PASS); buy OKX_VENDOR, sell OKX_PARTY, no contact rows. Fresh F PASS, no wrong sentence. Tester suggestions only in CHANGELOG. Own read-back of all records in a new export at the end of the sitting: all present.
