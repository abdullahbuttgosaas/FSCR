# CHANGELOG: Manage Inventory Organization Flexfields (GoSaaS gap fill)

Batch 10, sitting 6, AB. Fresh tests: F v1.0.0 PASS (100004743579736); R v1.0.0 PASS (100004743579779); R2 v1.0.2 PASS (100004743579957); R3 v1.0.3 PASS (100004744558864); R4 v1.0.4 PASS (100004744557180); R5 v1.0.5 PASS (100004744561338); R6 v1.0.6 PASS (100004744562089).

## 1.0.6 (2026-12-06): final
- A failed export: the `.out` file says why, look for an `error` line (it can be the first line, not the last).
## 1.0.5
- Export block in Step 4 with a real line break (1.0.4 had a literal backslash-n), `ls | wc -l` checks, what to do with 0 ZIPs, `$API` in every new shell, `<SEG>` only new inside the new context.
## 1.0.4
- Step 4 export written out in full (`cd <FSCR>`, `export_after` folder and `.out`), zero-match line, sign-in sentence corrected, compare list note, privacy note on raw output.
## 1.0.3
- Retry of a failed export into the same folder name (later commands unchanged); unzip only after the ZIP check.
## 1.0.2
- File names written in full (`..._SEGMENT.csv` ambiguity), `ls` before unzip.
## 1.0.1
- Broken backtick in Step 2, out-of-date counts, `$API` set as a variable.
## 1.0.0
- First version: new DISABLED context + one segment through the FSM CSV, parent flexfield row copied unchanged (`dff_context_package.py`), read back by REST and export compare.
