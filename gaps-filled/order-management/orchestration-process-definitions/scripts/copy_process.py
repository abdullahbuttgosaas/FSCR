"""Build rows.json for a NEW orchestration process definition copied from an existing one in a read-only export
(Manage Orchestration Process Definitions, task DOO_MANAGE_ORCHESTRATION_PROCESS_DEFINITIONS).

Usage (local only):
  python copy_process.py --export before.zip --source <existing ProcessName> --name FSCRT_XX_GF_OP1 \
      --dict FSCRT_XX_GF_OP1D --start YYYY/MM/DD [--status NEW] [--add-inactive-rule FSCRT_XX_GF_OP1X] --out rows.json
Then: python ../../../common-features/scripts/build_fsm_package.py --export before.zip --rows rows.json \
      --prefix FSCRT_XX_GF_ --out new.zip
Step dependencies and status conditions are NOT written: Oracle refuses them for a process that is not released
(VERIFIED). Add them on the page after the import, before you release the process.

What it copies (all values unchanged except the ones below): the process row, its translation, its steps and step
translations, and the process's rule dictionary under the new --dict name.
Changed: ProcessName -> --name; RuleDictionaryName -> --dict; ProcessReleaseStatusCode -> --status;
DeployedBpelVersion, CompositeNameSpace -> empty (never deployed); EffectiveStartDate -> --start; display name -> --name.
--probe writes only the process row: re-import it to read back (Oracle refuses an existing name with
DOO_ORCHD_UNIQUE_PROCESSNAME and creates nothing).
Not copied: status rule set and its assignment (shared records), activities.
Prints only counts; never user names.
"""
import argparse
import csv
import io
import json
import os
import sys
import zipfile

csv.field_size_limit(2**31 - 1)
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "../../../common-features/scripts"))
from rule_dictionary_tool import add_rule  # noqa: E402

AUDIT = ("CreatedBy", "LastUpdatedBy")
ap = argparse.ArgumentParser()
ap.add_argument("--export", required=True)
ap.add_argument("--source", required=True)
ap.add_argument("--name", required=True)
ap.add_argument("--dict", required=True)
ap.add_argument("--start", required=True)
ap.add_argument("--status", default="NEW")
ap.add_argument("--add-inactive-rule", default="")
ap.add_argument("--probe", action="store_true", help="write only the process row (read-back probe)")
ap.add_argument("--out", required=True)
a = ap.parse_args()
if not (a.name.startswith("FSCRT_") and a.dict.startswith("FSCRT_")):
    sys.exit("--name and --dict must start with FSCRT_")
z = zipfile.ZipFile(a.export)


def rd(n):
    return list(csv.DictReader(io.StringIO(z.read(n).decode("utf-8-sig"))))


proc = [r for r in rd("DOO_ORCHESTRATION_PROCESS.csv") if r["ProcessName"] == a.source]
if not proc:
    sys.exit("source process not in export")
proc = proc[0]
if not a.probe and a.name in {r["ProcessName"] for r in rd("DOO_ORCHESTRATION_PROCESS.csv")}:
    sys.exit("new process name already exists; never create it twice")
src_dict = proc["RuleDictionaryName"]
out = {}


def put(n, r):
    r = {k: ("{{SUBMITTED_BY}}" if k.endswith(AUDIT) else v) for k, v in r.items()}
    out.setdefault(n, []).append(r)


p = dict(proc, ProcessName=a.name, RuleDictionaryName=a.dict, ProcessReleaseStatusCode=a.status,
         DeployedBpelVersion="", CompositeNameSpace="", EffectiveStartDate=a.start, EffectiveEndDate="")
put("DOO_ORCHESTRATION_PROCESS.csv", p)
for n in ("ORA_DOO_ORCHESTRATION_PROCESS_TRANS.csv", "ORA_DOO_ORCHESTRATION_PROCESS_STEP_DEFINITION.csv",
          "ORA_DOO_TRANS_ORCH_PROCC_STEP_DEF.csv"):
    for r in rd(n):
        if r.get("ProcessName") == a.source or r.get("DOO_ORCHESTRATION_PROCESS.ProcessName") == a.source:
            r = dict(r)
            for k in ("ProcessName", "DOO_ORCHESTRATION_PROCESS.ProcessName"):
                if r.get(k) == a.source:
                    r[k] = a.name
            if "ProcessDisplayName" in r:
                r["ProcessDisplayName"] = a.name
                r["Description"] = "FSCRT test process (draft, never deployed)"
            put(n, r)
d = [r for r in rd("ORA_DOO_ORCHESTRATION_PROCESS_RULE_DICTIONARY.csv") if r["RuleDictionaryName"] == src_dict][0]
x = d["RuleDictionary"]
if a.add_inactive_rule:
    x = add_rule(x, a.add_inactive_rule)
put("ORA_DOO_ORCHESTRATION_PROCESS_RULE_DICTIONARY.csv", dict(d, RuleDictionaryName=a.dict, RuleDictionary=x))
if a.probe:
    out = {"DOO_ORCHESTRATION_PROCESS.csv": out["DOO_ORCHESTRATION_PROCESS.csv"]}
json.dump(out, open(a.out, "w", encoding="utf-8"), indent=0)
print("rows:", {k: len(v) for k, v in out.items()})
