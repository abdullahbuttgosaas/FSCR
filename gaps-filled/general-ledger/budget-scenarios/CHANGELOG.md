# CHANGELOG - budget-scenarios
- 26/11/2026 CSV route not used: it needs the seeded value set row in the ZIP (an FSM child row is processed only with its parent). Re-sending an existing record breaks the pack rule "never edit existing data"; the attempt was stopped before any upload.
- Own live test by REST POST: FSCRT_SS_GF_BS1 created in value set Accounting Scenario; GET count 1; export compare PASS (added 1, 0 changed).
- Fresh test FSCRT_SS_GF_BS1F: PASS (ValueId 454618). Wrong sentences reported and fixed: the suggested filter `grep -v href` still showed CreatedBy/LastUpdatedBy (now `grep -vE 'href|CreatedBy|LastUpdatedBy'`); UppercaseOnlyFlag was referenced but not read (added to the Prerequisite 1 fields).
- Re-test FSCRT_SS_GF_BS1R: PASS (ValueId 454619), no wrong sentence.
- Tester suggestions not applied: grep wanted fields instead; grep "count"; DESC length; one ZIP per folder; "cannot be deleted" is our rule, not an API limit.
