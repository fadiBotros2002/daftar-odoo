# فهرس التنقل — Specs Navigation

**لوحة المالك:** [`../PROJECT_CONTROL.md`](../PROJECT_CONTROL.md)  
**كتالوج الميزات:** [FEATURE_INDEX.md](FEATURE_INDEX.md)  
**التقدم:** [FEATURE_PROGRESS.md](FEATURE_PROGRESS.md)

---

## بنية المجلدات

```text
specs/
├── README.md                 ← فهرس عام
├── NAVIGATION.md             ← هذا الملف
├── FEATURE_INDEX.md          ← F00–F12 → مواصفات
├── FEATURE_PROGRESS.md       ← سجل تقدم الميزات
├── 01-overview/              ← نظرة عامة ومعمارية وسير عمل
├── 02-decisions/             ← قرارات، معيقات، مشاكل، سجل تغيير
├── 03-accounting/            ← أساس المحاسبة والضريبة والتحليل
├── 04-domains/               ← مجالات الأعمال (سلف، أصول، مخزون…)
├── 05-infrastructure/        ← بيئات ونسخ احتياطي
├── 06-delivery/              ← خطة تنفيذ، اختبار، تدقيق، إغلاق تصميم
└── modules/                  ← مواصفات موديولات daftar_*
```

---

## 1. لصاحب المشروع

| الملف | الدور |
|-------|------|
| [`../PROJECT_CONTROL.md`](../PROJECT_CONTROL.md) | لوحة عربية + أرقام الميزات |
| [FEATURE_INDEX.md](FEATURE_INDEX.md) | خريطة تقنية للميزة |
| [FEATURE_PROGRESS.md](FEATURE_PROGRESS.md) | ماذا أُنجز لكل ميزة |
| [CHATGPT_PROJECT_BRIEF.md](CHATGPT_PROJECT_BRIEF.md) | سبيك مختصر لنسخه إلى ChatGPT / AI خارجي |
| [06-delivery/DESIGN_CLOSURE_REPORT.md](06-delivery/DESIGN_CLOSURE_REPORT.md) | إغلاق التصميم |

---

## 2. التنفيذ والاختبار

| الملف | المجلد |
|-------|--------|
| [IMPLEMENTATION_BLUEPRINT.md](06-delivery/IMPLEMENTATION_BLUEPRINT.md) | `06-delivery/` |
| [END_TO_END_TEST_PLAN.md](06-delivery/END_TO_END_TEST_PLAN.md) | `06-delivery/` |
| [FINAL_SPEC_AUDIT.md](06-delivery/FINAL_SPEC_AUDIT.md) | `06-delivery/` |
| [ACCOUNTING_ROADMAP.md](03-accounting/ACCOUNTING_ROADMAP.md) | `03-accounting/` |
| [ACCOUNTING_UI_AND_STORIES_PLAN.md](03-accounting/ACCOUNTING_UI_AND_STORIES_PLAN.md) | خطة واجهات + قصص محاسب (برمجة أولاً) |
| [MVP_V1_SCOPE.md](03-accounting/MVP_V1_SCOPE.md) | نطاق الإصدار الأول للموظفين (2026-12-02) |
| [ux-redesign/README.md](03-accounting/ux-redesign/README.md) | تصميم UX Phase 1 (F04) — تدقيق + IA + Design System — بانتظار المالك |
| [DECISION_AND_BLOCKER_REGISTER.md](02-decisions/DECISION_AND_BLOCKER_REGISTER.md) | `02-decisions/` |

---

## 3. نظرة عامة ومعمارية — `01-overview/`

- [PROJECT_OVERVIEW.md](01-overview/PROJECT_OVERVIEW.md)
- [ARCHITECTURE.md](01-overview/ARCHITECTURE.md)
- [MODULE_REGISTRY.md](01-overview/MODULE_REGISTRY.md)
- [DATA_MODELS.md](01-overview/DATA_MODELS.md)
- [BUSINESS_WORKFLOWS.md](01-overview/BUSINESS_WORKFLOWS.md)

---

## 3b. موديولات مخصّصة — `modules/` + الكود

- [daftar_accounting_ui.md](modules/daftar_accounting_ui.md) — F04-UI-1 واجهة مسودة فاتورة
- [F04_UI1_INSTALL.md](05-infrastructure/F04_UI1_INSTALL.md) — دليل تثبيت على `odoo_20` (2026-11-29)
- [`daftar_accounting_ui/F04_UI2_REVIEW.md`](../../daftar_accounting_ui/F04_UI2_REVIEW.md) — مراجعة كود تبسيط UX
- [F04_UI2_UPGRADE.md](05-infrastructure/F04_UI2_UPGRADE.md) — تحديث 20.0.1.1.0 على `odoo_20` (2026-11-29)
- [F04_APPS_CATEGORY_UPGRADE.md](05-infrastructure/F04_APPS_CATEGORY_UPGRADE.md) — تصنيف Apps Daftar على `odoo_20` (2026-11-29)
- [`daftar_accounting_ui/F04_UI3_REVIEW.md`](../../daftar_accounting_ui/F04_UI3_REVIEW.md) — مراجعة كود UI-3 (قبل `-u`)
- [`daftar_accounting_ui/F04_UI4_REVIEW.md`](../../daftar_accounting_ui/F04_UI4_REVIEW.md) — مراجعة كود UI-4 Full-Width حديث (قبل `-u`)
- [`daftar_accounting_ui/F04_UI5_REVIEW.md`](../../daftar_accounting_ui/F04_UI5_REVIEW.md) — مراجعة كود UI-5 (RTL/Responsive وتحسين القائمة/البطاقات) قبل `-u`

## 4. قرارات — `02-decisions/`

- [DECISIONS.md](02-decisions/DECISIONS.md)
- [DECISION_AND_BLOCKER_REGISTER.md](02-decisions/DECISION_AND_BLOCKER_REGISTER.md)
- [KNOWN_ISSUES.md](02-decisions/KNOWN_ISSUES.md)
- [CHANGELOG.md](02-decisions/CHANGELOG.md)

---

## 5. الدفترية — `03-accounting/`

- [ACCOUNTING_CORE_AUDIT.md](03-accounting/ACCOUNTING_CORE_AUDIT.md)
- [ACCOUNTING_FEATURE_MATRIX.md](03-accounting/ACCOUNTING_FEATURE_MATRIX.md)
- [ACCOUNTING_ROADMAP.md](03-accounting/ACCOUNTING_ROADMAP.md)
- [CHART_OF_ACCOUNTS_DESIGN.md](03-accounting/CHART_OF_ACCOUNTS_DESIGN.md)
- [F01_CURRENCY_VERIFY.md](03-accounting/F01_CURRENCY_VERIFY.md) — KI-010 evidence (2026-11-29)
- [F01_ADD_101500.md](03-accounting/F01_ADD_101500.md) — USD Cash **101500/CSH1** + BNK1 rename (2026-12-05)
- [F01_LEARN_INSPECT.md](03-accounting/F01_LEARN_INSPECT.md) — read-only learn DB inspect (2026-11-29)
- [F01_LEARN_BNK1_CUSTOMER.md](03-accounting/F01_LEARN_BNK1_CUSTOMER.md) — BNK1 fallback + test customer (2026-11-29)
- [F01_LEARN_FIRST_INVOICE.md](03-accounting/F01_LEARN_FIRST_INVOICE.md) — first 100 USD untaxed invoice (2026-11-29)
- [F01_LEARN_FIRST_PAYMENT.md](03-accounting/F01_LEARN_FIRST_PAYMENT.md) — first 100 USD inbound payment (2026-11-29)
- [ANALYTIC_ACCOUNTING_DESIGN.md](03-accounting/ANALYTIC_ACCOUNTING_DESIGN.md)
- [SYRIAN_TAX_AND_STATUTORY_ACCOUNTING_DESIGN.md](03-accounting/SYRIAN_TAX_AND_STATUTORY_ACCOUNTING_DESIGN.md)

---

## 6. مجالات الأعمال — `04-domains/`

| ميزة | ملف |
|------|-----|
| F02 | [SECURITY…](04-domains/SECURITY_PERMISSIONS_AND_AUDIT_DESIGN.md) |
| F04 | [BANK_RECON…](04-domains/BANK_RECONCILIATION_AND_TREASURY_DESIGN.md), [DOCUMENT…](04-domains/DOCUMENT_MANAGEMENT_AND_ARCHIVING_DESIGN.md) |
| F05 | [ADVANCES…](04-domains/ADVANCES_AND_PREPAYMENTS_DESIGN.md) |
| F06 | [ASSET…](04-domains/ASSET_MANAGEMENT_DESIGN.md) |
| F07 | [INVENTORY…](04-domains/INVENTORY_AND_PROJECT_COSTING_DESIGN.md) |
| F08 | [PAYROLL…](04-domains/PAYROLL_AND_EMPLOYEE_ACCOUNTING_DESIGN.md) |
| F09 | [BUDGET…](04-domains/BUDGET_MANAGEMENT_DESIGN.md) |
| F10–F11 | [FINANCIAL_REPORTS…](04-domains/FINANCIAL_REPORTS_AND_DASHBOARDS_DESIGN.md) |
| F12 | [OPENING_BALANCES…](04-domains/OPENING_BALANCES_AND_DATA_MIGRATION_DESIGN.md) |

---

## 7. بنية تحتية — `05-infrastructure/` (F00)

- [F00_BUILD_LEARN_LAB.md](05-infrastructure/F00_BUILD_LEARN_LAB.md) — قاعدة التعلّم `odoo_daftar_learn` (2026-11-29)
- [INFRASTRUCTURE_AND_DEPLOYMENT_DESIGN.md](05-infrastructure/INFRASTRUCTURE_AND_DEPLOYMENT_DESIGN.md)
- [BACKUP_AND_DISASTER_RECOVERY_DESIGN.md](05-infrastructure/BACKUP_AND_DISASTER_RECOVERY_DESIGN.md)
- [F00_ENV_VERIFICATION.md](05-infrastructure/F00_ENV_VERIFICATION.md) — سجل تحقق DEV
- [F00_DEV_LAUNCH_SOP.md](05-infrastructure/F00_DEV_LAUNCH_SOP.md) — كيف تشغّل أودو (عربي)
- [F00_BACKUP_DRILL.md](05-infrastructure/F00_BACKUP_DRILL.md) — تمرين نسخ/استعادة تجريبي
- [F00_COMPLETION.md](05-infrastructure/F00_COMPLETION.md) — إغلاق F00 لنطاق DEV
- قالب الإعداد: [`../config/odoo.conf.example`](../config/odoo.conf.example)
- تشغيل: `scripts/start-odoo.bat` — نسخ: `scripts/backup-odoo.bat`

---

## 8. موديولات — `modules/`

[modules/](modules/) — مواصفات `daftar_*` (بما فيها الموقوف `daftar_account_base` — لا يُستعاد).

---

الملفات نُقلت إلى المجلدات أعلاه؛ الروابط النسبية حُدّثت. لا تعتمد مسارات قديمة على جذر `specs/` لملفات المجالات.
