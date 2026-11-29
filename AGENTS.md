# AGENTS.md — custom_addons (ASAS Ventures)

This directory is the custom addons root and the nested project docs repo.

**Full agent protocol:** see workspace root [`../AGENTS.md`](../AGENTS.md) (same rules).

**Owner board:** [`PROJECT_CONTROL.md`](PROJECT_CONTROL.md)  
**Feature index:** [`specs/FEATURE_INDEX.md`](specs/FEATURE_INDEX.md)  
**Progress:** [`specs/FEATURE_PROGRESS.md`](specs/FEATURE_PROGRESS.md)  
**Navigation:** [`specs/NAVIGATION.md`](specs/NAVIGATION.md)

When the user says `نفذ Fxx`, `وين وصلنا؟`, or `كمل الميزة الحالية`, follow the Feature execution protocol in the root `AGENTS.md`.

## DEV database (summary)

- Develop on **`odoo_20`** only.
- Do **not** use `odoo_asas_learn` for new work; do **not** delete it for now.
- Build + Learn: explain → one small step → stop for owner UI check on `localhost:8069`.
- Backup before impactful `odoo_20` changes; never auto-copy learn-lab data into `odoo_20`.
