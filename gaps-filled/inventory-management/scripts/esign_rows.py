"""Added by GoSaaS, not part of official FSCR. Gap fill, Inventory Management, sitting 7 (AB), 2026-12-07. Offline: no Oracle call.
Builds rows.json for the electronic signature preferences of ONE own test inventory organization from a read-only
export of the task ORA_EDR_ELECTRONIC_SIGN_PREF: one ORA_EDR_SIGNATURE_ORGANIZATION.csv row (IsSeedDataFlag N) and
one ORA_EDR_SIGNATURE_TRANSACTION.csv row per transaction type of a working organization of the export, with the
signature and the e-record switched OFF (SignatureEnabledFlag N, RecordEnabledFlag N) and ObjectVersionNumber 1
(Oracle refuses the rows with "ORA-01400: cannot insert NULL" when ObjectVersionNumber is empty, VERIFIED).
SignatureMode and SignatureModeEditableFlag are copied from the working organization.
Usage: python esign_rows.py <export zip> <ORG> <out rows.json> [--template <ORG_CODE>]
Prints only organization codes and counts (no user names, no addresses).
"""
import csv, io, json, sys, zipfile

ORGF, TRF = "ORA_EDR_SIGNATURE_ORGANIZATION.csv", "ORA_EDR_SIGNATURE_TRANSACTION.csv"
KEY = "ORA_EDR_SIGNATURE_ORGANIZATION.OrganizationCode"


def main():
    a = sys.argv[1:]
    tpl = None
    if "--template" in a:
        i = a.index("--template"); tpl = a[i + 1]; del a[i:i + 2]
    if len(a) != 3:
        print(__doc__); return 2
    zpath, org, out = a
    z = zipfile.ZipFile(zpath)
    orgs = list(csv.DictReader(io.StringIO(z.read(ORGF).decode("utf-8-sig"))))
    trs = list(csv.DictReader(io.StringIO(z.read(TRF).decode("utf-8-sig"))))
    if any(r["OrganizationCode"] == org for r in orgs):
        print(f"STOP: {org} already has electronic signature preferences; a load would update them"); return 1
    codes = [r["OrganizationCode"] for r in orgs if r.get("IsSeedDataFlag") != "Y"]
    if tpl is None:
        tpl = next((c for c in codes if any(t[KEY] == c for t in trs)), None)
    rows = [t for t in trs if t[KEY] == tpl]
    if not rows:
        print("STOP: no working organization with transaction rows in this export"); return 1
    tr = [{KEY: org, "TransactionTypeCode": t["TransactionTypeCode"], "SignatureEnabledFlag": "N",
           "SignatureMode": t["SignatureMode"], "RecordEnabledFlag": "N",
           "SignatureModeEditableFlag": t["SignatureModeEditableFlag"], "ObjectVersionNumber": "1"} for t in rows]
    json.dump({ORGF: [{"OrganizationCode": org, "IsSeedDataFlag": "N"}], TRF: tr}, open(out, "w", encoding="utf-8"), indent=1)
    print(f"template organization {tpl}: wrote {out} with 1 organization row and {len(tr)} transaction rows for {org}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
