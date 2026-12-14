# CHANGELOG - Manage Intelligent Document Recognition Options

## 2026-12-07 (sitting 3, batch 06)
- Export before (ProcessId 100004744567003): options 0 rows, extensions 0 rows. Two independent objects
  (IdrSetupOptionVO, IdrOptionExtensionsVO).
- Safe way tried first: a new disabled extension row with a PREFIX code.
  - try 1 FSCRT_AK_GF_IDR1, ProcessId 100004743596797: JBO-27041 ExtensionOptionId (19 digits) exceeds the
    decimal places allowed. Export after: 0 rows.
  - try 2 (+ CreatedBy/LastUpdatedBy = SubmittedBy), ProcessId 100004744567645: same error, same key.
  - try 3 shorter code FSCRT_AK_GF_I3, ProcessId 100004743597915: same error, different 19-digit key. Export
    after: 0 rows.
- No round trip or column compare possible (no working record). The options row (possible prerequisite) is
  a single absent global record: judged unsafe. SKILL.md written in full (GUESS parts labelled).
