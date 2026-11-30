# Changelog: Manage Travel Itinerary Validation Rules (GoSaaS gap fill)

- own try 1, ZIP with --only: Completed with errors (getChildNodes) but set and 7 rules created: `GAPFILL_AB_E3_TVR1 (7 rules, disabled)` ProcessId 100004743493321
- own try 2, all files: Completed successfully: `GAPFILL_AB_E3_TVR2 (2 rules, disabled)` ProcessId 100004743492636
- fresh F (v1.0.0): `GAPFILL_AB_E3_TVR3F` ProcessId 100004743493345
- re-test R (v1.0.1): `GAPFILL_AB_E3_TVR4R` ProcessId 100004743494795
- re-test R2 (v1.0.2): `GAPFILL_AB_E3_TVR5R` ProcessId 100004744454941
- Version 1.0.2 is final. Round F (v1.0.0) PASS but reported wrong/unclear sentences: Step 1 second block lacked the export line; Step 3 said the 1-row line is the set (log prints it under Travel Data Validation Rule). Fixed in v1.0.1; round R PASS, but the tester showed 'every existing set holds the same 7' was no longer true (own TVR2 holds 2). Fixed in v1.0.2; round R2 (v1.0.2): PASS, no wrong sentence (clarity remarks only: duplicate progress-line mention, 1-row line under rule object; not applied).
- Tester suggestions not applied: add later runs to the worked example.
