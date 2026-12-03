# Manage External Integration Routing Rules for Sales Orders (ORA_DOO_MANAGE_EXTERNAL_INTEGRATION_VIB_ROUTING_RULES) - FSM CSV route for the shared rule dictionary EILRouting (WRITTEN, NOT TESTED: unsafe)

## What it is and when to use
Order Management setup task **Manage External Integration Routing Rules for Sales Orders**. External integration routing rules decide which fulfillment system (connector) receives each fulfillment request of an order (shipment, activity, invoicing ...). The rules are Oracle Business Rules kept in **one shared rule
dictionary** (`EILRouting`), which FSCR's task-level CSV export/import moves as one XML document in one CSV cell.
**It was not loaded**: an import replaces that shared dictionary, which every fulfillment request of every order (routing to fulfillment systems) goes through, and Oracle rewrites
the dictionary on import, so the old value cannot be put back (see "Why it is unsafe"). Use this skill to read the
rules (export, safe anywhere) and, only in an environment of your own, to move the dictionary.

The "... for Sales Orders" tasks are written in the visual information builder on the setup page. Their task-level CSV export holds the rule dictionary named below (VERIFIED); whether the visual builder also keeps rules elsewhere is a GUESS (not seen in the export).

Route: FSM CSV. No public REST resource found (GUESS: none listed for rule dictionaries).

## Placeholders
| Placeholder | Meaning | Rule |
|---|---|---|
| `<FSCR>` | FSCR repository root (run every command from here) | |
| `<RUN>` | new, empty run folder outside any git repo and outside shared folders (exports hold user names) | |
| `<PREFIX>` | your test prefix, e.g. `FSCRT_XX_GF_` | upper case |
| `<GF>` | `gaps-filled` | |

## Notes for every run (VERIFIED)
- Use a separate empty folder for every export. Never list or print the file names in `<RUN>` or the metadata XML
  (they name the environment); quote only ProcessIds, codes and counts.
- Never print the `RuleDictionary` cell: it is a long XML document. Use `rule_dictionary_tool.py compare` to summarise it.
- `inspect_export.py` and `rule_dictionary_tool.py` raise Python's CSV field limit; other CSV readers must too
  (`csv.field_size_limit(2**31-1)`).

## Sign-in
`python3 core/auth/fusion-oauth-authentication/scripts/fusion_login.py --token-cache auto --open-browser`
(the person signs in in the browser; never type or print a password or token). On 401/403 sign in again.

## Prerequisites
1. None for the export. For a load (own environment only): the person who owns the rules agrees, and nobody else runs
   orders during the window.

## Export (read only, VERIFIED)
```bash
bash <GF>/common-features/scripts/export_task.sh <FSCR> ORA_DOO_MANAGE_EXTERNAL_INTEGRATION_VIB_ROUTING_RULES <RUN>/before
python3 <GF>/common-features/scripts/inspect_export.py <RUN>/before/*.zip --samples 0
python3 <GF>/common-features/scripts/rule_dictionary_tool.py compare <RUN>/before/*.zip <RUN>/before/*.zip
```
Four CSVs (VERIFIED), each with one row and the columns `RuleDictionaryName, RuleDictionaryVersion,
RuleDictionaryId, RuleDictionary, RuleDictionaryOwner`: `DOO_TRANSFORMATION_RULES.csv`,
`DOO_PROCESS_ASSIGNMENT_RULES.csv`, `ORA_DOO_EXTERNAL_INTERFACE.csv`, `ORA_FOM_ORDER_APPROVAL_RULE.csv`. All four hold
the same dictionary `EILRouting` (internal name `DOOExternalInterfaceLayerCustom`, owner `doo`, version 1). In the worked example it held
9 rules, all active (they route fulfillment requests of real orders); the package also holds `DOO_WEB_SERVICE_DETAILS.csv` (the connectors, 2 rows). The `compare` of the export with itself prints the dictionary name, size and rule names.

## Build rows (own environment only; GUESS except where marked)
A rule is not a CSV row: it lives inside the XML. There is no record of your own to add, and a dictionary under
another name is not read by order processing (it is not this task's record and the task export does not show it).
```bash
python3 <GF>/common-features/scripts/rule_dictionary_tool.py add-rule --export <RUN>/before/*.zip --name <PREFIX>R1 --out <RUN>/add.zip
python3 <GF>/common-features/scripts/rule_dictionary_tool.py restore  --export <RUN>/before/*.zip --out <RUN>/restore.zip
```
`add-rule` copies the four rows and inserts one **inactive** rule `<PREFIX>R1` (print action only) into the first rule
set; `restore` packages the exported rows unchanged. Write real rules on the setup page, not in the XML.

## Import (own environment only)
```bash
bash <GF>/common-features/scripts/import_task.sh <FSCR> ORA_DOO_MANAGE_EXTERNAL_INTEGRATION_VIB_ROUTING_RULES <RUN>/add.zip <RUN>/import
python3 <GF>/common-features/scripts/log_lines.py <RUN>/import
```
VERIFIED for the same package type (Manage Product Transformation Rules, unchanged round trip): detail object
`RuleDictionarySetup` "1 rows were processed. 0 rows of them failed", "Total Objects Failed: 0".

## Read back
```bash
bash <GF>/common-features/scripts/export_task.sh <FSCR> ORA_DOO_MANAGE_EXTERNAL_INTEGRATION_VIB_ROUTING_RULES <RUN>/after
python3 <GF>/common-features/scripts/rule_dictionary_tool.py compare <RUN>/before/*.zip <RUN>/after/*.zip
```
Expect `added ['<PREFIX>R1(active=false)']` and otherwise the same rules (GUESS). Even an unchanged import shows
`identical=False` (VERIFIED, see below).

## Why it is unsafe (reason for status written)
- (a) The load **overwrites an existing, seeded, shared record**: the one `EILRouting` dictionary, used by every fulfillment request of every order (routing to fulfillment systems). No
  `<PREFIX>` record can be created: rules are XML inside that one record, and order processing reads only this
  dictionary name.
- (b) **It cannot be put back.** VERIFIED on 2026-12-03 with the same package type (Manage Product Transformation
  Rules, dictionary ProdTransform): the exported dictionary was imported **unchanged** (import 100004743566145,
  0 failed), and the after-export (100004744540088) was **not identical**: Oracle rewrote two internal counters of the
  XML on import (the data model's `UpdateNumber` 199 -> 95 and the linked base dictionary's `UpdateNumber` 950 -> 969);
  rules and everything else unchanged. So a restore import cannot give back the old value either, and test-and-restore
  cannot be proven ("export again and prove it matches the first export" fails by design).
- Between a load and a restore, every fulfillment request of every order (routing to fulfillment systems) would run through the changed dictionary.

## What would make it safe
An environment (or pod) used only by you; or the agreement of the rules' owner to accept a dictionary whose internal
counters change (content proven equal by `rule_dictionary_tool.py compare`: same rule names, only `UpdateNumber`
values differ) plus a short window with no other orders.

## Rules and limits
- Never import this package in a shared environment. Never print the dictionary XML.
- The tool refuses a rule name without `FSCRT_` and refuses to add a rule that already exists.
- Never print tokens, server addresses or user names; keep exports and logs in `<RUN>`.

## Worked example (VERIFIED live, ProcessIds only)
Export 100004744539116: 4 CSVs, one `EILRouting` version 1 row each, 9 rules, all active (they route fulfillment requests of real orders); the package also holds `DOO_WEB_SERVICE_DETAILS.csv` (the connectors, 2 rows). Nothing of this task was imported.
