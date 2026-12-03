"""Added by GoSaaS. Offline. Writes STATUS.md, CHANGELOG.md and evidence txt for the 3 contract-type tasks (batch 10)."""
from pathlib import Path
MOD = Path(__file__).resolve().parents[2]
D = "2026-12-03"
P = "FSCRT_AA_GF_"
T = [
 ("manage-contract-types","OKC_MANAGE_CONTRACT_TYPES","Manage Contract Types","CT1","100004744520099","CTF","100004744523061","N","N",6,12,9,
  "Tries 1 and 2 refused (cause proven, see notes); try 3 accepted. "),
 ("manage-contract-types-intercompany-billing","PJB_MANAGE_CONTRACT_TYPE_FOR_INTERCOMPANY_BILLING","Manage Contract Types: Intercompany Billing Indicator","CTIC1","100004744519418","CTICF","100004744523077","Y","N",3,6,5,""),
 ("manage-contract-types-interproject-billing","PJB_MANAGE_CONTRACT_TYPE_FOR_INTERPROJECT_BILLING","Manage Contract Types: Interproject Billing Indicator","CTIP1","100004744520431","CTIPF","100004744520483","N","Y",3,6,5,""),
]
TRIES = ("FSCRT_AA_GF_CT1 try 1 (100004744500884): JBO-27014 Attribute SetId in ContractTypeEO is required (no SetCode); "
         "try 2 (100004744508992): OKC_SETUP_INVALID_SETID 'You must enter a valid contract types set' (SetCode COMMON only); both refused, nothing created (export 0 rows); "
         "try 3 (100004744520099): SetCode + SetNameTrans accepted")
for f, code, name, own, op, F, fp, ic, ip, w, t, wt, extra in T:
    d = MOD / f
    recs = (f"{TRIES}; " if own == "CT1" else "") + f"{P}{own} ({op}, own test); {P}{F} ({fp}, fresh F (v1.0.0))"
    notes = (f"PFM batch 10 (sitting 5, AA). {extra}Rows written in full (export 0 rows on a clean environment): Intent S, ContractClass CONTRACT, set COMMON with its name read live by REST setIdSets, InterCompany {ic}, InterProject {ip}, other options N. "
             "Read-back: second export added 1, removed 0, changed 0 (RESULT PASS) and the row shows the values sent. REST contractTypes returns 0 rows for every query (GUESS: business-unit data access), so the export is the proof. "
             "The three contract-type tasks share the package and export scope: tests ran one after the other. Fresh F PASS on v1.0.0, no wrong sentence. Own read-back of all 6 contract-type test records in a new export: all present with the right flags.")
    (d / "STATUS.md").write_text("\n".join([
        f"task_code: {code}", f"task_name: {name}", "module: Project Financial Management", "status: tested",
        "filled_by: AA", f"date: {D}", f"minutes_to_write: {w}", f"minutes_to_test: {t}", f"waiting_minutes: {wt}",
        "fresh_claude_pass: yes (fresh F PASS v1.0.0, no wrong sentence)",
        "route: FSM CSV (OKC_CONTRACT_TYPE + 4 child CSVs, header row only); set name read by REST setIdSets; read-back by second export",
        "depends_on: a reference data set (COMMON) and its name, read live",
        f"test_records: {recs}", f"notes: {notes}"]) + "\n", encoding="utf-8")
    (d / "CHANGELOG.md").write_text(f"""# CHANGELOG: {name}

## 1.0.0 ({D}, AA)
- First version. Own test `{P}{own}`, ProcessId {op}: PASS.{(' Earlier tries refused: ' + TRIES + '.') if own == 'CT1' else ''}
- Fresh F: `{P}{F}`, ProcessId {fp}: PASS, no wrong sentence.

## Tester suggestions (not applied)
- Step 4 could use the full business object names of the log ("Contract Type Additional Party" ...).
- The Step 5 one-liner breaks if the block is nested inside another quoted `bash -c '...'`; run it as written.
""", encoding="utf-8")
    ev = MOD / "evidence" / "batch-10" / code
    ev.mkdir(parents=True, exist_ok=True)
    src = "Source: gaps-filled/project-financial-management/" + f
    (ev / "01_missing.txt").write_text(f"{name} ({code})\nCoverage: route only (FSCR has the FSM CSV route, no task skill). Tracker status before this sitting: open.\n{src}\n", encoding="utf-8")
    (ev / "02_found.txt").write_text(f"Read-only export of {code}: metadata XML + OKC_CONTRACT_TYPE.csv (66 columns) and 4 child CSVs (additional party, allowed line, buyer role, seller role).\n"
        + ("0 rows on the first export. " if own == "CT1" else "Lists the same contract types as Manage Contract Types (shared scope). ")
        + "REST contractTypes exists but returns 0 rows. Set: COMMON via REST setIdSets.\n" + src + "/SKILL.md\n", encoding="utf-8")
    (ev / "03_skill.txt").write_text(f"SKILL.md v1.0.0 written: {f}/SKILL.md\nSteps: 1 export, 2 set name by REST, 3 build (contract_type_package.py), 4 import, 5 read-back (compare_exports.py + row check).\n{src}/SKILL.md\n", encoding="utf-8")
    (ev / "04_test_result.txt").write_text((f"Tries 1-2 refused (cause: set code and set name both required); " if own == "CT1" else "")
        + f"Own test {P}{own}: ProcessId {op}. Log: 1 row processed, 0 failed; IMPORT PASS.\nRead-back: OKC_CONTRACT_TYPE added 1, removed 0, changed 0; RESULT PASS; InterCompany {ic}, InterProject {ip}, Set COMMON.\n{src}/STATUS.md\n", encoding="utf-8")
    (ev / "05_fresh_test.txt").write_text(f"Fresh F {P}{F} (v1.0.0): ProcessId {fp}, RESULT PASS, no wrong sentence.\nOwn read-back in a new export: {P}{own} and {P}{F} present with the right flags.\n{src}/CHANGELOG.md\n", encoding="utf-8")
    print("cards", f)
