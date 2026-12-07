"""Rebuild gap_index.csv and gap_progress.tsv from the STATUS.md cards and screen-only.csv files.

GoSaaS tool, not official FSCR. Standard library only.
Run from the gaps-filled folder:  python rebuild_index.py

Reads:
  <module-folder>/<task-folder>/STATUS.md   one card per finished task (evidence folders are skipped)
  <module-folder>/screen-only.csv           columns task_code, task_name, reason
  ../fscr-main/_fscr_run_36_scope_map/module_scope_map.csv   all tasks of the 18 counted modules (for the root index)
Writes (nothing else):
  gap_index.csv      status and fill columns updated by task_code (CRLF kept)
  gap_progress.tsv   one line per module plus a total line (CRLF)
  ../INDEX.md, ../index.json                    root index of all 1,326 tasks: can work / cannot work yet
  ../drive_top_level/INDEX.md, README.md        copies for the top FSCR folder on Drive
Exit code 0 = no problems, 1 = problems printed (good cards are still applied).

A screen-only card may carry the extra line "Screen done: yes" once a consultant has done the task
on the Oracle screen; the root index then shows it as can work ("done on the Oracle screen").
"""
import csv
import io
import json
import os
import re
import shutil
import sys
import zipfile
from collections import Counter, defaultdict

ROOT = os.path.dirname(os.path.abspath(__file__))
INDEX = os.path.join(ROOT, 'gap_index.csv')
PROGRESS = os.path.join(ROOT, 'gap_progress.tsv')
MAIN = os.path.dirname(ROOT)                      # the FSCR main folder (repo root)
SCOPE_MAP = os.path.join(MAIN, 'fscr-main', '_fscr_run_36_scope_map', 'module_scope_map.csv')
PACK_DIR = 'fscr-main/fscr-module-test-pack'      # Oracle pack in the repo (Oracle part not in git)
PACK_ZIP = 'fscr-main/fscr-module-test-pack_v3.zip'
DRIVE_PACK_DIR = 'Pack/fscr-module-test-pack'     # on Drive: unzip Pack/fscr-module-test-pack_v3.zip inside Pack
DRIVE_DIR = os.path.join(MAIN, 'drive_top_level')

MODULES = ['Common Features', 'Security', 'General Ledger', 'Payables', 'Receivables', 'Cash Management',
           'Fixed Assets', 'Expenses', 'Revenue Management', 'Project Financial Management', 'Purchasing',
           'Procurement', 'Sourcing and Supplier Management', 'Inventory Management', 'Order Management',
           'Manufacturing', 'Cost Management', 'Supply Planning', 'Maintenance']
SLUG = {m.lower().replace(' ', '-'): m for m in MODULES}          # folder name -> module name
SLUG['sourcing-supplier-mgmt'] = 'Sourcing and Supplier Management'  # short folder name, same as on Drive (renamed from sourcing 2026-12-07)
KEYS = ['task_code', 'task_name', 'module', 'status', 'filled_by', 'date', 'minutes_to_write',
        'minutes_to_test', 'waiting_minutes', 'fresh_claude_pass', 'route', 'depends_on',
        'test_records', 'notes']
OPTIONAL = ['retest_after_wording_fix', 'Screen done']
CARD_STATUS = {'tested', 'written', 'failed', 'screen-only', 'open'}  # screen-only card: a route was tried and proven not to work; open card: set back to open with its findings (verification run 2026-11-26)
SKIP_DIRS = {'evidence'}  # also skipped: names starting with '_' or '.' (work and shared folders)

problems = []
warnings = []


def rel(path):
    return os.path.relpath(path, ROOT).replace(os.sep, '/')


def read_card(path):
    """Return dict of keys, or None after recording a problem."""
    data, order, bad = {}, [], False
    with open(path, encoding='utf-8-sig') as f:
        for n, line in enumerate(f, 1):
            line = line.strip()
            if not line:
                continue
            if ':' not in line:
                problems.append(f'{rel(path)}: line {n} is not "key: value": {line[:60]}')
                bad = True
                continue
            k, v = line.split(':', 1)
            k, v = k.strip(), v.strip()
            if k in data:
                problems.append(f'{rel(path)}: key "{k}" appears twice')
                bad = True
            data[k] = v
            order.append(k)
    missing = [k for k in KEYS if k not in data or data[k] == '']
    if missing:
        problems.append(f'{rel(path)}: missing key(s) or empty value: {", ".join(missing)}')
        bad = True
    extra = [k for k in data if k not in KEYS + OPTIONAL]
    if extra:
        warnings.append(f'{rel(path)}: unknown key(s) ignored: {", ".join(extra)}')
    if not missing and [k for k in order if k in KEYS] != KEYS:
        warnings.append(f'{rel(path)}: keys are not in the standard order')
    if data.get('status') and data['status'] not in CARD_STATUS:
        problems.append(f'{rel(path)}: unknown status "{data["status"]}" (use tested, written, failed, screen-only or open)')
        bad = True
    if data.get('module') and data['module'] not in MODULES:
        problems.append(f'{rel(path)}: module "{data["module"]}" is not one of the 19 tracker modules')
        bad = True
    return None if bad else data


def find_cards():
    cards = []
    for top in sorted(os.listdir(ROOT)):
        top_path = os.path.join(ROOT, top)
        if not os.path.isdir(top_path) or top in SKIP_DIRS or top[0] in '_.':
            continue
        for dirpath, dirnames, filenames in os.walk(top_path):
            dirnames[:] = sorted(d for d in dirnames if d not in SKIP_DIRS and d[0] not in '_.')
            if 'STATUS.md' in filenames:
                cards.append((top, os.path.join(dirpath, 'STATUS.md')))
    return cards


# ===================== root index (INDEX.md, index.json) =====================
# Two groups only: can work (oracle-delivered, tested, written, screen done) and cannot work yet
# (failed, screen-only, open). The detail word is kept in index.json so the tracker numbers still match.

PILLAR = {'Supply Planning': 'scm', 'Procurement': 'scm', 'Purchasing': 'scm', 'Inventory Management': 'scm',
          'Order Management': 'scm', 'Manufacturing': 'scm', 'Cost Management': 'scm', 'Maintenance': 'scm',
          'Sourcing and Supplier Management': 'scm'}
CAUTION_WRITTEN = 'not tested, check the card first'
NOTE_SCREEN_DONE = 'done on the Oracle screen, follow the card steps'
NOTE_SCREEN = 'do this on the Oracle screen; steps are on the card'
NOTE_OPEN = 'not filled yet'


def owner_names():
    """People's names to keep out of the index: read at run time from CONTEXT.md section 6 (never stored here)."""
    path = os.path.join(MAIN, 'CONTEXT.md')
    names = set()
    if not os.path.isfile(path):
        return names
    text = open(path, encoding='utf-8').read()
    m = re.search(r'\n## 6\..*?\n(.*?)\n## ', text, re.S)
    for line in (m.group(1).splitlines() if m else []):
        cells = [c.strip() for c in line.strip().strip('|').split('|')]
        if len(cells) == 2 and cells[1] and cells[1] not in ('Owner', '---'):
            names.add(cells[1])
            names.update(w for w in cells[1].split() if len(w) > 2)
    return names


_NAMES = None


def clean(text, limit=160):
    """One short line with no addresses, environment names, user names or people's names."""
    global _NAMES
    if _NAMES is None:
        _NAMES = sorted(owner_names(), key=len, reverse=True)
    t = ' '.join((text or '').split())
    t = re.sub(r'https?://\S+', '<URL>', t)
    t = re.sub(r'\b[\w.+-]+@[\w-]+(\.[\w-]+)+\b', '<EMAIL>', t)
    t = re.sub(r'\b[\w-]+(\.[\w-]+)*\.(com|net|org|io|ai|cloud)\b', '<HOST>', t)
    t = re.sub(r'\b\d{1,3}(\.\d{1,3}){3}\b', '<ADDRESS>', t)
    t = re.sub(r'\b[A-Z][A-Z0-9]*-(TEST|DEV|PROD|UAT|STAGE)\b', '<TEST_ENVIRONMENT>', t)
    t = re.sub(r'\b(user(?: name)?|username|login|signed in as|run by)\s*[:=]?\s*[`"]?[\w.@-]+[`"]?', r'\1 <USER>', t,
               flags=re.I)
    for n in _NAMES:
        t = re.sub(r'\b' + re.escape(n) + r'\b', '<OWNER>', t)
    t = re.sub(r'^[\w &-]*batch(es)? [\w ,-]+(\([^)]*\))?[.:;]\s*', '', t, flags=re.I)  # drop "X batch 04 (sitting 2)."
    sentences = [s.strip().rstrip('.;') for s in re.split(r'(?<=[.;])\s', t) if s.strip()]
    pick = next((s for s in sentences if re.search(r'\bcause', s, re.I)), sentences[0] if sentences else '')
    pick = re.sub(r'^(status\s*)?(failed|screen-only)\s*[:=,-]\s*', '', pick, flags=re.I)
    pick = re.sub(r'^(proven |likely )?cause( \([^)]*\))?\s*:\s*', '', pick, flags=re.I)
    t = '' if len(pick) < 12 else pick
    if len(t) > limit:
        t = t[:limit - 3].rsplit(' ', 1)[0] + '...'
    return t.replace('|', '/')


def evidence_dirs():
    """task_code -> evidence folder (relative to gaps-filled), from <module>/evidence/<batch>/<TASK_CODE>."""
    found = {}
    for top in sorted(os.listdir(ROOT)):
        ev = os.path.join(ROOT, top, 'evidence') if top != 'evidence' else os.path.join(ROOT, 'evidence')
        if top[0] in '_.' or not os.path.isdir(ev):
            continue
        for batch in sorted(os.listdir(ev)):
            bp = os.path.join(ev, batch)
            if os.path.isdir(bp):
                for code in os.listdir(bp):
                    if os.path.isdir(os.path.join(bp, code)):
                        found.setdefault(code, rel(os.path.join(bp, code)))
    return found


def oracle_tasks():
    """Oracle-delivered tasks (level a) of the 18 counted modules, with one skill path each."""
    if not os.path.isfile(SCOPE_MAP):
        return None
    out = []
    with open(SCOPE_MAP, newline='', encoding='utf-8-sig') as f:
        for r in csv.DictReader(f):
            if r['tracker_row'] not in MODULES or r['tracker_row'] == 'Security' or r['level'] != 'a':
                continue
            paths = [p.strip() for p in r['skill_paths'].split('|') if p.strip()]
            pil = PILLAR.get(r['tracker_row'], 'erp')
            best = next((p for p in paths if p.startswith(f'pillars/{pil}/')), paths[0] if paths else '')
            out.append({'module': r['tracker_row'], 'task_code': r['task_code'], 'task_name': r['task_name'],
                        'skill': best, 'guide_only': r['skill_or_guide'] == 'task guide only'})
    return out


def write_root_index(body, col, per_code, screen_reason):
    oracle = oracle_tasks()
    if oracle is None:
        return 'Root index: skipped (scope map not found)'
    evid = evidence_dirs()
    folder_of = {}
    for slug, m in SLUG.items():
        if os.path.isdir(os.path.join(ROOT, slug)):
            folder_of[m] = slug
    entries = []
    for o in oracle:
        entries.append({'module': o['module'], 'task_name': o['task_name'], 'task_code': o['task_code'],
                        'can_work': True, 'detail': 'oracle-delivered',
                        'skill': f'{PACK_DIR}/{o["skill"]}', 'card': '', 'evidence': '',
                        'note': 'Oracle task guide' if o['guide_only'] else '', '_oracle': o['skill']})
    for r in body:
        code, module, st = r[col['task_id']], r[col['module']], r[col['status']] or 'open'
        if module == 'Security':
            continue
        cards = per_code.get(code, [])
        card_data = cards[0] if len(cards) == 1 else {}
        skill = r[col['skill_path']]
        card = ''
        if card_data:
            card = rel(card_data['_path'])
        elif skill and os.path.isfile(os.path.join(ROOT, os.path.dirname(skill), 'STATUS.md')):
            card = os.path.dirname(skill) + '/STATUS.md'
        notes = card_data.get('notes', '')
        screen_done = card_data.get('Screen done', '').strip().lower() == 'yes'
        can, note, skill_out = False, '', ''
        if st in ('tested', 'written') and skill:
            can, skill_out = True, 'gaps-filled/' + skill
            note = CAUTION_WRITTEN if st == 'written' else ''
        elif st == 'screen-only':
            if screen_done and card:
                can, note = True, NOTE_SCREEN_DONE
            else:
                reason = clean(screen_reason.get(code, ''), 90)
                if not reason or re.match(r'(proof|verification|read-only|read only|screen-only)', reason, re.I):
                    reason = 'no CSV package or REST route'
                note = f'{NOTE_SCREEN} ({reason})'
        elif st == 'failed':
            note = 'failed: ' + (clean(notes) or 'the proven cause is on the card')
        else:
            note = NOTE_OPEN
        entries.append({'module': module, 'task_name': r[col['task_name']], 'task_code': code, 'can_work': can,
                        'detail': st, 'skill': skill_out, 'card': ('gaps-filled/' + card) if card else '',
                        'evidence': ('gaps-filled/' + evid[code]) if code in evid else '', 'note': note,
                        'screen_done': screen_done})

    order = {m: i for i, m in enumerate(MODULES)}
    entries.sort(key=lambda e: (order[e['module']], not e['can_work'], e['task_name'].lower()))
    total = len(entries)
    can = sum(e['can_work'] for e in entries)
    screen_wait = sum(1 for e in entries if e['detail'] == 'screen-only' and not e['can_work'])
    screen_done = sum(1 for e in entries if e['detail'] == 'screen-only' and e['can_work'])
    detail = Counter(e['detail'] for e in entries)

    # index.json (for agents)
    data = {'about': 'FSCR task index: one entry per task. can_work true = use the skill (read the note first). '
                     'Paths are relative to the FSCR main folder. Built by gaps-filled/rebuild_index.py; do not edit.',
            'total': total, 'can_work': can, 'cannot_work_yet': total - can,
            'screen_only_waiting_for_consultant': screen_wait, 'screen_only_done_on_screen': screen_done,
            'detail_counts': dict(sorted(detail.items())),
            'tasks': [{'module': e['module'], 'task': e['task_name'], 'task_code': e['task_code'],
                       'can_work': e['can_work'], 'detail': e['detail'], 'skill': e['skill'] or None,
                       'card': e['card'] or None, 'evidence': e['evidence'] or None, 'note': e['note']}
                      for e in entries]}
    with open(os.path.join(MAIN, 'index.json'), 'w', encoding='utf-8', newline='\n') as f:
        json.dump(data, f, indent=1, ensure_ascii=False)
        f.write('\n')

    def md(drive):
        pack = DRIVE_PACK_DIR if drive else PACK_DIR
        where = ('Oracle skills are inside `Pack/fscr-module-test-pack_v3.zip`: unzip it inside the `Pack` folder '
                 'first, so `Pack/fscr-module-test-pack/` exists.') if drive else \
                ('Oracle skills are in `fscr-main/fscr-module-test-pack/`. If its `pillars` folder is missing, unzip '
                 f'`{PACK_ZIP}` into `fscr-main/`.')
        out = ['# FSCR task index', '',
               'Generated from the tracker by `gaps-filled/rebuild_index.py`. Do not edit by hand.'
               + ('' if drive else ' Agents: use `index.json`.'), '',
               f'- **Can work: {can:,}** (use the skill)',
               f'- **Cannot work yet: {total - can:,}**', '',
               f'Total tasks: {total:,}. Screen-only waiting for a consultant: {screen_wait}. '
               f'Screen-only done on the Oracle screen: {screen_done}.', '',
               where + ' Paths are relative to this file. See README.md for how to read this index.', '']
        for m in [x for x in MODULES if x != 'Security']:
            rows = [e for e in entries if e['module'] == m]
            if not rows:
                continue
            c = sum(e['can_work'] for e in rows)
            out += [f'## {m} ({c} of {len(rows)} can work)', '', '| Task | Can work | Skill or reason |', '|---|---|---|']
            wait = []
            for e in rows:
                if e['detail'] == 'screen-only' and not e['can_work']:
                    wait.append(e)
                    continue
                name = e['task_name'].replace('|', '/')
                if e['can_work'] and e['skill']:
                    path = e['skill'] if not e['skill'].startswith(PACK_DIR + '/') else f'{pack}/{e["_oracle"]}'
                    cell = f'[skill]({path})' + (f' ({e["note"]})' if e['note'] else '')
                elif e['can_work']:
                    cell = f'[card]({e["card"]}): {e["note"]}'
                else:
                    cell = e['note'] + (f' ([card]({e["card"]}))' if e['card'] else '')
                out.append(f'| {name} | {"Yes" if e["can_work"] else "No"} | {cell} |')
            if wait:
                out += ['', f'**Screen-only: to be done by a consultant** ({len(wait)})', '',
                        '| Task | Can work | Reason |', '|---|---|---|']
                for e in wait:
                    cell = e['note'] + (f' ([card]({e["card"]}))' if e['card'] else '')
                    out.append(f'| {e["task_name"].replace("|", "/")} | No | {cell} |')
            out.append('')
        return '\n'.join(out)

    with open(os.path.join(MAIN, 'INDEX.md'), 'w', encoding='utf-8', newline='\n') as f:
        f.write(md(False))
    os.makedirs(DRIVE_DIR, exist_ok=True)
    with open(os.path.join(DRIVE_DIR, 'INDEX.md'), 'w', encoding='utf-8', newline='\n') as f:
        f.write(md(True))
    readme = os.path.join(MAIN, 'README.md')
    if os.path.isfile(readme):
        shutil.copyfile(readme, os.path.join(DRIVE_DIR, 'README.md'))

    # checks: every skill path exists (folder, or for Oracle skills the pack zip), no task twice
    zip_names = set()
    zp = os.path.join(MAIN, PACK_ZIP)
    if os.path.isfile(zp):
        zip_names = set(zipfile.ZipFile(zp).namelist())
    missing = [e for e in entries if e['skill'] and not os.path.isfile(os.path.join(MAIN, e['skill']))
               and not ('_oracle' in e and 'fscr-module-test-pack/' + e['_oracle'] in zip_names)]
    dup = total - len({(e['module'], e['task_code']) for e in entries})
    if missing:
        problems.append(f'root index: {len(missing)} skill path(s) not found')
    if dup:
        problems.append(f'root index: {dup} task(s) listed twice')
    return (f'Root index: {total} tasks, can work {can}, cannot work yet {total - can} '
            f'(screen-only waiting {screen_wait}, done on screen {screen_done}); '
            + ', '.join(f'{k} {v}' for k, v in sorted(detail.items()))
            + '; INDEX.md, index.json, drive_top_level/ written')


def main():
    raw = open(INDEX, 'rb').read().decode('utf-8')
    rows = list(csv.reader(io.StringIO(raw, newline='')))
    header, body = rows[0], rows[1:]
    if 'screen_only' not in header:
        sys.exit('gap_index.csv has no screen_only column; nothing changed')
    col = {h: i for i, h in enumerate(header)}
    by_code = {}
    for r in body:
        if r[col['task_id']] in by_code:
            problems.append(f'gap_index.csv: task_code {r[col["task_id"]]} has two rows')
        by_code[r[col['task_id']]] = r
        if r[col['module']] not in MODULES:
            problems.append(f'gap_index.csv: {r[col["task_id"]]} has module "{r[col["module"]]}", not in the list')

    # ---- cards ----
    found = find_cards()
    per_code = defaultdict(list)
    for top, path in found:
        if top not in SLUG:
            problems.append(f'{rel(path)}: folder "{top}" is not a module folder of the 19 modules')
            continue
        card = read_card(path)
        if card is None:
            continue
        if card['module'] != SLUG[top]:
            problems.append(f'{rel(path)}: module "{card["module"]}" does not match its folder "{top}"')
            continue
        skill = os.path.join(os.path.dirname(path), 'SKILL.md')
        if card['status'] == 'tested' and not os.path.isfile(skill):
            problems.append(f'{rel(path)}: status tested but no SKILL.md beside it')
            continue
        if card['task_code'] not in by_code:
            problems.append(f'{rel(path)}: task_code {card["task_code"]} is not in gap_index.csv')
            continue
        card['_path'] = path
        card['_skill'] = rel(skill) if os.path.isfile(skill) else ''
        per_code[card['task_code']].append(card)

    applied = set()
    screen = set()  # screen-only rows (from cards and from screen-only.csv lists)
    screen_reason = {}  # task_code -> reason from screen-only.csv
    for code, cards in per_code.items():
        if len(cards) > 1:
            problems.append(f'task_code {code} has {len(cards)} cards: '
                            + '; '.join(rel(c['_path']) for c in cards) + ' (none applied)')
            continue
        c, r = cards[0], by_code[code]
        if r[col['module']] != c['module']:
            problems.append(f'{rel(c["_path"])}: module "{c["module"]}" but gap_index.csv says "{r[col["module"]]}"')
            continue
        def put(name, value):
            if name == 'date':  # some colleague cards write dd/mm/yyyy; the index keeps yyyy-mm-dd
                d = value.split('/')
                if len(d) == 3 and len(d[2]) == 4 and d[0].isdigit() and d[1].isdigit():
                    value = f'{d[2]}-{int(d[1]):02d}-{int(d[0]):02d}'
            r[col[name]] = '' if value in ('unknown', 'none') else value
        put('status', c['status'])
        put('skill_path', c['_skill'])
        for k in ('filled_by', 'date', 'minutes_to_write', 'minutes_to_test', 'fresh_claude_pass', 'depends_on'):
            put(k, c[k])
        if c['status'] in ('tested', 'written'):
            r[col['screen_only']] = 'no'
        if c['status'] == 'screen-only':
            r[col['screen_only']] = 'yes'
            screen.add(code)
        applied.add(code)

    # ---- screen-only lists ----
    for slug, module in SLUG.items():
        path = os.path.join(ROOT, slug, 'screen-only.csv')
        if not os.path.isfile(path):
            continue
        with open(path, newline='', encoding='utf-8-sig') as f:
            reader = csv.DictReader(f)
            if not reader.fieldnames or 'task_code' not in reader.fieldnames:
                problems.append(f'{rel(path)}: no task_code column (need task_code, task_name, reason)')
                continue
            for n, s in enumerate(reader, 2):
                code = (s.get('task_code') or '').strip()
                if not code:
                    continue
                if code not in by_code:
                    problems.append(f'{rel(path)} line {n}: task_code {code} is not in gap_index.csv')
                    continue
                r = by_code[code]
                if r[col['module']] != module:
                    problems.append(f'{rel(path)} line {n}: {code} belongs to {r[col["module"]]}, not {module}')
                    continue
                if code in applied and r[col['status']] == 'screen-only':
                    continue  # the card says screen-only too
                if code in applied:
                    problems.append(f'{rel(path)} line {n}: {code} also has a STATUS.md card; card kept')
                    continue
                if not (s.get('reason') or '').strip():
                    warnings.append(f'{rel(path)} line {n}: {code} has no reason')
                screen_reason[code] = (s.get('reason') or '').strip()
                r[col['status']] = 'screen-only'
                r[col['screen_only']] = 'yes'
                screen.add(code)

    # rows left marked screen-only that no list names any more go back to open
    for code, r in by_code.items():
        if r[col['status']] == 'screen-only' and code not in screen:
            r[col['status']] = 'open'
            r[col['screen_only']] = 'unknown'
            warnings.append(f'{code}: no longer in any screen-only.csv, set back to open')
        elif r[col['status']] in CARD_STATUS and code not in applied and code not in screen:
            warnings.append(f'{code}: gap_index.csv says {r[col["status"]]} but no STATUS.md card was applied (left as is)')

    # ---- write index (CRLF) ----
    buf = io.StringIO()
    csv.writer(buf, lineterminator='\r\n').writerows([header] + body)
    new = buf.getvalue()
    if new != raw:
        with open(INDEX, 'wb') as f:
            f.write(new.encode('utf-8'))

    # ---- progress ----
    stats = {m: Counter() for m in MODULES}
    last = {m: '' for m in MODULES}
    for r in body:
        m = r[col['module']]
        if m not in stats:
            continue
        st = r[col['status']]
        stats[m]['Missing'] += 1
        key = {'tested': 'Tested', 'written': 'Written', 'screen-only': 'Screen-only'}.get(st, 'Open')
        stats[m][key] += 1
        if r[col['date']] > last[m]:
            last[m] = r[col['date']]
    cols = ['Module', 'Missing', 'Tested', 'Written', 'Open', 'Screen-only', '% done', 'Last update']

    def line(name, s, upd):
        base = s['Missing'] - s['Screen-only']
        pct = round(100.0 * s['Tested'] / base, 1) if base > 0 else 0.0
        return [name] + [str(s[k]) for k in cols[1:6]] + [f'{pct}', upd or '-']
    out = [cols] + [line(m, stats[m], last[m]) for m in MODULES]
    total = sum(stats.values(), Counter())
    out.append(line('All 19 modules', total, max(last.values())))
    with open(PROGRESS, 'wb') as f:
        f.write(''.join('\t'.join(x) + '\r\n' for x in out).encode('utf-8'))

    # ---- root index (INDEX.md, index.json, Drive copies) ----
    root_msg = write_root_index(body, col, per_code, screen_reason)

    # ---- report ----
    print(f'Cards found: {len(found)}; applied: {len(applied)}; screen-only rows: {len(screen)}')
    print(f'gap_index.csv: {"updated" if new != raw else "no change"}; gap_progress.tsv written')
    print(root_msg)
    print()
    widths = [max(len(x[i]) for x in out) for i in range(len(cols))]
    for x in out:
        print('  '.join(v.ljust(widths[i]) for i, v in enumerate(x)))
    if warnings:
        print(f'\nWarnings ({len(warnings)}):')
        for w in warnings:
            print('  - ' + w)
    if problems:
        print(f'\nPROBLEMS ({len(problems)}):')
        for p in problems:
            print('  - ' + p)
        return 1
    print('\nNo problems.')
    return 0


if __name__ == '__main__':
    sys.exit(main())
