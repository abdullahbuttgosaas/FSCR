# Batch 17 result (Project Financial Management, sitting 9, AA, 2026-12-07)

## Time log
| Time | Step |
|---|---|
| 22:38 | Sign-in (waiting, not task time); one sign-in covered the whole sitting |
| 22:41-22:48 | Read-only probe exports (WORK `probe9/`); own tests of Labor Costing Rules, Schedule Exceptions, Source Applications, Transaction Sources (Payroll copy) and Payables Documents. Payables try 1 (PD1) refused, try 2 (PD2) created |
| 22:55-22:57 | The working session stopped after the own tests (no cards written). This session resumed from the WORK logs: every own record was found in the after-exports, nothing was created twice |
| 22:57-23:00 | 10 SKILL.md files written (template `scripts/gen/gen_s9_skills.py` + `s9_tasks.py`; Source Applications from the tested lookup skill `manage-service-types`) |
| 23:01-23:04 | Fresh F tests in parallel (different packages): Labor Costing Rules, Schedule Exceptions, Source Applications, Transaction Sources: all PASS |
| 23:04 | Transaction Sources tester: two misleading sentences (AcctSourceCode explanation, document "rows processed" count) -> all 6 transaction-source skills v1.0.1; R test PSR PASS |
| 23:09 | Payables F tester: Payment document carries AP_PAY, not AP_INV -> v1.0.2; R tests PDR (23:20) and PS2R (23:22) |
| 23:25 | Cards, evidence, own read-back of every F and R record |

## Tasks
| Task | Status | Own test record (ProcessId) | Fresh F (ProcessId) | Fresh R (ProcessId) | Write / test / wait min |
|---|---|---|---|---|---|
| Manage Labor Costing Rules | tested | FSCRT_AA_GF_LCR1 (100004744567837) | LCRF (100004744569052) | not needed | 3 / 8 / 5 |
| Manage Project Schedule Exceptions | tested | FSCRT_AA_GF_SE1 (100004743599079) | SEF (100004743599229) | not needed | 3 / 7 / 5 |
| Manage Source Applications | tested | FSCRT_AA_GF_SA1 (100004743599103) | SAF (100004743600568) | not needed | 2 / 7 / 5 |
| Manage Project Transaction Sources | tested | FSCRT_AA_GF_PS1 (100004744568235) | PSF (100004744569039, v1.0.0) | PSR (100004743598524, v1.0.1); PS2R (100004744568576, v1.0.2) | 3 / 12 / 7 |
| Manage Project Transaction Sources: Payables Documents | tested | FSCRT_AA_GF_PD2 (100004744566813); try 1 PD1 (100004744567891) refused | PDF (100004743599351, v1.0.1) | PDR (100004744568541, v1.0.2) | 3 / 12 / 8 |
| **Total** | | | | | **14 / 46 / 30** |

## Problems and findings
1. **A new transaction source is a third-party source**: its documents need AcctSourceCode `PA` (or blank). Payables documents carry `AP_INV` / `AP_PAY`, Cost Management `INV` / `RCV`; Oracle refuses them with `PJF_SETUP_PJC_DOC_ACCT_SRC_ERR` (PD1, nothing created).
2. All six Manage Project Transaction Sources tasks export the **same** files and rows (every source), so their fresh tests ran one after the other.
3. The import log prints one "rows processed" line, for the Document object, and it says 1 even for 2 or 6 documents; the export compare is the proof.
4. Labor costing rule rows repeat the method lookup in three extra columns (Meaning, LookupType, LookupCode), as in the export.
5. ProcessIds are not issued in order on this environment (seen again).

## What is left
Batch 18 (same sitting). After it the sitting limit (10) is reached.
