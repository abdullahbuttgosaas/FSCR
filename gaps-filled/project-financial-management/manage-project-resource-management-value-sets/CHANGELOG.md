# CHANGELOG: Manage Project Resource Management Value Sets

## 1.0.2 (2026-12-03, AA)
- Wrong sentences fixed (reported by the GMS v1.0.1 re-tester, same template): 'hangs when it prints nothing' (output goes to a file); 'Run FSCR scripts with their full path' while blocks cd into FSCR; RUN never created; worked example 0 rows needs '(clean environment)'. Also: Step 1 prints whether CODE is free and whether the metadata XML is present; lookup count "not checked".
- Re-test R: `FSCRT_AA_GF_PRV2R`, ProcessId 100004744519321: PASS, no wrong sentence.

## 1.0.1 (2026-12-03, AA)
- Wording fixed after the fresh F tests of all value-set skills: Step 1 'all 6 hold 0 rows' needs the shared-environment case; Step 2 count line ends with hasMore=False; '3 rows' is 1 + number of values; Step 3 counts are the package only; 16-character wording; RUN 'project' rule unexplained.
- Re-test R: `FSCRT_AA_GF_PRVR`, ProcessId 100004744500932: PASS.

## 1.0.0 (2026-12-03, AA)
- First version. Own test `FSCRT_AA_GF_PRV1`, ProcessId 100004743558495: PASS.
- Fresh F: `FSCRT_AA_GF_PRVF`, ProcessId 100004744508945: PASS.

## Tester suggestions (not applied)
- Save the ModuleId to a file once instead of re-reading it in Steps 3 and 5.
- Set VALUES and their count once and reuse them in Steps 3 and 5 (now hard-coded V1, V2 and 2).
- Combine each step into one shell block with variables at the top; add an end-of-run "nothing left running" check.
