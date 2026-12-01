# CHANGELOG - statistical-units-of-measure
- 26/11/2026 Read-only export: GL_STAT_ACCOUNT_UOM.csv, 0 rows; columns recorded.
- Safe way checked: an own account value with the test prefix. The test chart's natural account value set allows 4 characters; no account value set on the environment allows 15+ (REST count 0). So no own value can be made.
- Status written (unsafe to test): loading would attach a unit to an existing shared account value, which cannot be removed through CSV. Not loaded; no records created.
