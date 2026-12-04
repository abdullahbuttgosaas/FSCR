#!/bin/bash
# GoSaaS helper (sitting 10). Test-and-restore of ONE column of ONE existing row through the task's FSM CSV.
# usage: FSCR=... S=... run_tr_csv.sh TASK TASKNAME RUN FILE KEYCOL KEYVAL COL NEWVAL
# needs RUN/export_before/unz (read-only export). Steps: change -> import -> export (mid) -> restore -> import -> export (after) -> compare.
set -u
export PYTHONUTF8=1 MSYS_NO_PATHCONV=1
TASK=$1; TNAME=$2; RUN=$3; FILE=$4; KC=$5; KV=$6; COL=$7; NEW=$8
B="$RUN/export_before/unz"
OLD=$(python -I -c "import csv,sys; r=list(csv.reader(open(sys.argv[1]+'/'+sys.argv[2],encoding='utf-8-sig'))); h=r[0]; print([x for x in r[1:] if x[h.index(sys.argv[3])]==sys.argv[4]][0][h.index(sys.argv[5])])" "$B" "$FILE" "$KC" "$KV" "$COL")
echo "old value of $COL: [$OLD], new test value: [$NEW]"
imp() { # zip outdir
  (cd "$FSCR"; python -B shared/setup-import/task-level-import/scripts/import_setup_task_csv.py --task-code "$TASK" --task-name "$TNAME" --zip-file "$1" --token-cache auto --wait-seconds 400 --poll-interval 15 --no-open-browser --output-dir "$2" > "$2.out" 2>&1)
  grep -o "Started setup task CSV import process: [0-9]*" "$2.out"
  python -I "$S/read_import_log.py" "$2"; }
exp() { # outdir
  (cd "$FSCR"; python -B shared/setup-export/task-level-export/scripts/export_setup_task_csv.py --task-code "$TASK" --data --token-cache auto --wait-seconds 400 --poll-interval 15 --no-open-browser --output-dir "$1" > "$1.out" 2>&1)
  python -I -c "import sys,zipfile,glob; z=glob.glob(sys.argv[1]+'/*.zip'); print('ZIP written' if z else 'NO ZIP'); z and zipfile.ZipFile(z[0]).extractall(sys.argv[1]+'/unz')" "$1"; }
python -I "$S/build_csv_package.py" --export-dir "$B" --out "$RUN/payload/change.zip" --prefix X --edit-row "$FILE|$KC=$KV|$COL=$NEW" || exit 1
echo "=== import change"; imp "$RUN/payload/change.zip" "$RUN/import_change"
exp "$RUN/export_mid"
echo "=== compare before vs mid (expect changed 1)"; python -I "$S/compare_exports.py" "$B" "$RUN/export_mid/unz" --key "$FILE=$KC" | grep -E "before|RESULT"
python -I "$S/build_csv_package.py" --export-dir "$B" --out "$RUN/payload/restore.zip" --prefix X --edit-row "$FILE|$KC=$KV|$COL=$OLD" || exit 1
echo "=== import restore"; imp "$RUN/payload/restore.zip" "$RUN/import_restore"
exp "$RUN/export_after"
echo "=== compare before vs after (expect changed 0)"; python -I "$S/compare_exports.py" "$B" "$RUN/export_after/unz" --key "$FILE=$KC" | grep -E "before|RESULT"
