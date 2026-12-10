task_code: PJB_MANAGE_INVOICE_FORMATS
task_name: Manage Invoice Formats
module: Project Financial Management
status: failed
filled_by: AB
date: 2026-12-05
minutes_to_write: 5
minutes_to_test: 8
waiting_minutes: 6
fresh_claude_pass: not run (task failed)
route: FSM CSV (PJB_INVOICE_FORMAT + PJB_INVOICE_FORMAT_DETAIL), rows written in full; no REST resource found
depends_on: a valid grouping option (InvoiceGroupName) and the column names of the detail rows (unreadable: no REST, empty export)
test_records: (none: all 4 tries refused) (ProcessId 100004743571887; 100004743573292; 100004744542303; 100004743573322)
notes: Batch 18. FAILED after 4 tries (all refused, nothing created). Cause: Oracle needs a valid InvoiceGroupName and a valid detail row, and neither can be read: the export is empty, there is no REST resource, no lookup holds the group names (search of lookups PJB_*GROUP*/GRP* found none). Tries: (1) LABOR without a group: PJB_INV_FMT_GRP_MND 'A valid grouping option is required' (100004743571887); (2) type INVOICES without a group: same error (100004743573292); (3) LABOR with InvoiceGroupName 'Contract Line Project/Task, Person' (name from an Oracle community post): the group was ACCEPTED, new error 'You must enter a valid detail record for the selected invoice format' (100004744542303); (4) same plus one detail row (StartPosition 1, EndPosition 30, Text): JBO-29000 / JBO-25009 Java exception (100004743573322), most likely because the detail row names no InvoiceGroupColumnName. Next step: make ONE invoice format on the Oracle page (Manage Invoice Formats), export the task, and copy its group and detail row values into a new PREFIX row (round trip).
