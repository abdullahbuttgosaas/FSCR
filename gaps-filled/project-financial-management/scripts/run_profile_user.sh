#!/bin/bash
# GoSaaS helper. USER-level profile option value for one own test user via the task's FSM CSV.
# usage: run_profile_user.sh TASK OPTION VALUE USER RUN [TASKNAME]    (env: FSCR S = scripts dir)
set -u
export PYTHONUTF8=1 MSYS_NO_PATHCONV=1
TASK=$1; OPT=$2; VAL=$3; USER=$4; RUN=$5; TNAME=${6:-$TASK}
API=/fscmRestApi/resources/11.13.18.05/profileOptions
mkdir -p "$RUN"
rc() { python -B "$S/rest_call.py" "$FSCR" "$1" "${@:3}" --no-open-browser --timeout 90 --output "$2" | tr '\n' ' '; echo; }
rc /hcmRestApi/scim/Users "$RUN/scim_user.json" --scim-only --query "filter=userName eq \"$USER\"" --query attributes=id,userName,active
python -I -c "import json,sys; r=json.load(open(sys.argv[1])).get('Resources',[]); print(len(r),'user(s) found',[(x['userName'],x.get('active'),'id length',len(x['id'])) for x in r])" "$RUN/scim_user.json"
rc "$API/$OPT" "$RUN/option.json" --query onlyData=true
rc "$API/$OPT/child/profileOptionLevels" "$RUN/levels.json" --query onlyData=true
rc "$API/$OPT/child/userProfileOptionValues" "$RUN/user_before.json" --query onlyData=true --query limit=500 --query fields=UserName,ProfileOptionValue
rc "$API/$OPT/child/siteProfileOptionValues" "$RUN/site_before.json" --query onlyData=true --query fields=LevelValue,ProfileOptionValue
python -I -c "import json,sys; a=json.load(open(sys.argv[1])); b=json.load(open(sys.argv[2])); print('hasMore',a.get('hasMore'),'user values n =',a['count']); print('USER value exists: STOP' if any(i['UserName']==sys.argv[3] for i in a['items']) else 'USER has no value: OK'); print('SITE',[i['ProfileOptionValue'] for i in b['items']])" "$RUN/user_before.json" "$RUN/site_before.json" "$USER"
(cd "$FSCR"; python -B shared/setup-export/task-level-export/scripts/export_setup_task_csv.py --task-code "$TASK" --data --token-cache auto --wait-seconds 400 --poll-interval 15 --no-open-browser --output-dir "$RUN/export_before" > "$RUN/export_before.out" 2>&1)
python -I -c "import sys,zipfile,glob; z=glob.glob(sys.argv[1]+'/*.zip'); print('ZIP written' if z else 'NO ZIP'); z and zipfile.ZipFile(z[0]).extractall(sys.argv[1]+'/unz')" "$RUN/export_before"
USERID=$(python -I -c "import json,sys; print(json.load(open(sys.argv[1]))['Resources'][0]['id'])" "$RUN/scim_user.json")
python -I "$S/profile_value_package.py" --export-dir "$RUN/export_before/unz" --out "$RUN/payload/new.zip" --option "$OPT" --option-json "$RUN/option.json" --levels-json "$RUN/levels.json" --level USER --level-value "$USERID" --value "$VAL" 2>&1 | sed "s/$USERID/<USERID>/"
echo "=== import"
(cd "$FSCR"; python -B shared/setup-import/task-level-import/scripts/import_setup_task_csv.py --task-code "$TASK" --task-name "$TNAME" --zip-file "$RUN/payload/new.zip" --token-cache auto --wait-seconds 400 --poll-interval 15 --no-open-browser --output-dir "$RUN/import_result" > "$RUN/import.out" 2>&1)
grep -o "Started setup task CSV import process: [0-9]*" "$RUN/import.out"
python -I "$S/read_import_log.py" "$RUN/import_result"
rc "$API/$OPT/child/userProfileOptionValues" "$RUN/user_after.json" --query onlyData=true --query limit=500 --query fields=UserName,ProfileOptionValue
rc "$API/$OPT/child/siteProfileOptionValues" "$RUN/site_after.json" --query onlyData=true --query fields=LevelValue,ProfileOptionValue
python -I -c "import json,sys; a=json.load(open(sys.argv[1])); b=json.load(open(sys.argv[2])); c=json.load(open(sys.argv[4])); print('USER',[(i['UserName'],i['ProfileOptionValue']) for i in a['items'] if i['UserName']==sys.argv[3]]); print('user values before',c['count'],'after',a['count']); print('SITE',[i['ProfileOptionValue'] for i in b['items']])" "$RUN/user_after.json" "$RUN/site_after.json" "$USER" "$RUN/user_before.json"
