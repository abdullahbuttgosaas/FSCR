---
name: manage-user-defined-rules-emp-bank-acct
task_code: ORA_IBY_MANAGE_USER_DEFINED_RULES_FOR_EMP_BANK_ACCT_APPROVALS
task_name: Manage User-Defined Rules for Employee Bank Account Approvals
module: Payables
route: FSM setup CSV export/import (task level), ORA_RULE_UPLOADS.csv + 9 child CSVs (rule set of one workflow); no REST resource found
status_note: written, NOT tested (unsafe on a shared environment; see Rules and limits)
---

# Manage User-Defined Rules for Employee Bank Account Approvals (CSV) - written, not tested

## What it is and when to use

Oracle's 25B readiness notes ("Employee Bank Account Ownership Verification Workflow"): this task holds the
approval rules for employee bank accounts entered on the Personal Payment Method page. You opt in to the
feature, download the simplified rule template from this task, name the approvers (users or groups) and
upload it. Users who configure it need the privilege `IBY_MANAGE_BANK_ACCOUNT_APPROVALS_PRIV`. When approvals
are used, employee bank accounts must not be created or updated through HDL.

Through FSM the rule set travels as one hierarchical package (VERIFIED from a read-only export; the same 10
CSVs as `ORA_MANAGE_PAYABLES_QUEUE_DEFINITIONS`):

| CSV | Level | Key / main columns |
| --- | --- | --- |
| `ORA_RULE_UPLOADS.csv` | 1 (top) | `WorkflowCode` (the seeded workflow), ActiveFlag, UploadStatusCode, JobStatusCode, StartDate, EndDate, CompositeRevision, JobDefinitionName, JobDefinitionPackage, TemplateFileName, JsonFileName, ZipFileName, LookupType, LookupCode, EnabledFlag |
| `ORA_DATASET.csv`, `ORA_RULELISTS.csv`, `ORA_TASK_CONFIGURATION.csv` | 2 | DatasetName/Value; ListName/Value; ConfigurationCode, ConfigurationParameters (hexBinary), ModuleId |
| `ORA_STAGE.csv` | 2 | StageName, CollectionName, StageKey, ParentStageKey |
| `ORA_PARTICIPANT.csv` | 3 | ParticipantName, ParticipantTypeCode, VoteOutcomeCode, RulesetName, RulesetActiveFlag |
| `ORA_RULE.csv` | 4 | RuleName, RuleAlias, RuleIndex, ActiveFlag, RulePriorityCode, RuleStartDate, RuleEndDate, SqlFilter |
| `ORA_ACTION.csv` | 5 | ActionTypeCode, ListBuilderTypeCode, ApprovalGroupName, ResourceLbUsers, AutoActionFlag, AutoActionCode, ... |
| `ORA_PATTERN.csv` / `ORA_CONDITION.csv` | 5 / 6 | FactPath, FactTypeName; LeftExpression, ConditionOperator, RightExpression |

Each child repeats its parents' keys in `ORA_<PARENT>.<Column>` columns.

## Placeholders

| Placeholder | Meaning |
| --- | --- |
| `<FSCR_ROOT>` | FSCR repository root (run every command from there) |
| `<RUN>` | a run folder OUTSIDE the repository and outside any git repo |
| `<WORKFLOW_CODE>` | the seeded workflow code of employee bank account approvals (GUESS: read it from an export of an environment where the template was uploaded on the screen) |
| `<RULE_NAME>` | a new rule name with your test prefix |
| `<GF_SCRIPTS>` | `gaps-filled/payables/scripts` inside the pack |
| `<YOUR_TEST_PREFIX>` | the common start of your new names |

## Sign-in

Use FSCR's `core/auth/fusion-oauth-authentication` (`fusion_login.py`, token cache `auto`). A sign-in lasts
about one hour; on HTTP 401/403 sign in again. Never print tokens, server addresses or user names.

## Prerequisites

1. Signed in, with `IBY_MANAGE_BANK_ACCOUNT_APPROVALS_PRIV` (Oracle's notes).
2. The approver user or approval group named in the action exists (GUESS: a user-based action names a user;
   never put a user name in a skill or evidence file - read it at run time).
3. A working rule set to copy the structure from: the export of THIS environment is empty (0 rows in all 10
   CSVs, VERIFIED 2026-12-07), so take a read-only export from an environment where the template was uploaded
   once through the screen (GUESS).
4. Approval of the environment owner (see Rules and limits).

## Export (read only)

```bash
python3 <GF_SCRIPTS>/gf_export.py --task-code ORA_IBY_MANAGE_USER_DEFINED_RULES_FOR_EMP_BANK_ACCT_APPROVALS --run <RUN> --label before
python3 <GF_SCRIPTS>/inspect_export.py <RUN>/before.zip
```

"status (unknown)" is normal. VERIFIED: 10 CSVs, as in the table above.

## Build rows (GUESS - never loaded)

1. Copy the working rule set's `ORA_RULE_UPLOADS` row and its dataset / task-configuration rows UNCHANGED.
2. Add one `ORA_RULE` row `<RULE_NAME>` with `ActiveFlag` = `N`, plus its action, pattern and condition rows
   (a condition no real bank account can match).
3. Build with `build_fsm_package.py --parent-rows ORA_RULE_UPLOADS.csv=WorkflowCode=<WORKFLOW_CODE>
   --prefix <YOUR_TEST_PREFIX> ...`.

## Import and read back (GUESS)

```bash
python3 <GF_SCRIPTS>/gf_import.py --task-code ORA_IBY_MANAGE_USER_DEFINED_RULES_FOR_EMP_BANK_ACCT_APPROVALS --zip <RUN>/load.zip --run <RUN> --label imp1
```

Keep the ProcessId. Then a second export compared with the first (`compare_fsm_exports.py ...
--allow-unchanged-parent`): only your rule's rows added, the copied parent rows "changed 0".

## Rules and limits

- UNSAFE ON A SHARED ENVIRONMENT (why this skill was not tested): the top record is the rule set of ONE seeded
  workflow (`WorkflowCode`), not a record with your own name. Uploading it is the opt-in: from then on every
  employee's bank account change on the Personal Payment Method page goes to approval, for every person
  using the environment, and bank accounts may no longer be loaded through HDL. An import cannot delete the
  rule set, so the environment cannot be put back to "not opted in" (test-and-restore impossible: the old
  value is "absent").
- Safe when: a private test environment is used, or the environment owner has already opted in and approves
  one inactive test rule.

## Worked example

None loaded. Read-only export 2026-12-07: ProcessId 100004744566123, 10 CSVs, 0 rows each.
