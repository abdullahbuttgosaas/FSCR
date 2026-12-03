---
name: manage-transmission-configurations
task_code: IBY_MANAGE_TRANSMISSION_CONFIGURATIONS
task_name: Manage Transmission Configurations
module: Payables
route: FSM setup CSV export/import (task level), configuration + parameter values with the seeded protocol row copied unchanged; no REST resource
---

# Manage Transmission Configurations (CSV)

## What it is and when to use

Creates an Oracle Payments transmission configuration (business object "Payment System Transmission
Configuration") through the FSM setup CSV import of task `IBY_MANAGE_TRANSMISSION_CONFIGURATIONS`. A
transmission configuration holds the values (path, server, credentials ...) of a seeded transmission
PROTOCOL (FTP, SFTP, UCM, local file pickup ...), and payment process profiles or payment systems use it to
send or pick up files.

Use it to create a NEW configuration. Do not change seeded protocols or another configuration.

## Placeholders

| Placeholder | Meaning |
| --- | --- |
| `<FSCR_ROOT>` | FSCR repository root (run every command from there) |
| `<RUN>` | a run folder OUTSIDE the repository and outside any git repo |
| `<CONFIG_NAME>` | new configuration name, e.g. `<YOUR_TEST_PREFIX>TC1` (16 characters VERIFIED) |
| `<PROTOCOL>` | a seeded protocol code from the export, e.g. `FILE_PULL` (VERIFIED) |
| `<PROTOCOL_NAME>` / `<CODE_LANG>` | that protocol's `TransmitProtocolName` and `TransmitCodeLanguage`, copied from its row in the export |
| `<PARAM>` / `<VALUE>` | a parameter code of the protocol and its value, e.g. `FULL_FILE_PATH` / `/tmp/<CONFIG_NAME>` |
| `<START_DATE>` | `YYYY/MM/DD` |
| `<GF_SCRIPTS>` | `gaps-filled/payables/scripts` inside the pack (helper scripts, standard library only) |
| `<YOUR_TEST_PREFIX>` | the common start of your new names (safety check in the builder) |

Create `<RUN>` first (`mkdir -p <RUN>`). Do not share it: the raw export CSVs and logs in it hold user names.
Never put a real password, key or server address in a test configuration.

## Sign-in

Use FSCR's `core/auth/fusion-oauth-authentication` (`fusion_login.py`, token cache `auto`). A sign-in lasts
about one hour. If you are not allowed to sign in yourself, stop and report on HTTP 401/403; otherwise sign
in again and continue. Never print tokens, server addresses or user names.

## Prerequisites

1. Signed in.
2. A seeded protocol (read only). List protocols and their parameters from the export (below):
   `inspect_export.py <RUN>/before.zip --file ORA_IBY_TRANSMISSION_CONFIG_PROTOCOL.csv` and
   `... --file ORA_IBY_TRANSMISSION_CONFIG_PARA.csv --grep <PROTOCOL>`. `FILE_PULL` (Local File System
   Pickup) needs only `FULL_FILE_PATH` (VERIFIED: the seeded configuration of this protocol has only that value).
3. The name must be new: `inspect_export.py <RUN>/before.zip --file IBY_TRANSMISSION_CONFIGURATION.csv
   --grep <CONFIG_NAME>` shows 0 rows. There is no REST resource (VERIFIED: probes returned errors).

## Export (read only)

```bash
python3 <GF_SCRIPTS>/gf_export.py --task-code IBY_MANAGE_TRANSMISSION_CONFIGURATIONS --run <RUN> --label before
python3 <GF_SCRIPTS>/inspect_export.py <RUN>/before.zip
```

Seven CSVs (VERIFIED): protocol (+ translation), protocol parameters (+ translation), configuration
(+ translation) and `ORA_IBY_PAYMENT_SYSTEM_TRAN_VAL.csv` (the values). The package is HIERARCHICAL: the
protocol is the parent of every other row.

## Build rows

`<RUN>/rows.json`: one configuration row and one value row per parameter you set; NO translation row
(VERIFIED: Oracle creates the US translation):

```json
{"IBY_TRANSMISSION_CONFIGURATION.csv": [{
   "ORA_IBY_TRANSMISSION_CONFIG_PROTOCOL.TransmitProtocolCode": "<PROTOCOL>",
   "ORA_IBY_TRANSMISSION_CONFIG_PROTOCOL.TransmitProtocolName": "<PROTOCOL_NAME>",
   "ORA_IBY_TRANSMISSION_CONFIG_PROTOCOL.TransmitCodeLanguage": "<CODE_LANG>",
   "TransmitConfigurationName": "<CONFIG_NAME>", "TransmitProtocolCode": "<PROTOCOL>",
   "TransmitProtocolName": "<PROTOCOL_NAME>", "StartDate": "<START_DATE>", "EndDate": "4712/12/31"}],
 "ORA_IBY_PAYMENT_SYSTEM_TRAN_VAL.csv": [{
   "ORA_IBY_TRANSMISSION_CONFIG_PROTOCOL.TransmitProtocolCode": "<PROTOCOL>",
   "ORA_IBY_TRANSMISSION_CONFIG_PROTOCOL.TransmitProtocolName": "<PROTOCOL_NAME>",
   "ORA_IBY_TRANSMISSION_CONFIG_PROTOCOL.TransmitCodeLanguage": "<CODE_LANG>",
   "IBY_TRANSMISSION_CONFIGURATION.TransmitConfigurationName": "<CONFIG_NAME>",
   "TransmitParameterCode": "<PARAM>", "TransmitVarchar2Value": "<VALUE>"}]}
```

Build with the seeded PROTOCOL row copied UNCHANGED into the package (`--parent-rows`): child rows are
processed only when their parent row is in the same ZIP (VERIFIED):

```bash
python3 <GF_SCRIPTS>/build_fsm_package.py --export <RUN>/before.zip --rows <RUN>/rows.json \
  --prefix <YOUR_TEST_PREFIX> --out <RUN>/load.zip \
  --parent-rows ORA_IBY_TRANSMISSION_CONFIG_PROTOCOL.csv=TransmitProtocolCode=<PROTOCOL>
```

Expected: `wrote package: ORA_IBY_TRANSMISSION_CONFIG_PROTOCOL.csv 1 row(s), IBY_TRANSMISSION_CONFIGURATION.csv
1 row(s), ORA_IBY_PAYMENT_SYSTEM_TRAN_VAL.csv 1 row(s)`. The copied parent row holds no prefix; that is
expected (the builder checks the prefix only in your rows).

## Import

```bash
python3 <GF_SCRIPTS>/gf_import.py --task-code IBY_MANAGE_TRANSMISSION_CONFIGURATIONS --zip <RUN>/load.zip --run <RUN> --label imp1
```

Look for (VERIFIED): "Detail Object: TransmissionProtocol ... 1 rows were processed. 0 rows of them failed"
and "Total Objects Failed: 0". The log counts only the top object (the protocol you copied); the export
compare is the proof for your configuration. Keep the ProcessId. If the connection drops after the import
started, do NOT import again: wait 2 minutes, then do the read-back export.

## Read back

```bash
python3 <GF_SCRIPTS>/gf_export.py --task-code IBY_MANAGE_TRANSMISSION_CONFIGURATIONS --run <RUN> --label after
python3 <GF_SCRIPTS>/compare_fsm_exports.py --before <RUN>/before.zip --after <RUN>/after.zip --prefix <YOUR_TEST_PREFIX>
```

Pass (VERIFIED) = `IBY_TRANSMISSION_CONFIGURATION.csv`, its translation and `ORA_IBY_PAYMENT_SYSTEM_TRAN_VAL.csv`
each `added 1` (one per value row), every protocol/parameter CSV `added 0, removed/changed 0` (the copied
parent did not change), and `RESULT: OK - only prefix rows added, nothing removed or changed`.

## Rules and limits

- New configurations only; the seeded protocol goes in only unchanged; never load the full export.
- A configuration is used only when a payment process profile or payment system points to it, so a new test
  configuration affects nobody.

## Worked example (sitting 2)

- `FSCRT_AK_GF_TC1`, protocol `FILE_PULL`, `FULL_FILE_PATH` = `/tmp/FSCRT_AK_GF_TC1`: ProcessId
  100004743459617, 0 failed; compare configuration 36 -> 37, translation 36 -> 37, values 176 -> 177,
  protocol and parameters unchanged (VERIFIED). Row counts depend on the environment.
