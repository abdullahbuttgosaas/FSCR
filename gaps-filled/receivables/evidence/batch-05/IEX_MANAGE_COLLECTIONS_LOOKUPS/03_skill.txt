# Manage Collections Lookups (IEX_MANAGE_COLLECTIONS_LOOKUPS): FAILED by FSM CSV import, do not use

## Status
FAILED on 2026-12-03. No skill is offered: a new lookup type could not be created for the Collections module. VERIFIED

## What it is
Collections lookups are lists of values for Advanced Collections. The task's FSM package has the 4 generic lookup
CSVs (`ORA_FINANCIALS_GENERIC_LOOKUP_TYPE.csv`, `FUN_APP_GENERIC_LOOKUP.csv` and their translations); all four were
empty in the export. VERIFIED

## What was tried (nothing was created)
1. A new type with ModuleKey IEX and ModuleType APPLICATION and no ModuleId: refused with "JBO-27014: Attribute
   ModuleId in LookupTypeEO is required". VERIFIED
2. Read the Collections module ID live by REST (`standardLookups` with `LookupType LIKE '%IEX%'`, `'ORA_IEX_%'`,
   `'%DUNNING%'`, `'%COLLECT%'`): no Advanced Collections lookup type is visible there, so no module ID could be
   read. VERIFIED A module ID must never be copied or guessed.

## Next step
Find the Collections module ID from a REST resource that lists application modules, then follow
`receivables-lookups/SKILL.md` with that ID. Or use the Manage Collections Lookups screen. GUESS
