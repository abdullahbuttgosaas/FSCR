# Changelog: Manage Travel Partner Integrations (GoSaaS gap fill)

- own test: `GAPFILL_AB_E7_TP1` (THIRD_PARTY) ProcessId 100004743500452 (try 1 100004743497521 refused: ContactPerson required; nothing created)
- fresh F (v1.0.0): `GAPFILL_AB_E7_TP2F` ProcessId 100004743498985: import PASS, compare FAIL (own row TP1 SSOLink placeholder -> empty; live GET_THERE row unchanged)
- v1.0.1: rows of one partner code share partner-level columns. Step 1 now stops if a live row uses PARTNER; no placeholder SSOLink; Step 4 shows how to read a change on own earlier rows (prints names and column names only) and stops if a live row changed; rule 1 updated.
- re-test R (v1.0.1): `GAPFILL_AB_E7_TP3R` ProcessId 100004743500558: PASS (added 1, changed 0), no wrong sentence.
- Version 1.0.1 is final.
- Tester suggestions not applied: count the unzipped files in Step 1; echo rc after the import; add the R run to the worked example; note that the builder prints Windows-style ZIP paths.
