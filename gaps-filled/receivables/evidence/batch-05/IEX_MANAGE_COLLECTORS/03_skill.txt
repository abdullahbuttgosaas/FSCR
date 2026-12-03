# Manage Collectors (IEX_MANAGE_COLLECTORS): FAILED by FSM CSV import, do not use

## Status
FAILED after 3 tries on 2026-12-03. No skill is offered: the FSM CSV route did not create a collector. VERIFIED

## What it is
A collector is the person (an employee resource) who works a customer's delinquencies. The task's FSM package has
one CSV, `IEX_COLLECTOR.csv` (Name, SetCode, Description, ResourceType, Status, PersonNumber, EmailAddress, ...).
Its export holds person numbers and email addresses: keep it in a private run folder and never share its rows.

## What was tried (every try was refused; nothing was created)
1. A row like the seeded collector that has no person (ResourceType RS_EMPLOYEE, Status A, no PersonNumber):
   refused with EMP_GROUP_REQUIRED "You must enter an employee name when creating a collector." VERIFIED
2. The same row with a PersonNumber read live by REST (`/hcmRestApi/resources/11.13.18.05/publicWorkers`) and
   Status I: same error. VERIFIED
3. The same with Status A and EffectiveStartDate: same error. VERIFIED

So the import does not resolve an employee from PersonNumber, and the CSV has no employee-name column. VERIFIED

## Next step
Try the Collections REST resource for collectors (if your release has one) or the Manage Collectors screen, then
read back with the task export. GUESS
