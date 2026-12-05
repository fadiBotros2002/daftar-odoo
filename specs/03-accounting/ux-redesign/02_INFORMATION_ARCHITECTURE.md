# 02 — Proposed Information Architecture

**Goal:** One primary employee app — **محاسبة أساس** — with task-oriented structure, Arabic labels, and role-filtered sections. No new business domains.

---

## 1. App entry strategy

| App in switcher | Decision |
|-----------------|----------|
| **محاسبة أساس** | **Primary** — only daily workspace for ASAS staff |
| **تقارير أساس** (standalone root) | **Hide / demote** — keep actions; menus only under محاسبة أساس → التقارير (or Controller home). Implementation: `active=False` on root menuitem or reparent-only (no duplicate web_icon app). |
| Native **Accounting** | **Do not uninstall**. Soft-hide for non-admins via menu groups: visible only to `base.group_system` and optionally `group_asas_accounting_admin` / controller for escape hatch. Document as “واجهة أودو الأصلية (للطوارئ)”. |
| Native Contacts / other | Unchanged unless they collide; ASAS partners stay inside محاسبة أساس |

**Principle (Notion/Linear):** one place to work; advanced tools behind role gates, not parallel apps.

---

## 2. Proposed top-level IA (محاسبة أساس)

```text
محاسبة أساس
├── 1. اليوم                    ← role-specific home (queues + CTAs)
├── 2. عمليات العملاء           ← AR
├── 3. عمليات الموردين          ← AP (+ office expenses as AP-adjacent)
├── 4. الصندوق والبنك           ← treasury
├── 5. الموظفون والمصاريف       ← advances + payroll + office (role-gated)
├── 6. التقارير                 ← F10 four reports (readonly+)
├── 7. المحاسبة المتقدمة        ← JE / CoA / journals (accountant+)
└── 8. الإدارة والصلاحيات       ← locks / role grant / matrix (controller+)
```

### Section intent

| Section | User question it answers | Notes |
|---------|--------------------------|-------|
| اليوم | ماذا عليّ أن أعمل الآن؟ | Replaces “لوحة المحاسب” as universal home |
| عمليات العملاء | إصدار وقبض | Rename away from pure “العملاء” ambiguity |
| عمليات الموردين | فواتير ودفع ومصاريف مكتب | Group office expenses here **or** under الموظفون — see decision D-IA-1 |
| الصندوق والبنك | مطابقة وسيولة تشغيلية | Collapse 5 menus → 3 task entries |
| الموظفون والمصاريف | سلف / رواتب / (optional expenses) | Only if user has relevant groups |
| التقارير | أطلع على القوائم | Hide from AR/AP clerks by default |
| المحاسبة المتقدمة | قيود ودليل | Accountant+ |
| الإدارة | أقفال وصلاحيات | Controller+; Arabic labels; **leave native Accounting parent** OR move under ASAS (preferred) |

### Open design decision (owner)

| ID | Question | Option A (recommended) | Option B |
|----|----------|------------------------|----------|
| D-IA-1 | Where do **مصاريف المكتب** live? | Under **عمليات الموردين** (spend with vendors) | Under **الموظفون والمصاريف** (admin ops) |
| D-IA-2 | Default invoice view | **List** first (speed) | Keep Kanban first |
| D-IA-3 | Native Accounting visibility | Hidden except System / Accounting Admin | Visible to all accountants |

---

## 3. Menu consolidation (treasury example)

**As-is (5):** حركات البنك والنقد · كشوف مجمّعة · مقبوضات الصندوق · مدفوعات الصندوق · حركات الصندوق  

**Proposed (3 task entries):**

| Menu | Meaning | Domain / action |
|------|---------|-----------------|
| حركات للتسوية | Unmatched bank+cash lines to match | `account.bank.statement.line` unmatched |
| قبض وصرف | All inbound/outbound payments (filter bank vs cash) | `account.payment` with journal type filters |
| كشوف البنك/الصندوق | Statement headers (accountant/treasury) | `account.bank.statement` |

Cash-specific create remains via filters/defaults, not five peer menus.

---

## 4. Contacts / partners

| Menu | Keep? | Rationale |
|------|-------|-----------|
| بطاقات العملاء | Yes | AR master data |
| بطاقات الموردين | Yes | AP master data |
| جهات الاتصال (all) | Demote to Advanced or remove from clerk tree | Overlaps; confuses “who is customer” |

---

## 5. Progressive disclosure model

```text
Level 0 — اليوم: queues + 2–4 CTAs
Level 1 — Daily ops forms (invoice, bill, expense, payment, advance)
Level 2 — Matching / credit notes / refunds
Level 3 — JE, CoA, journals, locks, tax config (existing native, gated)
```

Clerks live in 0–1. Accountants 0–3. Controllers 0–3 + admin. Auditors: اليوم (read queues) + التقارير + read-only lists.

---

## 6. Naming glossary (IA labels)

| Old | New (employee) | Accountant may still see |
|-----|----------------|--------------------------|
| لوحة المحاسب | اليوم | — |
| فواتير العملاء | فواتير للعملاء | same |
| إشعارات دائن | إشعارات تخفيض للعملاء | إشعارات دائن (tooltip) |
| مقبوضات العملاء | قبض من عميل | مقبوضات |
| فواتير الموردين | فواتير من الموردين | — |
| مرتجعات الموردين | مرتجعات لمورد | — |
| الخزينة والبنك | الصندوق والبنك | — |
| كشوف مجمّعة | كشوف البنك/الصندوق | — |
| المحاسبة | المحاسبة المتقدمة | — |
| قيود يومية | قيود يومية | — |
| تقارير أساس (app) | *(remove app)* التقارير | — |
| ASAS Security | الإدارة والصلاحيات | — |

---

## 7. Non-goals for IA

- No F11 executive dashboards  
- No new report types  
- No merging payroll engine into home KPIs  
- No second custom app shell besides محاسبة أساس
