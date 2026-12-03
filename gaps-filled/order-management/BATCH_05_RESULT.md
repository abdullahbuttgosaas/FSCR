# Batch 05 - Order Management gap fill (sitting 3, 2026-12-03)

## Time log
| Step | Start | End | Kind |
|---|---|---|---|
| Sign-in | 18:05 | 18:06 | waiting |
| Read-only exports (7 tasks, parallel) | 18:06 | 18:07 | waiting |
| Package study, rule_dictionary_tool.py, copy_process.py | 18:07 | 18:11 | working |
| Process definition own test (3 tries, after-exports) | 18:11 | 18:17 | working 4 / waiting 4 |
| ProdTransform unchanged round trip and compare | 18:19 | 18:20 | waiting |
| Skills (process definitions, 4 dictionary tasks), cards | 18:17 | 18:31 | working |
| Fresh test F, wording fixes, own read back, re-test R, own read back | 18:20 | 18:37 | working (testers) / waiting 3 |

## Tasks
| Task | Status | Working min | Waiting min | Test records | ProcessIds |
|---|---|---:|---:|---|---|
| Manage Orchestration Process Definitions | tested | 22 | 9 | draft processes FSCRT_AK_GF_OP1, _OPF, _OPR (own dictionaries _OP1D, _OPFD, _OPRD) | imports 100004744537668 (OP1), 100004743567050 (OPF), 100004744539612 (OPR); probes 100004744537902, 100004743566650, 100004743567243 |
| Manage Product Transformation Rules (re-judged) | written (unsafe to test), unchanged | 12 | 4 | none created | round trip import 100004743566145; exports 100004744538693, 100004744540088 |
| Manage Pretransformation Defaulting Rules | written (unsafe to test) | 5 | 1 | none | export 100004744532467 |
| Manage Pretransformation Rules for Sales Orders | written (unsafe to test) | 4 | 1 | none | export 100004744535715 |
| Manage Posttransformation Defaulting Rules | written (unsafe to test) | 4 | 1 | none | export 100004744532477 |

## Problems and findings
- **Process definitions:** a new draft process (status NEW from lookup DOO_PROCESS_RELEASE_STATUS_CD) loads with its
  steps and its own rule dictionary. Step dependencies and status conditions are refused for a draft ("You must
  provide a valid value for the ProcessName attribute"), both with the process and alone (3 tries, proven). The task
  export lists only released processes, and there is no REST resource, so the read back is a probe import of the
  process row, which Oracle refuses with DOO_ORCHD_UNIQUE_PROCESSNAME (it creates nothing). Every after-export: 0
  existing rows changed. Fresh test F passed and reported 4 incomplete sentences. They were fixed, and re-test R
  passed with no wrong sentence.
- **Rule dictionaries (unsafe, proven):** each of these tasks exports one seeded, shared rule dictionary (XML in one
  cell). The two pretransformation tasks hold the same dictionary, PreDefault. To try test-and-restore, the ProdTransform
  dictionary was imported **unchanged** (import 100004743566145, 0 failed). The after-export was **not identical**:
  Oracle rewrote two internal counters (UpdateNumber 199->95, linked UpdateNumber 950->969). The rules and all other
  content are the same. So no import can give back the old value, and test-and-restore cannot be proven. No PREFIX
  record is possible. Not loaded.
- **Side effect, reported:** that round trip left the seeded ProdTransform dictionary with those two new internal
  counter values. Its rules (0) and content are unchanged. No other seeded record was imported.

## What is left
Nothing open in this batch.
