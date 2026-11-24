# Decisions

Architecture and product decisions (lightweight ADR style). Newest first.

---

## ADR-006 — Custom accounting module set (post Community audit)

| Field | Value |
|-------|-------|
| **Date** | 2026-11-23 |
| **Status** | accepted (Phase 1A started 2026-11-23) |
| **Context** | Audit showed Community has the accounting engine but lacks Syria CoA, legal statement pack, assets, budgets, advances, payroll GL, and Enterprise bank recon widget. |
| **Decision** | Proceed with planned custom modules ordered in `ACCOUNTING_ROADMAP.md`: start with `asas_account_base` (Phase 1A foundation first), then analytic, then reports; treat `asas_cash_bank` and `asas_expenses` as conditional/thin; do not reimplement invoices/payments/double-entry. |
| **Alternatives considered** | Install Enterprise Accounting; buy third-party accounting suite; build one monolithic finance module |
| **Consequences** | Phase 1A code exists; Phase 1B CoA/tax still blocked on finance approval |

---

## ADR-007 — Do not globally imply group_account_user from group_account_manager

| Field | Value |
|-------|-------|
| **Date** | 2026-11-23 |
| **Status** | accepted |
| **Context** | Community `account.group_account_manager` implies only `group_account_invoice`. Full journal UI needs `group_account_user`. Changing manager implications globally would alter Odoo’s intended Community privilege model for all databases. |
| **Decision** | Leave standard group implications unchanged. Provide ASAS groups (`group_asas_accountant` / `group_asas_accounting_admin`) and a grant wizard that assigns them per user. |
| **Alternatives considered** | Make `group_account_manager` imply `group_account_user` via XML inherit; server action only |
| **Consequences** | Explicit assignment required; tested that manager still does not imply account_user after module install |

---

## ADR-005 — Reuse Community accounting engine; no Enterprise

| Field | Value |
|-------|-------|
| **Date** | 2026-11-23 |
| **Status** | accepted |
| **Context** | ASAS needs a complete internal accounting system on Odoo 20 Community without Enterprise or paid Accounting subscription. |
| **Decision** | Use existing Community modules (`account`, `analytic`, `hr_expense`, related) as the double-entry engine. Do not install Enterprise accounting modules. Close Community gaps with custom modules under `custom_addons/`. |
| **Alternatives considered** | Odoo Enterprise Accounting; external accounting software only; forking Enterprise addons |
| **Consequences** | Must custom-build financial statements, assets, budgets, advances, payroll GL; accountant groups must be configured deliberately (`group_account_user` not implied by Administrator alone) |

---

## ADR-004 — Company currency SYP

| Field | Value |
|-------|-------|
| **Date** | 2026-11-23 |
| **Status** | accepted |
| **Context** | ASAS Ventures operates in Syria; books should be in Syrian pounds. |
| **Decision** | Target company currency is SYP. Use Odoo `base.SYP` (activate and set on company during setup). Multi-currency remains available for foreign transactions. |
| **Alternatives considered** | USD books with SYP reporting only |
| **Consequences** | `asas_account_base` must include currency setup; FX rates policy still open (manual vs custom feed; Community has no live rates module) |

---

## ADR-003 — No Syria localization in Community tree

| Field | Value |
|-------|-------|
| **Date** | 2026-11-23 |
| **Status** | accepted |
| **Context** | Source audit found no `l10n_sy*` module. Neighbor charts (e.g. Lebanon) are not Syrian statutory packages. |
| **Decision** | Treat Syrian / ASAS chart of accounts and taxes as custom data (likely inside or loaded by `asas_account_base`). Do not assume `generic_coa` alone is sufficient for production without finance review. |
| **Alternatives considered** | Adopt Lebanon chart as-is; stay on generic CoA indefinitely |
| **Consequences** | Finance must approve CoA/tax design before Phase 1 data freeze |

---

## ADR-001 — Permanent specs knowledge base

| Field | Value |
|-------|-------|
| **Date** | 2026-11-16 |
| **Status** | accepted |
| **Context** | Custom ERP will grow across design, construction, IT, and back-office domains. Agents and developers need shared memory that stays aligned with code. |
| **Decision** | Maintain `custom_addons/specs/` as the official source of truth, enforced by always-applied Cursor rule `.cursor/rules/odoo-specs.mdc`. Documentation updates are mandatory with every custom-module code change. |
| **Alternatives considered** | Ad-hoc chat memory only; wiki outside the repo; documenting only on request |
| **Consequences** | Specs live in git; every feature change must update relevant docs; code remains authority when docs drift |

---

## ADR-002 — Custom code only under `custom_addons/`

| Field | Value |
|-------|-------|
| **Date** | 2026-11-16 |
| **Status** | accepted |
| **Context** | Need a clean boundary between Odoo Community upstream and company-specific ERP. |
| **Decision** | All custom modules live under `custom_addons/`. Do not patch core `odoo/` or standard `addons/` trees for business features. |
| **Alternatives considered** | Editing upstream modules in place |
| **Consequences** | Easier upgrades; clear ownership; `addons_path` must eventually include `custom_addons` |

---

## Template

```markdown
## ADR-XXX — Title
| Field | Value |
|-------|-------|
| **Date** | YYYY-MM-DD |
| **Status** | proposed \| accepted \| superseded \| rejected |
| **Context** | … |
| **Decision** | … |
| **Alternatives considered** | … |
| **Consequences** | … |
```
