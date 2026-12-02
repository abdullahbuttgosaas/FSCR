"""Added by GoSaaS, not part of official FSCR. Gap fill, Cash Management, 2026-12-01. Offline: no Oracle call.

Builds an FSM import ZIP that adds ONE USER-level value to ONE existing profile option, from the
read-only task export (files FND_APP_PROFILE_OPTION.csv, ORA_FND_APP_PROFILE_OPTION_LEVEL.csv,
FND_APP_PROFILE_VALUE.csv + ASM_SETUP_CSV_METADATA.xml).

- The option row is copied UNCHANGED from the export (parent row: a child row is processed only
  when its parent is in the same ZIP). The level file is written header only.
- The value file gets ONE new row: LevelName=USER, LevelValue=<--level-value>, ProfileOptionValue=<--value>.
- STOPs when the option is not in the export or when USER level is not enabled and updatable for it.
  The task export lists SITE values only, so the duplicate check below cannot see existing USER
  values: check by REST (userProfileOptionValues) before you build.
- ApplicationId is taken from the option's own export row at run time (never hard-coded).
- Audit columns stay empty when the parent row is built from REST; a parent row copied from the export keeps its values (accepted by Oracle, VERIFIED 2026-12-02). The metadata XML is copied unchanged (never read or printed: it holds a user name).
Never prints user names other than the LevelValue you give.

Fixed Assets change (2026-12-02): when the export holds NO row for the option (the Fixed Assets task
export lists no options at all, VERIFIED), give --option-json (REST profileOptions/<OPTION>?onlyData=true)
and --levels-json (REST profileOptions/<OPTION>/child/profileOptionLevels?onlyData=true): the parent row
is then built from the REST option (same values, audit columns empty) and the USER level check uses the
REST levels.

Usage:
  python -I profile_user_value_package.py --export-dir <RUN>/export_before/unz --out <RUN>/payload/new.zip \
     --option <PROFILE_OPTION_NAME> --level-value <USER_SCIM_ID>  (a user NAME is refused by Oracle, FND-4686) --value <VALUE>
"""
import argparse
import csv
import io
import sys
import zipfile
from pathlib import Path

OPT, LVL, VAL = "FND_APP_PROFILE_OPTION.csv", "ORA_FND_APP_PROFILE_OPTION_LEVEL.csv", "FND_APP_PROFILE_VALUE.csv"
AUDIT = {"CreatedBy", "CreationDate", "LastUpdatedBy", "LastUpdateDate", "LastUpdateLogin"}


def read(p):
    with open(p, encoding="utf-8-sig", newline="") as f:
        r = list(csv.reader(f))
    return r[0], [dict(zip(r[0], x)) for x in r[1:]]


def text(head, rows):
    b = io.StringIO()
    w = csv.writer(b, quoting=csv.QUOTE_ALL, lineterminator="\n")
    w.writerow(head)
    for r in rows:
        w.writerow([r.get(h, "") for h in head])
    return b.getvalue()


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--export-dir", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--option", required=True)
    ap.add_argument("--level-value", required=True)
    ap.add_argument("--value", required=True)
    ap.add_argument("--option-json", help="REST profileOptions/<OPTION> JSON, used only when the export has no row for --option")
    ap.add_argument("--levels-json", help="REST profileOptionLevels JSON, used with --option-json")
    a = ap.parse_args()
    d = Path(a.export_dir)
    oh, orows = read(d / OPT)
    lh, lrows = read(d / LVL)
    vh, vrows = read(d / VAL)
    opt = [r for r in orows if r["ProfileOptionName"] == a.option]
    if not opt and a.option_json and a.levels_json:
        import json
        j = json.load(open(a.option_json, encoding="utf-8"))
        if j.get("ProfileOptionName") != a.option:
            print("STOP: --option-json is not the option given")
            return 1
        opt = [{h: ("" if h in AUDIT else str(j.get(h) if j.get(h) is not None else "")) for h in oh}]
        print(f"parent row of {a.option} taken from --option-json (REST read)")
        lj = json.load(open(a.levels_json, encoding="utf-8"))
        lrows = [{"FND_APP_PROFILE_OPTION.ProfileOptionName": a.option, "LevelName": i.get("LevelName"),
                  "EnabledFlag": i.get("EnabledFlag"), "UpdateableFlag": i.get("UpdateableFlag")} for i in lj.get("items", [])]
    if len(opt) != 1:
        print(f"STOP: option {a.option} found {len(opt)} times in {OPT}")
        return 1
    app = opt[0]["ApplicationId"]
    lv = [r for r in lrows if r["FND_APP_PROFILE_OPTION.ProfileOptionName"] == a.option and r["LevelName"] == "USER"]
    if not lv or lv[0].get("EnabledFlag") != "Y" or lv[0].get("UpdateableFlag") != "Y":
        print("STOP: USER level is not enabled and updatable for this option")
        return 1
    if any(r["FND_APP_PROFILE_OPTION.ProfileOptionName"] == a.option and r["LevelName"] == "USER"
           and r["LevelValue"] == a.level_value for r in vrows):
        print("STOP: a USER value for this LevelValue already exists (would be an update)")
        return 1
    new = {"FND_APP_PROFILE_OPTION.ProfileOptionName": a.option, "FND_APP_PROFILE_OPTION.ApplicationId": app,
           "LevelName": "USER", "LevelValue": a.level_value, "ProfileOptionValue": a.value}
    out = Path(a.out)
    out.parent.mkdir(parents=True, exist_ok=True)
    with zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED) as z:
        z.write(d / "ASM_SETUP_CSV_METADATA.xml", "ASM_SETUP_CSV_METADATA.xml")
        z.writestr(OPT, text(oh, opt))
        z.writestr(LVL, text(lh, []))
        z.writestr(VAL, text(vh, [new]))
    print(f"{OPT}: 1 row (parent, unchanged)")
    print(f"{LVL}: 0 row(s)")
    print(f"{VAL}: 1 row(s) USER {a.level_value} = {a.value}")
    print("ZIP:", out)
    return 0


if __name__ == "__main__":
    sys.exit(main())
