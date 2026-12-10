# CHANGELOG: Manage Invoice Formats

## 1.0.0 (2026-12-08, AA)
- First version (template `scripts/gen/gen_s11_skills.py`). Own test `FSCRT_AA_GF_IF3`, ProcessId 100004743604121: PASS. Earlier tries: FSCRT_AA_GF_IF1 (100004744569895, refused PJB_INV_FMT_GRP_MND: grouping option missing, nothing created); FSCRT_AA_GF_IF2 (100004743603550, refused: valid detail record required, nothing created).
- First fresh test (stopped session, did not finish, not counted): FSCRT_AA_GF_IFF (100004743604198).
- Fresh F: `FSCRT_AA_GF_IF4F`, ProcessId 100004744582144: PASS; reported wrong sentence: Step 4 said a refused row creates nothing 'VERIFIED in other tasks of this module', while this task's own tries 1 and 2 proved it (the Prerequisites line said VERIFIED); the worked example's ProcessIds looked out of order with no explanation.

## 1.0.1 (2026-12-08, AA)
- Fixed: Step 4 now says the refused-row claim was proven by this task's tries 1 and 2; the worked example notes that ProcessIds are not issued in order; the compare_exports sentence now says added: lines show the key for a file compared with --key and the whole row only for a file without one.
- Fresh R: `FSCRT_AA_GF_IF4R`, ProcessId 100004744582398: PASS, no wrong sentence.

## Tester suggestions (not applied)
- Send rest_call.py console output to a file in Step 2.
- Use one wait time after a dropped connection (the skill says 10 minutes; the module rule says 2).
- R tester: say the builder prints the full local ZIP path (read only the row counts).
- R tester: say each block needs bash on Mac (zsh is the default shell).
