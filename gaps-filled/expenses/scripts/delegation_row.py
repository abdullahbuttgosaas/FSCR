"""Added by GoSaaS, not part of official FSCR. Gap fill, Expenses batch 04, 2026-11-30. Offline: no Oracle call.

Builds the ONE ORA_EXM_DELEGATIONS.csv row for build_csv_package.py from two REST reads of
hcmRestApi publicWorkers (each saved with --query expand=assignments):
  DelegateName    = the delegate's ListName ("Last, First")
  AssignmentName  = the owner's primary assignment name (e.g. E104)
  AssignmentEmail = the owner's WorkEmail
Writes the row text to --out (one line, "FILE|Col=value|..."); prints only the shape of the values
(letters as a, digits as 9) so no name or e-mail address is shown.

Check mode (offline): add --check-export <RUN>/export_*/unz/ORA_EXM_DELEGATIONS.csv to print only
"MATCHING ROWS: <n>" = rows whose DelegateName is the delegate's ListName, AssignmentName the owner's ListName
(the export shows the owner's ListName there) and StartDate = --start. No row is written in check mode.

Usage:
  python -I delegation_row.py --delegate-json <RUN>/delegate.json --owner-json <RUN>/owner.json \
     --start YYYY/MM/DD --comment "<text without |>" --out <RUN>/row.txt
"""
import argparse
import json
import re
import sys


def one(p):
    d = json.load(open(p, encoding="utf-8"))
    items = d.get("items", [])
    if len(items) != 1:
        sys.exit(f"STOP: {p} holds {len(items)} workers; need exactly 1")
    return items[0]


def shape(v):
    return re.sub("[A-Za-z]", "a", re.sub("[0-9]", "9", v or ""))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--delegate-json", required=True)
    ap.add_argument("--owner-json", required=True)
    ap.add_argument("--start", required=True)
    ap.add_argument("--comment", required=True)
    ap.add_argument("--out")
    ap.add_argument("--check-export")
    a = ap.parse_args()
    d, o = one(a.delegate_json), one(a.owner_json)
    if a.check_export:
        import csv
        rows = list(csv.DictReader(open(a.check_export, encoding="utf-8-sig")))
        n = sum(1 for r in rows if r.get("DelegateName") == d.get("ListName") and r.get("AssignmentName") == o.get("ListName")
                and r.get("StartDate") == a.start)
        print("MATCHING ROWS:", n)
        return
    if not a.out:
        sys.exit("STOP: --out is required")
    asg = [x for x in o.get("assignments", []) if x.get("PrimaryFlag")] or o.get("assignments", [])
    if not asg:
        sys.exit("STOP: the owner has no assignment (read it with --query expand=assignments)")
    email = o.get("WorkEmail") or ""
    if not email:
        sys.exit("STOP: the owner has no work e-mail")
    vals = {"DelegateName": d.get("ListName") or "", "AssignmentName": asg[0].get("AssignmentName") or "",
            "AssignmentEmail": email}
    for k, v in vals.items():
        if not v or "|" in v:
            sys.exit(f"STOP: {k} is empty or holds '|'")
    if "|" in a.comment:
        sys.exit("STOP: comment holds '|'")
    row = ("ORA_EXM_DELEGATIONS.csv|DelegateName={DelegateName}|AssignmentName={AssignmentName}|AssignmentEmail={AssignmentEmail}"
           .format(**vals) + f"|DelegationTypeCode=ORA_EXM_DEL_INDIVIDUAL|EnableAccountsFlag=N|EnableProjectsFlag=N"
           f"|StartDate={a.start}|Comments={a.comment}")
    open(a.out, "w", encoding="utf-8").write(row)
    print("ROW WRITTEN:", {k: shape(v) for k, v in vals.items()})


if __name__ == "__main__":
    main()
