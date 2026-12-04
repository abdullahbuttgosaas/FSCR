#!/bin/bash
# GoSaaS helper (sitting 10). One new code on a seeded standard lookup type: before export (already in RUN/export_before), REST, build, import, read back.
# usage: FSCR=... S=... run_lookup_std.sh TASK TYPE CODE MEANING RUN PREFIX [TASKNAME]
set -u
export PYTHONUTF8=1 MSYS_NO_PATHCONV=1
TASK=$1; TYPE=$2; CODE=$3; MEAN=$4; RUN=$5; PFX=$6; TNAME=${7:-$TASK}
P="/fscmRestApi/resources/11.13.18.05/standardLookups/$TYPE"
mkdir -p "$RUN"
[ -d "$RUN/export_before/unz" ] || { (cd "$FSCR"; python -B shared/setup-export/task-level-export/scripts/export_setup_task_csv.py --task-code "$TASK" --data --token-cache auto --wait-seconds 400 --poll-interval 15 --no-open-browser --output-dir "$RUN/export_before" > "$RUN/export_before.out" 2>&1); python -I -c "import sys,zipfile,glob; z=glob.glob(sys.argv[1]+'/*.zip'); print('ZIP written' if z else 'NO ZIP'); z and zipfile.ZipFile(z[0]).extractall(sys.argv[1]+'/unz')" "$RUN/export_before"; }
python -B "$S/rest_call.py" "$FSCR" "$P" --query onlyData=true --no-open-browser --output "$RUN/type_before.json" > "$RUN/rest1.out" 2>&1; echo "rc=$?"
python -B "$S/rest_call.py" "$FSCR" "$P/child/lookupCodes" --query onlyData=true --query limit=500 --no-open-browser --output "$RUN/codes_before.json" > "$RUN/rest2.out" 2>&1; echo "rc=$?"
TYPEROW=$(python -I "$S/lookup_type_row.py" "$RUN/type_before.json" --codes-json "$RUN/codes_before.json" --kind standard --new-code "$CODE" --new-meaning "$MEAN") || exit 1
python -I "$S/build_csv_package.py" --export-dir "$RUN/export_before/unz" --out "$RUN/payload/new.zip" --prefix "$PFX" --key ORA_FND_APP_STANDARD_LOOKUP_CODE.csv=LookupCode --row "$TYPEROW" --row "ORA_FND_APP_STANDARD_LOOKUP_CODE.csv|FND_APP_STANDARD_LOOKUP.LookupType=$TYPE|LookupCode=$CODE|Meaning=$MEAN|Description=GoSaaS gap fill test code|EnabledFlag=Y" || exit 1
(cd "$FSCR"; python -B shared/setup-import/task-level-import/scripts/import_setup_task_csv.py --task-code "$TASK" --task-name "$TNAME" --zip-file "$RUN/payload/new.zip" --token-cache auto --wait-seconds 400 --poll-interval 15 --no-open-browser --output-dir "$RUN/import_result" > "$RUN/import.out" 2>&1)
grep -o "Started setup task CSV import process: [0-9]*" "$RUN/import.out"
python -I "$S/read_import_log.py" "$RUN/import_result"
python -B "$S/rest_call.py" "$FSCR" "$P" --query onlyData=true --no-open-browser --output "$RUN/type_after.json" > "$RUN/rest3.out" 2>&1; echo "rc=$?"
python -B "$S/rest_call.py" "$FSCR" "$P/child/lookupCodes" --query onlyData=true --query limit=500 --no-open-browser --output "$RUN/codes_after.json" > "$RUN/rest4.out" 2>&1; echo "rc=$?"
python -I "$S/lookup_readback.py" "$RUN" "$CODE"
(cd "$FSCR"; python -B shared/setup-export/task-level-export/scripts/export_setup_task_csv.py --task-code "$TASK" --data --token-cache auto --wait-seconds 400 --poll-interval 15 --no-open-browser --output-dir "$RUN/export_after" > "$RUN/export_after.out" 2>&1)
python -I -c "import sys,zipfile,glob; z=glob.glob(sys.argv[1]+'/*.zip'); print('ZIP written' if z else 'NO ZIP'); z and zipfile.ZipFile(z[0]).extractall(sys.argv[1]+'/unz')" "$RUN/export_after"
python -I "$S/compare_exports.py" "$RUN/export_before/unz" "$RUN/export_after/unz" --key ORA_FND_APP_STANDARD_LOOKUP_CODE.csv=LookupCode --expect ORA_FND_APP_STANDARD_LOOKUP_CODE.csv="$CODE"
