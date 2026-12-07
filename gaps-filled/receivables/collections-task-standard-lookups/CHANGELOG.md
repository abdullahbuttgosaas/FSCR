# CHANGELOG: Manage Collections Task Standard Lookups (GoSaaS gap fill)

## 1.0.1 (2026-12-07, AB)
- Fixed after the F test: Step 1 printed the export ZIP name (it starts with the environment name); it now prints only a count. Added a one-line way to put MOD and DATE into rows.json, and MSYS_NO_PATHCONV in the build block.
- Re-test R (Sonnet): GAPFILL_AB_AR10_TL5R, ProcessId 100004743594947, PASS, no wrong sentence.
- Tester suggestions not applied: say again in Step 2 to use a re-run export folder (the shell rules already say it); say that PREFIX includes its underscore; how to find a ProcessId when grep prints nothing.

## 1.0.0 (2026-12-07, AB, batch 10)
- Try 1 GAPFILL_AB_AR10_TL1 with ModuleKey IEX and no ModuleId: refused JBO-27014 (ProcessId 100004743592390); REST: nothing created.
- Try 2 GAPFILL_AB_AR10_TL2 with the module id of IEX_PROMISE_DETAILS: accepted (ProcessId 100004744562927), REST count 1; a component-level id, so not kept in the skill.
- Try 3 GAPFILL_AB_AR10_TL3 with the module id of IEX_BANKRUPTCIES_FLEX: PASS (ProcessId 100004744564188); REST type count 1, code C1 EnabledFlag N. The task export lists 0 rows before and after (same as the tested Receivables Lookups skill), so REST is the read-back.
- Fresh test F: GAPFILL_AB_AR10_TL4F, ProcessId 100004744564205, PASS; read back by AB by REST (C1, N).
