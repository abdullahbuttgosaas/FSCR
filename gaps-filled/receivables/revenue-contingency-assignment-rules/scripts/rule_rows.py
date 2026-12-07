"""Write rows.json for Manage Revenue Contingency Assignment Rules: the seeded rule context row UNCHANGED
(copied from the export), one NEW query group (rule set) and one NEW DISABLED query (rule).
Usage: python -I rule_rows.py <unzipped export dir> <QUERY GROUP NAME> <QUERY NAME> <PREFIX> <out rows.json>
Never prints user names (audit columns are not copied)."""
import csv, json, sys

d, group, query, prefix, out = sys.argv[1:6]
P = "ORA_RECEIVABLES_REVENUE_CONTINGENCY_ASSIGNMENT_RULE"
rules = list(csv.DictReader(open(f"{d}/{P}.csv", encoding="utf-8-sig")))
if len(rules) != 1:
    sys.exit(f"STOP: expected 1 rule context row, found {len(rules)}")
par = rules[0]
groups = list(csv.DictReader(open(f"{d}/{P.replace('RULE', 'QUERY_GROUP')}.csv", encoding="utf-8-sig")))
queries = list(csv.DictReader(open(f"{d}/{P.replace('RULE', 'QUERY')}.csv", encoding="utf-8-sig")))
if any(g["QueryGroupName"] == group for g in groups) or any(q["QueryName"] == query for q in queries):
    sys.exit("STOP: the query group or query name already exists")
p = {k: v for k, v in par.items() if v}
p["_parent_unchanged"] = True
k = {P + ".ApplicationId": par["ApplicationId"], P + ".ContextName": par["ContextName"]}
qg = dict(k, QueryGroupName=group, QueryGroupUserName=group, QueryGroupDesc=prefix + " test rule set",
          MultiRuleResultFlag="N", UseDefaultResultFlag="N", IsDefaultResultReqFlag="N", UseContextMetadata="Y")
q = dict(k, **{P.replace("RULE", "QUERY_GROUP") + ".QueryGroupName": group}, QueryName=query, QueryUserName=query,
         QueryDesc=prefix + " test rule", EnabledFlag="N", SequenceNum="1")
json.dump({P + ".csv": [p], P.replace("RULE", "QUERY_GROUP") + ".csv": [qg], P.replace("RULE", "QUERY") + ".csv": [q]},
          open(out, "w", encoding="utf-8"), indent=1)
print(f"context {par['ContextName']} (unchanged), groups before {len(groups)}, queries before {len(queries)}; wrote {out}")
