task_code: ORA_MAINTENANCE_ORGANIZATION_RELATIONSHIPSIONSHIPS
task_name: Maintenance Organization Relationships
module: Maintenance
status: written
filled_by: AB
date: 2026-12-02
minutes_to_write: 10
minutes_to_test: 0
waiting_minutes: 4
fresh_claude_pass: n/a (written, unsafe to test)
route: FSM CSV (ORA_MNT_ORG_RELATIONSHIPS) or REST maintenanceOrganizationRelationships (both exist, VERIFIED read)
depends_on: two organizations the tester owns (one maintenance-enabled); relationship type codes from lookup ORA_CSE_ORG_RELATION_TYPE
test_records: none created (5 refused REST tries for own test organizations GAPFILL_AB_M1_O1; GET count 0 after each)
notes: Maintenance batch 02 (sitting 1). written (unsafe to test). Which records would change: a relationship links two EXISTING organizations (which organization maintains whose assets); every organization on the shared environment belongs to other people's tests, and the environment has 0 relationships today (export 0 rows, REST count 0). Why it cannot be done safely here: the safe way (two NEW GAPFILL organizations) was tried by REST inventoryOrganizations POST and refused 5 times with written causes: business unit name not settable; legal entity not valid for the signed-in user (data access); item grouping required; item definition organization not valid (twice, also with the working organization's values). Nothing was created. What would make it safe: two test inventory organizations made on the Manage Inventory Organizations page by someone with the legal entity access, or the owner's written OK to link two named test organizations. Skill: read steps VERIFIED, load steps GUESS.
