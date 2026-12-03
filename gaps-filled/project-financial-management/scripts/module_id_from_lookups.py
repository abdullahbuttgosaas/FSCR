"""Added by GoSaaS, not part of official FSCR. Offline: no Oracle call.

Read the Applications Core ModuleId of a product from a REST read of its standard
lookup types (standardLookups?q=LookupType LIKE '<PATTERN>'&fields=LookupType,ModuleId).
Prints the one ModuleId when every lookup type of the read has the same one;
otherwise STOPs (exit 1) and prints the counts.

  python -I module_id_from_lookups.py <RUN>/module_lookups.json
"""
import collections, json, sys

d = json.load(open(sys.argv[1], encoding="utf-8"))
items = d.get("items", [])
if not items:
    sys.exit("STOP: no lookup types in the read (check the LIKE pattern)")
if d.get("hasMore"):
    print("note: hasMore=true; read with limit=500", file=sys.stderr)
c = collections.Counter(i.get("ModuleId") for i in items)
if len(c) != 1 or None in c:
    print("STOP: more than one ModuleId:", c.most_common(5), file=sys.stderr)
    sys.exit(1)
print(next(iter(c)))
