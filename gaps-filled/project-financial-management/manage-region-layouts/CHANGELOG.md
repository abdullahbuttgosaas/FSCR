# CHANGELOG: Manage Region Layouts

## 1.0.0 (2026-12-08, AA)
- First version (template `scripts/gen/gen_s11_skills.py`). Own test `FSCRT_AA_GF_RL1`, ProcessId 100004744569949: PASS.
- First fresh test (stopped session, did not finish, not counted): FSCRT_AA_GF_RLF (100004744570496).
- Fresh F: `FSCRT_AA_GF_RL2F`, ProcessId 100004744580884: PASS, no wrong sentence. No re-test needed.

## Tester suggestions (not applied)
- Use one wait time after a dropped connection (skill 10 minutes, module rule 2).
- Step 2 prints about 56 measure codes: say any listed code will do, default BRDN_COST#ACT.
- Give a ready-to-paste bash -c wrapper for zsh users.
