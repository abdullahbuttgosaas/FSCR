"""Added by GoSaaS, not part of official FSCR. Gap fill, Cost Management, 2026-12-03. Offline: no Oracle call.

Builds rows.json for ONE new test inventory organization WITH project tracking (ProjectReferenceEnabled 1),
from a read-only export of the task INV_MANAGE_INVENTORY_ORGANIZATIONS. It copies a working self-master
project-tracked organization row of that export (OrganizationCode = MasterOrgCode = ItemDefinitionOrgCode,
Status A, ProjectReferenceEnabled 1) and changes only the code, the name, the master and item definition
organization, the Kanban prefix and two flags (maintenance N, contract manufacturing N). Location, business
unit, legal entity and calendar stay as in the template row. Needed by Manage Project Attribute Defaults, which
refuses an organization without project tracking ("The value of the attribute Organization isn't valid").

Usage: python project_plant_row.py <export zip> <NEW_CODE> <out rows.json> [--prefix <PREFIX>] [--template <CODE>]
--prefix: prefer a template whose code starts with your own prefix (your earlier test organization).
Prints only organization codes (no user names, no addresses)."""
import csv, io, json, sys, zipfile

FILE = "ORA_INV_ORG_PARENT_FOR_INVORG.csv"


def main():
    a = sys.argv[1:]
    tpl = None
    pref = None
    if "--prefix" in a:
        i = a.index("--prefix"); pref = a[i + 1]; del a[i:i + 2]
    if "--template" in a:
        i = a.index("--template"); tpl = a[i + 1]; del a[i:i + 2]
    if len(a) != 3:
        print(__doc__); return 2
    zpath, code, out = a
    if len(code) > 18:
        print("STOP: organization codes longer than 18 characters are not tested"); return 1
    z = zipfile.ZipFile(zpath)
    name = [n for n in z.namelist() if n.endswith(FILE)]
    if not name:
        print("STOP: no", FILE, "in the export"); return 1
    rows = list(csv.DictReader(io.TextIOWrapper(z.open(name[0]), encoding="utf-8-sig")))
    if any(r["OrganizationCode"] == code for r in rows):
        print("STOP:", code, "already exists"); return 1
    ok = [r for r in rows if r.get("Status") == "A" and r.get("ProjectReferenceEnabled") == "1"
          and r["OrganizationCode"] == r.get("MasterOrgCode") == r.get("ItemDefinitionOrgCode")]
    if tpl:
        ok = [r for r in ok if r["OrganizationCode"] == tpl]
    if not ok:
        print("STOP: no self-master project-tracked organization row to copy"); return 1
    if pref:
        ok.sort(key=lambda r: not r["OrganizationCode"].startswith(pref))
    t = dict(ok[0])
    t.update(OrganizationCode=code, Name=code, MasterOrgCode=code, ItemDefinitionOrgCode=code,
             KanbanCardPrefix=code + "-", EamEnabledFlag="N", ContractMfgFlag="N")
    t = {k: v for k, v in t.items() if v != ""}
    json.dump({FILE: [t]}, open(out, "w", encoding="utf-8"), indent=1)
    print("template", ok[0]["OrganizationCode"], "| candidates", [r["OrganizationCode"] for r in ok], "| new", code, "| wrote", out)
    return 0


if __name__ == "__main__":
    sys.exit(main())
