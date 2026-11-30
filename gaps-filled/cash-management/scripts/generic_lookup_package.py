"""Added by GoSaaS, not part of official FSCR. Gap fill, Expenses, 2026-11-30. Offline: no Oracle call.

Builds an FSM import ZIP that adds ONE new code to ONE Financials generic lookup type
(package files FUN_APP_GENERIC_LOOKUP*.csv + ORA_FINANCIALS_GENERIC_LOOKUP_TYPE*.csv,
used by the Expenses lookup tasks such as Manage Merchant Category Codes).

Input: the unzipped read-only task export, the type read live by REST
  standardLookups/<TYPE>?onlyData=true  (saved as JSON, --type-json), and ALL its codes
  standardLookups/<TYPE>/child/lookupCodes?limit=500&onlyData=true  (--codes-json).
  Do not use expand=lookupCodes for the codes: it returns only the first 25 (VERIFIED: a type
  with 109 codes showed 25).
Checks (STOP and build nothing when one fails):
  - the type allows new codes (CustomizationLevel E or U). Level S (system) stops the build unless
    --probe-system-type is given (VERIFIED 2026-11-30: Oracle's CSV import ACCEPTED a new code on the
    level-S type EXM_EMP_MATCH_RULE; use it only where a skill says so);
  - CODE starts with --prefix, is not a code of the type (REST) and not in the export;
  - MEANING is not the meaning of another code of the type;
  - CODE <= 30 characters, MEANING <= 80 (--max-code / --max-meaning to change; GUESS limits).
Writes: the code row (FUN_APP_GENERIC_LOOKUP.csv) and its US translation row
(FUN_APP_GENERIC_LOOKUP_TRANSLATION.csv); every other CSV of the export header only;
ASM_SETUP_CSV_METADATA.xml copied unchanged (never read or printed: it holds a user name).
ModuleId/ModuleKey/ModuleType come from the REST type (ModuleId) and the export header defaults
(ModuleKey from --module-key, ModuleType APPLICATION). ViewApplicationId 0, SetCode COMMON (VERIFIED for EXM types).
ChangeSinceLastRefresh = N on both rows (VERIFIED: empty gives JBO-27014 '... is required').
Never prints user names.

Usage:
  python -I generic_lookup_package.py --export-dir <RUN>/export_before/unz --type-json <RUN>/type_before.json \
     --codes-json <RUN>/codes_before.json --out <RUN>/payload/new.zip --prefix <PREFIX> --code <CODE> \
     --meaning "<MEANING>" [--desc "<DESC>"] [--enabled Y|N] [--probe-system-type] \
     [--module-key EXM] [--set-code COMMON] [--view-app 0]
"""
import argparse
import csv
import io
import json
import sys
import zipfile
from pathlib import Path

CODE_F = "FUN_APP_GENERIC_LOOKUP.csv"
TR_F = "FUN_APP_GENERIC_LOOKUP_TRANSLATION.csv"


def read_csv(p):
    with open(p, encoding="utf-8-sig", newline="") as f:
        r = list(csv.reader(f))
    return (r[0], r[1:]) if r else ([], [])


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--export-dir", required=True)
    ap.add_argument("--type-json", required=True)
    ap.add_argument("--codes-json", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--prefix", required=True)
    ap.add_argument("--code", required=True)
    ap.add_argument("--meaning", required=True)
    ap.add_argument("--desc", default="")
    ap.add_argument("--module-key", default="EXM")
    ap.add_argument("--set-code", default="COMMON")
    ap.add_argument("--view-app", default="0")
    ap.add_argument("--enabled", choices=["Y", "N"], default="Y", help="EnabledFlag of the new code (default Y)")
    ap.add_argument("--max-code", type=int, default=30)
    ap.add_argument("--probe-system-type", action="store_true",
                    help="build even when the type is level S (only to show Oracle's own answer; expect a refusal)")
    ap.add_argument("--max-meaning", type=int, default=80)
    a = ap.parse_args()

    ex = Path(a.export_dir)
    meta = ex / "ASM_SETUP_CSV_METADATA.xml"
    if not meta.exists():
        sys.exit("STOP: no ASM_SETUP_CSV_METADATA.xml in the export folder")
    files = {p.name: read_csv(p) for p in sorted(ex.glob("*.csv"))}
    if CODE_F not in files or TR_F not in files:
        sys.exit(f"STOP: the export has no {CODE_F} / {TR_F}: this is not the generic lookup package")

    t = json.load(open(a.type_json, encoding="utf-8"))
    ltype = t.get("LookupType")
    level = t.get("CustomizationLevel")
    cj = json.load(open(a.codes_json, encoding="utf-8"))
    if cj.get("hasMore"):
        sys.exit("STOP: the codes read has more pages: read with a larger limit")
    codes = {c["LookupCode"]: c for c in cj.get("items", [])}
    print(f"TYPE {ltype} level {level} codes {len(codes)}")
    if level not in ("E", "U") and not a.probe_system_type:
        sys.exit(f"STOP: type {ltype} has CustomizationLevel {level}: new codes are not allowed (need E or U)")
    if not a.code.startswith(a.prefix):
        sys.exit("STOP: CODE must start with the prefix")
    if len(a.code) > a.max_code or len(a.meaning) > a.max_meaning:
        sys.exit(f"STOP: CODE max {a.max_code} / MEANING max {a.max_meaning} characters")
    if "|" in a.meaning + a.desc:
        sys.exit("STOP: no | in MEANING or DESC")
    if a.code in codes:
        sys.exit("STOP: CODE already exists on the type (REST)")
    if any(c.get("Meaning") == a.meaning for c in codes.values()):
        sys.exit("STOP: MEANING TAKEN: pick another MEANING")
    h, rows = files[CODE_F]
    if any(dict(zip(h, r)).get("LookupType") == ltype and dict(zip(h, r)).get("LookupCode") == a.code for r in rows):
        sys.exit("STOP: CODE already in the export")
    module_id = t.get("ModuleId") or ""

    code_row = {"LookupType": ltype, "LookupCode": a.code, "ViewApplicationId": a.view_app, "SetCode": a.set_code,
                "Description": a.desc, "EnabledFlag": a.enabled, "Meaning": a.meaning,
                "ModuleKey": a.module_key, "ModuleType": "APPLICATION", "ModuleId": module_id,
                "ChangeSinceLastRefresh": "N"}
    tr_row = {"FUN_APP_GENERIC_LOOKUP.LookupType": ltype, "FUN_APP_GENERIC_LOOKUP.LookupCode": a.code,
              "FUN_APP_GENERIC_LOOKUP.ViewApplicationId": a.view_app, "FUN_APP_GENERIC_LOOKUP.SetCode": a.set_code,
              "Description": a.desc, "Language": "US", "LookupCode": a.code, "LookupType": ltype,
              "Meaning": a.meaning, "SourceLang": "US", "ViewApplicationId": a.view_app,
              "ChangeSinceLastRefresh": "N"}
    out_rows = {CODE_F: [code_row], TR_F: [tr_row]}

    Path(a.out).parent.mkdir(parents=True, exist_ok=True)
    with zipfile.ZipFile(a.out, "w", zipfile.ZIP_DEFLATED) as z:
        z.write(meta, "ASM_SETUP_CSV_METADATA.xml")
        for name, (head, _) in files.items():
            for r in out_rows.get(name, []):
                bad = [k for k in r if k not in head]
                if bad:
                    sys.exit(f"STOP: columns not in {name}: {bad}")
            buf = io.StringIO()
            w = csv.writer(buf, quoting=csv.QUOTE_ALL, lineterminator="\n")
            w.writerow(head)
            for r in out_rows.get(name, []):
                w.writerow([r.get(c, "") for c in head])
            z.writestr(name, buf.getvalue().encode("utf-8"))
            print(f"{name}: {len(out_rows.get(name, []))} row(s)")
    print("ZIP", a.out)


if __name__ == "__main__":
    sys.exit(main())
