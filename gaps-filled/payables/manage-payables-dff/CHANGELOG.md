# CHANGELOG - Manage Payables Descriptive Flexfields

## 2026-11-26 (sitting 2, batch 04)
- Export (ProcessId 100004743459800): 13 CSVs; one flexfield (AP_INVOICES) with 3 contexts, 2 global segments,
  2 context segments.
- Own test AP_INVOICES / FSCRT_AK_GF_CTX1: ProcessId 100004743457478, 2 rows processed (flexfield + context),
  0 failed; compare contexts 3 -> 4, flexfield and all segments changed 0. Not deployed.
- Fresh test F: FSCRT_AK_GF_CTX1F, ProcessId 100004743463030, PASS first try (4 -> 5, RESULT OK). No wrong sentence.
- Tester suggestions not applied: 17-character context code also works (placeholder says 16); add the F run
  to the worked example.
- Finding after F (Disbursement flexfield tester, confirmed by REST on three flexfields): the FSM import DEPLOYS
  the flexfield (DeploymentDate = minute of each import). The sentence "The import stores the definition only"
  was WRONG; fixed. Test contexts now load with EnabledFlag N (placeholder <ENABLED>).
- Retest R: FSCRT_AK_GF_CTX1R (EnabledFlag N), ProcessId 100004743462367, PASS (contexts 5 -> 6, RESULT OK,
  EnabledFlag N read back). No wrong sentence.
- Left as found (never edit existing records): FSCRT_AK_GF_CTX1 and FSCRT_AK_GF_CTX1F are enabled (Y) and
  deployed on AP_INVOICES. Tester suggestion not applied: "not offered to users" for N is still GUESS
  (not checked on screen).
