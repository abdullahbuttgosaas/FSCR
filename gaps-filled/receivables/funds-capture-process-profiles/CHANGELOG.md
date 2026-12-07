# CHANGELOG: Manage Funds Capture Process Profiles (GoSaaS gap fill)

## 1.0.0 (2026-12-07, AB, batch 11) - failed
- Try 1 GAPFILL_AB_AR11_FCP1 under Global Settlements: refused BepAccountId required (ProcessId 100004744564280).
- Try 2 GAPFILL_AB_AR11_FCP2 under the one system EFT profile on a payment system with accounts, Key1 + Suffix set: refused IBY_FCPP_TRANS_INCOMPLETE (ProcessId 100004743595201; connection dropped, log recovered by ProcessId).
- Try 3 GAPFILL_AB_AR11_FCP3 + outbound and inbound transmission configurations: same refusal (ProcessId 100004744565194).
- Exports after tries 1-2 and 3: no rows added. SKILL.md records what was learned and the next step.
