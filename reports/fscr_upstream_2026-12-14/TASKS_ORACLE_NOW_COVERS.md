# Gaps that Oracle now also covers (137)

From the official FSCR repo (latest 7 Dec 2026) vs our gap list. "We filled it" = tested or written by us.

| Group | Tasks |
|---|---:|
| tested | 112 |
| written | 6 |
| failed | 6 |
| screen-only | 3 |
| open | 10 |

| # | Module | Task code | Task name | We filled it | Our status | By | Date | Oracle route |
|---:|---|---|---|---|---|---|---|---|
| 1 | General Ledger | `FUN_MANAGE_INTERCOMPANY_SYSTEM_OPTIONS` | Manage Intercompany System Options | no | open |  |  | FSM |
| 2 | General Ledger | `ORA_XCC_ENABLE_BUDGETARY_CONTROL` | Manage Budgetary Control | no | open |  |  | FSM |
| 3 | General Ledger | `ORA_XCC_MANAGE_CONTROL_BUDGETS` | Manage Control Budgets | no | open |  |  | FSM |
| 4 | Project Financial Management | `ORA_PJC_MANAGE_MESSAGES` | Manage Project Costing Messages | no | open |  |  | - |
| 5 | Project Financial Management | `PJF_MANAGE_LABOR_COSTING_OVERRIDES` | Manage Labor Costing Overrides | no | open |  |  | FSM |
| 6 | Project Financial Management | `PJF_MANAGE_LABOR_ORGANIZATION_COSTING_RULES` | Manage Organization Costing Rules | no | open |  |  | FSM |
| 7 | Project Financial Management | `PJF_MANAGE_PROJECT_UNIT_SET_ASSIGNMENTS` | Manage Project Unit Set Assignments | no | open |  |  | FSM |
| 8 | Project Financial Management | `PJF_MANAGE_RESOURCE_CLASS_ATTRIBUTES` | Manage Resource Classes | no | open |  |  | FSM |
| 9 | Project Financial Management | `PJF_SUBMIT_PROCESS_TO_BUILD_NEW_ORGANIZATION_BURDEN_MULTIPLIERS` | Submit Process to Build New Organization Burden Multipliers | no | open |  |  | ESS |
| 10 | Project Financial Management | `PJF_SUBMIT_PROCESS_TO_REFRESH_RESOURCE_ELEMENTS` | Submit Process to Refresh Resource Breakdown Structure Element Names | no | open |  |  | ESS |
| 11 | Expenses | `EXM_MANAGE_CORPORATE_CARD_PROGRAMS` | Manage Corporate Card Programs | no | failed | AB | 2026-11-30 | FSM |
| 12 | Payables | `IBY_MANAGE_PAYMENT_SYSTEMS` | Manage Payment Systems | no | failed | AK | 2026-11-25 | FSM |
| 13 | Project Financial Management | `PJC_PROJECT_STANDARD_COST_COLLECTION_DESCRIPTIVE_FLEXFIELD` | Manage Project Standard Cost Collection Flexfield | no | failed | AB | 2026-12-05 | FSM |
| 14 | Receivables | `AR_MANAGE_APPROVAL_LIMITS` | Manage Approval Limits | no | failed | AB (Claude) | 2026-12-07 | FSM |
| 15 | Receivables | `IBY_MANAGE_FUNDS_CAPTURE_PROCESS_PROFILES` | Manage Funds Capture Process Profiles | no | failed | AB (Claude) | 2026-12-07 | FSM |
| 16 | Receivables | `IEX_MANAGE_COLLECTORS` | Manage Collectors | no | failed | AM (Claude) | 2026-12-03 | FSM |
| 17 | Expenses | `EXM_MANAGE_CORPORATE_CARD_ISSUERS` | Manage Corporate Card Issuers | no | screen-only | AB | 2026-11-30 | FSM |
| 18 | Inventory Management | `ORA_MANAGE_REGISTRATION_TO_RECEIVE_RECALL_ALERTS` | Manage Registration to Receive Recall Alerts | no | screen-only |  |  | REST |
| 19 | Supply Planning | `ORA_MSC_CONFIGURE_REMAINING_SHELF_LIFE_RULE` | Configure Remaining Shelf Life Rule | no | screen-only |  |  | REST |
| 20 | General Ledger | `FUN_MANAGE_INTERCOMPANY_CUSTOMER_SUPPLIER_ASSOCIATION` | Manage Intercompany Customer Supplier Association | yes | written | SS | 2026-12-01 | FSM |
| 21 | Payables | `AP_MANAGE_INTEREST_RATES` | Manage Interest Rates | yes | written | AK | 2026-11-26 | FSM |
| 22 | Payables | `ORA_MANAGE_INTELLIGENT_DOCUMENT_RECOGNITION_OPTIONS` | Manage Intelligent Document Recognition Options | yes | written | AK | 2026-12-07 | FSM |
| 23 | Receivables | `AR_MANAGE_CUSTOMER_PAYING_RELATIONSHIP_ASSIGNMENTS` | Manage Customer Paying Relationship Assignments | yes | written | AB (Claude) | 2026-12-07 | FSM |
| 24 | Receivables | `IEX_MANAGE_COLLECTIONS_PREFERENCES` | Manage Collections Preferences | yes | written | AB (Claude) | 2026-12-07 | FSM |
| 25 | Receivables | `ORA_IEX_MANAGE_COLLECTIONS_METHODS` | Manage Collections Methods | yes | written | AB (Claude) | 2026-12-07 | FSM |
| 26 | Cash Management | `CE_MANAGE_BANKS` | Manage Banks | yes | tested | AB | 2026-11-30 | FSM |
| 27 | Cash Management | `CE_MANAGE_BANK_BRANCHES` | Manage Bank Branches | yes | tested | AB | 2026-11-30 | FSM |
| 28 | Common Features | `FND_MANAGE_DOCUMENT_SEQUENCE_CATEGORIES` | Manage Document Sequence Categories | yes | tested | AB | 2026-11-20 | FSM |
| 29 | Common Features | `GL_MANAGE_CONVERSION_RATE_TYPES` | Manage Conversion Rate Types | yes | tested | AB | 2026-11-20 | FSM |
| 30 | Common Features | `GL_MANAGE_DATA_ACCESS_SETS` | Manage Data Access Sets | yes | tested | AB | 2026-11-25 | FSM |
| 31 | Common Features | `ORA_FUN_MANAGE_DATA_ACCESS_FOR_USERS` | Manage Data Access for Users | yes | tested | AB | 2026-11-25 | FSM |
| 32 | Cost Management | `ORA_CST_MANAGE_COST_ORG_DATA_ACCESS` | Manage Cost Organization Data Access for Users | yes | tested | AB | 2026-12-03 | REST |
| 33 | Expenses | `EXM_MANAGE_AUDIT_LOOKUP_TYPES` | Manage Expense Report Auditing Lookup Types | yes | tested | AB | 2026-11-30 | FSM |
| 34 | Expenses | `EXM_MANAGE_CORPORATE_CARD_EXPENSE_TYPES` | Manage Corporate Card Expense Types | yes | tested | AB | 2026-11-30 | FSM |
| 35 | Expenses | `EXM_MANAGE_CORPORATE_CARD_EXPENSE_TYPES_MAPPING` | Manage Corporate Card Expense Types Mapping | yes | tested | AB | 2026-11-30 | FSM |
| 36 | Expenses | `EXM_MANAGE_DETAIL_TRANSACTION_CODES` | Manage Corporate Card Issuer Product Codes | yes | tested | AB | 2026-11-30 | FSM |
| 37 | Expenses | `EXM_MANAGE_MERCHANT_CATEGORY_CODES` | Manage Merchant Category Codes | yes | tested | AB | 2026-11-30 | FSM |
| 38 | Expenses | `EXM_MANAGE_MIS_INDUSTRY_CODES` | Manage MIS Industry Codes | yes | tested | AB | 2026-11-30 | FSM |
| 39 | Expenses | `EXM_MANAGE_STANDARD_INDUSTRIAL_CLASSIFICATION_CODES` | Manage Standard Industrial Classification Codes | yes | tested | AB | 2026-11-30 | FSM |
| 40 | Expenses | `ORA_EXM_MANAGE_POLICIES_BY_EXPENSE_CATEGORY` | Manage Policies by Expense Category | yes | tested | AB | 2026-11-30 | FSM |
| 41 | Fixed Assets | `FA_MANAGE_BONUS_RULE` | Manage Bonus Rules | yes | tested | AB | 2026-12-02 | FSM |
| 42 | Fixed Assets | `FA_MANAGE_CEILING` | Manage Ceilings | yes | tested | AB | 2026-12-02 | FSM |
| 43 | Fixed Assets | `FA_MANAGE_DEPRECIATION_METHOD` | Manage Depreciation Methods | yes | tested | AB | 2026-12-02 | FSM |
| 44 | Fixed Assets | `ORA_FA_MANAGE_ASSET_PRICE_INDEXES` | Manage Asset Price Indexes | yes | tested | AB | 2026-12-02 | FSM |
| 45 | General Ledger | `FUN_MANAGE_INTERCOMPANY_ORGANIZATIONS` | Manage Intercompany Organizations | yes | tested | SS | 2026-12-01 | FSM |
| 46 | General Ledger | `FUN_MANAGE_INTERCOMPANY_RECEIVABLES_ASSIGNMENT` | Manage Intercompany Receivables Assignment | yes | tested | SS | 2026-12-01 | FSM |
| 47 | General Ledger | `FUN_MANAGE_INTERCOMPANY_TRANSACTION_TYPES` | Manage Intercompany Transaction Types | yes | tested | SS | 2026-11-26 | FSM |
| 48 | General Ledger | `GL_MANAGE_JOURNAL_CATEGORIES` | Manage Journal Categories | yes | tested | GoSaaS (Runs 24, 26a-c) | 2026-11-15 | FSM |
| 49 | Inventory Management | `ORA_ACCOUNT_ALIASES` | Account Aliases | yes | tested | HF (Claude, Opus) | 2026-12-01 | FSM |
| 50 | Inventory Management | `ORA_EDR_ELECTRONIC_SIGN_PREF` | Configure Electronic Signature Preferences | yes | tested | AB | 2026-12-07 | REST |
| 51 | Inventory Management | `ORA_INVENTORY_ATTRIBUTE_CONFIGURATION` | Inventory Attribute Configurations | yes | tested | AB | 2026-12-07 | REST |
| 52 | Inventory Management | `ORA_INV_DEFAULT_CLASSIFICATION_GROUP` | Default Classification Group | yes | tested | HF (Claude, Opus) | 2026-12-04 | REST |
| 53 | Inventory Management | `ORA_INV_POLICY_PROFILE_ASSIGNMENTS` | Policy Profile Assignments | yes | tested | HF (Claude, Opus) | 2026-12-01 | REST |
| 54 | Inventory Management | `ORA_WSH_MANAGE_SHIPPING_LEGAL_ENTITY_DOCUMENT_SEQUENCES` | Manage Shipping Legal Entity Document Sequences | yes | tested | HF (Claude, Opus) | 2026-12-01 | FSM |
| 55 | Inventory Management | `WSH_MANAGE_SHIPPING_DOCUMENT_SEQUENCE` | Manage Shipping Document Sequences | yes | tested | HF (Claude, Opus) | 2026-12-01 | FSM |
| 56 | Inventory Management | `WSH_MANAGE_SHIPPING_ZONES` | Manage Shipping Zones | yes | tested | HF (Claude, Opus) | 2026-12-01 | FSM |
| 57 | Manufacturing | `ORA_WIE_SMART_OPERATIONS_CONFIGURATIONS` | Smart Operations Configurations | yes | tested | AB | 2026-12-03 | FSM |
| 58 | Payables | `AP_MANAGE_AGING_PERIODS` | Manage Aging Periods | yes | tested | AK | 2026-11-25 | FSM |
| 59 | Payables | `AP_MANAGE_DISTRIBUTION_SETS` | Manage Distribution Sets | yes | tested | AK | 2026-11-26 | FSM |
| 60 | Payables | `AP_MANAGE_INVOICE_HOLDS_AND_RELEASES` | Manage Invoice Holds and Releases | yes | tested | AK | 2026-11-25 | FSM |
| 61 | Payables | `AP_MANAGE_INVOICE_TOLERANCES` | Manage Invoice Tolerances | yes | tested | AK | 2026-11-25 | FSM |
| 62 | Payables | `AP_MANAGE_PAYABLES_DESCRIPTIVE_FLEXFIELDS` | Manage Payables Descriptive Flexfields | yes | tested | AK | 2026-11-26 | FSM |
| 63 | Payables | `AP_MANAGE_PAYABLES_LOOKUPS` | Manage Payables Lookups | yes | tested | AK | 2026-11-25 | - |
| 64 | Payables | `AP_MANAGE_PAYABLES_PROFILE_OPTIONS` | Manage Payables Profile Options | yes | tested | AK | 2026-11-26 | - |
| 65 | Payables | `AP_MANAGE_REPORTING_ENTITIES` | Manage Reporting Entities | yes | tested | AK | 2026-12-07 | FSM |
| 66 | Payables | `IBY_MANAGE_CODE_MAP_GROUPS` | Manage Code Map Groups | yes | tested | AK | 2026-11-26 | FSM |
| 67 | Payables | `IBY_MANAGE_DISBURSEMENT_SYSTEM_OPTIONS` | Manage Disbursement System Options | yes | tested | AK | 2026-12-07 | FSM |
| 68 | Payables | `IBY_MANAGE_FORMATS` | Manage Formats | yes | tested | AK | 2026-11-26 | FSM |
| 69 | Payables | `IBY_MANAGE_PAYMENT_CODES` | Manage Payment Codes | yes | tested | AK | 2026-11-25 | FSM |
| 70 | Payables | `IBY_MANAGE_PAYMENT_METHODS` | Manage Payment Methods | yes | tested | AK | 2026-11-25 | FSM |
| 71 | Payables | `IBY_MANAGE_PAYMENT_METHOD_DEFAULTING_RULES` | Manage Payment Method Defaulting Rules | yes | tested | AK | 2026-12-07 | FSM |
| 72 | Payables | `IBY_MANAGE_PAYMENT_PROCESS_PROFILES` | Manage Payment Process Profiles | yes | tested | AK | 2026-12-07 | FSM |
| 73 | Payables | `IBY_MANAGE_TRANSMISSION_CONFIGURATIONS` | Manage Transmission Configurations | yes | tested | AK | 2026-11-26 | FSM |
| 74 | Payables | `ORA_AP_MANAGE_PAYMENT_PROCESS_REQUEST_TEMPLATE` | Create Payment Process Request Templates | yes | tested | AK | 2026-12-07 | FSM |
| 75 | Procurement | `ORA_PO_MANAGE_SPECIAL_HANDLING_TYPES` | Manage Special Handling Types | yes | tested | AB | 2026-11-25 | REST |
| 76 | Procurement | `PO_CONFIGURE_PROCUREMENT_BUSINESS_FUNCTION` | Configure Procurement Business Function | yes | tested | AB | 2026-11-27 | REST |
| 77 | Procurement | `PO_MANAGE_PURCHASING_PROFILE_OPTIONS` | Manage Purchasing Profile Options | yes | tested | AB | 2026-11-25 | FSM |
| 78 | Project Financial Management | `ORA_PJC_MANAGE_VALUE_SETS` | Manage Project Costing Value Sets | yes | tested | AA | 2026-12-03 | FSM |
| 79 | Project Financial Management | `ORA_PJC_ZERO_QTY_NONBILL_SETUP_TASK` | Allow Cost Transactions with Zero Quantity as Nonbillable | yes | tested | AB | 2026-12-05 | FSM |
| 80 | Project Financial Management | `PJC_ALLOW_UPDATE_OF_ACCTS_PROJECT_DISTRIBUTIONS_PROFILE_OPT` | Allow Account Updates on Project-Related Distributions | yes | tested | AB | 2026-12-05 | FSM |
| 81 | Project Financial Management | `PJC_DEF_EXPENDITURE_ITEM_DATE_FOR_SUPPLIER_CST_PROFILE_OPT` | Specify Default Expenditure Item Date for Supplier Cost Transactions | yes | tested | AB | 2026-12-05 | FSM |
| 82 | Project Financial Management | `PJC_DERIVE_BILLABLE_STATUS_OF_EXPENDITURE_ITEMS_FROM_WORK_TYPE` | Derive Billable Status of Expenditure Items from Work Type | yes | tested | AB | 2026-12-05 | FSM |
| 83 | Project Financial Management | `PJC_DERIVE_WORK_TYPE_FOR_PROJECT_EXPENDITURE_ITEMS` | Derive Work Type for Project Expenditure Items | yes | tested | AB | 2026-12-05 | FSM |
| 84 | Project Financial Management | `PJC_MANAGE_PROJECT_COSTING_DESCRIPTIVE_FLEXFIELDS` | Manage Project Costing Descriptive Flexfields | yes | tested | AA | 2026-12-10 | FSM |
| 85 | Project Financial Management | `PJC_PROJECT_ALLOCATION_METHOD_BASIS_AMOUNT_ZERO_PROFILE_OPT` | Specify Allocation Method for Zero-Basis Amounts | yes | tested | AB | 2026-12-05 | FSM |
| 86 | Project Financial Management | `PJF_MANAGE_BURDEN_COST_BASES` | Manage Burden Cost Bases | yes | tested | AA | 2026-12-03 | FSM |
| 87 | Project Financial Management | `PJF_MANAGE_BURDEN_COST_BASE_TYPES` | Manage Burden Cost Base Types | yes | tested | AB | 2026-12-01 | FSM |
| 88 | Project Financial Management | `PJF_MANAGE_BURDEN_COST_CODES` | Manage Burden Cost Codes | yes | tested | AB | 2026-12-01 | FSM |
| 89 | Project Financial Management | `PJF_MANAGE_BURDEN_SCHEDULES` | Manage Burden Schedules | yes | tested | AA | 2026-12-07 | FSM |
| 90 | Project Financial Management | `PJF_MANAGE_BURDEN_STRUCTURES` | Manage Burden Structures | yes | tested | AA | 2026-12-04 | FSM |
| 91 | Project Financial Management | `PJF_MANAGE_CLASS_CATEGORIES` | Manage Project Class Categories | yes | tested | AB | 2026-12-01 | FSM |
| 92 | Project Financial Management | `PJF_MANAGE_EXPENDITURE_CATEGORIES` | Manage Expenditure Categories | yes | tested | AB | 2026-12-01 | FSM |
| 93 | Project Financial Management | `PJF_MANAGE_EXPENDITURE_TYPES` | Manage Expenditure Types | yes | tested | AA | 2026-12-01 | FSM |
| 94 | Project Financial Management | `PJF_MANAGE_LABOR_COSTING_MULTIPLIERS` | Manage Labor Costing Multipliers | yes | tested | AA | 2026-12-03 | FSM |
| 95 | Project Financial Management | `PJF_MANAGE_LABOR_COSTING_RULES` | Manage Labor Costing Rules | yes | tested | AA | 2026-12-07 | FSM |
| 96 | Project Financial Management | `PJF_MANAGE_NONLABOR_RESOURCES` | Manage Nonlabor Resources | yes | tested | AA | 2026-12-04 | FSM |
| 97 | Project Financial Management | `PJF_MANAGE_PREDEFINED_SOURCES_AND_DOCUMENTS` | Manage Project Transaction Sources | yes | tested | AA | 2026-12-07 | FSM |
| 98 | Project Financial Management | `PJF_MANAGE_PROJECT_PRIORITY_VALUES` | Manage Project Priority Values | yes | tested | AB | 2026-12-01 | FSM |
| 99 | Project Financial Management | `PJF_MANAGE_REPORTING_RESOURCE_BREAKDOWN_STRUCTURES` | Manage Reporting Resource Breakdown Structures | yes | tested | AA | 2026-12-08 | FSM |
| 100 | Project Financial Management | `PJF_MANAGE_SERVICE_TYPES` | Manage Service Types | yes | tested | AB | 2026-12-01 | FSM |
| 101 | Project Financial Management | `PJF_MANAGE_SOURCE_PRODUCTS` | Manage Source Applications | yes | tested | AA | 2026-12-07 | FSM |
| 102 | Project Financial Management | `PJF_MANAGE_TRANSFER_PRICE_RULES` | Manage Transfer Price Rules | yes | tested | AA | 2026-12-04 | FSM |
| 103 | Project Financial Management | `PJF_MANAGE_TRANSFER_PRICE_SCHEDULES` | Manage Transfer Price Schedules | yes | tested | AA | 2026-12-03 | FSM |
| 104 | Project Financial Management | `PJF_NUMBER_DAYS_AFTER_TERMINATION_DISP_EMP_PJTS_PROFILE_OPT` | Specify Number of Days to Display People with Terminated Assignments | yes | tested | AB | 2026-12-05 | FSM |
| 105 | Project Financial Management | `PJF_TASK_MANAGERS_MUST_BE_PROJECT_MEMBERS_PROFILE_OPTION` | Require Task Managers to be Project Team Members | yes | tested | AB | 2026-12-05 | FSM |
| 106 | Purchasing | `ORA_PO_MANAGE_ASSIGNMENT_RULE_SETS_LOOKUP` | Manage Buyer Assignment Rule Sets Lookup | yes | tested | MZ | 2026-11-26 | FSM |
| 107 | Purchasing | `ORA_PO_MANAGE_BUYER_ASSIGNMENT_RULES` | Manage Buyer Assignment Rules | yes | tested | MZ | 2026-11-26 | REST |
| 108 | Purchasing | `PO_MANAGE_APPROVED_SUPPLIER_LIST_STATUSES` | Manage Approved Supplier List Statuses | yes | tested | MZ | 2026-11-26 | REST |
| 109 | Purchasing | `PO_MANAGE_CHANGE_ORDER_TEMPLATES` | Manage Change Order Templates | yes | tested | MZ | 2026-11-26 | REST |
| 110 | Purchasing | `PO_MANAGE_HAZARD_CLASSES` | Manage Hazard Classes | yes | tested | MZ | 2026-11-26 | REST |
| 111 | Purchasing | `PO_MANAGE_PURCHASING_DESCRIPTIVE_FLEXFIELDS` | Manage Purchasing Descriptive Flexfields | yes | tested | MZ | 2026-11-26 | FSM |
| 112 | Purchasing | `PO_MANAGE_PURCHASING_VALUE_SETS` | Manage Purchasing Value Sets | yes | tested | MZ | 2026-11-26 | FSM |
| 113 | Purchasing | `PO_MANAGE_UN_NUMBERS` | Manage UN Numbers | yes | tested | MZ | 2026-11-26 | REST |
| 114 | Receivables | `AR_MANAGE_APPLICATION_RULE_SETS` | Manage Application Rule Sets | yes | tested | AM (Claude) | 2026-11-30 | FSM |
| 115 | Receivables | `AR_MANAGE_AUTOCASH_RULE_SETS` | Manage AutoCash Rule Sets | yes | tested | AM (Claude) | 2026-11-30 | FSM |
| 116 | Receivables | `AR_MANAGE_AUTOMATCH_RULE_SETS` | Manage AutoMatch Rule Sets | yes | tested | AM (Claude) | 2026-11-30 | FSM |
| 117 | Receivables | `AR_MANAGE_INTEREST_TIERS` | Manage Interest Tiers | yes | tested | AM (Claude) | 2026-11-30 | FSM |
| 118 | Receivables | `AR_MANAGE_LATE_CHARGE_SCHEDULES` | Manage Late Charge Schedules | yes | tested | AM (Claude) | 2026-12-03 | FSM |
| 119 | Receivables | `AR_MANAGE_LOCKBOX` | Manage Lockbox | yes | tested | AB (Claude) | 2026-12-07 | FSM |
| 120 | Receivables | `AR_MANAGE_RECEIPT_APPLICATION_EXCEPTION_RULES` | Manage Receipt Application Exception Rules | yes | tested | AM (Claude) | 2026-11-30 | FSM |
| 121 | Receivables | `AR_MANAGE_RECEIVABLES_ACTIVITIES` | Manage Receivables Activities | yes | tested | AB (Claude) | 2026-12-07 | FSM |
| 122 | Receivables | `AR_MANAGE_RECEIVABLES_CUSTOMER_PROFILE_CLASSES` | Manage Receivables Customer Profile Classes | yes | tested | AM (Claude) | 2026-11-30 | FSM |
| 123 | Receivables | `AR_MANAGE_STANDARD_MEMO_LINES` | Manage Standard Memo Lines | yes | tested | AM (Claude) | 2026-11-30 | FSM |
| 124 | Receivables | `AR_MANAGE_TRANSMISSION_FORMATS_FOR_LOCKBOX` | Manage Transmission Formats for Lockbox | yes | tested | AM (Claude) | 2026-11-30 | FSM |
| 125 | Receivables | `IBY_MANAGE_ACCEPTED_CREDIT_CARD_BRANDS` | Manage Accepted Credit Card Brands | yes | tested | AM (Claude) | 2026-11-30 | FSM |
| 126 | Receivables | `IBY_MANAGE_FUNDS_CAPTURE_PAYMENT_METHODS` | Manage Funds Capture Payment Methods | yes | tested | AM (Claude) | 2026-11-30 | FSM |
| 127 | Receivables | `IBY_MANAGE_INTERNAL_PAYEES` | Manage Internal Payees | yes | tested | AB (Claude) | 2026-12-07 | FSM |
| 128 | Receivables | `IEX_MANAGE_AGING_METHODS` | Manage Aging Methods | yes | tested | AM (Claude) | 2026-11-30 | FSM |
| 129 | Receivables | `IEX_MANAGE_DUNNING_CONFIGURATIONS` | Manage Dunning Configurations | yes | tested | AM (Claude) | 2026-11-30 | FSM |
| 130 | Receivables | `ORA_AR_MANAGE_RECEIVABLES_DOCUMENT_SEQUENCES` | Manage Receivables Document Sequences | yes | tested | AB (Claude) | 2026-12-07 | FSM |
| 131 | Receivables | `ORA_AR_MANAGE_RECEIVABLES_REVERSAL_REASON_TO_CATEGORY_MAPPING` | Manage Receivables Reversal Reason to Category Mappings | yes | tested | AB (Claude) | 2026-12-07 | FSM |
| 132 | Receivables | `ORA_IEX_MANAGE_COLLECTIONS_SCORING` | Manage Collections Scoring | yes | tested | AM (Claude) | 2026-12-03 | FSM |
| 133 | Receivables | `ORA_IEX_MANAGE_COLLECTIONS_SCORING_AND_STRATEGIES_ASSIGNMENTS` | Manage Collections Scoring and Strategy Assignments | yes | tested | AB (Claude) | 2026-12-07 | FSM |
| 134 | Receivables | `ORA_IEX_MANAGE_COLLECTIONS_SCORING_DATA_POINTS` | Manage Collections Scoring Data Points | yes | tested | AM (Claude) | 2026-11-30 | FSM |
| 135 | Receivables | `ORA_IEX_MANAGE_COLLECTIONS_STRATEGIES` | Manage Collections Strategies | yes | tested | AM (Claude) | 2026-11-30 | FSM |
| 136 | Receivables | `ORA_IEX_MANAGE_COLLECTIONS_STRATEGY_TASKS` | Manage Collections Strategy Tasks | yes | tested | AM (Claude) | 2026-11-30 | FSM |
| 137 | Revenue Management | `ORA_VRM_MANAGE_REVENUE_PRICE_EFFECTIVE_PERIODS` | Manage Standalone Selling Price Effective Periods | yes | tested | AB | 2026-12-03 | FSM |

Skill paths (ours and Oracle's) are in `TASKS_ORACLE_NOW_COVERS.csv`.
