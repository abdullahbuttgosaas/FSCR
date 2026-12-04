#!/bin/bash
# GoSaaS helper (offline except FSCR calls). One own DFF context test: parent by REST, build, import, read back.
# usage: run_dff_own.sh TASK DFF PREFIX CTXSUFFIX COL RUN [TASKNAME]  (env: FSCR GAPS PY)
set -u
export PYTHONUTF8=1 MSYS_NO_PATHCONV=1
TASK=$1; DFF=$2; PREFIX=$3; SUF=$4; COL=$5; RUN=$6; TNAME=${7:-$1}
CTX="${PREFIX}${SUF}"; SEG="${PREFIX}S${SUF}"
S="$GAPS/project-financial-management/scripts"
mkdir -p "$RUN"
cd "$FSCR"
exp() { # $1 = folder name
  $PY -B shared/setup-export/task-level-export/scripts/export_setup_task_csv.py --task-code "$TASK" --data --token-cache auto --wait-seconds 400 --poll-interval 15 --no-open-browser --output-dir "$RUN/$1" > "$RUN/$1.out" 2>&1; echo "export $1 rc=$?"
  $PY -I -c "import sys,zipfile,glob; z=glob.glob(sys.argv[1]+'/*.zip'); print('ZIP written' if z else 'NO ZIP'); z and zipfile.ZipFile(z[0]).extractall(sys.argv[1]+'/unz')" "$RUN/$1"
}
[ -d "$RUN/export_before/unz" ] || exp export_before
$PY -B "$GAPS/common-features/scripts/rest_call.py" "$FSCR" /fscmRestApi/resources/11.13.18.05/descriptiveFlexfields --query "q=DescriptiveFlexfieldCode='$DFF'" --query onlyData=true --no-open-browser --output "$RUN/parent.json" > "$RUN/parent.log" 2>&1
$PY -I "$S/dff_context_package.py" --export-dir "$RUN/export_before/unz" --dff "$DFF" --parent-json "$RUN/parent.json" --prefix "$PREFIX" --context "$CTX" --segment "$SEG" --column "$COL" --value-set "Text 150" --enabled N --out-dir "$RUN/payload" --zip-name new.zip || exit 2
echo "--- import $CTX"
$PY -B shared/setup-import/task-level-import/scripts/import_setup_task_csv.py --task-code "$TASK" --task-name "$TNAME" --zip-file "$RUN/payload/new.zip" --token-cache auto --wait-seconds 400 --poll-interval 15 --no-open-browser --output-dir "$RUN/import_result" > "$RUN/import.out" 2>&1; echo "import rc=$?"
grep -o "Started setup task CSV import process: [0-9]*" "$RUN/import.out"
$PY -I "$S/read_import_log.py" "$RUN/import_result"
exp export_after
$PY -I "$S/compare_exports.py" "$RUN/export_before/unz" "$RUN/export_after/unz" --key ORA_FND_APP_DESCRIPTIVE_FLEXFIELD_CONTEXT.csv=ContextCode | grep -v "^   added:"
$PY -I "$S/row_check.py" "$RUN/export_after/unz/ORA_FND_APP_DESCRIPTIVE_FLEXFIELD_CONTEXT.csv" ContextCode "$CTX" "EnabledFlag=N"
