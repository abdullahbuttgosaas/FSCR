# CHANGELOG - processing-schedules
- 26/11/2026 Own live test FSCRT_SS_GF_PS1 (disabled, existing calendar, day 1): FSM ProcessId 4489826, Succeeded 1/1, compare PASS.
- Fresh test FSCRT_SS_GF_PS1F: ProcessId 4489870, PASS. Reported "wrong": inspect_export.py --match prints user names. Checked: the current helper prints `<hidden>` for CreatedBy/LastUpdatedBy/LastUpdateLogin, and built ZIPs hold none. No change to the skill.
- Tester suggestions not applied: 16 characters also load; say where to find a calendar name; export prints "StatusCode: (unknown)" on success; export console output shows the environment name.
