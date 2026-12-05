# Syrian Tax & Statutory Accounting Design — Daftar

**Status**: `design` proposal — **NOT finance-approved** — **NOT legal-approved**  
**Date**: 2026-11-26  
**Scope**: Documentation only. No modules, installs, DB/config changes, tax activation, commits, or restore of `daftar_account_base`.  
**Company**: Daftar (Syria)  
**Books currency**: USD (ADR-008); SYP for transactions  
**Engine**: Odoo 20 Community `account` + `analytic`  
**Related**: [CHART_OF_ACCOUNTS_DESIGN.md](CHART_OF_ACCOUNTS_DESIGN.md), [PAYROLL_AND_EMPLOYEE_ACCOUNTING_DESIGN.md](../04-domains/PAYROLL_AND_EMPLOYEE_ACCOUNTING_DESIGN.md), [ASSET_MANAGEMENT_DESIGN.md](../04-domains/ASSET_MANAGEMENT_DESIGN.md), [FINANCIAL_REPORTS_AND_DASHBOARDS_DESIGN.md](../04-domains/FINANCIAL_REPORTS_AND_DASHBOARDS_DESIGN.md), [OPENING_BALANCES_AND_DATA_MIGRATION_DESIGN.md](../04-domains/OPENING_BALANCES_AND_DATA_MIGRATION_DESIGN.md), [DECISION_AND_BLOCKER_REGISTER.md](../02-decisions/DECISION_AND_BLOCKER_REGISTER.md), [DECISIONS.md](../02-decisions/DECISIONS.md) (ADR-003, ADR-008, ADR-010, ADR-012, ADR-016, ADR-018, ADR-021), [KNOWN_ISSUES.md](../02-decisions/KNOWN_ISSUES.md) (KI-004)

### Validation note (important)

1. This document designs **how** Daftar may configure and account for taxes once a Syrian professional defines the applicable regime.  
2. It does **not** declare that any specific tax, rate, deadline, exemption, or filing form applies to Daftar.  
3. Legal claims cite authoritative or secondary sources and carry an explicit **verification status**.  
4. **Rates, brackets, and deadlines that appear in source excerpts are research notes for the local adviser — not Daftar configuration values.**  
5. CoA / tax / fiscal policies remain **unapproved**. Do **not** activate tax rules without the Legal Sign-off Gate (§12).  
6. There is **no** `l10n_sy*` pack in Odoo 20 Community (ADR-003, KI-004). Do **not** restore `daftar_account_base` (ADR-010).

---

## 1. Design principles

1. Prefer the **native Community tax engine** (`account.tax`, groups, repartition, fiscal positions, tags, locks).  
2. Treat Daftar books as **management USD books** first; statutory SYP presentation is a **reporting / conversion** concern pending C-LEGAL-1.  
3. Keep tax accounts as **placeholders** until C-TAX-1 / C-TAX-2 are signed.  
4. Separate **invoice transaction taxes**, **withholding**, **payroll statutory**, and **corporate income tax accrual** — they are different accounting patterns.  
5. Do **not** claim that Community’s Generic Tax Report satisfies Syrian law.  
6. Propose a custom localization / filing addon **only** after a verified legal or functional gap (TAX-MOD-1).  
7. Never invent statutory account codes, VAT-like rates, or e-invoice obligations for Daftar.

### Native vs custom (summary)

| Capability | Path |
|------------|------|
| Tax master data, computation, invoice tax lines | **Native** `account.tax` |
| Fiscal positions / partner tax mapping | **Native** `account.fiscal.position` |
| Tax tags / grids | **Native** `account.account.tag` (applicability=`taxes`) |
| Tax lock date | **Native** `res.company.tax_lock_date` |
| Generic Tax Report **definitions** | **Native** data (`account.report`) — **no** Enterprise interactive closing UI in this tree |
| Management tax ledger / period summary | **Custom extracts** via `daftar_account_reports` (or interim AML pivots) — not statutory |
| Syrian filing forms / e-invoice API link | **Deferred** until applicability confirmed (TAX-MOD-1 / TAX-EINV-1) |
| Payroll statutory calc | **Custom** `daftar_payroll_accounting` after legal rates (ADR-016) |
| Corporate income tax accrual | **Manual / misc JE** until adviser defines method |

---

## 2. Research method and confidence legend

### 2.1 Method

- Official Syrian Ministry of Finance / General Commission for Taxes and Fees (GCTF) pages.  
- Official Social Insurance Institution materials.  
- Parliamentary / law aggregators citing primary texts.  
- Secondary guides (embassy investor handbook, professional digests) — **never** sole authority for Daftar rates.  
- Odoo 20 Community source inspection under `addons/account/`.

### 2.2 Confidence / verification status

| Status | Meaning |
|--------|---------|
| **FRAMEWORK-VERIFIED** | Primary instrument exists and is relevant to Syrian companies generally |
| **CONDITIONALLY APPLICABLE** | Framework exists; Daftar application depends on activity, taxpayer category, location, or contracts |
| **RATE-CITED / NEEDS CONFIRMATION** | Published rates found in sources; **must not** be loaded into Odoo until local adviser confirms currency-year, amendments, and Daftar facts |
| **UNVERIFIED** | Insufficient trustworthy primary evidence for this design task, or conflicting secondary reports |
| **NOT ASSUMED FOR Daftar** | Topic researched; no automatic applicability claim |

Every legal topic below requires **local accountant / lawyer confirmation** before configuration or go-live.

---

## 3. Potentially applicable Syrian statutory topics

> **Do not assume all topics apply to Daftar** (architecture/engineering, construction/contracting, IT/software).

### 3.1 Business income taxation

| Field | Content |
|-------|---------|
| Topic | Tax on business / professional profits (ضريبة الدخل على الأرباح) |
| Primary references | Law No. **24 of 2003** (Income Tax Law) — GCTF listing; amendments including Legislative Decree No. **30 of 2023** (Ministry of Finance announcement, published 2023-08-28) |
| Articles / notes | Decree 30/2023 amends Law 24/2003 (e.g. Art. 16 progressive bands for certain taxpayers; tourism / agricultural exemptions described in MoF summary). Exact article text for each Daftar fact pattern needs adviser pull of consolidated law. |
| Publication / effective | Law 24/2003; Decree 30/2023 (MoF page dated 2023-08-28; amendment effective dates per decree text — **confirm**) |
| Applicability conditions | Depends on legal form, registration, profit assessment method (e.g. actual profits vs other assessment categories), investment incentives (e.g. Investment Law No. 18/2021 mentioned in secondary handbook) |
| Confidence | **FRAMEWORK-VERIFIED**; Daftar method/rates **RATE-CITED / NEEDS CONFIRMATION** — **NOT ASSUMED** |
| Required confirmation | Entity classification; assessment category; current year brackets/add-ons; filing calendar; whether USD books are acceptable with SYP conversion schedules |

**Accounting implication (design only):** year-end / periodic **income tax expense** and **tax payable** via misc JE — not automatic invoice tax. Placeholder liability may use **252000** (EXISTING-REVIEW) only after C-TAX-1.

### 3.2 Sales / consumption / turnover-style taxes

| Field | Content |
|-------|---------|
| Topic | Consumer Expenditure Duty / رسم الإنفاق الاستهلاكي (often confused with “VAT”; it is **schedule-based**, not a general EU-style VAT) |
| Primary references | Legislative Decree No. **11 of 2015**; amended by Law No. **14 of 2017** and Law No. **15 of 2024** (Damascus Chamber of Industry posting of Law 15/2024; law text aggregators) |
| Articles / notes | Art. 1 imposes duty on materials/services in appended tables (1–4). Art. 2 defines collection points (service invoice add-on; customs; local sales; etc.). Art. 3 imposes registration, invoicing, books, and monthly declaration duties for covered operators. |
| Publication / effective | Decree 11/2015 (28/1/2015 cited in implementing instructions); Law 15/2024 amendment |
| Applicability conditions | Only if Daftar supplies **listed** goods/services or is otherwise a collection point under the tables. Construction / design / IT services are **not** automatically covered. |
| Confidence | **FRAMEWORK-VERIFIED**; Daftar coverage **CONDITIONALLY APPLICABLE** / **NOT ASSUMED** |
| Required confirmation | Map Daftar product/service catalog to Decree 11 tables; confirm any construction- or software-specific circulars |

**Design implication:** If adviser confirms non-applicability, do **not** create fake “VAT 0%” packs that imply a VAT regime. If applicable for specific lines, configure **named** `account.tax` records tied to those products only.

### 3.3 Withholding taxes (non-payroll)

| Field | Content |
|-------|---------|
| Topic | Withholding / source deduction on certain payments to suppliers or non-employees |
| Primary references | Law **24/2003** and implementing instructions discuss source deduction for salaries (Title IV). Broader commercial withholdings / “contract tax” concepts appear in secondary investor materials — **primary article coverage for Daftar vendor types is incomplete in this research pass**. |
| Confidence | Payroll withholding **FRAMEWORK-VERIFIED** (§3.4). Non-payroll withholding **UNVERIFIED** for Daftar until adviser cites instruments. |
| Required confirmation | Whether Daftar must withhold on contractor fees, rent, professional services, foreign payments; rates; remittance accounts |

**Design implication:** Keep Odoo capable of **purchase taxes with negative factor / payable-to-authority pattern** (native reverse-charge style repartition) **or** payroll-like liability accounts — activate only after TAX-WHT-1.

### 3.4 Payroll taxation (salaries & wages)

| Field | Content |
|-------|---------|
| Topic | ضريبة الرواتب والأجور — employer withholds at payment |
| Primary references | Law **24/2003** Title IV (Arts. **66–77** summarized on GCTF); implementing instructions for Law 24/2003 (GCTF); amendments via Decree **30/2023** (salary tax reductions described by MoF) |
| Articles / notes | Art. 66 scope; Art. 67 exemptions; Art. 68–69 rates & exemption threshold (**historical text on GCTF — superseded brackets likely**); Art. 72 tax due at payment; Art. 76 employer withholds; Art. 77 semi-annual lists to tax authority within 15 days after each six months (per GCTF implementing instructions excerpt) |
| FX note | Implementing instructions discuss converting foreign-currency wages to SYP using a specified public-sector rate for tax calculation — **current operative rate source for 2026 is UNVERIFIED** (historical 48.50 example is obsolete for configuration). |
| Confidence | **FRAMEWORK-VERIFIED**; current brackets **RATE-CITED / NEEDS CONFIRMATION**; Daftar employee coverage **CONDITIONALLY APPLICABLE** |
| Required confirmation | Current brackets & exemption after Decree 30/2023 and later acts; filing frequency still semi-annual vs amended; FX conversion rule for USD payroll (PAY-CUR-1) |

**Accounting implication:** Use payroll module liabilities **230100** (employee statutory) — labels TBD (C-PAY-1). Do not use invoice `account.tax` as the primary salary-tax engine.

### 3.5 Social insurance

| Field | Content |
|-------|---------|
| Topic | اشتراكات التأمينات الاجتماعية |
| Primary references | Social Insurance Law No. **92 of 1959** (parliamentary text); General Organization for Social Insurance contribution guide (`taminat.gov.sy` / `taminat.sy`) |
| Articles / notes | Law Art. 2 coverage/exclusions; Art. 21 work-injury employer share; Art. 56 old-age/disability/survivor financing (employer + employee shares); Art. 75 monthly fee one-per-mille. Official GESS guide states employee **7%**, employer **14%** (pensions), employer **3%** (work injury), employer **0.1%** monthly fee — **confirm against current GESS circulars and wage base caps**. |
| Confidence | **FRAMEWORK-VERIFIED**; published % **RATE-CITED / NEEDS CONFIRMATION**; Daftar employee categories & registered-wage caps **CONDITIONALLY APPLICABLE** |
| Required confirmation | Mandatory registration timing; contribution base (registered vs contractual wage); construction-site casual labor exclusions; remittance deadlines |

**Accounting implication:** Employer cost → expense (e.g. **630000** / PAY-ER-1); employer payable → **230200**; employee deduction → **230100**.

### 3.6 Tax treatment of customer and supplier invoices

| Field | Content |
|-------|---------|
| Topic | Whether invoices carry consumption duty, stamp considerations, or other add-ons |
| Primary references | Decree **11/2015** Art. 2–3 (invoice/contract for covered services); Stamp Duty Legislative Decree No. **44 of 2005** (GCTF) for contracts/documents |
| Confidence | Invoice formalities for covered consumption-duty operators **FRAMEWORK-VERIFIED**. Stamp duty on contracts **FRAMEWORK-VERIFIED**. Whether ordinary Daftar customer invoices must show a sales tax line **UNVERIFIED / NOT ASSUMED**. |
| Required confirmation | Mandatory invoice fields; bilingual requirements; tax ID display; when stamp duty is on contract vs invoice |

### 3.7 Fixed-asset depreciation for tax purposes

| Field | Content |
|-------|---------|
| Topic | Tax-accepted useful lives / capital allowances vs management (IAS-style) depreciation |
| Primary references | Law 24/2003 profit determination rules + MoF instructions (detailed schedules **not fully retrieved** in this pass); Daftar asset design already flags FA-TAX-1 / FA-TAXBOOK-1 |
| Confidence | Existence of tax vs accounting differences is **plausible** but **UNVERIFIED** as to Daftar schedules |
| Required confirmation | Acceptable lives by asset class; whether dual tax book required (working recommendation remains **no dual book in pilot** — FA-TAXBOOK-1) |

### 3.8 Foreign-currency accounting and statutory presentation

| Field | Content |
|-------|---------|
| Topic | USD management books vs SYP statutory / tax presentation |
| Primary references | ADR-008 (company policy USD + SYP txns); Law 24 implementing instructions (FX conversion for wage tax); secondary Deloitte Syria Highlights 2019 (SYP currency; Syrian GAAP / IFRS for certain entities); U.S. Embassy *Investors Handbook* (draft Apr 2026) on tax file opening and record-keeping |
| Confidence | Daftar **management** currency policy **accepted** (ADR-008). Statutory presentation currency and conversion methodology for income-tax filing **UNVERIFIED** for Daftar. |
| Required confirmation | C-LEGAL-1; which FX rate table tax authority accepts; whether dual ledgers required or conversion schedules suffice |

### 3.9 Filing, reporting, and record retention

| Field | Content |
|-------|---------|
| Topic | Declarations, remittances, inspections, retention |
| Primary references | Law 24/2003 (penalties Art. 107 excerpt on GCTF); Decree 11/2015 Art. 3 monthly sales/service statements for covered operators; Art. 77 payroll lists; Stamp Decree 44/2005 remittance rules; secondary investor handbook on tax file & inspections |
| Retention | Tax-filing retention for Daftar **UNVERIFIED** (TAX-RET-1). Separately, Commercial Code Law **33/2007** Art. **19** requires **10 years** for *commercial books* after closing (**FRAMEWORK-VERIFIED**); Labor Law **17/2010** Art. **91** requires employee files **≥1 year** after termination — see [DOCUMENT_MANAGEMENT_AND_ARCHIVING_DESIGN.md](../04-domains/DOCUMENT_MANAGEMENT_AND_ARCHIVING_DESIGN.md). Do not treat Art. 19 as automatic approval of all tax archives or of Odoo e-storage. |
| Confidence | Filing duties **CONDITIONALLY APPLICABLE** by tax type; tax retention **UNVERIFIED**; commercial books retention framework cited |
| Required confirmation | Calendar of returns; payment channels; tax retention years; Arabic filing captions (C-AR-1); DOC-LEGAL-1 / DOC-ELEC-1 |

### 3.10 E-invoicing / electronic invoice linking

| Field | Content |
|-------|---------|
| Topic | آلية الربط الالكتروني للفواتير / approved accounting software / EVC portal |
| Primary references | GCTF / MoF notices: Decision **1019** dated **8/10/2024** (transmission windows by taxpayer category); Decision **638ق.م** **21/5/2024** (Aleppo subset mandate example); MoF note **27/6/2024** on **65** tax-approved accounting programs + `evc.gov.sy` PDF issuance; Decision **2285/ق.و** **31/12/2024** (waiver of certain e-link violations through end-2024). Secondary press (Arab News Jul 2025) reports draft reforms including mandatory e-invoicing/QR **proposed** for early 2026 — **not treated as enacted law here**. |
| Confidence | Electronic linking regime **FRAMEWORK-VERIFIED** as an existing tax-administration mechanism; **Daftar mandate CONDITIONALLY APPLICABLE / UNVERIFIED** (depends on directorate decisions, taxpayer category, activity). |
| Required confirmation | TAX-EINV-1 — whether Daftar is currently obligated; whether Odoo must be certified; API vs portal workaround |

**Design implication:** Do **not** build an e-invoice connector in Phase 1. Track as optional future integration after legal confirmation.

### 3.11 Stamp duty (رسم الطابع)

| Field | Content |
|-------|---------|
| Topic | Stamp duty on contracts and documents |
| Primary references | Legislative Decree No. **44 of 2005**; GCTF implementing instructions |
| Confidence | **FRAMEWORK-VERIFIED**; Daftar document set **CONDITIONALLY APPLICABLE** |
| Accounting | Usually expense or prepaid when paid; rarely an `account.tax` on every invoice — adviser decides TAX-STAMP-1 |

---

## 4. Odoo 20 Community tax capabilities (source-verified)

**Inspection date**: 2026-11-26  
**Paths**: `addons/account/models/account_tax.py`, `partner.py` (fiscal position), `company.py` (locks), `account_report.py`, `data/account_reports_data.xml`  
**Enterprise module `account_reports`**: **absent** from this Community tree (0 matches).

### 4.1 Models and fields

| Object | Community? | Role |
|--------|------------|------|
| `account.tax` | Yes | Tax masters: `type_tax_use` (sale/purchase/none), `amount_type` (percent/fixed/division/group), `amount`, `price_include_override`, `include_base_amount`, `is_base_affected`, `tax_exigibility` (on_invoice / on_payment), `country_id`, `tax_group_id`, `tax_scope`, tracking via `mail.thread` |
| `account.tax.group` | Yes | Display grouping on documents; country-scoped |
| `account.tax.repartition.line` | Yes | Invoice/refund × base/tax distribution; `factor_percent`; `account_id`; `tag_ids` (tax grids); `use_in_tax_closing` |
| `account.account.tag` | Yes | Tax grids when `applicability='taxes'` |
| `account.fiscal.position` | Yes | Partner tax/account mapping; `foreign_vat`; domestic detection |
| `account.fiscal.position.account` | Yes | Account remaps |
| Invoice computation | Yes | Embedded in `account.move` / tax computation helpers in `account_tax.py` (large CE engine) |
| Cash basis | Yes | Company `tax_exigibility` flag; transition account; CABA moves |
| Lock dates | Yes | `tax_lock_date`, plus `fiscalyear_lock_date`, `sale_lock_date`, `purchase_lock_date`, `hard_lock_date` on `res.company` |
| `account.report` + Generic Tax Report **data** | Yes | Definitions in `account_reports_data.xml` (“Generic Tax report” + Account>Tax / Tax>Account variants) |
| Interactive Enterprise tax closing / return UI | **No** | Requires Enterprise `account_reports` (absent) |

### 4.2 What Community can do well for Daftar

- Configurable sale/purchase taxes, groups of taxes, tax-included/excluded pricing.  
- Multi-line repartition (e.g. recoverable vs expense portion via factor %).  
- Fiscal positions for domestic vs export / special partners (**once** defined).  
- Credit notes / refunds with mirrored repartition.  
- Multi-currency invoices: tax computed in transaction currency, company-currency amounts on AML (native).  
- Tax return lock date to freeze tax-affecting moves after a period.  
- Chatter tracking on tax master changes (including repartition string tracking).

### 4.3 What Community does **not** provide (for Daftar)

- Syrian localization pack / chart / taxes (`l10n_sy*`).  
- Legal Syrian tax return forms or e-invoice API.  
- Enterprise tax report runner / tax closing wizard product.  
- Payroll statutory engine (`hr_payroll*` absent).  
- Automatic corporate income tax computation.

### 4.4 Installed configuration vs source capability

| Item | Source capability | Runtime on `odoo_20` (docs) |
|------|-------------------|-----------------------------|
| Tax engine code | Present | Engine available with `account` **installed** |
| Daftar Syrian taxes | N/A | **Not** configured / **must not** invent |
| Fiscal country | Field exists | Likely still generic/US assumption from `generic_coa` — **C-TAX-2 open**; runtime value UNVERIFIED this task |
| Tax accounts 131000/251000/252000 | In CoA inventory | Present as **REVIEW** placeholders |

---

## 5. Proposed tax architecture (configuration design — inactive until approval)

### 5.1 Configuration layers

```text
Legal sign-off (C-TAX-1/2, TAX-*) 
    → Fiscal country = Syria (res.company.account_fiscal_country_id)
    → Tax groups (management labels)
    → account.tax masters (only approved taxes)
    → Repartition → CoA tax accounts + tags
    → Fiscal positions (partner/product mapping)
    → Product/partner defaults
    → Period reports + lock dates
```

**Pilot watermark:** Until sign-off, any UAT taxes must be labeled **“management pilot — not statutory”** and excluded from production claims.

### 5.2 Tax definition template (data fields — values blank until approved)

| Field | Guidance |
|-------|----------|
| Name / invoice label | Arabic + English per C-AR-1 |
| `type_tax_use` | `sale` / `purchase` / `none` (children) |
| `amount_type` / `amount` | From signed adviser sheet only |
| Price include | Company default + per-tax override |
| Exigibility | Default `on_invoice` unless adviser requires cash basis |
| Repartition invoice/refund | Base line + tax line(s); accounts from §6 |
| Tags | Optional management grids; statutory grids only after form mapping |
| Fiscal positions | Map domestic ↔ exempt/export/special **after** C-TAX-2 |

### 5.3 Multiple taxes

Native **group of taxes** and sequence / `include_base_amount` support stacked taxes if legally required. Do not stack speculative duties.

### 5.4 Customer invoices / vendor bills

| Flow | Design |
|------|--------|
| Customer invoice | Sale taxes on lines → output liability (e.g. **251000**) + AR gross |
| Vendor bill | Purchase taxes → recoverable (**131000**) and/or expense (non-recoverable factor) + AP |
| Credit notes | Native refund repartition (reverse tax) |
| Down payments | Follow ADV-CUST-1 (**212000**); tax on DP **only** if adviser requires (TAX-DP-1) |

### 5.5 Withholding & payroll deductions

| Mechanism | When to use |
|-----------|-------------|
| `account.tax` purchase withholding pattern | If commercial WHT confirmed (TAX-WHT-1) |
| Payroll run components → **230100/230200** | Salary tax + social insurance (ADR-016) |
| Misc JE | Corporate income tax accrual; stamp duty batches; adjustments |

### 5.6 Tax-inclusive vs exclusive

Use company `account_price_include` + per-tax `price_include_override`. Construction/IT quotes often tax-exclusive — confirm commercially (TAX-PRICE-1).

### 5.7 Adjustments and reversals

- Credit notes for invoice corrections.  
- Misc journal for tax authority settlements, penalties, and out-of-period adjustments (Controller only; W-LOCK-1).  
- Avoid silent AML edits after `tax_lock_date`.

### 5.8 USD / SYP handling

| Rule | Design |
|------|--------|
| Company currency | USD (ADR-008) |
| Taxable documents in SYP | Native conversion at document rate; tax AML hold company-currency balance |
| Statutory SYP packs | Export/convert from posted AML + rate evidence — **do not** revalue historical tax with today’s rate for filings (align reports design) |
| Payroll FX for wage tax | Adviser rule (TAX-FX-PAY-1); separate from management FX gain/loss **441000/641000** |

### 5.9 Audit trail

- Tax master chatter (`mail.thread` on `account.tax`).  
- Posted moves immutable except reverse/credit.  
- Supporting document register (§8.6).  
- Configuration change log export for audits (management).

### 5.10 Activation policy

**Forbidden without Legal Sign-off Gate (§12):** setting live rates, assigning default taxes on products used in production, enabling fiscal positions that change invoice tax, claiming statutory compliance.

---

## 6. Chart of Accounts mapping (tax-related)

Working Preserve+Add codes from [CHART_OF_ACCOUNTS_DESIGN.md](CHART_OF_ACCOUNTS_DESIGN.md). All REVIEW until C-TAX-1.

| Code | Proposed role | Collision / notes |
|------|---------------|-------------------|
| **131000** | Recoverable / input tax (asset) | EXISTING; rename candidate |
| **132000** | Tax receivable (other) | EXISTING; use only if adviser distinguishes from 131000 |
| **251000** | Output / collected tax | EXISTING |
| **252000** | Taxes payable (authority control / CIT / settlement) | EXISTING; type REVIEW (`liability_payable` vs current) |
| **230100** | Employee statutory deductions payable | Payroll — not invoice VAT |
| **230200** | Employer statutory contributions payable | Payroll |
| **630000** | Salary / employer statutory expense (policy PAY-ER-1) | May share with wages |
| Optional NEW | Only if adviser needs distinct duty payable vs CIT vs stamp | Must be free codes; **no** inventing statutory code scheme |

**Collisions to avoid:**

- Do not post output tax to **212000** (customer prepayments).  
- Do not post payroll withholdings to **251000**.  
- Do not reuse **101300** PoS AR for tax.  
- Income tax expense should **not** hit revenue accounts **411–413**.

Ideal migrate-only bands (113–116 tax assets, 231 tax liabilities) remain **C-NUM-1** only.

---

## 7. Illustrative accounting entries

> **HYPOTHETICAL EXAMPLES ONLY.** Amounts and tax % are **not** Syrian legal requirements and **must not** be configured as Daftar rates. Currency USD for management books.

### 7.1 Customer invoice with configured tax (example)

Facts (illustrative): Service fee 1,000; configured sale tax 10% → tax 100; total 1,100.

| Account | Debit | Credit |
|---------|------:|-------:|
| 121000 Trade Receivables | 1,100 | |
| 411000 AE Revenue *(example)* | | 1,000 |
| 251000 Output / Collected Tax | | 100 |

### 7.2 Vendor bill — recoverable vs non-recoverable (example)

Facts: Expense 500; purchase tax 50 of which 40 recoverable / 10 non-recoverable (repartition factors).

| Account | Debit | Credit |
|---------|------:|-------:|
| 612000 Rent *(example expense)* | 510 | |
| 131000 Recoverable Input Tax | 40 | |
| 211000 Trade Payables | | 550 |

*(If entire tax non-recoverable, debit expense 550; no 131000.)*

### 7.3 Withholding tax on vendor payment (example)

Facts: Bill 1,000 net of illustrative 5% WHT payable to authority; vendor net 950.

| Account | Debit | Credit |
|---------|------:|-------:|
| Expense / Asset | 1,000 | |
| 211000 Trade Payables | | 950 |
| 252000 Taxes Payable *(WHT)* | | 50 |

Settlement: Dr 252000 / Cr Bank when remitted.

### 7.4 Tax settlement (example)

| Account | Debit | Credit |
|---------|------:|-------:|
| 251000 Output Tax | 100 | |
| 131000 Input Tax | | 40 |
| 252000 Taxes Payable / Bank | | 60 |

*(Netting method is policy — TAX-SETTLE-1.)*

### 7.5 Tax refund / credit note (example)

Customer credit note reversing §7.1:

| Account | Debit | Credit |
|---------|------:|-------:|
| 411000 Revenue | 1,000 | |
| 251000 Output Tax | 100 | |
| 121000 Receivables | | 1,100 |

### 7.6 Multi-currency tax transaction (example)

SYP invoice at rate 1 USD = 10,000 SYP (illustrative only): line 10,000,000 SYP + tax 1,000,000 SYP.

| Account | Debit (USD) | Credit (USD) |
|---------|------------:|-------------:|
| 121000 AR | 1,100 | |
| Revenue | | 1,000 |
| 251000 Output Tax | | 100 |

AML store SYP amounts + rate; company currency as above. FX differences arise on **payment**, not on inventing a second tax base — unless adviser mandates statutory re-measure (TAX-FX-1).

### 7.7 Payroll statutory (cross-link; illustrative)

See [PAYROLL_AND_EMPLOYEE_ACCOUNTING_DESIGN.md](../04-domains/PAYROLL_AND_EMPLOYEE_ACCOUNTING_DESIGN.md) — Dr expense / Cr **230000** + **230100** + **230200**; remittance clears statutory payables. Rates TBD.

---

## 8. Reports and compliance design

### 8.1 Tax transaction ledger

| Item | Design |
|------|--------|
| Source | Posted AML with `tax_line_id` / tax tags / tax accounts 131/251/252 |
| Grain | Move line + partner + tax + currency + rate + analytic |
| Native | Journal Items / Tax filters |
| Custom | Optional `daftar_account_reports` extract — **management** |

### 8.2 Tax summary by period

Group by tax, tax group, direction (sale/purchase), period. Community Generic Tax Report **definitions** may inspire layout; **do not** treat as Syrian return.

### 8.3 Tax payable / receivable reconciliation

| Control | Check |
|---------|-------|
| REC-TAX-01 | Σ 251000 − Σ 131000 ≈ expected net before settlement |
| REC-TAX-02 | 252000 subledger (CIT/WHT/other) agrees adviser schedule |
| REC-TAX-03 | Payroll **230100/230200** excluded from invoice-tax REC unless intentionally combined |
| REC-TAX-04 | After remittance, open tax liabilities match unpaid declarations |

### 8.4 Invoice tax audit trail

Invoice PDF + posted move + tax line details + partner tax ID + fiscal position used. Credit notes linked.

### 8.5 Tax configuration change log

Export chatter / tracking values on `account.tax` (amount, repartition, accounts). Restrict write to Accounting Admin / Controller.

### 8.6 Supporting document register

Maintain register (attachment or DMS later): tax returns filed, remittance receipts, GESS payment proofs, stamp receipts, e-link acknowledgements if any. Retention years = adviser (TAX-RET-1).

### 8.7 Statutory filing export

| Status | Note |
|--------|------|
| Pending confirmation | Form layouts, XML/CSV, Arabic captions |
| Interim | CSV/XLSX extracts from tax ledger for adviser |
| Claim restriction | **No** assertion that Generic Tax Report = Syrian compliance (RPT-TAX-1) |

---

## 9. Native versus custom development decision

| Need | Decision |
|------|----------|
| Compute & post invoice/bill taxes | **Native only** |
| Fiscal positions | **Native only** |
| Management tax extracts | Prefer AML pivots → then `daftar_account_reports` tax section |
| Syrian return forms / grids | Custom **only after** signed form mapping (TAX-MOD-1 = defer) |
| E-invoice linking API | Custom **only if** TAX-EINV-1 confirms obligation and portal workaround insufficient |
| Payroll statutory | `daftar_payroll_accounting` (already designed) — not a tax localization pack |
| Speculative `l10n_sy` / restore `daftar_account_base` | **Forbidden** |

**Working recommendation (TAX-MOD-1):** **No** Daftar tax localization module in the near roadmap. Reopen only behind verified gap + Legal Sign-off.

---

## 10. Integration with other Daftar designs

| Domain | Link |
|--------|------|
| CoA | Placeholder tax/payroll accounts; C-TAX-*, C-PAY-1, C-LEGAL-1 |
| Payroll | Salary tax + GESS → 230xxx; PAY-* open |
| Assets | FA-TAX-1 / FA-TAXBOOK-1 — management dep ≠ tax dep |
| Advances | ADV-TAX-1 taxable benefit open |
| Reports | RPT-TAX-1; watermark until pack approved |
| Opening balances | MIG-TAX-1 — open invoices with/without tax lines |
| Security | Tax config = Admin/Controller; tax_lock_date ownership with W-LOCK-1 |
| Currency | ADR-008; TAX-FX-* |

---

## 11. Open decisions (tax / statutory)

| Stable ID | Description | Working recommendation | Class | Blocks | Approval |
|-----------|-------------|------------------------|-------|--------|----------|
| **ADR-021** | Adopt this tax architecture design | Accept as design baseline; no rates | Legal + Finance | P1 / GO | proposed |
| **C-TAX-1** | Applicable taxes & rates for Daftar | Adviser sheet only | LEGAL | P1 / GO | open |
| **C-TAX-2** | Fiscal country / positions | Set Syria; no blind `l10n_*` | LEGAL | P1 / GO | open |
| **C-LEGAL-1** | Statutory vs management CoA / SYP pack | Management first; conversion schedules | LEGAL | GO | open |
| **C-PAY-1** | Payroll statutory GL labels | Keep 230xxx REVIEW until named | LEGAL | P8 / GO | open |
| **TAX-SCOPE-1** | Consumption duty applicable to Daftar lines? | Confirm vs Decree 11 tables | LEGAL | P1 / GO | open |
| **TAX-WHT-1** | Non-payroll withholding | Confirm instruments | LEGAL | P4 / GO | open |
| **TAX-STAMP-1** | Stamp duty process | Expense/misc vs tax engine | LEGAL | P4 / GO | open |
| **TAX-EINV-1** | Electronic invoice linking mandate | Confirm directorate decisions | LEGAL | GO | open |
| **TAX-FX-1** | Statutory FX conversion method | Adviser + Central Bank/tax tables | LEGAL | GO | open |
| **TAX-FX-PAY-1** | Wage-tax FX rule | Align PAY-CUR-1 | LEGAL + HR | P8 / GO | open |
| **TAX-SETTLE-1** | Netting output/input vs gross remit | Adviser | FINANCE | P4 / GO | open |
| **TAX-PRICE-1** | Default tax-included pricing | Prefer excluded for B2B pilot | FINANCE | P4 | proposed |
| **TAX-DP-1** | Tax on customer down payments | Adviser | LEGAL | P5 / GO | open |
| **TAX-RET-1** | Record retention years | Adviser | LEGAL | GO | open |
| **TAX-MOD-1** | Build Syrian tax localization module | **Defer** — native first | PRODUCT | — | proposed |
| **RPT-TAX-1** | Statutory tax report pack | Defer forms; management extracts OK | LEGAL | GO | open |
| **MIG-TAX-1** | Tax on opening AR/AP | Depends C-TAX-* | LEGAL | P12 / GO | open |
| **FA-TAX-1** | Tax depreciation | Adviser | LEGAL | GO | open |
| **ADV-TAX-1** | Advances taxable benefit | Adviser | LEGAL | GO | open |

---

## 12. Compliance verification checklist & Legal Sign-off Gate

### 12.1 Compliance verification checklist (pre-configuration)

| # | Check | Owner | Status |
|---|-------|-------|--------|
| CV-01 | Daftar legal form, tax file number, financial directorate identified | Legal / Finance | open |
| CV-02 | Income-tax assessment category confirmed | Tax adviser | open |
| CV-03 | Decree 11 consumption-duty tables mapped to Daftar catalog | Tax adviser | open |
| CV-04 | Non-payroll WHT obligations listed with articles | Tax adviser | open |
| CV-05 | Current salary-tax brackets & exemption (post Decree 30/2023+) | Tax adviser | open |
| CV-06 | GESS registration & contribution base/rates confirmed | HR + Legal | open |
| CV-07 | Stamp duty document matrix | Legal | open |
| CV-08 | E-invoice / electronic linking applicability (TAX-EINV-1) | Tax adviser | open |
| CV-09 | Statutory presentation currency & FX tables (TAX-FX-1) | Tax adviser | open |
| CV-10 | Filing calendar (income, payroll lists, consumption duty, stamp) | Tax adviser | open |
| CV-11 | Record retention period (TAX-RET-1) | Legal | open |
| CV-12 | Tax vs accounting depreciation differences (FA-TAX-1) | Tax adviser | open |
| CV-13 | Invoice mandatory fields / Arabic captions (C-AR-1) | Legal | open |
| CV-14 | CoA tax account rename/type approvals (131/251/252/230xxx) | Finance | open |
| CV-15 | Written “not applicable” list for taxes researched but excluded | Tax adviser | open |

### 12.2 Legal Sign-off Gate (hard block)

**Gate ID:** GATE-TAX-LEGAL-1  
**Blocks:** Production tax activation, statutory compliance claims, GO phase, MIG-TAX-1 production load with tax lines presented as compliant.

**Required signatures:**

| Role | Signs that… |
|------|-------------|
| External Syrian tax adviser / CPA | Applicable regime sheet (taxes, rates, bases, calendars) is correct for Daftar as of stated date |
| Company legal counsel | Employment/social/stamp/e-invoice conclusions accepted |
| Finance Controller | CoA mappings & settlement process accepted |
| Managing Director (or delegate) | Authorization to configure production taxes |

**Explicit non-goals of this gate:** approving management CoA wholesale (still ADR-012 / KI-015); approving payroll product build without PAY-*; claiming Odoo Community is a certified Syrian e-invoicing suite without TAX-EINV-1.

**Until gate passes:** watermark all tax UAT; keep rates out of production DB; KI-004 remains open.

---

## 13. Implementation blueprint touchpoints (future — not executed)

| Phase | Tax-related work |
|-------|------------------|
| P1 | After GATE-TAX-LEGAL-1 **or** explicit management-only watermark: fiscal country, placeholder accounts rename, **no** unverified rates |
| P2 | Restrict tax config rights; tax_lock_date SOP |
| P4 | Invoice/bill tax pilot only with approved taxes |
| P8 | Payroll statutory components from signed rates |
| P10 | Management tax ledger/summary in `daftar_account_reports`; statutory pack only if RPT-TAX-1 approved |
| P12 | MIG-TAX-1; GATE-TAX-LEGAL-1 required for GO |

---

## 14. Testing / UAT ideas (design only)

| ID | Scenario | Expect |
|----|----------|--------|
| T-TAX-01 | Invoice without tax (pre-approval) | Posts; watermark |
| T-TAX-02 | Invoice with approved sale tax | Balanced; 251000 |
| T-TAX-03 | Bill recoverable/non-recoverable split | 131000 + expense factors |
| T-TAX-04 | Credit note reverses tax | 251000 debit |
| T-TAX-05 | SYP invoice tax company-currency | Rate stored; USD balances |
| T-TAX-06 | tax_lock_date blocks prior-period tax move | Native lock |
| T-TAX-07 | Tax master rate change tracked in chatter | Audit trail |
| T-TAX-08 | Payroll statutory not double-posted as invoice tax | Separate 230xxx |
| T-TAX-09 | Generic Tax Report ≠ filing claim | Process control |
| T-TAX-10 | Unapproved rate cannot be marked production | Gate checklist |

---

## 15. Document history

| Date | Change |
|------|--------|
| 2026-11-26 | Initial Syrian tax & statutory accounting design: legal topic research with sources/confidence; Community tax engine source verification; architecture; illustrative JEs; reports; native-first decision; compliance checklist & Legal Sign-off Gate; ADR-021 proposed. **Not** finance/legal-approved. Documentation only; no rates activated; `daftar_account_base` not restored. |
