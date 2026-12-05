# F03 — DEV completion package

**Feature**: F03 — Analytic departments & projects  
**Date**: 2026-11-30  
**DB**: `odoo_20`  
**Status**: **IMPLEMENTED** for **DEV / management** scope  
**Not**: finance GO · D9 product auto-create policy · stock/purchase bridges · mandatory D4

## Steps completed

| Step | Backup | Summary |
|------|--------|---------|
| F03-1 | `20261130_160709` | Install `project` + `project_account`; D8=Yes |
| F03-2 | `20261130_163257` | `daftar_analytic_accounting` Departments + 4 depts |
| F03-3 | `20261130_163843` | Sample project + Project Plan analytic + DEPT-ARCH |

## Delivered on `odoo_20`

- Native Project app installed  
- Plans: Project Plan + **Departments** (optional)  
- Starter depts: ARCH / CONST / IT / ADMIN  
- Sample project with dual-plan distribution key verified  
- Thin module `daftar_analytic_accounting` 20.0.1.0.0  

## Explicitly out of F03 DEV close

- D9 auto-create on every project create  
- Making Departments mandatory  
- Inventory/purchase install (KI-012 remainder)  
- Posting live invoices with analytic (F04)  

## Next feature

**F04** remains paused as priority per owner board; resume only on explicit request after F01–F03 path. Owner may say `نفذ F04` when ready.
