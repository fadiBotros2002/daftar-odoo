# daftar_asset_management

## A. Module Overview

- **Technical name**: `daftar_asset_management`
- **Display name**: Daftar Asset Management
- **Business purpose**: Manage the fixed-asset (PPE) register for Daftar — capitalization from vendor bills/openings, straight-line depreciation schedules and postings, custody/transfers, improvements, impairment, and disposal/sale/write-off — posting exclusively through native Community `account.move` into the proposed CoA (**151xxx / 152xxx / 619000 / 451000 / 619100 / 619200**).
- **Current status**: `design` (documented; **no** installable module folder)
- **Version**: n/a (not scaffolded)
- **Dependencies** (`depends` proposed): `account`, `analytic`, `mail`; optional `hr` for custodians
- **Related modules**: CoA configuration (native); later `daftar_account_reports` for legal BS presentation; analytic seed `daftar_analytic_accounting` if dept distribution on depreciation is mandatory
- **Do not depend on / restore**: `daftar_account_base` (ADR-010); Enterprise `account_asset` / Assets app (absent from Community)

Full design: [../ASSET_MANAGEMENT_DESIGN.md](../04-domains/ASSET_MANAGEMENT_DESIGN.md) (ADR-014).

## B. Business Scenarios

### Scenario: Capitalize from vendor bill (WF-ACC-010-A)
- **Actors / roles**: Accountant, Approver/Controller
- **Business requirements**: Create unique asset; capitalize eligible cost to **151xxx**; reject/expense below threshold on **611000**
- **Preconditions**: CoA FA accounts approved/loaded; category defaults; FA-CAP-1 policy
- **Steps**: Bill post → create asset wizard → approve → register → generate dep schedule
- **Expected results**: Gross on BS; AP until paid; schedule ready
- **Exceptions**: Capex misclassified as opex; SYP bill FX on payment (do not revise historical cost)

### Scenario: Monthly depreciation (WF-ACC-010-B)
- **Actors / roles**: Accountant, Controller (review)
- **Business requirements**: Straight-line post Dr **619000** / Cr **152xxx**; analytic per FA-ANA-1
- **Preconditions**: Assets `in_use`; journal; unlocked period
- **Steps**: Run wizard → preview → post (or draft-then-review per FA-AUTO-1)
- **Expected results**: NBV reduced; no double-post same period
- **Exceptions**: Period lock; fully depreciated residual; estimate change prospective only

### Scenario: Disposal / write-off (WF-ACC-010-F)
- **Actors / roles**: Requestor, Controller, Accountant
- **Business requirements**: Clear gross + accum; recognize gain **451000** or loss **619100**; attachments mandatory
- **Preconditions**: Posted dep up to date; approval
- **Steps**: Dispose wizard → post → terminal state
- **Expected results**: Asset off NBV reports; P&L gain/loss correct vs NBV
- **Exceptions**: Partial sale; insurance recovery later to other income

**Out of scope for pilot:** full CMMS, IFRS 16 leases, tax dual books, Enterprise Assets UI.

## C. Technical Architecture

- **New models (proposed)**: `daftar.asset.category`, `daftar.asset`, `daftar.asset.depreciation.line`, optional `daftar.asset.event` / `daftar.asset.location`, wizards for depreciate/dispose/transfer
- **Inherited**: thin links from `account.move` / bill lines as needed; no fork of payment/invoice engines
- **GL**: **151xxx** gross, **152xxx** accum, **619000** dep expense, **451000** gain, **619100** loss, **619200** impairment, **611000** expensed tools
- **Security**: asset user / manager / controller groups; SoD on capitalize & write-off
- **Scheduled actions**: monthly depreciation generation/posting (FA-FREQ-1 / FA-AUTO-1)
- **No Enterprise**: no `account_asset`

## D. Implemented Features

| Feature | Status |
|---------|--------|
| Design documentation | `design` (2026-11-26) |
| Installable code | **not started** |

## E. Change History

| Date | Change | Why | Files |
|------|--------|-----|-------|
| 2026-11-26 | Module spec created at `design`; points to asset management design doc | Phase 1 foundation; registry requires per-module spec | `modules/daftar_asset_management.md`, `ASSET_MANAGEMENT_DESIGN.md` |
