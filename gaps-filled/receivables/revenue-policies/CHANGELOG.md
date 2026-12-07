# CHANGELOG: Manage Revenue Policies (GoSaaS gap fill)

## 1.0.0 (2026-12-07, AB, batch 14) - written, unsafe to test
- Unsafe: revenue policies are columns of AR_SYSTEM_OPTIONS, one row per business unit (19); a test would overwrite a live business unit's options; a new row needs a new business unit.
