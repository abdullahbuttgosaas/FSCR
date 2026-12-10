# CHANGELOG: Manage Action Controls

## 1.0.0 (2026-12-08, AA)
- First version (template `scripts/gen/gen_s11_skills.py`). Own test `FSCRT_AA_GF_SA1`, ProcessId 100004743605003: PASS.
- First fresh test (stopped session, did not finish, not counted): action control on existing own source application FSCRT_AA_GF_SAF (ACF tester, ProcessId 100004743605319).
- Fresh F: `FSCRT_AA_GF_AC2F`, ProcessId 100004744583038: PASS; reported wrong sentence: Placeholders said 'Pick a NAME that does not exist yet', but NAME must already exist as a source application (Step 2 checks it; only the action control must be new); 'held 0 rows before the test' read as the expected count.

## 1.0.1 (2026-12-08, AA)
- Fixed: Placeholders now say NAME must already exist as a source application code (made first with Prerequisite 1 if missing) with no action control for the same action yet; the 0-rows line now says later runs add rows. (R tester made source application FSCRT_AA_GF_AC2R first, ProcessId 100004744582384.)
- Fresh R: `FSCRT_AA_GF_AC2R`, ProcessId 100004743616024: PASS, no wrong sentence.

## Tester suggestions (not applied)
- Put the source-application check first and name the prerequisite skill's path.
- Name a run subfolder for the prerequisite (e.g. <RUN>/source_app).
- Filter the Step 2 listing to NAME only.
- Tester made the prerequisite source application FSCRT_AA_GF_AC2F itself (ProcessId 100004744582164, manage-source-applications).
- R tester: run the source-application check (Step 2) before Step 1, or make the builder refuse a NAME missing from the lookup.
- R tester: say a brand-new NAME needs the whole manage-source-applications skill first (about 5 minutes) and which run subfolder to use.
