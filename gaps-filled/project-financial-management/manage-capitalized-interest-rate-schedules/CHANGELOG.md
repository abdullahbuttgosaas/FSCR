# Changelog: Manage Capitalized Interest Rate Schedules

## v1.0.0 (2026-12-05, AB, sitting 7)
- Skill written and tested live: failed.
- Own record: (none: all 3 tries refused) (ProcessId 100004743571915; 100004743574384; 100004743574410).
- Batch 18. FAILED after 3 tries (all refused, nothing created). Cause (proven by the same error three times): JBO-PJC PJC_IRS_INVALID_ORG_HIERARCHY (PJC-2220866) 'The organization hierarchy is invalid for the interest rate schedule because it either doesn't exist or isn't available for use.' Tries: (1) no tree columns (100004743571915); (2) the only ACTIVE tree of the environment, a department tree (PER_DEPT_TREE_STRUCTURE) (100004743574384); (3) the organization tree structure PER_ORG_TREE_STRUCTURE with its only tree, whose only version is in status DRAFT (100004743574410). The tree export (FND_MANAGE_TREES_AND_TREE_VERSIONS) shows no ACTIVE organization hierarchy. Next step: have an organization hierarchy tree with an ACTIVE version created or activated by the owner (skill manage-trees-and-tree-versions in common-features; activating the existing draft tree changes shared data, so it needs the owner's OK), then retry with its tree structure code, tree code and version name in the schedule row.
- Earlier tries: three tries refused.
- Fresh test: not run (task failed) Records: . 
