# Batch 04 - Payables gap fill (sitting 2, 2026-11-26, initials AK)

## Time log

| Time | Step |
| --- | --- |
| 18:57-18:58 | read-only exports of the 5 tasks in parallel |
| 18:58-19:01 | distribution sets: try 1 refused, try 2 round trip OK, try 3 OK (cause: EnterpriseId missing) |
| 19:01-19:03 | Payables DFF: new context with parent row copied unchanged, OK |
| 19:03-19:06 | distribution sets skill + fresh F; Payables DFF skill |
| 19:06-19:11 | IBY flexfields: export of all DFFs (no IBY ones), REST descriptiveFlexfields found; disbursement own test (path B), connectivity own test with new helper dff_parent_from_rest.py |
| 19:07-19:10 | distribution sets wording fix + retest R; Payables DFF fresh F |
| 19:11-19:14 | IBY flexfield skills; disbursement fresh F; profile options own test + skill + fresh F |
| 19:15-19:16 | finding: the FSM flexfield import deploys the flexfield -> wording fixed in 3 skills (EnabledFlag N for tests) |
| 19:16-19:20 | Payables DFF retest R, connectivity fresh F, then disbursement retest R (same scope, one after the other) |

## Tasks

| Task code | Task | Status | Working min | Waiting min | Test records | Import ProcessIds |
| --- | --- | --- | --- | --- | --- | --- |
| AP_MANAGE_DISTRIBUTION_SETS | Manage Distribution Sets | tested | 18 | 7 | FSCRT_AK_GF_DSET2, _DSET3, _DSET1F, _DSET1R | refused 100004743461156; ok 100004743461178, 100004743461221, 100004743460909, 100004743457590 |
| AP_MANAGE_PAYABLES_DESCRIPTIVE_FLEXFIELDS | Manage Payables Descriptive Flexfields | tested | 15 | 6 | FSCRT_AK_GF_CTX1, _CTX1F, _CTX1R | 100004743457478, 100004743463030, 100004743462367 |
| IBY_MANAGE_FLEXFIELDS:_DISBURSEMENTS | Manage Disbursement Flexfields | tested | 14 | 5 | FSCRT_AK_GF_CTX2, _CTX2F, _CTX2R | 100004743463047, 100004744437014, 100004743463089 |
| IBY_MANAGE_FLEXFIELDS:_EXTERNAL_CONNECTIVITY | Manage Payment System Connectivity Flexfields | tested | 9 | 4 | FSCRT_AK_GF_CTX3, _CTX3F | 100004743457637, 100004743462384 |
| AP_MANAGE_PAYABLES_PROFILE_OPTIONS | Manage Payables Profile Options | tested | 11 | 4 | FSCRT_AK_GF_PO1, _PO1F | 100004743457728, 100004743462285 |

## Problems and findings

- Distribution sets: `EnterpriseId` on the header is required; without it the line is not attached and Oracle
  refuses the header with `AP_AT_LEAST_ONE_CHILD`. Proven by a round trip (OK) and a one-change retry (OK).
  The account cell has 30 slots, each followed by a line break (tester found the first wording wrong; fixed).
- Flexfields: the FSM import DEPLOYS the flexfield (REST DeploymentDate = minute of each import on
  AP_INVOICES, IBY_PAYMENT_METHODS, IBY_BEPINFO). Deployment also publishes other pending changes of that
  flexfield. Test contexts now load with EnabledFlag N. Earlier test contexts FSCRT_AK_GF_CTX1, _CTX1F,
  _CTX2, _CTX2F, _CTX3 were loaded enabled before this was known; they stay as they are (never edit existing
  records) and are listed for Abdullah.
- IBY flexfields: the export holds only configured flexfields and was empty; the parent row comes from REST
  `descriptiveFlexfields` (new helper `scripts/dff_parent_from_rest.py`). After that first load the flexfield
  is in scope and later runs copy it from the export. Both IBY flexfield tasks export the same scope: tests
  ran one after the other.
- Profile options: a NEW PREFIX option with a SITE value is the safe way; Oracle adds the PRODUCT and USER
  levels itself (disabled). No existing option or value was changed.

## Left after this batch

See MODULE_TRACKER.csv. Sitting limit of 10 reached with this batch; no further batch in this sitting.
