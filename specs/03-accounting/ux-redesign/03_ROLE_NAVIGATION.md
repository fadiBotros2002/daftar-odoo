# 03 — Role-Based Navigation Map

**Principle:** Same app (`الدفتر`), different **visible tree** and **اليوم** layout per Daftar role pack.  
**Mechanism (later implementation):** `groups=` on menuitems + optional `invisible` on dashboard blocks via computed role flags — **without** changing native imply graph (ADR-007 / F02).

---

## 1. Role packs (existing — F02)

| Pack | XML ID | Primary native groups |
|------|--------|------------------------|
| موظف عملاء (AR) | `group_daftar_ar_clerk` | `account.group_account_invoice` |
| موظف موردين (AP) | `group_daftar_ap_clerk` | `account.group_account_invoice` |
| خزينة | `group_daftar_treasury` | `account.group_account_basic` |
| محاسب | `group_daftar_accountant` | `account.group_account_user` |
| مدير محاسبة | `group_daftar_accounting_admin` | manager + user |
| مدير مالي | `group_daftar_controller` | manager + user |
| مدقق داخلي | `group_daftar_auditor` | `account.group_account_readonly` |
| رواتب (extra) | `group_daftar_payroll_user` / manager | payroll module groups |

**Known limitation (document, don’t “fix” in UX alone):** AR and AP clerks currently share the same native `group_account_invoice`, so **menu ACL alone cannot separate AR vs AP** without either:
- record rules / action domains, or  
- dedicated Daftar UI groups that do **not** grant extra accounting power (category groups for menu visibility only).

**Proposed (design):** introduce thin **menu-visibility groups** (e.g. `group_daftar_ui_ar`, `group_daftar_ui_ap`) implied by the role packs — **no** extra accounting rights. Owner must approve before implementation (SEC-adjacent; still under F02/F04 UI).

---

## 2. Navigation matrices

Legend: ● full · ◐ read / limited · ○ hidden

### 2.1 Top sections

| Section | AR | AP | Treasury | Accountant | Acct Admin | Controller | Auditor | Payroll user |
|---------|----|----|----------|------------|------------|------------|---------|--------------|
| اليوم | ● | ● | ● | ● | ● | ● | ◐ | ● if pack |
| عمليات العملاء | ● | ○ | ◐ payments | ● | ● | ● | ◐ | ○ |
| عمليات الموردين | ○ | ● | ◐ payments | ● | ● | ● | ◐ | ○ |
| الصندوق والبنك | ◐ receive only* | ◐ pay only* | ● | ● | ● | ● | ◐ | ○ |
| الموظفون والمصاريف | ○ | ◐ expenses | ○ | ● | ● | ● | ◐ | ● |
| التقارير | ○ | ○ | ○ | ● | ● | ● | ● | ○ |
| المحاسبة المتقدمة | ○ | ○ | ○ | ● | ● | ● | ◐ CoA | ○ |
| الإدارة والصلاحيات | ○ | ○ | ○ | ○ | ● | ● | ◐ matrix RO | ○ |

\*Clerks: payment menus only for their side; unmatched bank preferably treasury+.

### 2.2 اليوم (home) widgets per role

| Widget / CTA | AR | AP | Treasury | Accountant | Controller | Auditor |
|--------------|----|----|----------|------------|------------|---------|
| مسودات فواتير عملاء | ● | ○ | ○ | ● | ● | ◐ |
| فواتير بانتظار قبض | ● | ○ | ● | ● | ● | ◐ |
| مسودات فواتير موردين | ○ | ● | ○ | ● | ● | ◐ |
| فواتير بانتظار دفع | ○ | ● | ● | ● | ● | ◐ |
| حركات غير مطابقة | ○ | ○ | ● | ● | ● | ◐ |
| قيود مسودة | ○ | ○ | ○ | ● | ● | ◐ |
| مصاريف بانتظار اعتماد | ○ | ● | ○ | ● | ● | ○ |
| سلف بانتظار صرف | ○ | ○ | ●/acct | ● | ● | ○ |
| CTA أنشئ فاتورة | ● | ○ | ○ | ● | ● | ○ |
| CTA سجّل فاتورة مورد | ○ | ● | ○ | ● | ● | ○ |
| CTA سجّل مصروف | ○ | ● | ○ | ● | ● | ○ |
| تقارير shortcuts | ○ | ○ | ○ | ● | ● | ● |

**Sensitive data rule:** widgets = **counts and task links only**. No revenue, cash balance, payroll total, or aged debt sums on home.

---

## 3. Per-role menu trees (target)

### موظف عملاء (AR)

```text
اليوم
عمليات العملاء
  ├── فواتير للعملاء
  ├── إشعارات تخفيض للعملاء
  ├── قبض من عميل
  └── بطاقات العملاء
الصندوق والبنك
  └── قبض وصرف   (default inbound / customer)
```

### موظف موردين (AP)

```text
اليوم
عمليات الموردين
  ├── فواتير من الموردين
  ├── مرتجعات لمورد
  ├── دفع لمورد
  ├── بطاقات الموردين
  └── مصاريف المكتب
        ├── المصاريف
        └── أنواع المصاريف (accountant+ only — hide types from pure clerk if possible)
الصندوق والبنك
  └── قبض وصرف   (default outbound / supplier)
```

### خزينة

```text
اليوم
الصندوق والبنك
  ├── حركات للتسوية
  ├── قبض وصرف
  └── كشوف البنك/الصندوق
عمليات العملاء → قبض من عميل
عمليات الموردين → دفع لمورد
```

### محاسب

Full tree: اليوم + AR + AP + treasury + employees section + reports + المحاسبة المتقدمة  
(Office expense types, JE, CoA; journals if manager implies not — journals stay manager per current menu)

### مدير مالي / مدير محاسبة

All accountant menus + **الإدارة والصلاحيات**:
- منح حزمة صلاحيات  
- تواريخ إقفال الفترات  
- مصفوفة الموافقات (عرض)

### مدقق داخلي

```text
اليوم (read counts)
التقارير (4)
عمليات العملاء / الموردين / الصندوق (read-only via native)
المحاسبة المتقدمة → دليل الحسابات (read)
```

### مستخدم رواتب

```text
اليوم (+ payroll queue if added later without salary totals)
الموظفون والمصاريف
  ├── مسيرات الرواتب
  ├── الموظفون
  └── سلف الموظفين
```

---

## 4. Cross-app escape hatch

| Who | Can open native Accounting |
|-----|----------------------------|
| System admin | Yes |
| مدير محاسبة / مدير مالي | Optional (D-IA-3) |
| Others | No (menu hidden) |

---

## 5. Implementation note (no code now)

1. Tag every `menuitem` with Daftar UI groups.  
2. Rebuild dashboard form as role-conditional blocks (XML `groups=` on divs / buttons).  
3. Do **not** weaken ACLs to “make menus simpler”.  
4. Arabic-rename security menus; preferably reparent under الدفتر → الإدارة.
