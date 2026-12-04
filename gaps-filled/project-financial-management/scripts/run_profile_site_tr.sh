#!/bin/bash
# GoSaaS helper. SITE-level profile option value test-and-restore via the task's FSM CSV. Both ZIPs are built BEFORE the change.
# usage: run_profile_site_tr.sh TASK OPTION ALTVALUE RUN [TASKNAME]    (env: FSCR S = scripts dir)
set -u
export PYTHONUTF8=1 MSYS_NO_PATHCONV=1
TASK=$1; OPT=$2; ALT=$3; RUN=$4; TNAME=${5:-$TASK}
API=/fscmRestApi/resources/11.13.18.05/profileOptions
mkdir -p "$RUN"
rc() { python -B "$S/rest_call.py" "$FSCR" "$1" --query onlyData=true "${@:3}" --no-open-browser --timeout 90 --output "$2" | tr '\n' ' '; echo; }
site() { rc "$API/$OPT/child/siteProfileOptionValues" "$RUN/$1" --query fields=LevelValue,ProfileOptionValue; python -I -c "import json,sys; print('SITE', [(i['LevelValue'],i['ProfileOptionValue']) for i in json.load(open(sys.argv[1]))['items']])" "$RUN/$1"; }
imp() { # $1 zip name, $2 result dir
  (cd "$FSCR"; python -B shared/setup-import/task-level-import/scripts/import_setup_task_csv.py --task-code "$TASK" --task-name "$TNAME" --zip-file "$RUN/payload/$1.zip" --token-cache auto --wait-seconds 400 --poll-interval 15 --no-open-browser --output-dir "$RUN/$2" > "$RUN/$2.out" 2>&1)
  grep -o "Started setup task CSV import process: [0-9]*" "$RUN/$2.out"
  python -I "$S/read_import_log.py" "$RUN/$2"
}
exp() { (cd "$FSCR"; python -B shared/setup-export/task-level-export/scripts/export_setup_task_csv.py --task-code "$TASK" --data --token-cache auto --wait-seconds 400 --poll-interval 15 --no-open-browser --output-dir "$RUN/$1" > "$RUN/$1.out" 2>&1)
  python -I -c "import sys,zipfile,glob; z=glob.glob(sys.argv[1]+'/*.zip'); print('ZIP written' if z else 'NO ZIP'); z and zipfile.ZipFile(z[0]).extractall(sys.argv[1]+'/unz')" "$RUN/$1"; }
echo "=== before reads"
rc "$API/$OPT" "$RUN/option.json"
rc "$API/$OPT/child/profileOptionLevels" "$RUN/levels.json"
rc "$API/$OPT" "$RUN/opt_full_before.json" --query expand=all
site site_before.json
ORIG=$(python -I -c "import json,sys; i=json.load(open(sys.argv[1]))['items']; assert len(i)==1; print(i[0]['ProfileOptionValue'])" "$RUN/site_before.json") || { echo "STOP: need exactly one SITE value"; exit 1; }
[ -d "$RUN/export_before/unz" ] || exp export_before
echo "=== build (change to $ALT; restore value is the one just read)"
[ "$ALT" != "$ORIG" ] || { echo "STOP: ALT equals original"; exit 1; }
for v in "change:$ALT" "restore:$ORIG"; do
  python -I "$S/profile_value_package.py" --export-dir "$RUN/export_before/unz" --out "$RUN/payload/${v%%:*}.zip" --option "$OPT" --option-json "$RUN/option.json" --levels-json "$RUN/levels.json" --level SITE --level-value SITE --value "${v#*:}" | tail -2
done
echo "=== import CHANGE ($(date +%H:%M:%S))"; imp change import_change
site site_changed.json
echo "=== import RESTORE ($(date +%H:%M:%S))"; imp restore import_restore
site site_after.json
rc "$API/$OPT" "$RUN/opt_full_after.json" --query expand=all
python -I - "$RUN" "$ORIG" "$ALT" <<'PYEOF'
import json,sys
r,o,a=sys.argv[1:4]
v=lambda f:[i['ProfileOptionValue'] for i in json.load(open(f'{r}/{f}'))['items']]
print('before',v('site_before.json'),'changed',v('site_changed.json'),'after',v('site_after.json'))
ok=v('site_before.json')==[o] and v('site_changed.json')==[a] and v('site_after.json')==[o]
def clean(f):
    d=json.load(open(f'{r}/{f}'))
    def walk(x):
        if isinstance(x,dict): return {k:walk(y) for k,y in x.items() if k not in('LastUpdateDate','LastUpdatedBy','CreatedBy','CreationDate','LastUpdateLogin','links')}
        if isinstance(x,list): return [walk(y) for y in x]
        return x
    return walk(d)
same=clean('opt_full_before.json')==clean('opt_full_after.json')
print('option row, levels and values identical (audit columns ignored):',same)
print('TEST-AND-RESTORE:', 'PASS' if ok and same else 'FAIL')
PYEOF
echo "=== export after"; exp export_after
