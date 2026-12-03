"""Added by GoSaaS, not part of official FSCR. Gap fill, Cost Management, 2026-12-03.
Write rows.json for ONE new supply chain financial orchestration documentation and accounting rule set
(task ORA_FOS_DEFINE_TRADE_AND_ACCOUNTING_RULES) by copying the document rows of an existing rule set from a
read-only export of that task. Only the rule set name and the start dates change; audit columns (LastUpdatedBy,
which holds a user name) are left out. Nothing is sent to Oracle; the existing rule set is not changed.

Usage: python3 ta_rule_set_rows.py <export.zip> <SOURCE_RULE_SET_NAME> <NEW_NAME> <START YYYY/MM/DD> <OUT rows.json>
       python3 ta_rule_set_rows.py <export.zip> --list     (rule set names and their document line counts)
Prints only counts and codes."""
import csv, io, json, sys, zipfile

H = "ORA_FOS_TA_RULE_SET"


def read(z, name):
    return list(csv.DictReader(io.StringIO(z.read(name).decode("utf-8-sig"))))


def main():
    if len(sys.argv) == 3 and sys.argv[2] == "--list":
        z = zipfile.ZipFile(sys.argv[1])
        docs = read(z, H + "_DOCUMENT.csv")
        for r in read(z, H + ".csv"):
            n = sum(1 for d in docs if d[H + ".TaRuleSetName"] == r["TaRuleSetName"])
            print(f"rule set: {r['TaRuleSetName']} | document lines: {n}")
        return 0
    if len(sys.argv) != 6:
        print(__doc__); return 2
    zp, src, new, start, out = sys.argv[1:]
    z = zipfile.ZipFile(zp)
    heads = [r for r in read(z, H + ".csv") if r["TaRuleSetName"] == src]
    if not heads:
        print(f"rule set {src!r} not found in the export"); return 1
    if any(r["TaRuleSetName"] == new for r in read(z, H + ".csv")):
        print(f"{new!r} already exists: pick another name"); return 1
    h = heads[0]
    head = {k: v for k, v in h.items() if v and k != "LastUpdatedBy"}
    end = head.get("EffectiveEndDate", "4712/12/31")
    head.update({"TaRuleSetName": new, "EffectiveStartDate": start})
    docs = []
    for r in read(z, H + "_DOCUMENT.csv"):
        if r[H + ".TaRuleSetName"] != src:
            continue
        d = {k: v for k, v in r.items() if v and k != "LastUpdatedBy"}
        d.update({H + ".TaRuleSetName": new, H + ".EffectiveStartDate": start, H + ".EffectiveEndDate": end,
                  "EffectiveStartDate": start})
        docs.append(d)
    tr = [{H + ".EffectiveStartDate": start, H + ".EffectiveEndDate": end, H + ".TaRuleSetName": new,
           "Description": new + " test rule set", "Language": "US", "SourceLang": "US",
           "EffectiveEndDate": end, "EffectiveStartDate": start, "EnterpriseId": head.get("EnterpriseId", "")}]
    json.dump({H + ".csv": [head], H + "_DOCUMENT.csv": docs, H + "_TRANSLATION.csv": tr},
              open(out, "w", encoding="utf-8"), indent=1)
    print(f"wrote {out}: 1 rule set {new}, {len(docs)} document rows copied from {src}, 1 translation row")
    return 0 if docs else 1


if __name__ == "__main__":
    sys.exit(main())
