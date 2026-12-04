# Changelog: Allow Cost Transactions with Zero Quantity as Nonbillable

## 1.0.2 (2026-12-05, AB, batch 21)
- Written from the empty export of this task, REST and the live test. Own test: own test-and-restore: change N -> Y ProcessId 100004744548859, restore ProcessId 100004744543505, REST proves both.
- Fresh tests: F v1.0.0 100004744546716/100004744549790; R v1.0.1 100004743576654/100004744546955; R2 v1.0.2 100004744547406/100004744543918 (change/restore)
- Wording fixed after a fresh tester: v1.0.0 -> v1.0.1: after an earlier import the export holds 1 option row, 1 value row and 3 level rows (not 0), the builder line says 'copied unchanged from the export' in that case, rule 3 about audit columns. v1.0.1 -> v1.0.2: the example 'change:N restore:Y' replaced by this task's own values; Step 5 must start only after the change import returned (never in parallel with Step 4), Step 5 also after a FAIL log when the value changed
- Tester notes: paths with spaces (use quotes and a shell function, never a variable holding the python command); copyable per-call preamble; set the tool timeout to 480000 ms or more for exports and imports; ProcessIds do not increase in order; one combined Step 4+5 block; ready command for the unit-of-measure check; Step 1 row-count listing prints only unzipped CSV names (safe)
