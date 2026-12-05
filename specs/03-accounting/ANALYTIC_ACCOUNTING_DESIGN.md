# Analytic Accounting Design — Departments & Projects

**Status**: design only (`planned`) — no custom code in this task  
**Date**: 2026-11-25  
**Scope**: Flexible department and project costing for Daftar on Odoo 20 Community  
**Constraint**: Community only; no Enterprise; no core patches; no module implementation in this document’s task

Related: [ACCOUNTING_ROADMAP.md](ACCOUNTING_ROADMAP.md), [ACCOUNTING_CORE_AUDIT.md](ACCOUNTING_CORE_AUDIT.md), [ACCOUNTING_FEATURE_MATRIX.md](ACCOUNTING_FEATURE_MATRIX.md), [DECISIONS.md](../02-decisions/DECISIONS.md) (ADR-008 currency, ADR-009 analytic plans), [BUSINESS_WORKFLOWS.md](../01-overview/BUSINESS_WORKFLOWS.md) (WF-ACC-003, WF-ANA-005, WF-ACC-016/017 — detailed journal examples 2026-11-26)

---

## 1. Goals

1. Represent **departments** as user-managed records (create, rename, archive) without code changes when the org chart evolves.
2. Represent **projects** as user-managed records with an **optional responsible department**.
3. Allocate **revenues**, **expenses**, and **shared/overhead costs** to departments and/or projects using Odoo’s native analytic engine.
4. Keep company **base currency = USD**, with **SYP** (and other) currencies available on transactions.
5. Clearly separate **native Community capabilities** from **custom development** required later (planned module: `daftar_analytic_accounting` — mostly seed/config; department-on-project is native).

### Non-goals (this design)

- Implementing modules, installing apps, or changing any database
- Recreating or restoring `daftar_account_base` (deprecated — ADR-010)
- Replacing the GL / double-entry engine
- Building full legal financial statements (owned by planned `daftar_account_reports`)

---

## 2. Source-Verified Community Baseline

Evidence from Odoo 20 Community source under `addons/analytic`, `addons/account`, `addons/project`, `addons/project_account`, `addons/hr` (and related auto bridges `sale_project` / `project_purchase` for distribution defaults). Deep `project` / `project_account` verification: 2026-11-25.

### 2.1 Core analytic models

| Model | Role |
|-------|------|
| `account.analytic.plan` | Dimension / axis (e.g. Projects, Departments). Root plans; optional hierarchy via `parent_id`. |
| `account.analytic.account` | Cost/profit center within a plan. Has `name`, `code`, `active` (archive), `plan_id`, optional `partner_id`, `company_id`. |
| `account.analytic.line` | Posted analytic item (amount in **company currency**). One column per root plan (`account_id` for Project Plan; `x_plan{id}_id` for others). |
| `analytic.mixin` / `analytic_distribution` | JSON `%` distribution on business documents (invoice lines, bills, expenses, misc entries, …). |
| `account.analytic.distribution.model` | Prefill rules (partner, partner category, company, …). |
| `account.analytic.applicability` | Per-plan optional / mandatory / unavailable by business domain. |

### 2.2 Project Plan (seeded)

- Data record `analytic.analytic_plan_projects` (“Project Plan”) with ICP `analytic.project_plan`.
- That plan’s column on analytic lines is fixed as `account_id`.
- **Do not change** the Project Plan identity after go-live without a migration strategy (upstream comment in `addons/analytic/data/analytic_data.xml`).

### 2.3 Document → analytic flow

1. User sets `analytic_distribution` on `account.move.line` (widget; domains `invoice` / `bill` / `general`).
2. On post, `account.move.line._create_analytic_lines()` builds `account.analytic.line` rows from distribution percentages × company-currency `balance`.
3. Applicability can require 100% on selected plans (`_validate_distribution`).

`account` extends applicability `business_domain` with `invoice` and `bill` (base analytic only has `general`).

### 2.4 Projects (`project` + `project_account`) — verified 2026-11-25

| Fact | Evidence |
|------|----------|
| `project` depends on `analytic` (Community app) | `addons/project/__manifest__.py` |
| `project.project` inherits `analytic.plan.fields.mixin` | `addons/project/models/project_project.py` |
| Project Plan link | Explicit `account_id` → `account.analytic.account` (Project Plan column) |
| Other plans on the project | Post-init `_sync_plan_column('project.project')` creates `x_plan{id}_id` for every root plan; form view patches them next to `account_id` |
| Combined distribution helper | Mixin `_get_analytic_distribution()` returns `{ "proj[,dept…]": 100 }` from all set plan fields |
| Analytic account auto-create | **Not** on every project create in base `project`. Method `_create_analytic_account()` exists; `hr_timesheet` calls it when `allow_timesheets` is enabled. Users can also set/create `account_id` manually on the project form. |
| `project_account` | `auto_install` when both `account` and `project` are installed. **Community code only**: embedded **Analytic Items** action (`action_open_analytic_items` domain on `account_id`) + customer search context on partner fields. Manifest text about profitability sections is **not** implemented in this Community tree. |

### 2.5 HR departments

- `hr.department` has **no** native link to analytic accounts.
- HR org structure and **analytic costing dimensions** should be treated as related but separate unless a future sync is approved.

### 2.6 Reporting available in Community

- Analytic Items: list / kanban / graph / pivot on `account.analytic.line` (amount, date, plan columns).
- Per-account “Gross Margin” action; Accounting menu **Analytic Report** points at analytic lines.
- **Not** available: Enterprise `account_reports` financial statements grouped by analytic (BS/P&L legal pack remains a separate roadmap item).

### 2.7 Multi-currency

- Company books use `res.company.currency_id`.
- Move lines carry document currency + company-currency `balance`.
- Analytic line `amount` / `currency_id` follow **company currency**.
- `base.USD` and `base.SYP` both exist in base currency data (inactive until activated).

---

## 3. Proposed Architecture

### 3.1 Two root analytic plans (dimensions)

```text
                    ┌─────────────────────────────┐
                    │  account.move.line          │
                    │  analytic_distribution JSON │
                    └─────────────┬───────────────┘
                                  │ on post
                                  ▼
                    ┌─────────────────────────────┐
                    │  account.analytic.line      │
                    │  (company currency = USD)   │
                    └──────┬──────────────┬───────┘
                           │              │
              account_id   │              │  x_plan{N}_id
              (Project     │              │  (Departments
               Plan)       │              │   Plan)
                           ▼              ▼
              project analytic        department analytic
              accounts                accounts
                           ▲
                           │
                    project.project.account_id
```

| Plan | Source | Analytic accounts mean | Lifecycle |
|------|--------|------------------------|-----------|
| **Project Plan** | Native seeded plan | One (typical) analytic account per `project.project` | Create/rename/archive via Projects + analytic account `active` |
| **Departments** | New root plan (configuration data; later may be seeded by `daftar_analytic_accounting`) | One analytic account per business department | Users create / rename / set `active=False` to archive — **no code change** |

Initial seed departments (examples only — not hardcoded in Python):

- Architecture & Engineering  
- Construction & Contracting  
- IT & Software  
- Administration / Shared Services  

Finance may add, rename, or archive departments at any time by editing analytic accounts under the Departments plan.

### 3.2 Why analytic accounts for departments (not `hr.department`)

| Option | Pros | Cons | Decision |
|--------|------|------|----------|
| `hr.department` as costing entity | Familiar HR UI | No analytic engine link; wrong tool for GL allocation | Reject as primary costing dimension |
| Department = `account.analytic.account` on Departments plan | Native distribution, pivot, mandatory rules | Names may diverge from HR tree | **Accepted** |
| Custom `daftar.department` model | Full control | Duplicates analytic; more code | Reject unless requirements exceed analytic |

Optional later: soft link `hr.department` ↔ department analytic account (custom) if HR and Finance want name sync — **not required** for Phase 2 minimum.

### 3.3 Projects and optional responsible department

| Concern | Native (verified) | Proposed Daftar rule |
|---------|-------------------|--------------------|
| Project master | `project.project` | Users create/rename/archive projects in Project app |
| Project costing ID | `project.account_id` on Project Plan | Always maintain a 1:1 (or shared) analytic account for costing (manual or via timesheets / helpers) |
| Responsible department | **Native** once Departments root plan exists: dynamic `x_plan{id}_id` on `project.project` via `analytic.plan.fields.mixin` + `_sync_plan_column` — **no core patch, no custom field required** | Optionally set that Departments-plan field on the project form; leave empty when none |

Behavior when responsible department is set (**native**):

1. Set the Departments-plan column on `project.project` (UI label = plan name).
2. Documents that call `project._get_analytic_distribution()` (notably SO/PO lines via Community `sale_project` / `project_purchase`) default to **both** project + department analytics at 100% each plan.
3. Allow override per line (split across departments, or project-only when applicability permits).
4. Manual invoices/bills/misc without a project-linked SO/PO still need distribution set by user or distribution model.

Behavior when responsible department is empty:

- Project plan may still be filled from `account_id`.
- Department plan left empty unless manually set or filled by a distribution model — subject to applicability (optional vs mandatory).

**Custom field note (revised):** A dedicated `daftar_department_analytic_id` is **optional UX polish** (stable technical name, help text, domain, validation) — **not** required for feasibility. Prefer the native plan column unless product naming/validation needs exceed stock behavior.

### 3.4 Currency policy (aligned with ADR-008)

| Item | Policy |
|------|--------|
| Company currency | **USD** |
| Operational / local currency | **SYP** activated for transactions |
| Other currencies | Allowed under standard multi-currency |
| Analytic amounts | Always in **USD** (company currency), converted at posting from document currency via standard Odoo rates |
| FX rates | Manual (or future custom feed); Community has no live-rate module |

Documents may be entered in SYP or USD; P&L by department/project for management is read in USD unless a future FX presentation report is scoped.

---

## 4. Allocation Patterns (Native)

Distribution JSON keys are analytic account id(s); values are percentages. Multiple plans on one “slice” use comma-joined ids (e.g. `"12,45": 100` = Project 12 + Department 45 at 100%).

### 4.1 Revenue → department and/or project

| Scenario | How (native) |
|----------|----------------|
| Invoice for a single project owned by Architecture | Line `analytic_distribution`: Project analytic + Architecture department analytic @ 100% each plan |
| Retainer split 60/40 Architecture / IT, no project | Two slices on Departments plan only: `{arch: 60, it: 40}` |
| Credit note | Same distribution as original invoice (user/copy); analytic lines reverse with move |

Preconditions: Analytic Accounting group enabled; sale journal; CoA; partners/products configured.

### 4.2 Direct expenses → department and/or project

| Scenario | How (native) |
|----------|----------------|
| Vendor bill for project materials | Bill lines: Project + Department (or project only) |
| Employee expense (`hr_expense`) | Expense inherits `analytic.mixin`; same widget |
| Misc journal (salary allocation, accruals) | Journal items with `business_domain` general |

### 4.3 Shared / overhead costs

Prefer these **native** patterns before building allocation engines:

| Pattern | Mechanism | When to use |
|---------|-----------|-------------|
| **A. Split at entry** | On the bill/misc line, set percentages across department (and optional project) accounts so sums are 100% per mandatory plan | Known split at booking time (rent, utilities by %) |
| **B. Shared department then reclass** | Post originally to “Administration / Shared” department analytic; later misc entry redistributes via new lines with target department/project analytics | Month-end allocation when keys arrive later |
| **C. Distribution models** | `account.analytic.distribution.model` by partner / partner category / company (account module also adds product category / account prefix criteria) | Repeatable defaults (e.g. always charge ISP bills 100% to IT) |
| **D. Mandatory applicability** | Plan applicability `mandatory` on `invoice` / `bill` / `general` | Force capture; does not invent split logic |

**Not native:** automatic headcount-/revenue-/m²-driven allocation keys, scheduled cascading reallocations, or closed-period allocation worksheets — those require custom development (or spreadsheet + manual misc entry).

### 4.4 Cross-dimension examples

```text
# Single project, single department (typical job)
{ "PROJ_ID,DEPT_ID": 100 }

# Shared cost across two departments, no project
{ "DEPT_ARCH": 70, "DEPT_IT": 30 }

# One project, cost split across two departments
{ "PROJ_ID,DEPT_ARCH": 50, "PROJ_ID,DEPT_IT": 50 }
```

(Actual keys are numeric analytic account ids as strings.)

---

## 5. Native vs Custom

### 5.1 Native (configure only — no custom module required)

| Capability | Notes |
|------------|-------|
| Enable Analytic Accounting | Settings → `group_analytic_accounting` |
| Create Departments plan | Accounting → Analytic Plans |
| Create/rename/archive department analytic accounts | `active` flag archives |
| Create projects + project analytic accounts | Project app |
| Manual analytic distribution on invoices, bills, misc, expenses | Widget on lines |
| Distribution models (partner / category / company / account prefix / product category) | Prefill |
| Optional / mandatory / unavailable applicability | Per plan × domain |
| Analytic Items pivot/graph | Community |
| Multi-currency USD books + SYP documents | Activate currencies; set company currency USD |
| Project Analytic Items embedded action | Via `project_account` (filter on project `account_id`) |
| Optional project → department on project form | Native `x_plan{id}_id` after Departments plan exists |
| Default SO/PO analytic from project (+ all set plan fields) | `sale_project` / `project_purchase` call `_get_analytic_distribution()` |

### 5.2 Custom development (planned `daftar_analytic_accounting`)

| Feature | Why custom | Priority |
|---------|------------|----------|
| Seed Departments plan + starter department accounts (data XML) | Consistency across DBs; still editable afterward | High (config convenience) |
| Daftar labels / help / domain on project department column | Optional polish; native field already works | Low |
| Auto-create Project Plan analytic when project is created without timesheets | Base `project` does not always auto-create `account_id` | Medium if Daftar does not use `hr_timesheet` |
| Validation rules beyond standard applicability (e.g. “if project set, department required”) | Stronger than stock rules | Medium after pilot |
| Management reports: P&L / margin by department, by project, dept×project | Community pivot is raw analytic lines | High (often via `daftar_account_reports`) |
| Automated shared-cost allocation engine (drivers, schedules) | Only if Pattern A–C prove insufficient | Later |
| Optional sync with `hr.department` | Only if approved | Later |

**No longer required for MVP:** inventing a parallel Many2one for responsible department, or a custom distribution helper that only concatenates project + department (already native on the mixin).

### 5.3 Explicitly out of scope for analytic module

- Legal company BS/P&L/TB/GL/Aged → `daftar_account_reports`
- Bank recon widget → optional `daftar_cash_bank`
- Recreating double-entry, invoices, or payments
- Changing Project Plan ICP after production without migration plan
- Hardcoding department names in Python

---

## 6. Target Workflows

### WF-ANA-001 — Maintain departments (dynamic)

- **Status**: planned (native-capable; optional seed via custom data)
- **Actors**: Accounting Admin / Finance
- **Steps**:
  1. Ensure Departments root plan exists.
  2. Create analytic account under Departments (name, code, company).
  3. Rename anytime via analytic account form.
  4. Archive via `active = False` (keeps history on existing analytic lines).
- **Expected**: No module upgrade required for org changes.
- **Exception**: Do not delete accounts that already have analytic lines; archive instead.

### WF-ANA-002 — Create project with optional department

- **Status**: planned (fully native once Departments plan exists; optional custom seed/auto-create)
- **Actors**: PM, Finance
- **Steps**:
  1. Create `project.project`.
  2. Confirm / create Project Plan analytic account (`account_id`) — manual, or auto via `hr_timesheet` when timesheets are allowed, or via a thin custom helper if desired.
  3. Optionally set the Departments-plan field on the project form (native `x_plan{id}_id`).
- **Expected**: Project appears as costing dimension; when department is set, linked SO/PO lines can default both plans via `_get_analytic_distribution()`.

### WF-ANA-003 — Post revenue with analytics

- **Status**: planned (native)
- **Actors**: Accounting
- **Steps**: Customer invoice → set analytic distribution (project ± department) → confirm/post → analytic lines created in USD.
- **Links**: WF-ACC-002, WF-ACC-003 (expanded journal examples in [BUSINESS_WORKFLOWS.md](../01-overview/BUSINESS_WORKFLOWS.md))

### WF-ANA-004 — Post direct cost with analytics

- **Status**: planned (native)
- **Actors**: Accounting, Purchase
- **Steps**: Vendor bill or expense → distribution → post.
- **Links**: WF-ACC-001, WF-ACC-008, WF-ACC-014; WF-ACC-003

### WF-ANA-005 — Allocate shared cost

- **Status**: planned (native patterns A–C first)
- **Actors**: Accounting
- **Steps**: Choose Pattern A (split on entry), B (reclass misc entry), or C (distribution model). Document chosen key in memo.
- **Escalation**: If monthly driver-based allocation becomes mandatory → scope custom engine (approval required).
- **Detail**: Full actors, GL, illustrative entries, and controls in [BUSINESS_WORKFLOWS.md](../01-overview/BUSINESS_WORKFLOWS.md) § WF-ANA-005

### WF-ANA-006 — Review department / project performance

- **Status**: planned (native pivot short-term; custom reports medium-term)
- **Actors**: Finance, management
- **Steps**: Analytic Items → pivot by Departments plan column and/or Project `account_id`, filter dates; later replace with Daftar management reports.
- **Links**: WF-ACC-017 reporting gate

---

## 7. Reporting Requirements

### 7.1 Near-term (Community analytic UI)

| Report need | Approach |
|-------------|----------|
| Cost/revenue by project | Pivot/filter Analytic Items on Project Plan column / project’s analytic account |
| Cost/revenue by department | Pivot on Departments plan dynamic column |
| Project × department | Pivot with both dimensions |
| Time filter | `date` on analytic lines; fiscal filters where available |

Limits: sign conventions follow analytic amount rules; not a statutory P&L; multi-company and deep hierarchies need careful plan design.

### 7.2 Medium-term (custom / `daftar_account_reports` + analytic)

| Requirement | Priority | Notes |
|-------------|----------|-------|
| Management P&L by department (USD) | High | Map income/expense GL accounts × department analytic |
| Management P&L / margin by project | High | Use project analytic; optional department filter |
| Department × project matrix | Medium | Shared-cost visibility |
| Budget vs actual by analytic | Later | Depends on `daftar_budget_management` |
| SYP presentation of analytic P&L | Low / optional | Books remain USD; presentation FX policy needed if required |

### 7.3 Success criteria (design acceptance)

1. New department can be added by a finance user without developer involvement.
2. Project can exist with or without responsible department.
3. A posted invoice in SYP produces USD analytic lines tagged to the intended project/department.
4. Shared rent can be split across departments using only native distribution (Pattern A) in a pilot.
5. Specs list which follow-up items need custom code before implementation starts.

---

## 8. Configuration Checklist (runtime — not done in this task)

1. Set company currency to **USD**; activate **SYP** (and rates).
2. Enable Analytic Accounting.
3. Confirm Project Plan ICP intact.
4. Create **Departments** root plan; set applicability (recommend: mandatory on `invoice`/`bill` after pilot; optional during pilot).
5. Create starter department analytic accounts; archive unused later — do not hardcode in modules.
6. Install/configure `project` (+ `project_account` when account present).
7. Train users on distribution widget and Pattern A/B shared costs.
8. Only after approval: implement `daftar_analytic_accounting` for seed data, project→department field, and stricter defaults.

---

## 9. Proposed Custom Module Boundary (`daftar_analytic_accounting`)

| Layer | Content |
|-------|---------|
| Depends (proposed) | `analytic`, `account`, and **`project` if Project-app masters are approved** (optional `hr` only if sync approved; optional `hr_timesheet` if relying on its auto-create). **Must not** depend on deprecated `daftar_account_base`. |
| Data | Departments plan + sample accounts (noupdate-friendly) |
| Models | Prefer **no** new department Many2one; optionally inherit `project.project` only for auto-create `account_id`, validation, or UX labels |
| Security | Reuse analytic / project groups; add Daftar groups only if needed |
| Reports | Thin enhancements or defer structured P&L to `daftar_account_reports` |
| Tests | Plan presence; archive department; project with/without department column; SO/PO distribution defaults |

Status: **design** (not implemented). No files under `custom_addons/daftar_analytic_accounting/`.

### Project module dependencies to verify (before implementation)

Source review confirms Community **`project`** + auto-install **`project_account`** are compatible with this design **without core patches**. Stakeholder/runtime checks remain:

| Check | Why it matters | Source status |
|-------|----------------|---------------|
| Will Daftar use the **Project** app for engagements/jobs? | If no, use analytic-only “projects” under Project Plan | **Open** (KI-012 / D8) |
| Is `project` (and `project_account`) installed on `odoo_20`? | Menus and Analytic Items action | Runtime UNVERIFIED (this task: source only) |
| Is Project Plan ICP `analytic.project_plan` intact? | Required for project analytic column `account_id` | Seeded in `analytic` data |
| Are PMs willing to maintain `project.project` records? | Otherwise department+project costing may be analytic accounts only | **Open** |
| Will SO/PO project links be used? | Native default of project+department distribution depends on `sale_project` / `project_purchase` | Process decision |
| License/process fit for construction vs IT service projects | May need project types/stages later — out of Phase 1 | Later |

Tracked as **KI-012**.

---

## 10. Decisions Requiring Approval

| ID | Topic | Options | Recommendation |
|----|-------|---------|----------------|
| D1 | Company currency | USD books + SYP txns vs SYP books | **Accepted** — USD books + SYP txns (ADR-008) |
| D2 | Department master | Analytic accounts vs `hr.department` vs custom model | **Accepted** — analytic accounts on Departments plan (ADR-009) |
| D3 | Project↔department | Native Departments-plan column on `project.project` vs custom Many2one vs convention-only | **Revised recommendation**: use **native** plan column; custom field only if UX/validation needs exceed stock |
| D4 | Department applicability | Mandatory on invoice/bill from day 1 vs pilot optional | Recommended: pilot **optional**, then mandatory |
| D5 | Shared-cost engine | Native A–C only vs build allocation wizard | Recommended: start native; revisit after 1–2 close cycles |
| D6 | Base-module dependency | Depend on / restore `daftar_account_base` vs standalone | **Accepted** — standalone; **do not restore** base (ADR-010) |
| D7 | Report ownership | Analytic pivots only vs early custom dept/project P&L | Recommended: pivots first; structured P&L with reports module |
| D8 | Odoo `project` app | Use `project.project` masters vs analytic-only projects | **Open — must verify** (KI-012); source proves feasibility if yes |
| D9 | Project analytic auto-create | Rely on manual / `hr_timesheet` vs thin custom on create | Recommended: decide with D8; custom only if Project used without timesheets |

---

## 11. Change Impact on Prior Specs

- Supersedes narrative that costing is limited to a **fixed four departments in code**.
- Updates currency target from SYP-as-company-currency to **USD company / SYP transactions** (ADR-008).
- Clarifies Phase 2 (`daftar_analytic_accounting`) as **configuration + thin custom**, not a parallel analytic engine.
- Does **not** recreate `daftar_account_base` (deprecated; must not restore — ADR-010).

---

## 12. Document History

| Date | Change |
|------|--------|
| 2026-11-25 | Initial design from Community source review; flexible departments/projects; USD/SYP policy |
| 2026-11-25 | Consistency review: status `design`; no restore of `daftar_account_base`; project-app verification checklist (KI-012); D1/D2/D6 marked accepted |
| 2026-11-25 | **Project/project_account source verification**: responsible department is native via plan mixin on `project.project`; `project_account` = Analytic Items only (no Community profitability pack); project analytic auto-create not universal; custom scope reduced (D3 revised, D9 added) |
| 2026-11-26 | Cross-linked to core accounting workflow design in `BUSINESS_WORKFLOWS.md` (revenue/cost/overhead/FX/lifecycle journal examples). Architecture decisions unchanged. |
| 2026-11-26 | Cross-linked advances design: employee advance issuance analytic optional; expense settlement requires project±dept; commercial prepaid/DP follow CoA rules ([ADVANCES_AND_PREPAYMENTS_DESIGN.md](../04-domains/ADVANCES_AND_PREPAYMENTS_DESIGN.md)). |
