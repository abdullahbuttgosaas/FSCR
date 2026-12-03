# CHANGELOG: Manage Receivables Distribution Sets

- 2026-12-03 written; own test FSCRT_AM_GF_DS1, import ProcessId 100004743560957: 1 row processed (top object), 0 failed; after-export only FSCRT_AM_GF_DS1 rows added, 0 removed or changed.
- 2026-12-03 fresh test (FSCRT_AM_GF_DSF): FAIL before import (nothing created): the BU's primary ledger from REST had no revenue accounts. Reported 2 wrong sentences.
- 2026-12-03 fixed: BU and ledger now come from the Receivables activities export (BuName, SOBName); the chart is read live by ledger name.
- 2026-12-03 retest (FSCRT_AM_GF_DSR): PASS, ProcessId 100004744527778; no wrong sentence.
- Suggestions not applied: quote the compare's last line with its 'RESULT:' start; say the export shows dates as YYYY/MM/DD.
