# CHANGELOG

- 2026-12-03 v1.0.0 written by AB from the live export and own test own item GAPFILL_AB_CM5_IT1 (REST itemsV2 HTTP 201 in master and inventory organization); try 1 refused (no CreationSourceCode, ProcessId 100004743560658, nothing created); try 2 ProcessId 100004744526714.
- 2026-12-03 own try 1 refused (no CreationSourceCode, 100004743560658), try 2 PASS (100004744526714).
- 2026-12-03 fresh test F: GAPFILL_AB_CM5_IT2F, ProcessId 100004744527602, PASS; wrong order of grant check, <TODAY> twice, <NAME> undefined, ledger Name vs cost organization name.
- 2026-12-03 v1.0.1: Step 1 export first, one <TODAY>, name placeholder <NAME>, ledger Name note, how to pick profile values.
- 2026-12-03 R re-test: GAPFILL_AB_CM5_IT3R, ProcessId 100004744527659, PASS, no wrong sentence.
- Tester suggestions not applied (each would need a re-test): note that EffectiveStartDate is stored as 0001/01/01; a --grep <CO_CODE> example to shorten the relationships listing.
