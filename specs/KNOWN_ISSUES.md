# Known Issues

Bugs, limitations, risks, and tech debt affecting the custom ERP.

| ID | Severity | Area | Description | Status | Related |
|----|----------|------|-------------|--------|---------|
| KI-001 | medium | runtime config | `odoo20.conf` `addons_path` now includes `custom_addons` (2026-11-23). Confirm other environments mirror this. | mitigated | ARCHITECTURE.md, odoo20.conf |
| KI-002 | low | repo hygiene | Local `odoo20.conf` / `odoo20_asas_test.conf` and `venv/` are untracked/local; do not commit secrets (`admin_passwd`, DB credentials). | open | — |
| KI-003 | high | accounting Community gap | Legal financial statements (BS, P&L, GL, Trial Balance, Aged AR/AP) are not shipped; Enterprise `account_reports` absent. | open | ACCOUNTING_CORE_AUDIT.md, asas_account_reports |
| KI-004 | high | localization | No `l10n_sy*` chart/tax pack. Phase 1A hooks exist; production CoA/tax content not yet designed (Phase 1B). | open | ADR-003, asas_account_base |
| KI-005 | medium | accounting access | Standard manager still does not imply account_user (by design, ADR-007). Mitigated via ASAS groups + grant wizard. Runtime menu visibility in UI UNVERIFIED. | mitigated (code) / UI UNVERIFIED | asas_account_base |
| KI-006 | medium | bank recon UX | Bank reconciliation widget is Enterprise; Community has models/API only. Usability without custom UX UNVERIFIED. | open | ACCOUNTING_FEATURE_MATRIX.md #12 |
| KI-007 | medium | missing domains | Fixed assets, budgets, employee advances, payroll accounting absent from Community — require custom modules. | open | ACCOUNTING_ROADMAP.md |
| KI-008 | low | Windows/Postgres | Creating disposable DBs via Odoo can fail with mismatched LC_COLLATE/LC_CTYPE; create DB explicitly matching `odoo_20` collation first. | open | odoo20_asas_test.conf |

## Severity Guide

| Level | Meaning |
|-------|---------|
| critical | Blocks production use or corrupts data |
| high | Major feature broken or serious workaround required |
| medium | Important limitation; workaround exists |
| low | Minor annoyance or documentation/process gap |

## Update Rule

Add or close issues when discovered or fixed during development. Link module specs and changelog entries when applicable.
