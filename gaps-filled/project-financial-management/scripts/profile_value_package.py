"""Added by GoSaaS, not part of official FSCR. Gap fill, Project Financial Management, 2026-12-05. Offline: no Oracle call.

Builds an FSM import ZIP (FND profile package: FND_APP_PROFILE_OPTION.csv, ORA_FND_APP_PROFILE_OPTION_LEVEL.csv,
FND_APP_PROFILE_VALUE.csv + the export's metadata XML) that sets ONE value of ONE existing profile option.
  --level USER : adds a USER value for one own test user (--level-value = that user's SCIM id, never the user name: FND-4686).
  --level SITE : sets the SITE value (LevelValue = the word SITE). On an existing SITE value this is an UPDATE: use it only
                 for test-and-restore (build the change ZIP and the restore ZIP first, see the skill).
The option row is built from REST (--option-json = profileOptions/<OPTION>?onlyData=true, who columns left empty, every other
column as read) because these task exports list NO option rows until a first import. If the export already holds the option row
it is copied unchanged instead. The level file is written header only. The level check uses --levels-json
(profileOptions/<OPTION>/child/profileOptionLevels?onlyData=true): the chosen level must be enabled AND updatable, else STOP.
Never prints user names. Audit columns stay empty.

Usage:
  python -I profile_value_package.py --export-dir <RUN>/export_before/unz --out <RUN>/payload/x.zip --option <OPTION> \
     --option-json <opt.json> --levels-json <levels.json> --level SITE|USER --level-value <SITE|SCIM id> --value <VALUE>
"""
import argparse
import csv
import io
import json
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
    ap.add_argument("--option-json", required=True)
    ap.add_argument("--levels-json", required=True)
    ap.add_argument("--level", required=True, choices=["USER", "SITE"])
    ap.add_argument("--level-value", required=True)
    ap.add_argument("--value", required=True)
    a = ap.parse_args()
    d = Path(a.export_dir)
    oh, orows = read(d / OPT)
    lh, _ = read(d / LVL)
    vh, _ = read(d / VAL)
    opt = [r for r in orows if r["ProfileOptionName"] == a.option]
    if opt:
        print(f"parent row of {a.option} copied unchanged from the export")
    else:
        j = json.load(open(a.option_json, encoding="utf-8"))
        if j.get("ProfileOptionName") != a.option:
            print("STOP: --option-json is not the option given")
            return 1
        opt = [{h: ("" if h in AUDIT else str(j.get(h) if j.get(h) is not None else "")) for h in oh}]
        print(f"parent row of {a.option} taken from --option-json (REST read)")
    if len(opt) != 1:
        print("STOP: parent row not found exactly once")
        return 1
    lv = [i for i in json.load(open(a.levels_json, encoding="utf-8")).get("items", []) if i.get("LevelName") == a.level]
    if not lv or lv[0].get("EnabledFlag") != "Y" or lv[0].get("UpdateableFlag") != "Y":
        print(f"STOP: {a.level} level is not enabled and updatable for this option")
        return 1
    new = {"FND_APP_PROFILE_OPTION.ProfileOptionName": a.option, "FND_APP_PROFILE_OPTION.ApplicationId": opt[0]["ApplicationId"],
           "LevelName": a.level, "LevelValue": a.level_value, "ProfileOptionValue": a.value}
    out = Path(a.out)
    out.parent.mkdir(parents=True, exist_ok=True)
    with zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED) as z:
        z.write(d / "ASM_SETUP_CSV_METADATA.xml", "ASM_SETUP_CSV_METADATA.xml")
        z.writestr(OPT, text(oh, opt))
        z.writestr(LVL, text(lh, []))
        z.writestr(VAL, text(vh, [new]))
    shown = a.level_value if a.level == "SITE" else "<USERID>"
    print(f"{OPT}: 1 row (parent)")
    print(f"{LVL}: 0 row(s)")
    print(f"{VAL}: 1 row(s) {a.level} {shown} = {a.value}")
    print("ZIP:", out)
    return 0


if __name__ == "__main__":
    sys.exit(main())
