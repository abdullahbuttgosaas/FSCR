# CHANGELOG - Manage Payment Method Defaulting Rules

## 2026-12-07 (sitting 3, batch 05)
- Export before (ProcessId 100004743596580): 2 rules (priorities 1, 2), 10 condition rows (5 per rule).
  No REST resource (paymentMethodDefaultingRules / disbursementPaymentMethodDefaultingRules: 404).
- Own test FSCRT_AK_GF_PMR1 (priority 3, method FSCRT_AK_GF_PM1, PAYER_ORG = one BU, id read live by REST):
  ProcessId 100004743596639, 1 row processed, 0 failed, first try. Compare: 2 -> 3, 10 -> 15, removed/changed 0.
- Fresh test F: FSCRT_AK_GF_PMR1F (priority 4, method FSCRT_AK_GF_PM1F), import ProcessId 100004743596660,
  PASS first try (3 -> 4, 15 -> 20, RESULT OK).
- Wording fixes after F (tester: unclear, not wrong): prerequisite 5 now gives the full grep command with
  --file; import note that "(no result yet)/(unknown)" is normal; StringValueFlag, RuleConditionEntrySequence,
  LegalEntity are left empty (VERIFIED), a single-LE condition is GUESS.
- Retest R: FSCRT_AK_GF_PMR1R (priority 5), import ProcessId 100004744564885, PASS (4 -> 5, 20 -> 25,
  RESULT OK). No wrong sentence.
- Own read-back (final export): rules 2 -> 5 (PMR1 3, PMR1F 4, PMR1R 5), conditions 10 -> 25, existing
  rules (priorities 1, 2) unchanged.
- Tester suggestions not applied: ship a rows-builder script instead of the JSON shorthand; a one-line
  command for the highest priority; mark the worked-example counts as "at that time"; say <RUN> may exist;
  say how to check that an earlier "any" rule exists; rest_read --fields does not limit the saved file.
