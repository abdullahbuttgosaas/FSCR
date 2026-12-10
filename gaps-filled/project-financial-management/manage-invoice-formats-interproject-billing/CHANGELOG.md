# CHANGELOG: Manage Invoice Formats: Interproject Billing Formats

## 1.0.0 (2026-12-08, AA)
- First version (template `scripts/gen/gen_s11_skills.py`). Own test `FSCRT_AA_GF_IPF1`, ProcessId 100004743602688: PASS.
- Fresh F: `FSCRT_AA_GF_IPF2F`, ProcessId 100004744580949: PASS; reported wrong sentence: 'compare_exports.py prints whole rows on its added: lines' is only half true (a file compared with --key shows the key; only a file without a key shows the whole row); the Prerequisites said a refused row creates nothing 'VERIFIED' while Step 4 said 'VERIFIED in other tasks' (this task had no refused try).

## 1.0.1 (2026-12-08, AA)
- Fixed: the compare_exports sentence now says added: lines show the key for a file compared with --key and the whole row only without one; the refused-row claim now names the sister task Manage Invoice Formats as its proof. (R tester's import connection timed out after the ProcessId was printed: the skill's recovery path worked, no second import, log fetched, IMPORT PASS.)
- Fresh R: `FSCRT_AA_GF_IPF2R`, ProcessId 100004743615505: PASS, no wrong sentence.

## Tester suggestions (not applied)
- Send rest_call.py console output to a file in Step 2.
- Also pass a key for PJB_INVOICE_FORMAT_DETAIL.csv (PJB_INVOICE_FORMAT.Name).
- Python: python3 3.9 also ran every step (kept as a note; the placeholder names FSCR's stated 3.10+ requirement).
- R tester: in Step 4, say 'IMPORT: FAIL (found 0 process logs)' right after a timeout is not a failure when the ProcessId was printed; put the full recovery block there.
