# CHANGELOG: Manage Resource Pools

## 1.0.0 (2026-12-08, AA)
- First version (template `scripts/gen/gen_s11_skills.py`). Own test `FSCRT_AA_GF_RP1`, ProcessId 100004743603321: PASS.
- First fresh test (stopped session, did not finish, not counted): FSCRT_AA_GF_RPF (100004743604209).
- Fresh F: `FSCRT_AA_GF_RP2F`, ProcessId 100004743613639: PASS, no wrong sentence. No re-test needed.

## Tester suggestions (not applied)
- Step 2: say that link rows with another parent (e.g. 'Resources with No Pool Membership') are expected and skipped.
- Say the translation file can have fewer rows than the pool file.
- Use one wait time after a dropped connection in every skill (the skill says 10 minutes; the module rule says 2).
