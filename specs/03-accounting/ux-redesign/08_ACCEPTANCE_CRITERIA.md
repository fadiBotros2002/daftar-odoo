# 08 — UX Acceptance Criteria

Use for owner UAT after implementation phases. Passing UX UAT ≠ finance/legal/production approval.

---

## A. App & navigation

| ID | Criterion | Pass |
|----|-----------|------|
| AC-NAV-01 | Staff primary workspace is **الدفتر** only | ☐ |
| AC-NAV-02 | Standalone **تقارير الدفتر** app icon no longer duplicates the four reports | ☐ |
| AC-NAV-03 | Native Accounting hidden from clerk roles (per approved D-IA-3) | ☐ |
| AC-NAV-04 | Section names match glossary (عمليات العملاء / الموردين / الصندوق والبنك / …) | ☐ |
| AC-NAV-05 | AR clerk cannot see AP section menus | ☐ |
| AC-NAV-06 | AP clerk cannot see AR section menus | ☐ |
| AC-NAV-07 | Reports hidden from AR/AP clerks | ☐ |
| AC-NAV-08 | المحاسبة المتقدمة hidden from clerks | ☐ |
| AC-NAV-09 | الإدارة والصلاحيات Arabic + under Daftar (controller+) | ☐ |
| AC-NAV-10 | Treasury menus ≤ 3 top task entries | ☐ |

---

## B. اليوم (home)

| ID | Criterion | Pass |
|----|-----------|------|
| AC-HOME-01 | Home title is **اليوم** (not لوحة المحاسب) | ☐ |
| AC-HOME-02 | Shows role-relevant queues only | ☐ |
| AC-HOME-03 | Primary CTA present for clerk create actions | ☐ |
| AC-HOME-04 | Queue widgets show **counts only** — no revenue/cash/payroll totals | ☐ |
| AC-HOME-05 | Each queue opens the correct filtered Daftar action | ☐ |
| AC-HOME-06 | Auditor home has no posting CTAs | ☐ |

---

## C. Forms & daily ops

| ID | Criterion | Pass |
|----|-----------|------|
| AC-FORM-01 | Customer invoice list is default view (if D-IA-2 = list) | ☐ |
| AC-FORM-02 | Clerk invoice form: partner, date, currency, lines, totals — no CoA field | ☐ |
| AC-FORM-03 | Tax & analytic not required / collapsed for clerks | ☐ |
| AC-FORM-04 | Post/approve confirm text is plain Arabic for clerks | ☐ |
| AC-FORM-05 | After post, next step to register payment is obvious | ☐ |
| AC-FORM-06 | Vendor bill UX parity with customer invoice | ☐ |
| AC-FORM-07 | Payment form supports clear bank vs cash choice without jargon | ☐ |
| AC-FORM-08 | Office expense creatable without picking GL account manually | ☐ |
| AC-FORM-09 | Advance UI does not call the advance a “salary expense” | ☐ |
| AC-FORM-10 | Existing post/pay/match **business results** unchanged vs pre-redesign smoke | ☐ |

---

## D. Design system & RTL

| ID | Criterion | Pass |
|----|-----------|------|
| AC-DS-01 | Shared color/spacing tokens used on invoice, bill, payment, home | ☐ |
| AC-DS-02 | No css_error on `web.assets_backend` LTR and RTL builds | ☐ |
| AC-DS-03 | Arabic UI: reading order and alignment correct on home + invoice | ☐ |
| AC-DS-04 | English user language does not break layout catastrophically | ☐ |
| AC-DS-05 | Status pills use Arabic labels + non-color-only cues | ☐ |
| AC-DS-06 | Primary buttons meet ~44px touch height on mobile width | ☐ |

---

## E. States & accessibility

| ID | Criterion | Pass |
|----|-----------|------|
| AC-ST-01 | Empty list shows title + body + one CTA | ☐ |
| AC-ST-02 | Draft and posted banners are mutually exclusive and accurate | ☐ |
| AC-ST-03 | Validation messages understandable without developer jargon | ☐ |
| AC-ST-04 | Keyboard: can reach primary header actions | ☐ |
| AC-ST-05 | Focus visible on Daftar primary buttons | ☐ |

---

## F. Security & constraints regression

| ID | Criterion | Pass |
|----|-----------|------|
| AC-SEC-01 | Role packs still compose native groups (no imply-graph hack) | ☐ |
| AC-SEC-02 | Clerk still cannot edit journals/taxes/CoA | ☐ |
| AC-SEC-03 | No Enterprise dependency added | ☐ |
| AC-SEC-04 | `daftar_account_base` not restored | ☐ |
| AC-SEC-05 | Automated accounting/UI tests still PASS on `odoo_20` | ☐ |
| AC-SEC-06 | DEV tax/legal watermark retained where applicable | ☐ |

---

## G. Journey scripts (manual)

### G1 — AR clerk (15 min)

1. Login as AR pack user → lands conceptually on **اليوم**.  
2. Create customer invoice → save → approve → PDF.  
3. Register payment from invoice.  
4. Confirm no AP/reports/JE menus.

### G2 — AP clerk (15 min)

1. Create vendor bill → approve → pay.  
2. Create office expense → approve → pay.  
3. Confirm no AR/reports/JE menus.

### G3 — Treasury (10 min)

1. Open unmatched queue from اليوم.  
2. Match one line via wizard.  
3. Confirm ≤3 treasury menus.

### G4 — Accountant (10 min)

1. See both AR/AP + reports + JE.  
2. Open TB from reports section (not second app).

### G5 — Controller (5 min)

1. Open Arabic lock dates + role grant under Daftar الإدارة.

---

## Sign-off

| Role | Name | Date | Result |
|------|------|------|--------|
| Owner | | | ☐ UX redesign accepted for DEV |
| Accountant (optional) | | | ☐ |

**Reminder:** Accepted UX ≠ APPROVED production ≠ legal tax GO.
