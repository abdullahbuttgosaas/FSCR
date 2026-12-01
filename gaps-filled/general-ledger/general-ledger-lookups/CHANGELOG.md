# CHANGELOG - general-ledger-lookups
- 01/12/2026 Probes: genericLookups has no GL types; standardLookups holds the GL module's user lookup types (8). Module id read from GL_JOURNALS_WATCHLIST.
- Own live test by REST: type FSCRT_SS_GF_LT1 + code FSCRT_SS_GF_C1; GET count 1; FSM export of the task compare PASS (added 4, 0 changed), ModuleKey GL.
- Fresh test FSCRT_SS_GF_LT1F / C1F: PASS, no wrong sentence.
- Tester suggestions not applied: the export may already hold other users' types; 16-character type also loads; hide the export command's console output; agent runs should stop if no browser; delete run folders afterwards.
