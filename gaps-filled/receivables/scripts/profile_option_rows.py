"""Write rows.json for a NEW profile option definition (no value) of one application.
Usage: python -I profile_option_rows.py <unzipped export dir> <APPLICATION_ID> <MODULE_ID> <NAME> <PREFIX> <TODAY yyyy/mm/dd> <out rows.json>
Levels: PRODUCT off, SITE enabled and updatable, USER off. No profile value row is written.
Stops if NAME does not start with PREFIX or already exists in the export. Prints no user names."""
import csv, json, sys

d, app, mod, name, prefix, today, out = sys.argv[1:8]
if not name.startswith(prefix):
    sys.exit("STOP: NAME must start with PREFIX")
if len(mod) != 32:
    sys.exit("STOP: MODULE_ID must be 32 characters")
opts = list(csv.DictReader(open(f"{d}/FND_APP_PROFILE_OPTION.csv", encoding="utf-8-sig")))
if any(o["ProfileOptionName"] == name for o in opts):
    sys.exit("STOP: NAME already exists")
k = {"FND_APP_PROFILE_OPTION.ProfileOptionName": name, "FND_APP_PROFILE_OPTION.ApplicationId": app}
rows = {
    "FND_APP_PROFILE_OPTION.csv": [{"ProfileOptionName": name, "ApplicationId": app, "ModuleId": mod,
                                    "Description": prefix + " test profile option, no value",
                                    "StartDateActive": today, "UserProfileOptionName": name}],
    "ORA_FND_APP_PROFILE_OPTION_LEVEL.csv": [
        dict(k, LevelName="PRODUCT", UpdateableFlag="N", EnabledFlag="N"),
        dict(k, LevelName="SITE", UpdateableFlag="Y", EnabledFlag="Y"),
        dict(k, LevelName="USER", UpdateableFlag="N", EnabledFlag="N")],
}
json.dump(rows, open(out, "w", encoding="utf-8"), indent=1)
print(f"options before {len(opts)}; wrote {out} (1 option, 3 levels, 0 values)")
