# CHANGELOG - accounting-calendar-open-first-period
- 01/12/2026 Own live test FSCRT_SS_GF_CA1: FSM ProcessId 4503417, Succeeded 1/1, compare PASS (13 rows, 0 changed).
- 01/12/2026 Fresh test CA1F not run: the filler gave a 16-character name (limit 15). Wording fixed ("cut to 15" removed; length check before the export).
- 01/12/2026 Re-test FSCRT_SS_GF_CAR: ProcessId 4504071, Succeeded.
- 02/12/2026 CAR read back: compare `added_prefix_rows=13 removed_or_changed_existing_rows=0 -> PASS`; REST accountingCalendarsLOV count 1 with its own MONTH<number> period type.
