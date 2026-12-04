"""GoSaaS helper, offline (sitting 10). Writes SKILL.md for test-and-restore tasks (one column of the one existing row)."""
import os

T = {
    'manage-project-resource-management-implementation-options': dict(
        code='PJR_MANAGE_PROJECT_RESOURCE_MANAGEMENT_IMPLEMENTATION_OPTIONS',
        name='Manage Project Resource Management Implementation Options',
        what='the enterprise-wide implementation options of Project Resource Management (resource requests, assignments, utilisation and availability defaults). There is exactly ONE row for the enterprise.',
        file='PJT_PROJECT_RESOURCE_MANAGEMENT_IMPLEMENTATION_OPTION.csv', kc='EnterpriseId',
        col='ProjResourceReqCancelFlag', new='N', old='Y',
        pids='change 100004744550049, restore 100004743578227', extra=''),
    'manage-program-options': dict(
        code='ORA_PJS_MANAGE_PROGRAM_OPTIONS', name='Manage Program Options',
        what='the enterprise-wide options of project programs (enterprise calendar, period type, percent complete and earned value sources, exchange rate defaults and the program currencies). There is exactly ONE options row and a small list of program currencies.',
        file='ORA_PJS_PROGRAM_IMPL_OPTIONS.csv', kc='EnterpriseCalendarId',
        col='PercentCompleteDerivMethod', new='ORA_PJS_EFFORT', old='ORA_PJS_COST',
        pids='see CHANGELOG', extra=' and `ORA_PJS_PROGRAM_CURRENCY.csv` with 1 row (the program currencies; leave it alone: the import log may list it as a second object, VERIFIED)'),
}

TEMPLATE = open(os.path.join(os.path.dirname(__file__), 'tr_skill_template.md'), encoding='utf-8').read()

for folder, d in T.items():
    s = TEMPLATE
    for k, v in d.items():
        s = s.replace('{' + k + '}', v)
    s = s.replace('{folder}', folder)
    os.makedirs(folder, exist_ok=True)
    open(os.path.join(folder, 'SKILL.md'), 'w', encoding='utf-8').write(s)
    print('wrote', folder)
