# CHANGELOG: Search Facility Schedules

## 2026-12-04 (sitting 5, batch 08)
- Read-only export: ZMM_SR_SCHEDULE.csv (+ _TRANSLATION), ORA_SCHEDULE_WORKDAY_PATTERNS.csv, ORA_SCHEDULE_EXCEPTION_ASSOCIATION.csv; 31 schedules before.
- Own test FSCRT_HF_GF_SCH1: ProcessId 100004743574005, 0 failed objects; after-export 32 schedules; REST schedules count 1, only prefix rows added, existing changed 0.
- Skill written (VERIFIED parts from the live test).
- Task judged not screen-only: its export holds the schedule package and a new schedule loads.
- REST read-back: schedules?q=Name='FSCRT_HF_GF_SCH1' count 1.
- Fresh test F (FSCRT_HF_GF_SCH1F, ProcessId 100004743571767): PASS (REST count 1). Reported: the pattern list covers only patterns used by a schedule; which existing schedule to copy was vague. Clarified; plus the shared 'rows added N' fix.
- Fresh test R (FSCRT_HF_GF_SCH1R, ProcessId 100004743574196): PASS (REST count 1). Reported the placeholder 'max 30 characters' vs the rule 'GUESS: 30': not changed, the placeholder is an instruction to stay within that length, not a claim about Oracle.
- Tester suggestions not applied (not errors): name the known-good pattern and warn against ELAPSED patterns; say what the build prints.
