# Changelog: Allow Account Updates on Project-Related Distributions

## 1.0.2 (2026-12-05, AB, batch 21)
- Written from the empty export of this task, REST and the live test. Own test: own test: USER value Y for GAPFILL_AB_B11_U1, ProcessId 100004744549325.
- Fresh tests: USER GAPFILL_AB_B11_U2F = Y (F, v1.0.0, ProcessId 100004744546766); U3R = N (R, v1.0.1, 100004744547361); U4R = Y (R2, v1.0.2, 100004743577027)
- Wording fixed after a fresh tester: v1.0.0 -> v1.0.1: export row counts after an earlier import, builder line wording, rule 3. v1.0.1 -> v1.0.2: a '#' comment inside the SCIM command continuation removed (it cut the command), worked example ProcessId filled in, note that VALUE may equal the SITE value (then only the user-value count proves it)
- Tester notes: paths with spaces (use quotes and a shell function, never a variable holding the python command); copyable per-call preamble; set the tool timeout to 480000 ms or more for exports and imports; ProcessIds do not increase in order; one combined Step 4+5 block; ready command for the unit-of-measure check; Step 1 row-count listing prints only unzipped CSV names (safe)
