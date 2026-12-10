# Changelog: Manage Invoice Formats

## v1.0.0 (2026-12-05, AB, sitting 7)
- Skill written and tested live: failed.
- Own record: (none: all 4 tries refused) (ProcessId 100004743571887; 100004743573292; 100004744542303; 100004743573322).
- Batch 18. FAILED after 4 tries (all refused, nothing created). Cause: Oracle needs a valid InvoiceGroupName and a valid detail row, and neither can be read: the export is empty, there is no REST resource, no lookup holds the group names (search of lookups PJB_*GROUP*/GRP* found none). Tries: (1) LABOR without a group: PJB_INV_FMT_GRP_MND 'A valid grouping option is required' (100004743571887); (2) type INVOICES without a group: same error (100004743573292); (3) LABOR with InvoiceGroupName 'Contract Line Project/Task, Person' (name from an Oracle community post): the group was ACCEPTED, new error 'You must enter a valid detail record for the selected invoice format' (100004744542303); (4) same plus one detail row (StartPosition 1, EndPosition 30, Text): JBO-29000 / JBO-25009 Java exception (100004743573322), most likely because the detail row names no InvoiceGroupColumnName. Next step: make ONE invoice format on the Oracle page (Manage Invoice Formats), export the task, and copy its group and detail row values into a new PREFIX row (round trip).
- Earlier tries: four tries refused.
- Fresh test: not run (task failed) Records: . 
