"""Added by GoSaaS. Offline. Writes SKILL.md for the 10 tasks of sitting 6 (batches 11 and 12)."""
from pathlib import Path
MOD = Path(__file__).resolve().parents[2]
VER = "1.0.1"
G = '"<GAPS>/project-financial-management/scripts'

def lk(t):
    return (f'<PY> -B "<GAPS>/common-features/scripts/rest_call.py" "<FSCR>" /fscmRestApi/resources/11.13.18.05/standardLookups/{t}/child/lookupCodes '
            f'--query onlyData=true --query fields=LookupCode,Meaning,EnabledFlag --no-open-browser --output "<RUN>/lookup_{t}.json"\n'
            f'<PY> -I -c "import json,sys; [print(i[\'LookupCode\'], \'=\', i[\'Meaning\'], i[\'EnabledFlag\']) for i in json.load(open(sys.argv[1]))[\'items\']]" "<RUN>/lookup_{t}.json"')

T = []
# ---------------- clone tasks ----------------
T.append(dict(folder="manage-invoice-methods-intercompany-billing", code="PJB_MANAGE_INTERCOMPANY_BILLING_INDICATOR_ON_INVOICE_METHODS",
  tname="Manage Invoice Methods: Intercompany Billing Indicator", batch="11", mode="clone", top="ORA_PJB_BILLING_METHOD.csv", key="BillMethodName",
  thing="invoice method", files="`ORA_PJB_BILLING_METHOD.csv` (BillMethodFlag, BillMethodName, ActiveFlag, BillTypeClassCode, BillMethodDesc, IntercompanyMethod, CalculationLevelCode, MethodCfgType ...), `ORA_PJB_BILLING_ASSIGNMENTS.csv` (the method's billing extension assignments) and `ORA_PJB_BILLING_METHOD_TRANSLATION.csv`",
  what="An invoice method (BillMethodFlag `I`) tells Oracle how to calculate invoice amounts. This task sets its **Intercompany Billing** indicator (`IntercompanyMethod`). This skill adds a **new** invoice method with `IntercompanyMethod = Y` by copying a working invoice method of the export (round trip) under a new name.",
  scope="The export lists only invoice methods (`BillMethodFlag = I`); the sister task Manage Revenue Methods: Intercompany Billing Indicator uses the same package but lists only revenue methods (`R`) (VERIFIED on our first exports: 3 `I` rows here, 2 `R` rows there). Run their tests one after the other to be safe.",
  showcols="BillMethodFlag BillMethodName ActiveFlag IntercompanyMethod BillTypeClassCode",
  src_rule="SOURCE = an active invoice method (ActiveFlag Y) with IntercompanyMethod N. Its billing-extension assignment rows are copied too, so the new method uses the same extension (that existing extension is only referenced, never changed).",
  ex_src="an amount-based, extension-based invoice method with one billing-extension assignment",
  sets=['"ORA_PJB_BILLING_METHOD.csv:IntercompanyMethod=Y"', '"*:BillMethodDesc=<DESC>"'], drop=[],
  expect_build="`ORA_PJB_BILLING_METHOD.csv: 1 row(s)`, `ORA_PJB_BILLING_ASSIGNMENTS.csv: <n> row(s)` (SOURCE's assignments) and `ORA_PJB_BILLING_METHOD_TRANSLATION.csv: 1 row(s)`",
  objs="`Business object: Project Invoice and Revenue Method. Status: Completed successfully`, `A total of 1 rows were processed. 0 rows of them failed`, `Total Objects Processed: 1`, `Total Objects Succeeded: 1`",
  checks=[("ORA_PJB_BILLING_METHOD.csv","BillMethodName","IntercompanyMethod=Y BillMethodFlag=I ActiveFlag=Y","")],
  prereq="1. **A working invoice method** in the export to copy (SOURCE). Its billing extension must exist (it does, since SOURCE uses it).\nNothing else (VERIFIED).",
  own="FSCRT_AA_GF_IMI1", pid="100004744520786", maxlen=30, tries=""))
T.append(dict(folder="manage-revenue-methods-intercompany-billing", code="PJB_MANAGE_INTERCOMPANY_BILLING_INDICATOR_ON_REVENUE_METHODS",
  tname="Manage Revenue Methods: Intercompany Billing Indicator", batch="11", mode="clone", top="ORA_PJB_BILLING_METHOD.csv", key="BillMethodName",
  thing="revenue method", files="`ORA_PJB_BILLING_METHOD.csv` (BillMethodFlag, BillMethodName, ActiveFlag, BillTypeClassCode, BillMethodDesc, IntercompanyMethod ...), `ORA_PJB_BILLING_ASSIGNMENTS.csv` and `ORA_PJB_BILLING_METHOD_TRANSLATION.csv`",
  what="A revenue method (BillMethodFlag `R`) tells Oracle how to recognize revenue. This task sets its **Intercompany Billing** indicator (`IntercompanyMethod`). This skill adds a **new** revenue method with `IntercompanyMethod = Y` by copying a working revenue method of the export (round trip) under a new name.",
  scope="The export lists only revenue methods (`BillMethodFlag = R`); the sister task for invoice methods uses the same package but lists only `I` rows (VERIFIED on our first exports). Run their tests one after the other to be safe.",
  showcols="BillMethodFlag BillMethodName ActiveFlag IntercompanyMethod BillTypeClassCode",
  src_rule="SOURCE = an active revenue method (ActiveFlag Y) with IntercompanyMethod N. Its billing-extension assignment rows are copied too (the existing extension is only referenced).",
  ex_src="an amount-based, extension-based revenue method with one billing-extension assignment",
  sets=['"ORA_PJB_BILLING_METHOD.csv:IntercompanyMethod=Y"', '"*:BillMethodDesc=<DESC>"'], drop=[],
  expect_build="`ORA_PJB_BILLING_METHOD.csv: 1 row(s)`, `ORA_PJB_BILLING_ASSIGNMENTS.csv: <n> row(s)` and `ORA_PJB_BILLING_METHOD_TRANSLATION.csv: 1 row(s)`",
  objs="`Business object: Project Invoice and Revenue Method. Status: Completed successfully`, `A total of 1 rows were processed. 0 rows of them failed`, `Total Objects Processed: 1`, `Total Objects Succeeded: 1`",
  checks=[("ORA_PJB_BILLING_METHOD.csv","BillMethodName","IntercompanyMethod=Y BillMethodFlag=R ActiveFlag=Y","")],
  prereq="1. **A working revenue method** in the export to copy (SOURCE).\nNothing else (VERIFIED).",
  own="FSCRT_AA_GF_RMI1", pid="100004744523190", maxlen=30, tries=""))
T.append(dict(folder="manage-period-profiles", code="PJO_MANAGE_PERIOD_PROFILES", tname="Manage Period Profiles", batch="11", mode="clone",
  top="PJO_PERIOD_PROFILE.csv", key="Name", thing="period profile",
  files="`PJO_PERIOD_PROFILE.csv` (Name, Description, PreDefinedFlag, StartDate, TimePhaseCode ...), `PJO_PERIOD_PROFILE_DETAIL.csv` (the period buckets: FromAnchorPosition, AnchorPeriodFlag, NumOfPeriods) and `PJO_PERIOD_PROFILE_TRANSLATION.csv`",
  what="A period profile defines how periods are grouped in the project financial plan views (based on the accounting calendar, `TimePhaseCode G`, or the project accounting calendar, `P`). This skill adds a **new** period profile by copying a predefined one (round trip) with `PreDefinedFlag = N`.",
  scope="The export lists the two predefined profiles `Accounting Period` and `Project Accounting Period` plus any profiles made later (VERIFIED).",
  showcols="Name PreDefinedFlag TimePhaseCode StartDate",
  src_rule="SOURCE = `Accounting Period` (TimePhaseCode G) or `Project Accounting Period` (P). Both are predefined and should exist in every environment (VERIFIED here; GUESS elsewhere). The copy keeps all its detail rows (period buckets).",
  ex_src="`Accounting Period`",
  sets=['"PJO_PERIOD_PROFILE.csv:PreDefinedFlag=N"', '"PJO_PERIOD_PROFILE.csv:StartDate=<START>"', '"*:Description=<DESC>"'], drop=[],
  expect_build="`PJO_PERIOD_PROFILE.csv: 1 row(s)`, `PJO_PERIOD_PROFILE_DETAIL.csv: <n> row(s)` (54 for `Accounting Period`, VERIFIED) and `PJO_PERIOD_PROFILE_TRANSLATION.csv: 1 row(s)`",
  objs="`Business object: Project Period Profile. Status: Completed successfully`, `A total of 1 rows were processed. 0 rows of them failed`, `Business object: Project Period Profile Detail. Status: Completed successfully`, `Total Objects Processed: 2`, `Total Objects Succeeded: 2`",
  checks=[("PJO_PERIOD_PROFILE.csv","Name","PreDefinedFlag=N",""),("PJO_PERIOD_PROFILE_DETAIL.csv","PJO_PERIOD_PROFILE.Name","",""),],
  prereq="None: a period profile is stand-alone. Never change the predefined profiles: the copy gets a new name and `PreDefinedFlag = N` (VERIFIED).",
  own="FSCRT_AA_GF_PP1", pid="100004744519491", maxlen=30, tries=""))
PT_SCOPE = ("The tasks Manage Project Types: Billing Indicator, Burdening Options and Capitalization Options use the **same** package and export scope (every project type is listed in all three, VERIFIED): run their tests one after the other.")
T.append(dict(folder="manage-project-types-billing-indicator", code="PJF_MANAGE_BILLING_INDICATOR_ON_PROJECT_TYPES", tname="Manage Project Types: Billing Indicator", batch="11", mode="clone",
  top="PJF_PROJECT_TYPE.csv", key="ProjectType", thing="project type",
  files="`PJF_PROJECT_TYPE.csv` (ProjectType, StartDateActive, EnableBillingFlag, EnableCapitalizationFlag, BurdenCostFlag, SetCode, many options ...), `PJF_CLASS_CATEGORY.csv` (class categories required by the type) and `PJF_PROJECT_TYPE_TRANSLATION.csv`",
  what="A project type sets the options projects inherit (billing, burdening, capitalization). This task sets the **Billing** indicator (`EnableBillingFlag`). This skill adds a **new** project type with `EnableBillingFlag = Y` by copying a working project type (round trip) under a new name.",
  scope=PT_SCOPE, showcols="ProjectType SetCode EnableBillingFlag EnableCapitalizationFlag BurdenCostFlag",
  src_rule="SOURCE = a project type with SetCode `COMMON` and EnableBillingFlag, EnableCapitalizationFlag and BurdenCostFlag all N (a plain type: the copy then differs only by the billing flag). Its class-category rows are dropped (`--drop-child`), so the copy needs no class category.",
  ex_src="a plain project type in set COMMON",
  sets=['"PJF_PROJECT_TYPE.csv:EnableBillingFlag=Y"', '"PJF_PROJECT_TYPE.csv:StartDateActive=<START>"', '"*:Description=<DESC>"'], drop=["PJF_CLASS_CATEGORY.csv"],
  expect_build="`PJF_PROJECT_TYPE.csv: 1 row(s)`, `PJF_CLASS_CATEGORY.csv: 0 row(s)` and `PJF_PROJECT_TYPE_TRANSLATION.csv: 1 row(s)`",
  objs="`Business object: Project Type. Status: Completed successfully`, `A total of 1 rows were processed. 0 rows of them failed`, `Total Objects Processed: 1`, `Total Objects Succeeded: 1`",
  checks=[("PJF_PROJECT_TYPE.csv","ProjectType","EnableBillingFlag=Y SetCode=COMMON","")],
  prereq="1. **A plain project type in set COMMON** in the export to copy (SOURCE).\nNothing else: billing needs no extra column (VERIFIED).",
  own="FSCRT_AA_GF_PTB1", pid="100004744523171", maxlen=20, tries=""))
T.append(dict(folder="manage-project-types-capitalization-options", code="PJF_MANAGE_CAPITALIZATION_OPTIONS_ON_PROJECT_TYPES", tname="Manage Project Types: Capitalization Options", batch="11", mode="clone",
  top="PJF_PROJECT_TYPE.csv", key="ProjectType", thing="project type",
  files="`PJF_PROJECT_TYPE.csv` (ProjectType, EnableCapitalizationFlag, CapitalCostTypeCode, CipGroupingMethodCode, InterfaceCompleteAssetFlag, AssetAllocationMethod, SetCode ...), `PJF_CLASS_CATEGORY.csv` and `PJF_PROJECT_TYPE_TRANSLATION.csv`",
  what="This task sets a project type's **Capitalization** options. This skill adds a **new** capital project type (`EnableCapitalizationFlag = Y`, asset line grouping method and cost type set) by copying a plain project type (round trip) under a new name.",
  scope=PT_SCOPE, showcols="ProjectType SetCode EnableBillingFlag EnableCapitalizationFlag BurdenCostFlag",
  src_rule="SOURCE = a project type with SetCode `COMMON` and EnableBillingFlag, EnableCapitalizationFlag and BurdenCostFlag all N. Its class-category rows are dropped.",
  ex_src="a plain project type in set COMMON",
  sets=['"PJF_PROJECT_TYPE.csv:EnableCapitalizationFlag=Y"', '"PJF_PROJECT_TYPE.csv:CipGroupingMethodCode=<GROUPING>"', '"PJF_PROJECT_TYPE.csv:CapitalCostTypeCode=<COSTTYPE>"', '"PJF_PROJECT_TYPE.csv:StartDateActive=<START>"', '"*:Description=<DESC>"'], drop=["PJF_CLASS_CATEGORY.csv"],
  extra_ph="GROUPING = an asset line grouping method code (lookup PJC_CIP_GROUPING_METHOD, e.g. ALL)\nCOSTTYPE = R (Raw). Use R with this skill: B (Burdened) is refused unless burdened cost accounting journals are enabled, which a plain SOURCE does not have (VERIFIED)\n",
  lookups=["PJC_CIP_GROUPING_METHOD","PJC_CAPITAL_COST_TYPE"],
  expect_build="`PJF_PROJECT_TYPE.csv: 1 row(s)`, `PJF_CLASS_CATEGORY.csv: 0 row(s)` and `PJF_PROJECT_TYPE_TRANSLATION.csv: 1 row(s)`",
  objs="`Business object: Project Type. Status: Completed successfully`, `A total of 1 rows were processed. 0 rows of them failed`, `Total Objects Processed: 1`, `Total Objects Succeeded: 1`",
  checks=[("PJF_PROJECT_TYPE.csv","ProjectType","EnableCapitalizationFlag=Y CipGroupingMethodCode=<GROUPING> CapitalCostTypeCode=<COSTTYPE>","")],
  prereq="1. **A plain project type in set COMMON** to copy (SOURCE).\n2. **An asset line grouping method** (`CipGroupingMethodCode`, lookup `PJC_CIP_GROUPING_METHOD`) and **a capital cost type** (`CapitalCostTypeCode`, lookup `PJC_CAPITAL_COST_TYPE`), read live in Step 2. Without them Oracle refuses the row: `PJF_SETUP_GRP_METHOD_MISSING: Select an asset line grouping method`, then `PJF_SETUP_COST_TYPE_MISS: Select a cost type` (VERIFIED).\n3. **Cost type R (Raw)**. With COSTTYPE B and a plain SOURCE Oracle refuses the row with an empty message code and the text `The option to create burdened cost accounting journals must be enabled when the capitalization option construction in progress cost type is burdened` (VERIFIED, fresh test 2026-12-03). B needs the project type's burdening and burdened-cost journal options, which need a burden schedule (not covered here; GUESS).",
  own="FSCRT_AA_GF_PTC3", pid="100004744523321", maxlen=20,
  tries="| Earlier tries (same day) | `FSCRT_AA_GF_PTC1` (ProcessId 100004744522723): `PJF_SETUP_GRP_METHOD_MISSING`; `FSCRT_AA_GF_PTC2` (100004744523292, grouping ALL): `PJF_SETUP_COST_TYPE_MISS`. Both refused, nothing created (export compare added 0) |\n",
  ex_extra="grouping method ALL, cost type R"))
T.append(dict(folder="manage-expenditure-types-proceeds-of-sale", code="PJF_MANAGE_PROCEEDS_OF_SALE_INDICATOR_ON_EXPENDITURE_TYPES", tname="Manage Expenditure Types: Proceeds of Sale Indicator", batch="12", mode="clone",
  top="PJF_PROJECT_EXPENDITURE_TYPE.csv", key="ExpenditureTypeName", thing="expenditure type",
  files="`PJF_PROJECT_EXPENDITURE_TYPE.csv` (ExpenditureTypeName, RevenueCategoryCode, UnitOfMeasure1, StartDateActive, ProceedsFlag, ExpenditureCategoryName ...), `PJF_EXPENDITURE_TYPE_LINKAGE.csv` (expenditure type classes), `PJF_PROJECT_EXPENDITURE_TYPE_ST.csv` (set assignments), `PJF_PROJECT_EXPENDITURE_TYPE_TRANSLATION.csv` and `PJF_EXPENDITURE_TYPE_BU.csv` (tax per business unit)",
  what="This task sets an expenditure type's **Proceeds of Sale** indicator (`ProceedsFlag`), used to track proceeds of sale of capital assets. This skill adds a **new** expenditure type with `ProceedsFlag = Y` by copying a working expenditure type (round trip) under a new name. See also `../manage-expenditure-types/SKILL.md` (same package, same method).",
  scope="The export is the same as Manage Expenditure Types: it lists every expenditure type (VERIFIED).",
  showcols="ExpenditureTypeName ExpenditureCategoryName ProceedsFlag StartDateActive",
  src_rule="SOURCE = an expenditure type that has a set assignment row with SetCode COMMON and at least one linkage row (VERIFIED with `Professional`: linkages OT and ST). Never copy a SOURCE whose name or description holds a customer or person name into a report.",
  ex_src="`Professional`",
  sets=['"PJF_PROJECT_EXPENDITURE_TYPE.csv:ProceedsFlag=Y"', '"PJF_PROJECT_EXPENDITURE_TYPE.csv:Description=<DESC>"', '"PJF_PROJECT_EXPENDITURE_TYPE_TRANSLATION.csv:Description=<DESC>"', '"PJF_PROJECT_EXPENDITURE_TYPE.csv:StartDateActive=<START>"', '"PJF_EXPENDITURE_TYPE_LINKAGE.csv:StartDateActive=<START>"', '"PJF_PROJECT_EXPENDITURE_TYPE.csv:EndDateActive="', '"PJF_EXPENDITURE_TYPE_LINKAGE.csv:EndDateActive="'],
  keep=['"PJF_PROJECT_EXPENDITURE_TYPE_ST.csv:SetCode=COMMON"'], drop=[],
  src_check='''<PY> -I -c "import sys,csv,os; d=sys.argv[1]; k='PJF_PROJECT_EXPENDITURE_TYPE.ExpenditureTypeName'; st={r[k] for r in csv.DictReader(open(os.path.join(d,'PJF_PROJECT_EXPENDITURE_TYPE_ST.csv'),encoding='utf-8-sig')) if r['SetCode']=='COMMON'}; ln={}; [ln.setdefault(r[k],[]).append(r.get('SystemLinkageFunction','')) for r in csv.DictReader(open(os.path.join(d,'PJF_EXPENDITURE_TYPE_LINKAGE.csv'),encoding='utf-8-sig'))]; [print(n, '| COMMON set:', 'yes' if n in st else 'no', '| linkages:', ' '.join(ln.get(n,[])) or 'none') for n in sorted(st|set(ln))]" "<RUN>/export_before/unz"''',
  expect_build="`PJF_PROJECT_EXPENDITURE_TYPE.csv: 1 row(s)`, `PJF_EXPENDITURE_TYPE_LINKAGE.csv: <n> row(s)`, `PJF_PROJECT_EXPENDITURE_TYPE_ST.csv: 1 row(s)`, `PJF_PROJECT_EXPENDITURE_TYPE_TRANSLATION.csv: 1 row(s)` and `PJF_EXPENDITURE_TYPE_BU.csv: 0 row(s)` (or SOURCE's tax rows). If `_ST.csv` shows 0 rows, SOURCE has no COMMON set: pick another SOURCE",
  objs="`Business object: Project Expenditure Type. Status: Completed successfully`, `A total of 1 rows were processed. 0 rows of them failed`, `Total Objects Processed: 1`, `Total Objects Succeeded: 1`",
  checks=[("PJF_PROJECT_EXPENDITURE_TYPE.csv","ExpenditureTypeName","ProceedsFlag=Y","")],
  prereq="1. **A working expenditure type** to copy (SOURCE). The copy keeps SOURCE's expenditure category, revenue category, unit of measure and classes (VERIFIED).\nNothing else (VERIFIED).",
  own="FSCRT_AA_GF_ETP1", pid="100004744519511", maxlen=30, tries=""))
T.append(dict(folder="manage-transaction-sources-cross-charge", code="PJF_CROSS_CHARGE_INDICATOR_ON_TRANSACTION_DOCUMENT_ENTRIES", tname="Manage Project Transaction Sources: Cross-Charge Indicator", batch="12", mode="clone",
  top="PJF_TXN_SOURCE.csv", key="UserTransactionSource", thing="transaction source",
  files="`PJF_TXN_SOURCE.csv` (UserTransactionSource, BatchSize, Description, PredefinedFlag ...), `PJF_TXN_DOC.csv` (documents), `PJF_TXN_DOC_ENTRY.csv` (document entries: DocEntryName, CcProcessFlag = cross-charge, SystemLinkageFunction ...) and the 3 translation CSVs",
  what="A transaction source with its documents and document entries tells Oracle how imported costs are processed. This task sets the **Cross-Charge** indicator of document entries (`CcProcessFlag`). This skill adds a **new** user transaction source by copying a predefined source with all its documents and entries (round trip) under a new name, with `PredefinedFlag = N` everywhere and `CcProcessFlag = Y` on every entry. The predefined sources themselves are never changed.",
  scope="The export lists every transaction source with its documents and entries (VERIFIED: 6 predefined Oracle Fusion sources on a clean environment).",
  showcols="UserTransactionSource PredefinedFlag BatchSize",
  src_rule="SOURCE = `Oracle Fusion Projects` (predefined; should exist in every environment, VERIFIED here). Its documents and document entries are copied; their names stay the same (they are unique only inside one source).",
  ex_src="`Oracle Fusion Projects`",
  sets=['"*:PredefinedFlag=N"', '"PJF_TXN_DOC_ENTRY.csv:CcProcessFlag=Y"', '"PJF_TXN_SOURCE.csv:Description=<DESC>"', '"PJF_TXN_SOURCE_TRANSLATION.csv:Description=<DESC>"'], drop=[],
  expect_build="`PJF_TXN_SOURCE.csv: 1 row(s)`, `PJF_TXN_DOC.csv: <d> row(s)`, `PJF_TXN_DOC_ENTRY.csv: <e> row(s)`, the matching translation counts and `PJF_TXN_SOURCE_TRANSLATION.csv: 1 row(s)` (11 documents and 13 entries for `Oracle Fusion Projects`, VERIFIED)",
  objs="`Business object: Project Transaction Document. Status: Completed successfully`, `A total of 1 rows were processed. 0 rows of them failed`, `Business object: Project Transaction Document Entry. Status: Completed successfully`, `Business object: Project Transaction Source. Status: Completed successfully`, `Total Objects Processed: 3`, `Total Objects Succeeded: 3`",
  checks=[("PJF_TXN_SOURCE.csv","UserTransactionSource","PredefinedFlag=N",""),("PJF_TXN_DOC_ENTRY.csv","PJF_TXN_SOURCE.UserTransactionSource","CcProcessFlag=Y PredefinedFlag=N","")],
  prereq="1. **A predefined transaction source** to copy (SOURCE).\nNothing else (VERIFIED). A transaction source that no import uses changes nobody's work.",
  own="FSCRT_AA_GF_TS1", pid="100004744522939", maxlen=30, tries=""))
# ---------------- rows tasks ----------------
T.append(dict(folder="manage-burden-cost-bases", code="PJF_MANAGE_BURDEN_COST_BASES", tname="Manage Burden Cost Bases", batch="12", mode="rows",
  top="PJF_COST_BASE.csv", key="CostBase", thing="burden cost base",
  files="`PJF_COST_BASE.csv` only (CostBase, CostBaseType, Description, StartDateActive, EndDateActive, ReportSortOrder)",
  what="A burden cost base groups burden cost codes for burden structures. This skill adds a **new** cost base, written in full (the export is empty on a clean environment).",
  scope="The export lists every cost base (0 rows on a clean environment, VERIFIED).",
  rows=['"PJF_COST_BASE.csv|CostBase=<NAME>|CostBaseType=<BASETYPE>|Description=<DESC>|StartDateActive=<START>|ReportSortOrder=900"'],
  extra_ph="BASETYPE = a cost base type code (lookup PJF_COST_BASE_TYPE, e.g. INDIRECT COST = Burden cost)\n", lookups=["PJF_COST_BASE_TYPE"],
  expect_build="`PJF_COST_BASE.csv: 1 row(s)`",
  objs="`Business object: Project Cost Base. Status: Completed successfully`, `A total of 1 rows were processed. 0 rows of them failed`, `Total Objects Processed: 1`, `Total Objects Succeeded: 1`",
  checks=[("PJF_COST_BASE.csv","CostBase","CostBaseType=<BASETYPE>","")],
  prereq="1. **A cost base type** (`CostBaseType`, lookup `PJF_COST_BASE_TYPE`), read live in Step 2. Note: the code `INDIRECT COST` contains a space (VERIFIED).\nNothing else (VERIFIED). This cost base is the first link of the burden chain (cost base, then burden structure, then burden schedule) that Manage Project Types: Burdening Options needs.",
  own="FSCRT_AA_GF_CB1", pid="100004744521283", maxlen=30, tries="", ex_extra="type INDIRECT COST"))
T.append(dict(folder="manage-work-types-billing-indicator", code="PJF_MANAGE_BILLING_INDICATOR_ON_WORK_TYPES", tname="Manage Work Types: Billing Indicator", batch="12", mode="rows",
  top="PJF_PROJECT_WORK_TYPE.csv", key="Name", thing="work type",
  files="`PJF_PROJECT_WORK_TYPE.csv` (Name, BillableCapitalizableFlag, UtilizableFlag, TpAmtTypeCode, StartDateActive ...), `PJF_PROJECT_WORK_TYPE_ST.csv` (set assignment) and `PJF_PROJECT_WORK_TYPE_TRANSLATION.csv`",
  what="A work type classifies work for billing, capitalization and utilization. This task sets its **Billable or Capitalizable** indicator (`BillableCapitalizableFlag`). This skill adds a **new** work type with the indicator Y, written in full (the export is empty on a clean environment).",
  scope="The export lists the work types made through this route; seeded work types are not exported (0 rows on a clean environment, VERIFIED).",
  rows=['"PJF_PROJECT_WORK_TYPE.csv|Name=<NAME>|Description=<DESC>|BillableCapitalizableFlag=Y|UtilizableFlag=N|TpAmtTypeCode=<TPTYPE>|StartDateActive=<START>"',
        '"PJF_PROJECT_WORK_TYPE_ST.csv|PJF_PROJECT_WORK_TYPE.Name=<NAME>|SetCode=COMMON"',
        '"PJF_PROJECT_WORK_TYPE_TRANSLATION.csv|PJF_PROJECT_WORK_TYPE.Name=<NAME>|Name=<NAME>|Description=<DESC>|Language=US|SourceLang=US"'],
  extra_ph="TPTYPE = a transfer price amount type code (lookup PJF_TP_AMT_TYPE_CODE: COST_TRANSFER or REVENUE_TRANSFER)\n", lookups=["PJF_TP_AMT_TYPE_CODE"],
  expect_build="`PJF_PROJECT_WORK_TYPE.csv: 1 row(s)`, `PJF_PROJECT_WORK_TYPE_ST.csv: 1 row(s)` and `PJF_PROJECT_WORK_TYPE_TRANSLATION.csv: 1 row(s)`",
  objs="`Business object: Project Work Type. Status: Completed successfully`, `A total of 1 rows were processed. 0 rows of them failed`, `Total Objects Processed: 1`, `Total Objects Succeeded: 1`",
  checks=[("PJF_PROJECT_WORK_TYPE.csv","Name","BillableCapitalizableFlag=Y TpAmtTypeCode=<TPTYPE>",""),("PJF_PROJECT_WORK_TYPE_ST.csv","PJF_PROJECT_WORK_TYPE.Name","SetCode=COMMON","")],
  prereq="1. **A transfer price amount type** (`TpAmtTypeCode`, lookup `PJF_TP_AMT_TYPE_CODE`), read live in Step 2. Without it: `JBO-27014: Attribute TpAmtTypeCode in WorkTypeEO__DefCustomizer__ is required` (VERIFIED).\n2. The reference set `COMMON` (exists everywhere).",
  own="FSCRT_AA_GF_WTB2", pid="100004744520983", maxlen=30,
  tries="| Earlier try (same day) | `FSCRT_AA_GF_WTB1` (ProcessId 100004744522845) without TpAmtTypeCode: JBO-27014, refused, nothing created |\n", ex_extra="TpAmtTypeCode COST_TRANSFER, set COMMON"))
T.append(dict(folder="manage-billing-cycles", code="PJB_MANAGE_BILLING_CYCLES", tname="Manage Billing Cycles", batch="12", mode="rows",
  top="PJF_PROJECT_BILLING_CYCLE.csv", key="BillingCycleName", thing="billing cycle",
  files="`PJF_PROJECT_BILLING_CYCLE.csv` (BillingCycleName, BillingCycleType, StartDateActive, BillingCycleDesc, BillingValue1-5 ...) and `PJF_PROJECT_BILLING_CYCLE_TRANSLATION.csv`",
  what="A billing cycle sets how often a contract is billed. This skill adds a **new** billing cycle, written in full (the export is empty on a clean environment). Use a cycle type that needs no extra values (e.g. `LAST_DAY_OF_MONTH`); types such as `DATE_OF_MONTH` or `BILLING_CYCLE_DAYS` also need BillingValue1 (GUESS).",
  scope="The export lists every billing cycle (0 rows on a clean environment, VERIFIED).",
  rows=['"PJF_PROJECT_BILLING_CYCLE.csv|BillingCycleName=<NAME>|BillingCycleType=<CYCLETYPE>|BillingCycleDesc=<DESC>|StartDateActive=<START>"',
        '"PJF_PROJECT_BILLING_CYCLE_TRANSLATION.csv|PJF_PROJECT_BILLING_CYCLE.BillingCycleName=<NAME>|BillingCycleName=<NAME>|BillingCycleDesc=<DESC>|Language=US|SourceLang=US"'],
  extra_ph="CYCLETYPE = a billing cycle type code (lookup PJF_BILLING_CYCLE_TYPE), e.g. LAST_DAY_OF_MONTH\n", lookups=["PJF_BILLING_CYCLE_TYPE"],
  expect_build="`PJF_PROJECT_BILLING_CYCLE.csv: 1 row(s)` and `PJF_PROJECT_BILLING_CYCLE_TRANSLATION.csv: 1 row(s)`",
  objs="`Business object: Project Billing Cycle. Status: Completed successfully`, `A total of 1 rows were processed. 0 rows of them failed`, `Total Objects Processed: 1`, `Total Objects Succeeded: 1`",
  checks=[("PJF_PROJECT_BILLING_CYCLE.csv","BillingCycleName","BillingCycleType=<CYCLETYPE>","")],
  prereq="1. **A billing cycle type** (`BillingCycleType`, lookup `PJF_BILLING_CYCLE_TYPE`), read live in Step 2. Without it: `JBO-27014: Attribute BillingCycleType in BillingCycleEO is required` (VERIFIED).\nNothing else (VERIFIED).",
  own="FSCRT_AA_GF_BC2", pid="100004744523411", maxlen=30,
  tries="| Earlier try (same day) | `FSCRT_AA_GF_BC1` (ProcessId 100004744523362) without BillingCycleType: JBO-27014, refused, nothing created |\n", ex_extra="type LAST_DAY_OF_MONTH"))

HEAD = '''---
skill_id: "gosaas.gap-fills.project-financial-management.{folder}"
name: "{tname} (GoSaaS gap fill)"
description: "Add ONE new {thing} through FSCR's setup-task CSV export and import ({how}), then prove it with a second export. New records only. Added by GoSaaS, not part of official FSCR."
origin: "GoSaaS gap fill, Project Financial Management sitting 6 (batch {batch}), 2026-12-03. Written and tested live on one test environment. NOT official FSCR."
task_code: "{code}"
task_name: "{tname}"
offering: "Project Financial Management"
dataloader_import_mode: "FSM"
owner_team: "GoSaaS"
version: "{ver}"
depends_on:
  - "core.auth.fusion-oauth-authentication"
  - "shared.setup-export.task-level-export"
  - "shared.setup-import.task-level-import"
side_effects:
  - "Read-only CSV exports (and REST GETs of lookups); one CSV import that adds one new {thing}. Plan as if it stays (this skill never deletes)."
---

# {tname} (GoSaaS gap fill)

> **Added by GoSaaS, not part of official FSCR.** FSCR has a CSV route for this task but no task skill. This skill runs FSCR's scripts in place and never edits an FSCR file.
> Labels: **VERIFIED** = seen in our live test (2026-12-03) · **GUESS** = judgment, not tested.

## What it is and when to use
{what}
{scope}
Use this skill to add a **new** {thing}. Do not use it to change, end-date or delete an existing one: a row with an existing key would update it.

## Placeholders
```text
FSCR     = the FSCR root folder (holds core/, shared/ and core/auth/fusionEnv.properties). Read only.
GAPS     = the gaps-filled folder that holds project-financial-management/scripts/ and common-features/scripts/rest_call.py (in this pack: <FSCR>/gaps-filled)
RUN      = a NEW empty work folder OUTSIDE FSCR and outside any git repo; no folder in its path named exactly "project" (FSCR treats a folder named "project" as its own project workspace; a name like "gwproject-x" is fine)
PY       = your Python 3.10+ command (python on Windows, python3 on Mac/Linux)
PREFIX   = your test prefix, e.g. FSCRT_<INITIALS>_GF_
NAME     = the new {thing} name: PREFIX + short name, upper case letters, digits and _ ; at most {maxlen} characters (GUESS; names of 15 to 17 characters VERIFIED)
DESC     = a short neutral description, e.g. "GoSaaS gap fill test {thing}"
START    = a start date in the export's format, e.g. 2026/01/01
{srcph}{extra_ph}```
Pick a NAME that does not exist yet (Step 1 says whether it is free). Do not reuse the names of the worked example.
Replace every `<...>` before you run a block (or set shell variables at the top of the same block).

## Shell, logs and counts (read first)
- Start every shell call with `export PYTHONUTF8=1` (Windows Git Bash also `MSYS_NO_PATHCONV=1`; write paths as `E:/...`). Shell variables do not survive between tool calls. Use bash (in zsh an unquoted variable holding two words stays one argument).
- **Never read the import log or the export metadata XML with cat, sed or grep**, and never list `import_result` with `ls`: the log holds the environment name and the submitting user name, and FSCR's output file names start with the environment name. Read the log only with `<PY> -I "<GAPS>/project-financial-management/scripts/read_import_log.py" "<RUN>/import_result"`.
- `import.out` (FSCR's console output) is not the import log: the one `grep -o` in Step 4 prints only the ProcessId and is allowed.
- `compare_exports.py` prints whole rows on its "added:" lines (they may hold an audit user name); Step 5 filters them out. Never paste them into reports.
- If an export makes no ZIP, run it again into a NEW folder (read only; up to 3 times, a few minutes apart).
- Counts grow: on a shared environment the before-export already lists records made by earlier runs of this skill. That is normal.
- A call "hangs" when it has not returned after 10 minutes (output goes to a file; exports and imports wait up to 500 seconds by design).
- Network drop during the import: if `import.out` has no ProcessId line, wait 10 minutes, run Step 5's export, and only if NAME is absent try once more with a NEW name. If the ProcessId line was printed, never import again; fetch the log with FSCR's `shared/setup-import/task-level-import/scripts/get_setup_task_csv_import_result.py --task-code {code} --process-id <n> --token-cache auto --no-open-browser --output "<RUN>/import_result/recovered_process_log.txt"`.
- Generic database error at the insert (JBO-26041 or similar) after "0 failed" at validation: rebuild with `--audit-from-metadata` (fills CreatedBy/LastUpdatedBy with the export's submitter, never printed). GUESS: not needed in our test (audit columns empty were accepted).

## Sign-in
- Run FSCR scripts from `<FSCR>` with `<PY> -B` (the blocks `cd "<FSCR>"` first and use paths relative to it); run `rest_call.py` with `<PY> -B` (never `-I`: it must import FSCR's REST client from its own folder). The GoSaaS helpers run with `<PY> -I`.
- On HTTP 401/403, or a call that hangs, stop it and sign in with FSCR `core/auth/fusion-oauth-authentication`: `cd "<FSCR>"; <PY> -B core/auth/fusion-oauth-authentication/scripts/fusion_login.py --token-cache auto --open-browser --callback-timeout 600 > "<RUN>/login.log" 2>&1` (a person signs in on the browser tab; do not print the log). A sign-in lasts about an hour.
- Never print tokens, the server address or user names.

## Prerequisites
{prereq}

## Step 1. Read-only export
```bash
export PYTHONUTF8=1
mkdir -p "<RUN>"
cd "<FSCR>"
<PY> -B shared/setup-export/task-level-export/scripts/export_setup_task_csv.py \\
  --task-code {code} --data \\
  --token-cache auto --wait-seconds 500 --poll-interval 15 --no-open-browser \\
  --output-dir "<RUN>/export_before" > "<RUN>/export_before.out" 2>&1; echo "rc=$?"
<PY> -I -c "import sys,zipfile,glob; z=glob.glob(sys.argv[1]+'/*.zip'); print('ZIP written' if z else 'NO ZIP: run again into a new folder'); z and zipfile.ZipFile(z[0]).extractall(sys.argv[1]+'/unz')" "<RUN>/export_before"
<PY> -I -c "import sys,glob,csv,os; [print(os.path.basename(f), len(list(csv.reader(open(f,encoding='utf-8-sig'))))-1, 'rows') for f in sorted(glob.glob(sys.argv[1]+'/*.csv'))]" "<RUN>/export_before/unz"
<PY> -I -c "import sys,csv; c=[r[sys.argv[2]] for r in csv.DictReader(open(sys.argv[1],encoding='utf-8-sig'))]; print('NAME is', 'TAKEN: pick another' if sys.argv[3] in c else 'free')" "<RUN>/export_before/unz/{top}" {key} "<NAME>"
```
Expect `ZIP written` and these CSV files (VERIFIED): {files}. If NAME is TAKEN, pick a new one (the Step 3 builder also refuses a duplicate).

{step2}

## Step 3. Build the package
```bash
export PYTHONUTF8=1
{build}
```
Expect {expect_build} and the ZIP path (VERIFIED). The package holds only the new rows, never the records already in the export; the metadata XML is copied unchanged and the audit columns are left empty (VERIFIED: Oracle accepts them empty). {build_note}

## Step 4. Import
Approval: the person must approve the environment, the task and NAME before this step (a brief that names them and says proceed is the approval).
```bash
export PYTHONUTF8=1
cd "<FSCR>"
<PY> -B shared/setup-import/task-level-import/scripts/import_setup_task_csv.py \\
  --task-code {code} --task-name "{tname}" \\
  --zip-file "<RUN>/payload/new.zip" \\
  --token-cache auto --wait-seconds 500 --poll-interval 15 --no-open-browser \\
  --output-dir "<RUN>/import_result" > "<RUN>/import.out" 2>&1; echo "rc=$?"
grep -o "Started setup task CSV import process: [0-9]*" "<RUN>/import.out"
<PY> -I "<GAPS>/project-financial-management/scripts/read_import_log.py" "<RUN>/import_result"
```
Keep the ProcessId. Success (VERIFIED): {objs}, `Total Objects Failed: 0`, `IMPORT: PASS`. The import took under a minute. A refused row shows `Completed with errors`, `1 rows of them failed` and the Oracle message{msgref}; a refused row creates nothing (VERIFIED), so fix the cause and try again with a NEW name.

## Step 5. Read back (second export compared with the first)
Run this step also when the import failed: it proves whether anything changed.
```bash
export PYTHONUTF8=1
cd "<FSCR>"
<PY> -B shared/setup-export/task-level-export/scripts/export_setup_task_csv.py \\
  --task-code {code} --data \\
  --token-cache auto --wait-seconds 500 --poll-interval 15 --no-open-browser \\
  --output-dir "<RUN>/export_after" > "<RUN>/export_after.out" 2>&1; echo "rc=$?"
<PY> -I -c "import sys,zipfile,glob; z=glob.glob(sys.argv[1]+'/*.zip'); print('ZIP written' if z else 'NO ZIP: run again into a new folder'); z and zipfile.ZipFile(z[0]).extractall(sys.argv[1]+'/unz')" "<RUN>/export_after"
<PY> -I {G}/compare_exports.py" "<RUN>/export_before/unz" "<RUN>/export_after/unz" --key {top}={key} | grep -v "^   added:"
{checks}
```
PASS = every file shows `removed 0, changed 0`, the files of the package show `added` = the package counts of Step 3, `RESULT: PASS`, and each `row_check.py` run shows `(ok)` on every column line and ends with `CHECK: PASS` (VERIFIED). This skill uses no REST resource for the read-back (none was tried); the second export is the proof.

## Rules and limits
1. New records only; never send an existing key and never import a full export.
2. Keep every file of the export in the package (the builder does); the metadata XML unchanged.
3. Test records stay (no delete). A new {thing} that nothing uses changes nobody's work.
4. Tested on one environment, release 11.13.26.10.0, on 2026-12-03 (VERIFIED).

## Worked example (VERIFIED, 2026-12-03). Do not reuse these names.
| Step | Result |
|---|---|
| Export before | the CSV files above; NAME free |
{ex_src_row}| New record | `{own}`{ex_extra} |
| Import | ProcessId {pid}: 1 row processed, 0 failed; IMPORT: PASS |
| Export after | only the new rows added, removed 0, changed 0: RESULT: PASS; CHECK: PASS |
{tries}'''

for t in T:
    clone = t["mode"] == "clone"
    t.setdefault("extra_ph", ""); t.setdefault("lookups", []); t.setdefault("ex_extra", "")
    srcph = "SOURCE   = the name of a working record of the export to copy (Step 2)\n" if clone else ""
    lkblock = "\n".join(lk(x) for x in t["lookups"])
    if clone:
        step2 = ("## Step 2. Choose SOURCE (read only)\n" + t["src_rule"] + "\n```bash\nexport PYTHONUTF8=1\n"
                 f"<PY> -I -c \"import sys,csv; cols=sys.argv[2].split(); [print(' | '.join(r.get(c,'') for c in cols)) for r in csv.DictReader(open(sys.argv[1],encoding='utf-8-sig'))]\" \"<RUN>/export_before/unz/{t['top']}\" \"{t['showcols']}\"\n"
                 + (lkblock + "\n" if lkblock else "") + (t["src_check"] + "\n" if t.get("src_check") else "") + "```\n"
                 + (f"The first command prints one line per record ({t['showcols'].replace(' ', ', ')}); pick SOURCE by the rule above. Each `rest_call.py` command saves a lookup to a JSON file and the command after it prints its codes (code = meaning, enabled flag); use an enabled code (VERIFIED: the codes of the worked example were listed)." if lkblock
                    else (f"The first command prints one line per record ({t['showcols'].replace(' ', ', ')}); the second prints, per expenditure type, whether it has a COMMON set row and which linkages (classes) it has (the child CSVs key on the column `PJF_PROJECT_EXPENDITURE_TYPE.ExpenditureTypeName`). Pick SOURCE by the rule above." if t.get("src_check") else f"The command prints one line per record ({t['showcols'].replace(' ', ', ')}); pick SOURCE by the rule above.")))
        args = [f'--export-dir "<RUN>/export_before/unz" --out "<RUN>/payload/new.zip"',
                f'--prefix "<PREFIX>" --top {t["top"]} --key {t["key"]} --source "<SOURCE>" --new "<NAME>" --max-len {t["maxlen"]}']
        args += [f'--set {s}' for s in t["sets"]] + [f'--keep-rows {k}' for k in t.get("keep", [])] + [f'--drop-child {d}' for d in t["drop"]]
        build = f'<PY> -I {G}/clone_record_package.py" \\\n  ' + " \\\n  ".join(args)
        build_note = (f"The builder copies SOURCE's top row and every child row that points to it, puts NAME in the key columns, applies the `--set` values"
                      + (", drops the listed child files' rows" if t["drop"] else "") + f", and refuses a NAME without PREFIX, longer than {t['maxlen']}, or already in the export.")
        ex_src_row = f"| SOURCE | {t['ex_src']} |\n"
        how = "round-trip copy of a working record"
    else:
        step2 = ("## Step 2. Read the lookup codes (read only)\n```bash\nexport PYTHONUTF8=1\n" + lkblock + "\n```\n"
                 "The `rest_call.py` command saves the lookup to a JSON file; the command after it prints its codes (code = meaning, enabled flag). Use an enabled code (VERIFIED: the code of the worked example was listed).")
        build = (f'<PY> -I {G}/build_csv_package.py" \\\n  --export-dir "<RUN>/export_before/unz" --out "<RUN>/payload/new.zip" \\\n  --prefix "<PREFIX>" --key {t["top"]}={t["key"]} \\\n  '
                 + " \\\n  ".join(f"--row {r}" for r in t["rows"]))
        build_note = "The builder writes the export's headers with only the given columns filled, keeps every other file with its header only, and refuses a key that does not start with PREFIX or that is already in the export."
        ex_src_row = ""
        how = "rows written in full, with lookup codes read live by REST"
    chk = []
    for f, kc, cols, _ in t["checks"]:
        chk.append((f'<PY> -I {G}/row_check.py" "<RUN>/export_after/unz/{f}" {kc} "<NAME>" ' + " ".join(f'"{c}"' for c in cols.split())).rstrip())
    checks = "\n".join(chk)
    ex_extra = (", " + t["ex_extra"]) if t["ex_extra"] else ""
    d = MOD / t["folder"]; d.mkdir(exist_ok=True)
    ver = "1.0.2" if t["folder"] == "manage-project-types-capitalization-options" else VER
    (d / "SKILL.md").write_text(HEAD.format(ver=ver, G=G, srcph=srcph, step2=step2, build=build, build_note=build_note, checks=checks,
        ex_src_row=ex_src_row, how=how, msgref=(" (the known causes are listed under Prerequisites)" if ("JBO-" in t["prereq"] or "PJF_SETUP" in t["prereq"]) else ""), **{k: v for k, v in t.items() if k not in ("ex_extra", "checks")}, ex_extra=ex_extra), encoding="utf-8")
    print("wrote", t["folder"])
