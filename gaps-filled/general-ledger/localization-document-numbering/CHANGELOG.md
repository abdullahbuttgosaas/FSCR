# CHANGELOG - localization-document-numbering
- 02/12/2026 Own test try 1 FSCRT_SS_GF_DS1 (15 chars): ProcessId 4507113 Failed, JBO-27040 SeriesCode exceeds the maximum length. Nothing created.
- 02/12/2026 Try 2 FSCRT_SS_GF_2 (13 chars, shortest prefixed form): ProcessId 4507130 Failed, same error. Compare 0 added, 0 changed.
- Not loaded further: the SeriesCode limit (12 or fewer) is shorter than the required test prefix; an unprefixed code is not allowed by the pack rules. Skill written with the load steps marked GUESS.
