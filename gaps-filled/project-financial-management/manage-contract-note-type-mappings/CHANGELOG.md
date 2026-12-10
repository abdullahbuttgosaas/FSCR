# CHANGELOG: Manage Contract Note Type Mappings

## 1.0.0 (2026-12-08, AA)
- First version (tested skill `manage-project-note-type-mapping` by exact text replacement (`scripts/gen/gen_s11_skills.py`)). Own test `FSCRT_AA_GF_CNM1`, ProcessId 100004744569768: PASS.
- First fresh test (stopped session, did not finish, not counted): FSCRT_AA_GF_CNMF (100004743605306).
- Fresh F: `FSCRT_AA_GF_CNM2F`, ProcessId 100004744580871: PASS; reported wrong sentence: the NOTETYPE placeholder ('your own test code; the gap skill manage-project-note-type makes one') read as if every tester must make a new note type, while Prerequisite 1 and the worked example reuse the existing PREFIX code.

## 1.0.1 (2026-12-08, AA)
- Fixed: the NOTETYPE placeholder now says to reuse an existing PREFIX note type code (e.g. the one of Prerequisite 1) and to make one only when none exists.
- Fresh R: `FSCRT_AA_GF_CNM2R`, ProcessId 100004744580974: PASS, no wrong sentence.

## Tester suggestions (not applied)
- Step 1: check that NOTETYPE exists (in MappedLookupCode of the export) before building.
- Say that two rows sent show in the log as 1 row under one object (Object Lookup Mapping).
- Python: python3 3.9 also ran every step on this Mac (not applied as a fix: the placeholder names FSCR's stated 3.10+ requirement; kept as a note).
- R tester: give a one-liner listing existing PREFIX codes in MappedLookupCode.
- R tester: say the builder prints the local ZIP path; run Steps 2 to 4 in one shell call.
