# Changelog: Manage Expense Report Audit Selection Rules (GoSaaS gap fill)

- own test: `GAPFILL_AB_E5_AS1 assigned to GAPFILL_AB_B15_BU1` ProcessId 100004743499028
- fresh F (v1.0.0): `GAPFILL_AB_E5_AS2F -> GAPFILL_AB_B15_BU2F` ProcessId 100004743498444
- re-test R (v1.0.1): `GAPFILL_AB_E5_AS3R -> GAPFILL_AB_B15_BU5R` ProcessId 100004743497414
- Version 1.0.1 is final. Round F (v1.0.0) PASS but reported unclear sentences: '5-file package' vs '6 files', row counts not tied to file names, position of the '0 rows' log line. Fixed in v1.0.1 (plus mkdir RUN first). Round R (v1.0.1) PASS; it called two shared template sentences unclear (which 'audit columns'; approving 'the environment' when names are not printed): not wrong, kept as suggestions.
- Tester suggestions not applied: name the audit columns; say 'the shared test environment' in the approval line; list the log lines in log order; put row counts next to file names; echo rc after export/import; say 'STOP = do not import'.
