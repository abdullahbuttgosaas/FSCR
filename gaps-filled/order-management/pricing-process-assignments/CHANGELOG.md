# CHANGELOG - Manage Pricing Process Assignments (ORA_QP_MANAGE_PRICING_PROCESS_ASSIGNMENTS)

## 2026-12-01 (sitting 2, batch 04)
- Read-only export; safe ways checked (new PREFIX record, test-and-restore) and none possible; SKILL.md written, not loaded. Unsafe to test: an assignment makes a shared, seeded pricing operation run another algorithm for every user (no PREFIX operation exists), and the CSV import cannot remove it again (no delete; export has 0 rows, so no old value to restore). Safe with: an environment of your own, an operation only own test transactions use, or a proven way to remove the assignment. Export 100004743528063 (0 rows).
