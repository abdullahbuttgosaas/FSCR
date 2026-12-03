# Batch 12 result (Project Financial Management, sitting 6, AA, 2026-12-03)

## Time log
| Time | Step |
|---|---|
| 01:18 | Proceeds-of-sale expenditure type own test (round trip of `Professional`): PASS |
| 01:24-01:26 | Burden cost base (PASS); work type and billing cycle try 1 refused (JBO-27014: TpAmtTypeCode, BillingCycleType) |
| 01:27-01:30 | Lookups found (PJF_TP_AMT_TYPE_CODE, PJF_BILLING_CYCLE_TYPE); tries 2: PASS |
| 01:31 | Transaction source own test (copy of Oracle Fusion Projects with 11 documents and 13 entries, CcProcessFlag Y): PASS |
| 01:33-01:36 | SKILL.md files (shared generator, see batch 11) |
| 01:36-01:39 | 5 fresh F tests in parallel: all PASS; burden cost base tester found the unquoted row_check value (`INDIRECT COST`) |
| 01:40-01:44 | v1.0.1; 5 re-tests R: all PASS, no wrong sentence |
| 01:48 | Own read-back of every record in new exports: all present |

## Tasks
| Task | Status | Own test record (ProcessId) | Fresh F (ProcessId) | Re-test R v1.0.1 (ProcessId) | Write / test / wait min |
|---|---|---|---|---|---|
| Manage Expenditure Types: Proceeds of Sale Indicator | tested | FSCRT_AA_GF_ETP1 (100004744519511) | ETPF (100004744519597) | ETPR (100004744523649) | 3 / 8 / 5 |
| Manage Project Transaction Sources: Cross-Charge Indicator | tested | FSCRT_AA_GF_TS1 (100004744522939) | TSF (100004744524105) | TSR (100004744521407) | 3 / 8 / 5 |
| Manage Burden Cost Bases | tested | FSCRT_AA_GF_CB1 (100004744521283) | CBF (100004743559027) | CBR (100004744524275) | 3 / 7 / 4 |
| Manage Work Types: Billing Indicator | tested | FSCRT_AA_GF_WTB2 (100004744520983); try WTB1 (100004744522845) refused | WTBF (100004743559036) | WTBR (100004744519627) | 3 / 9 / 6 |
| Manage Billing Cycles | tested | FSCRT_AA_GF_BC2 (100004744523411); try BC1 (100004744523362) refused | BCF (100004744523509) | BCR (100004744523668) | 3 / 9 / 6 |
| **Total** | 5 tested | | | | **15 / 41 / 26** |

## Problems and findings
1. **Rows written in full** (empty exports) for cost bases, work types and billing cycles: Oracle names the missing column (JBO-27014), and the lookup gives the codes: `PJF_COST_BASE_TYPE` (`INDIRECT COST`, with a space), `PJF_TP_AMT_TYPE_CODE`, `PJF_BILLING_CYCLE_TYPE`.
2. **Transaction sources**: every source is predefined, so the safe route is a copy of a predefined source under a PREFIX name with `PredefinedFlag N` on every row; the predefined source is never sent. The log counts only "1 rows" although 11 documents and 13 entries are created.
3. Proceeds of sale reuses the expenditure-type round trip; its skill now prints, per type, the COMMON set row and linkages, so SOURCE can be checked.
4. The work-type F and R testers used `REVENUE_TRANSFER` (the worked example used `COST_TRANSFER`): both codes work.

## Test records (all new, nothing existing changed)
- Expenditure types (ProceedsFlag Y): `FSCRT_AA_GF_ETP1`, `ETPF`, `ETPR`.
- Transaction sources (cross-charge Y on every entry): `FSCRT_AA_GF_TS1`, `TSF`, `TSR`.
- Burden cost bases (INDIRECT COST): `FSCRT_AA_GF_CB1`, `CBF`, `CBR`.
- Work types (billable Y, set COMMON): `FSCRT_AA_GF_WTB2`, `WTBF`, `WTBR`.
- Billing cycles (LAST_DAY_OF_MONTH): `FSCRT_AA_GF_BC2`, `BCF`, `BCR`.
- Not created (refused): `WTB1`, `BC1`.

## What is left
Sitting limit reached (10 tasks). 139 open tasks; see `MODULE_RESULT.md`.
