# F03 — Step 3: Sample project + analytic link

**Feature**: F03  
**Date**: 2026-11-30  
**DB**: `odoo_20`  
**Backup before**: `custom_addons/backups/dev/20261130_163843/`

## Delivered

| Item | Result |
|------|--------|
| Project | **F03 DEV Sample — Architecture Pilot** (`project.project` id=1) |
| Project Plan analytic | Auto via native `_create_analytic_account()` → account id=5, plan=Project Plan |
| Departments column | `x_plan2_id` = **DEPT-ARCH** (Architecture & Engineering) |
| `_get_analytic_distribution()` | `{'5,1': 100}` (project analytic 5 + dept analytic 1 @ 100%) |
| Analytic group on admin | Granted `analytic.group_analytic_accounting` for UI |

## D9 note (DEV lean)

Project create does **not** auto-create Project Plan analytic in Community without an explicit call/helper. This sample used native `_create_analytic_account()` after create. **D9** (auto-create vs manual/timesheets) remains open for product policy; pilot = **manual/native helper**.

## Not done / deferred

- Distribution models for recurring patterns  
- Mandatory department applicability (D4 stays optional)  
- Invoice/bill analytic posting smoke (belongs with F04 pilot)  

## Completion gate (blueprint P3)

| Gate | Status |
|------|--------|
| Departments plan + starter depts | DONE (F03-2) |
| Sample project + Project Plan analytic (+ dept) | **DONE** |
| D8 recorded | DONE (Yes / install project) |
| KI-012 project slice | DONE (stock/purchase still open) |
