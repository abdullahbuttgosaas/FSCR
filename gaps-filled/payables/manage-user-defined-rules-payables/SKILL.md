---
name: manage-user-defined-rules-payables
task_code: ORA_MANAGE_PAYABLES_QUEUE_DEFINITIONS
task_name: Manage User-Defined Rules for Payables
module: Payables
route: FSM setup CSV export/import (task level), ORA_RULE_UPLOADS.csv + 9 child CSVs (rule set of one workflow); no REST resource found
status_note: written, NOT tested (unsafe on a shared environment; see Rules and limits)
---

# Manage User-Defined Rules for Payables (CSV) - written, not tested

## What it is and when to use

Oracle's docs (Payables, "Overview of User-Defined Holds" / "How You Configure User-Defined Holds"): this task
holds the user-defined rules that put a hold on, or release a hold from, Payables invoices. Every eligible
invoice is evaluated against the rules at validation (refund invoices from Receivables and one-time payment
invoices are excluded). On the screen the rules are written in a downloaded spreadsheet template
("User-Defined Holds") and uploaded; the hold the rule applies must already exist (task
`AP_MANAGE_INVOICE_HOLDS_AND_RELEASES`, gap skill `manage-invoice-holds`).

Through FSM the rule set travels as one hierarchical package (VERIFIED from a read-only export):

| CSV | Level | Key / main columns |
| --- | --- | --- |
| `ORA_RULE_UPLOADS.csv` | 1 (top) | `WorkflowCode` (the seeded workflow), ActiveFlag, UploadStatusCode, JobStatusCode, StartDate, EndDate, CompositeRevision, JobDefinitionName, JobDefinitionPackage, TemplateFileName, JsonFileName, ZipFileName, LookupType, LookupCode, EnabledFlag |
| `ORA_DATASET.csv`, `ORA_RULELISTS.csv`, `ORA_TASK_CONFIGURATION.csv` | 2 | DatasetName/Value; ListName/Value; ConfigurationCode, ConfigurationParameters (hexBinary), ModuleId |
| `ORA_STAGE.csv` | 2 | StageName, CollectionName, StageKey, ParentStageKey |
| `ORA_PARTICIPANT.csv` | 3 | ParticipantName, ParticipantTypeCode, VoteOutcomeCode, RulesetName, RulesetActiveFlag |
| `ORA_RULE.csv` | 4 | RuleName, RuleAlias, RuleIndex, ActiveFlag, RulePriorityCode, RuleStartDate, RuleEndDate, SqlFilter |
| `ORA_ACTION.csv` | 5 | ActionTypeCode, ActionParameters, ListBuilderTypeCode, ApprovalGroupName, ... |
| `ORA_PATTERN.csv` / `ORA_CONDITION.csv` | 5 / 6 | FactPath, FactTypeName; LeftExpression, ConditionOperator, RightExpression |

Each child repeats its parents' keys in `ORA_<PARENT>.<Column>` columns. The same package (same CSV names)
is used by `ORA_IBY_MANAGE_USER_DEFINED_RULES_FOR_EMP_BANK_ACCT_APPROVALS`; the `WorkflowCode` tells them
apart (GUESS).

## Placeholders

| Placeholder | Meaning |
| --- | --- |
| `<FSCR_ROOT>` | FSCR repository root (run every command from there) |
| `<RUN>` | a run folder OUTSIDE the repository and outside any git repo |
| `<WORKFLOW_CODE>` | the seeded workflow code of the Payables user-defined holds rules (GUESS: read it from an export of an environment where rules were uploaded on the screen) |
| `<RULE_NAME>` | a new rule name with your test prefix |
| `<HOLD_NAME>` | an existing hold the rule applies |
| `<GF_SCRIPTS>` | `gaps-filled/payables/scripts` inside the pack |
| `<YOUR_TEST_PREFIX>` | the common start of your new names |

## Sign-in

Use FSCR's `core/auth/fusion-oauth-authentication` (`fusion_login.py`, token cache `auto`). A sign-in lasts
about one hour; on HTTP 401/403 sign in again. Never print tokens, server addresses or user names.

## Prerequisites

1. Signed in.
2. The hold the rule applies exists (gap skill `manage-invoice-holds`; VERIFIED that this skill works).
3. A working rule set to copy the structure from: the export of THIS environment is empty (0 rows in all 10
   CSVs, VERIFIED 2026-12-07), so take a read-only export from an environment where the rules were uploaded
   once through the screen template (GUESS: the export then shows the `WorkflowCode`, the dataset rows and
   the hexBinary `ConfigurationParameters`, which cannot be written by hand).
4. Approval of the environment owner (see Rules and limits).

## Export (read only)

```bash
python3 <GF_SCRIPTS>/gf_export.py --task-code ORA_MANAGE_PAYABLES_QUEUE_DEFINITIONS --run <RUN> --label before
python3 <GF_SCRIPTS>/inspect_export.py <RUN>/before.zip
```

"status (unknown)" is normal. VERIFIED: 10 CSVs, as in the table above.

## Build rows (GUESS - never loaded)

1. Copy the working rule set's `ORA_RULE_UPLOADS` row and its dataset / task-configuration rows UNCHANGED
   (a hierarchical child is processed only when its parent is in the same ZIP).
2. Add ONE stage/participant (reuse the existing ones unchanged), one `ORA_RULE` row with `RuleName` =
   `<RULE_NAME>`, `ActiveFlag` = `N`, and its `ORA_ACTION` (apply `<HOLD_NAME>`), `ORA_PATTERN` and
   `ORA_CONDITION` rows (a condition that only your own test invoice can match, e.g. invoice number =
   your prefix + `NONE`).
3. Build with `build_fsm_package.py --parent-rows ORA_RULE_UPLOADS.csv=WorkflowCode=<WORKFLOW_CODE> ...`
   (parent copied unchanged) and `--prefix <YOUR_TEST_PREFIX>`.

## Import (GUESS)

```bash
python3 <GF_SCRIPTS>/gf_import.py --task-code ORA_MANAGE_PAYABLES_QUEUE_DEFINITIONS --zip <RUN>/load.zip --run <RUN> --label imp1
```

Keep the ProcessId. `JobDefinitionName` / `CompositeRevision` suggest the import starts a job that deploys
the rule set (GUESS); check the log and the job.

## Read back (GUESS)

A second export compared with the first (`compare_fsm_exports.py ... --allow-unchanged-parent`): only your
rule's rows added, the copied parent rows "changed 0".

## Rules and limits

- UNSAFE ON A SHARED ENVIRONMENT (why this skill was not tested): the top record is the rule set of ONE seeded
  workflow (`WorkflowCode`), not a record with your own name. Creating it (this environment has none) turns on
  user-defined hold rules for EVERY eligible invoice of every business unit at validation, and a load that
  deploys a wrong rule set can stop or change invoice validation for everyone. An import cannot delete it, so
  the environment cannot be put back to "no rule set" (test-and-restore impossible: the old value is
  "absent"). A rule named with your prefix still lives inside that shared rule set.
- Safe when: a private test environment is used, or the environment owner approves a rule set for the
  workflow (then: one inactive rule with an impossible condition, as in Build rows).
- Never send an existing rule set changed: the next upload of the same workflow replaces it (GUESS).

## Worked example

None loaded. Read-only export 2026-12-07: ProcessId 100004744565851, 10 CSVs, 0 rows each.
