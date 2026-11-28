# ASAS Ventures — Custom Odoo Addons

Custom ERP extensions for **ASAS Ventures** on **Odoo 20 Community**, covering architecture/engineering, construction/contracting, IT/software, and shared back-office (accounting, purchasing, inventory, HR, projects).

This repository directory is the `custom_addons` root on the Odoo `addons_path`. **Official project memory** lives under [`specs/`](specs/).

## Current phase

**Design complete** (2026-11-28). Implementation not started. Owner board: [`PROJECT_CONTROL.md`](PROJECT_CONTROL.md) (Arabic Feature IDs **F00–F12**).

| Area | Status |
|------|--------|
| Specs knowledge base | Active |
| Feature control system | [`PROJECT_CONTROL.md`](PROJECT_CONTROL.md) + [`specs/FEATURE_INDEX.md`](specs/FEATURE_INDEX.md) |
| Community accounting audit | Done (source review) |
| Flexible departments & project analytic design | Done — see [`specs/ANALYTIC_ACCOUNTING_DESIGN.md`](specs/ANALYTIC_ACCOUNTING_DESIGN.md) |
| Custom accounting modules in this tree | **None implemented** |
| `asas_account_base` | **Intentionally deleted — do not restore** |

Confirmed policy:

- Company / base accounting currency: **USD**
- Transaction currency support: **SYP** (and others as needed)
- Departments and projects: **flexible, user-configurable** (analytic design)

## Repository layout

```text
custom_addons/
├── PROJECT_CONTROL.md     # Arabic owner board (Feature IDs)
├── AGENTS.md              # Agent protocol pointer
├── config/
│   └── odoo.conf.example  # Conf template (no secrets) — F00
├── specs/
│   ├── FEATURE_INDEX.md / NAVIGATION.md / README.md
│   ├── 01-overview/ … 06-delivery/   # designs by role
│   └── modules/                      # asas_* stubs
├── README.md
└── .gitignore
```

Installable custom module folders will appear here when implementation phases start. Until then, only specs (and control files) should be expected.

## Start here

1. **Owner:** [`PROJECT_CONTROL.md`](PROJECT_CONTROL.md) — progress & `نفذ Fxx`  
2. **Cursor/devs:** [`specs/FEATURE_INDEX.md`](specs/FEATURE_INDEX.md) + [`specs/NAVIGATION.md`](specs/NAVIGATION.md)  
3. [`specs/README.md`](specs/README.md) — full specs index  
4. [`specs/PROJECT_OVERVIEW.md`](specs/PROJECT_OVERVIEW.md) — company scope  
5. [`specs/ARCHITECTURE.md`](specs/ARCHITECTURE.md) — layering and conventions  
4. [`specs/MODULE_REGISTRY.md`](specs/MODULE_REGISTRY.md) — custom module inventory and statuses  
5. [`specs/ANALYTIC_ACCOUNTING_DESIGN.md`](specs/ANALYTIC_ACCOUNTING_DESIGN.md) — departments & projects design  
6. [`specs/ACCOUNTING_ROADMAP.md`](specs/ACCOUNTING_ROADMAP.md) — accounting build order  
7. [`specs/DECISIONS.md`](specs/DECISIONS.md) — ADR-style decisions  
8. [`specs/CHANGELOG.md`](specs/CHANGELOG.md) — chronological changes  

**Rule**: Treat **current code** under `custom_addons/` as authority if docs disagree. Documentation updates are mandatory with every custom-module code change (see `.cursor/rules/odoo-specs.mdc` in the Odoo workspace).

## Remote

GitLab: [gitlab.com/fadib2002/accounting](https://gitlab.com/fadib2002/accounting)

```bash
git remote add origin git@gitlab.com:fadib2002/accounting.git
git branch -M main
git push -u origin main
```

## Collaboration notes

- Prefer merge requests for reviewable changes.
- Do not commit secrets (`*.conf`, `.env`, DB dumps) — see `.gitignore`.
- Do not patch Odoo core or standard `addons/`; custom work belongs here under new module directories.

## Status legend (modules)

| Status | Meaning |
|--------|---------|
| `planned` | Agreed intent; not implemented |
| `design` | Design documented; no installable code |
| `in_progress` | Installable but incomplete |
| `implemented` | Present in code and reflected in specs |
| `deprecated` | Removed or must not be extended/restored |
