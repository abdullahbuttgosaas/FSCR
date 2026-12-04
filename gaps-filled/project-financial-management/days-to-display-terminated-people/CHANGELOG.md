# Changelog: Specify Number of Days to Display People with Terminated Assignments

## 1.0.2 (2026-12-05, AB, batch 22)
- Written from the empty export of this task, REST and the live test. Own test: own test-and-restore: change 0 -> 1 ProcessId 100004743576133, restore ProcessId 100004744543622, REST proves both.
- Fresh tests: F v1.0.0 100004744547297/100004743576355; R v1.0.1 100004743576639/100004743576708; R2 v1.0.2 100004743576881/100004744543933
- Wording fixed after a fresh tester: v1.0.0 -> v1.0.1: after an earlier import the export holds 1 option row, 1 value row and 3 level rows (not 0), the builder line says 'copied unchanged from the export' in that case, rule 3 about audit columns. v1.0.1 -> v1.0.2: the example 'change:N restore:Y' replaced by this task's own values; Step 5 must start only after the change import returned (never in parallel with Step 4), Step 5 also after a FAIL log when the value changed
- Tester notes: paths with spaces (use quotes and a shell function, never a variable holding the python command); copyable per-call preamble; set the tool timeout to 480000 ms or more for exports and imports; ProcessIds do not increase in order; one combined Step 4+5 block; ready command for the unit-of-measure check; Step 1 row-count listing prints only unzipped CSV names (safe)
