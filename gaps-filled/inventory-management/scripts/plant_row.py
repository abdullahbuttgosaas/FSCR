"""Added by GoSaaS, not part of official FSCR. Gap fill, Manufacturing, 2026-12-03. Offline: no Oracle call.

Builds rows.json for ONE new test inventory organization (a manufacturing plant) from a read-only export of the
task INV_MANAGE_INVENTORY_ORGANIZATIONS: it copies a working self-master manufacturing plant row of that export
(OrganizationCode = MasterOrgCode = ItemDefinitionOrgCode, MfgPlantFlag Y, Status A), and changes only the code,
the name, the master and item definition organization, the Kanban prefix and two flags (maintenance N,
contract manufacturing N). Plants with project tracking (ProjectReferenceEnabled 1) are never used as templates:
Oracle refuses to make such a plant a contract manufacturing plant (RCS-3360261). Location, business unit, legal entity and calendar stay as in the template row.
Inventory Management copy (AB, 2026-12-06): the template's expired-lot quarantine columns (ExpiredLot*, ExpiredSubinventorySIN) are left out.

Usage: python plant_row.py <export zip> <NEW_CODE> <out rows.json> [--template <CODE>]
Prints only organization codes (no user names, no addresses).
"""
import csv, io, json, sys, zipfile

FILE = "ORA_INV_ORG_PARENT_FOR_INVORG.csv"


def main():
    a = sys.argv[1:]
    tpl = None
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
    ok = [r for r in rows if r.get("MfgPlantFlag") == "Y" and r.get("Status") == "A"
          and r["OrganizationCode"] == r.get("MasterOrgCode") == r.get("ItemDefinitionOrgCode")
          and r.get("ProjectReferenceEnabled", "") != "1"]  # project-tracked plants can never be contract plants (RCS-3360261)
    if tpl:
        ok = [r for r in ok if r["OrganizationCode"] == tpl]
    if not ok:
        print("STOP: no self-master manufacturing plant row to copy"); return 1
    t = dict(ok[0])
    t.update(OrganizationCode=code, Name=code, MasterOrgCode=code, ItemDefinitionOrgCode=code,
             KanbanCardPrefix=code + "-", EamEnabledFlag="N", ContractMfgFlag="N", MfgPlantFlag="Y")
    for k in list(t):  # never copy the template's expired-lot quarantine setting (it names the template's own subinventory)
        if k.startswith("ExpiredLot") or k == "ExpiredSubinventorySIN":
            t[k] = ""
    t = {k: v for k, v in t.items() if v != ""}
    json.dump({FILE: [t]}, open(out, "w", encoding="utf-8"), indent=1)
    print("template", ok[0]["OrganizationCode"], "| candidates", [r["OrganizationCode"] for r in ok], "| new", code, "| wrote", out)
    return 0


if __name__ == "__main__":
    sys.exit(main())
