# Custom ERP Specs — Source of Truth

This directory is the **official project knowledge base** for the Odoo 20 Community custom ERP for **ASAS Ventures** (Syria).

It documents business scenarios, architecture, modules, data models, workflows, decisions, and change history for architecture/engineering, construction/contracting, IT/software, and shared back-office functions (accounting, purchasing, inventory, HR, project management).

## How Agents and Developers Must Use This

1. **Before development**: read this README, then `PROJECT_OVERVIEW.md`, `ARCHITECTURE.md`, `MODULE_REGISTRY.md`, and the relevant `modules/<module_name>.md`.
2. **For accounting work**: also read `ACCOUNTING_CORE_AUDIT.md`, `ACCOUNTING_FEATURE_MATRIX.md`, and `ACCOUNTING_ROADMAP.md`.
3. **Verify against code**: treat current code under `custom_addons/` as the authority if docs and code disagree; fix the docs.
4. **After every code change**: update the affected specs automatically — do not wait for a documentation request.

## Document Index

| File | Purpose |
|------|---------|
| [PROJECT_OVERVIEW.md](PROJECT_OVERVIEW.md) | Company domains, ERP goals, scope |
| [ARCHITECTURE.md](ARCHITECTURE.md) | Technical architecture and module layering |
| [MODULE_REGISTRY.md](MODULE_REGISTRY.md) | Inventory of all custom modules |
| [BUSINESS_WORKFLOWS.md](BUSINESS_WORKFLOWS.md) | Cross-module business processes |
| [DATA_MODELS.md](DATA_MODELS.md) | Models, fields, and relationships |
| [CHANGELOG.md](CHANGELOG.md) | Chronological project-level changes |
| [DECISIONS.md](DECISIONS.md) | Architecture and product decisions (ADR-style) |
| [KNOWN_ISSUES.md](KNOWN_ISSUES.md) | Bugs, limitations, and risks |
| [ACCOUNTING_CORE_AUDIT.md](ACCOUNTING_CORE_AUDIT.md) | Source audit of Community accounting |
| [ACCOUNTING_FEATURE_MATRIX.md](ACCOUNTING_FEATURE_MATRIX.md) | Feature-by-feature Community vs custom matrix |
| [ACCOUNTING_ROADMAP.md](ACCOUNTING_ROADMAP.md) | Custom accounting module plan and order |
| [modules/](modules/) | Per-module specifications |

## Status Legend

| Status | Meaning |
|--------|---------|
| `planned` | Agreed intent; not implemented in code |
| `in_progress` | Partial implementation exists |
| `implemented` | Present and reflected in code |
| `deprecated` | Still present or documented, but should not be extended |

## Current Snapshot

- **Odoo version**: 20 Community
- **Company**: ASAS Ventures (Syria); target currency SYP
- **Custom modules**: `asas_account_base` Phase 1A (`in_progress`); others planned
- **Addons root**: `custom_addons/` (on `addons_path`)
- **Accounting audit**: completed 2026-11-23; Phase 1A tests on disposable DB passed
- **Specs initialized**: 2026-11-16
