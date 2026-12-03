"""Added by GoSaaS, not part of official FSCR. Gap fill, Procurement 2026-11-25; extended for
Project Financial Management 2026-12-01 (set-enabled lookups, separate codes read). Offline: no Oracle call.

Turns a REST read of ONE existing lookup type into the UNCHANGED type row for build_csv_package.py
(the FSM lookup package needs the parent type row in the same ZIP for a new code to be processed).

Kinds:
  standard     REST standardLookups/<TYPE>      -> FND_APP_STANDARD_LOOKUP.csv
               copies LookupType, Meaning, Description, ModuleId, CustomizationLevel, RestAccessSecured
  set-enabled  REST setEnabledLookups/<TYPE>    -> FND_APP_SET_ENABLED_LOOKUP.csv
               copies the same plus ReferenceGroupName
Audit columns stay empty. Codes: pass the full code list read with
  <resource>/<TYPE>/child/lookupCodes?limit=500&onlyData=true  as --codes-json
(expand=lookupCodes returns only the first 25 codes; VERIFIED in Expenses).

Checks (STOP, prints no row): the type allows new codes (CustomizationLevel E or U), the code list is complete
(hasMore false), each --new-code is not already a code of the type, each --new-meaning is not already a meaning.

Usage: python -I lookup_type_row.py <type.json> --codes-json <codes.json> [--kind standard|set-enabled]
                                    [--new-code CODE ...] [--new-meaning TEXT ...]   -> prints the --row value
"""
import argparse
import json
import sys

FILES = {"standard": "FND_APP_STANDARD_LOOKUP.csv", "set-enabled": "FND_APP_SET_ENABLED_LOOKUP.csv"}
COLS = {"standard": ("LookupType", "Meaning", "Description", "ModuleId", "CustomizationLevel", "RestAccessSecured"),
        "set-enabled": ("LookupType", "ReferenceGroupName", "Meaning", "Description", "ModuleId",
                        "CustomizationLevel", "RestAccessSecured")}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("json")
    ap.add_argument("--codes-json")
    ap.add_argument("--kind", choices=FILES, default="standard")
    ap.add_argument("--new-code", action="append", default=[])
    ap.add_argument("--new-meaning", action="append", default=[])
    a = ap.parse_args()
    d = json.load(open(a.json, encoding="utf-8"))
    if "items" in d:
        if len(d["items"]) != 1:
            sys.exit(f"STOP: expected 1 lookup type, found {len(d['items'])}")
        d = d["items"][0]
    lvl = d.get("CustomizationLevel")
    if lvl not in ("E", "U"):
        sys.exit(f"STOP: CustomizationLevel {lvl!r}: this type does not allow new codes")
    codes = []
    if a.codes_json:
        c = json.load(open(a.codes_json, encoding="utf-8"))
        if c.get("hasMore"):
            sys.exit("STOP: the code list is not complete (hasMore true): read again with a higher limit")
        codes = c.get("items", [])
    elif isinstance(d.get("lookupCodes"), dict):
        codes = d["lookupCodes"].get("items", [])
    elif isinstance(d.get("lookupCodes"), list):
        codes = d["lookupCodes"]
    have = {x.get("LookupCode") for x in codes}
    means = {(x.get("Meaning") or "").strip().lower() for x in codes}
    for code in a.new_code:
        if code in have:
            sys.exit(f"STOP: code {code} already exists in {d['LookupType']}: importing it would UPDATE it")
    for m in a.new_meaning:
        if m.strip().lower() in means:
            sys.exit(f"STOP: meaning '{m}' is already used by a code of {d['LookupType']}")
    vals = []
    for k in COLS[a.kind]:
        v = d.get(k) or ""
        if "|" in v:
            sys.exit(f"STOP: {k} holds '|', which the builder cannot pass")
        vals.append(f"{k}={v}")
    print(FILES[a.kind] + "|" + "|".join(vals))


if __name__ == "__main__":
    main()
