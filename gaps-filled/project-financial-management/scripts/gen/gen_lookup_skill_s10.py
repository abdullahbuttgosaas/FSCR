"""GoSaaS helper, offline. Makes a standard-lookup SKILL.md from manage-award-purpose-codes (sitting 10)."""
import sys, re
src = open('manage-award-purpose-codes/SKILL.md', encoding='utf-8').read()
tc, tn, lt, folder, what = sys.argv[1:6]
s = src.replace('ORA_GMS_MANAGE_AWARD_PURPOSE_CODES', tc).replace('Manage Award Purpose Codes', tn)
s = s.replace('ORA_GMS_AWARD_PURPOSE_CODE', lt).replace('manage-award-purpose-codes', folder)
s = s.replace('batch 02, 2026-12-01', 'batch 23, 2026-12-05')
s = re.sub(r'The task maintains the purpose codes.*?\(VERIFIED: the task', what + ' The values are the codes of the seeded **standard** lookup type `' + lt + '` (VERIFIED: the task', s, flags=re.S)
# worked example and verified markers must be redone after the live test
open(folder + '/SKILL.md', 'w', encoding='utf-8').write(s)
