# Cash Management, batch 04 result (AB, sitting 2)

## Time log (2026-12-01)

| Step | Start | Finish | Minutes |
|---|---|---|---|
| Read-only exports (options, forecasting options, financing, report) and REST probes | 16:55 | 16:58 | 3 (waiting) |
| Oracle docs (helper agent, read only, in parallel) | 16:47 | 16:53 | (parallel) |
| Skills written (options, forecasting options, financing programs) | 17:00 | 17:05 | 5 working + 9 split per task |
| Cards, screen-only proof, evidence | 17:10 | 17:13 | 3 |

## Table

| Task | Status | Route | Working min | Waiting min | Test records / ProcessIds |
|---|---|---|---:|---:|---|
| ORA_CE_SPECIFY_CASH_POSITIONING_AND_FORECASTING_OPTION | written (unsafe to test) | FSM CSV | 5 | 2 | none (not loaded) |
| ORA_CE_PCF_REVIEW_CASH_FORECASTING_DATA_EXTRACTION_OPTIONS | written (unsafe to test) | FSM CSV | 4 | 2 | none (not loaded) |
| ORA_CE_MANAGE_FINANCING_PROGRAMS | failed | REST financingPrograms (no CSV) | 6 | 2 | none (no POST sent) |
| ORA_CE_CREATE_CASH_POSITIONING_REPORT | screen-only | none | 4 | 3 | none |

## Problems and findings

- **Cash positioning options and forecasting options** (written, unsafe): each is one row for the whole environment (Oracle table CE_CP_OPTIONS has no ledger, business unit or legal entity column). Both exports are empty, so there is no old value to restore, and the CSV route has no delete. A load would set cash positioning up for everyone, and the row locks once a cube is built. No safe way exists. It needs an environment we own, or the owner's written OK.
- **Financing programs** (failed):
  - REST GET `financingPrograms` gives HTTP 403 (also on 2026-11-30). Other REST calls in the same minute answered 200, so this is a missing privilege, not a sign-in problem.
  - `describe` answers 200 and shows create.
  - The CSV export flag is N.
  - No POST was sent, as AB asked: do not try to get around a 403.
  - Oracle's public docs do not name the privilege.
  - Next step: AB asks the environment owner for the privilege for the test user.
- **Create Cash Positioning Report** (screen-only): the proof is on its card. The export flag is N, there is no ZIP, 15 REST names give HTTP 404, and Oracle's 26D REST list has no cash positioning resource. The report is built in the Cash Positioning work area.

## What is left

Nothing in this batch: all 4 tasks have a final status.
