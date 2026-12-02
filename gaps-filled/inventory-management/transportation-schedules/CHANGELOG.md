# CHANGELOG: Manage Transportation Schedules

## 01/12/2026 (sitting 3, batch 05)
- Read-only export: WSH_CALENDAR_ASSIGNMENT.csv, ORA_WSH_TRANSPORTATION_SCHEDULE_SITE_ASSIGNMENT.csv; 4 assignments before.
- First try succeeded.
- Own test record FSCRT_HF_GF_CAR1: ProcessId 100004743519680, 0 failed objects; after-export 5 assignments, only prefix rows added, existing changed 0.
- Skill written (VERIFIED parts from the live test).
- Prerequisite carrier FSCRT_HF_GF_CAR1 created by FSM CSV (WSH_MANAGE_CARRIERS, ProcessId 100004744475285); Oracle assigned its own party number.
- Fresh test F (carrier FSCRT_HF_GF_CAR1F, assignment ProcessId 100004744479385): PASS. Wrong sentences fixed: the schedules REST query failed with a space in the name (now %20); the compare lists the carrier name, not the assignment code; the carrier prerequisite had no commands.
- Fresh test R (FSCRT_HF_GF_CAR1R, ProcessId 100004744479786): PASS. Wrong sentences fixed: the carriers REST check had no script path; the site-assignment CSV is not empty in the export (send none of its rows).
- Fresh test R2 (FSCRT_HF_GF_CAR2R, ProcessId 100004743524214): PASS. Misleading order fixed: the Step 1 name check for this task must grep the party number (now a prerequisite note); onlyData=true added to REST reads.
- Fresh test R3 (FSCRT_HF_GF_CAR3R, ProcessId 100004743526691): PASS, no wrong sentence reported.
- Tester suggestions not applied (not errors): <NAME> is not defined for this task (the carrier name plays its part); say to skip the schedule look-ups when running Steps 1-4 for the carrier.
