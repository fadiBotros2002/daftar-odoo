# Document Management & Accounting Archive Design — Daftar

**Status**: `design` proposal — **NOT finance/legal/IT-security-approved**  
**Date**: 2026-11-28  
**Scope**: Documentation only — no modules, installs, DB/config changes, commits, or restore of `daftar_account_base`  
**Engine**: Odoo 20 Community `ir.attachment` + `mail.thread` / `mail.activity` (native-first)  
**Related**: [SECURITY_PERMISSIONS_AND_AUDIT_DESIGN.md](SECURITY_PERMISSIONS_AND_AUDIT_DESIGN.md), [BUSINESS_WORKFLOWS.md](../01-overview/BUSINESS_WORKFLOWS.md), [SYRIAN_TAX_AND_STATUTORY_ACCOUNTING_DESIGN.md](../03-accounting/SYRIAN_TAX_AND_STATUTORY_ACCOUNTING_DESIGN.md), [OPENING_BALANCES_AND_DATA_MIGRATION_DESIGN.md](OPENING_BALANCES_AND_DATA_MIGRATION_DESIGN.md), [BANK_RECONCILIATION_AND_TREASURY_DESIGN.md](BANK_RECONCILIATION_AND_TREASURY_DESIGN.md), ADR-023  

---

## 0. Design principles

1. Prefer **native** attachments, chatter, and activities on accounting and domain records.  
2. Do **not** depend on Enterprise Documents, OCR, Digitize, or automated extraction packs.  
3. Do **not** build a parallel binary storage engine unless a demonstrated gap remains after native pilot.  
4. Distinguish **application controls** (ACL, SOP, soft restrict) from **legally compliant immutable archival** — the latter is **not** claimed for Community Odoo without legal sign-off (align SEC-AUDIT-1).  
5. Retention periods are **configurable**; statutory durations require local legal confirmation (DOC-LEGAL-1 / TAX-RET-1).  
6. CoA and financial policies remain **unapproved**; this design does not approve them.  
7. Never restore `daftar_account_base` (ADR-010).

---

## 1. Native Community capabilities (source-verified)

### 1.1 Present in Community tree

| Capability | Location / model | Notes |
|------------|------------------|-------|
| Binary / URL attachments | `ir.attachment` (`odoo/addons/base/models/ir_attachment.py`) | `type` = binary \| url; `raw` / `db_datas` / `store_fname` |
| File vs DB storage | `_file_write` / `_file_read`; filestore under `data_dir` | SHA1 `checksum`; optional GC of orphan files |
| Link to any record | `res_model` + `res_id` (+ optional `res_field`) | Index `(res_model, res_id)` |
| Access control | `check` / `res_access_read` / `res_access_write` | Access follows **parent record** ACL; orphan attachments → creator or system |
| Public / token access | `public`, `access_token`, `_can_return_content` | Portal/share patterns; tokens `groups=base.group_user` for field |
| ACL CSV | `base/security/ir.access.csv` | Public read domain; write via `res_access_write` |
| Chatter | `mail.thread` | Messages + attachments on post |
| Main attachment | `mail.thread.main.attachment` | `message_main_attachment_id` |
| Activities | `mail.activity` + `mail.activity.mixin` | Deadlines / to-dos on documents |
| Accounting moves | `account.move` inherits `mail.thread.main.attachment`, `mail.activity.mixin` | Source: `account_move.py` |
| Invoice PDF attachment | `invoice_pdf_report_id` / `invoice_pdf_report_file` | Generated on send/print flows |
| Import source file | `import_source_attachment_id` | Optional retained import blob |
| Payment / statement PDFs | Account QWeb reports | Native report attachments when printed/sent |

### 1.2 Absent / do not assume

| Feature | Status |
|---------|--------|
| Enterprise **Documents** app (`documents`) | **Absent** from this Community addons tree |
| OCR / bank statement extract / invoice digitize | Upsell / Enterprise-oriented — not a Community dependency |
| WORM / legally immutable store | **Not** provided by `ir.attachment` (unlink possible with ACL) |
| Ministry-approved electronic commercial books | Legal/process — **not** an Odoo feature (see §5) |
| Full attachment version tree UI | Native overwrite/replace only; no first-class DMS versioning product |

### 1.3 Source vs runtime

| Layer | Status |
|-------|--------|
| Source models/ACL | Verified in Community tree |
| Filestore path / backup practice on Daftar servers | Filestore path **observed** under local AppData `data_dir` for `odoo_20` (2026-11-28 read-only); **formal backup/restore drills still open** (DOC-BK-1 → [BACKUP_AND_DISASTER_RECOVERY_DESIGN.md](../05-infrastructure/BACKUP_AND_DISASTER_RECOVERY_DESIGN.md)) |
| Which domain models currently inherit `mail.thread` on `odoo_20` install set | Partially known (`account` yes; HR/stock/purchase often **uninstalled** — KI-012/KI-019) |

---

## 2. Business requirements

| ID | Requirement | Priority |
|----|-------------|----------|
| BR-DOC-01 | Attach supporting files to invoices, bills, payments, statements, POs, advances, assets, inventory, payroll, projects, tax filings, migration packs | Must |
| BR-DOC-02 | Categories + minimum checklist by document type | Must |
| BR-DOC-03 | Access follows accounting/HR SoD (payroll confidential) | Must |
| BR-DOC-04 | Restrict careless deletion after post/approve | Must |
| BR-DOC-05 | Configurable retention hints + legal register | Must |
| BR-DOC-06 | Missing-document and expiry reports | Should |
| BR-DOC-07 | Backup/restore of filestore + DB attachments | Must |
| BR-DOC-08 | No Enterprise Documents dependency | Must |

**Out of scope:** full ECM/DMS product clone; claiming Syrian court-admissible electronic book status without DOC-LEGAL-1; OCR automation.

---

## 3. Document architecture (native-first)

### 3.1 Storage model

```text
Business record (account.move, account.payment, purchase.order, …)
        │
        ├── ir.attachment (res_model, res_id)     ← primary store
        ├── mail.message + attachment_ids        ← chatter evidence
        └── mail.activity                        ← “upload missing docs” tasks
```

Optional thin registry (`daftar.document.requirement` / checklist) **references** attachments; it does **not** duplicate binary blobs.

### 3.2 Categories (working taxonomy)

| Code | Category | Typical parent models | Sensitivity |
|------|----------|----------------------|-------------|
| DOC-INV-CUST | Customer invoice / CN PDF + external evidence | `account.move` out_* | Normal |
| DOC-INV-VEND | Vendor bill / CN + supplier tax invoice scan | `account.move` in_* | Normal |
| DOC-PAY | Payment voucher / receipt / remittance advice | `account.payment` | Normal |
| DOC-BANK | Bank statement PDF / recon pack | `account.bank.statement` / period close folder | Normal |
| DOC-PO | Purchase order / contract / bid | `purchase.order` / partner | Normal–High |
| DOC-ADV | Advance request / settlement / repayment proof | `daftar.employee.advance` (when live) | High |
| DOC-EXP | Expense receipts | `hr.expense` | Normal–High |
| DOC-PAYROLL | Payslip register, bank file, statutory lists | Payroll run / employee | **Confidential** |
| DOC-FA | Asset invoice, title, disposal/sale evidence | Asset register / bill | Normal–High |
| DOC-STK | GRN / delivery note / adjustment count sheet | `stock.picking` / inventory | Normal |
| DOC-PROJ | Project contract, variation, acceptance | `project.project` / analytic | Normal–High |
| DOC-TAX | Tax return, remittance, stamp, GESS proofs | Period close / company | High |
| DOC-MIG | Opening TB, subledger extracts, cutover sign-off | Migration pack (attachments on misc JE / folder record) | High |
| DOC-CORP | Commercial register, licenses, MoM | Company / DMS folder | High |

### 3.3 Metadata (native + optional custom)

| Field | Native? | Notes |
|-------|---------|-------|
| Filename, mimetype, size, checksum | Native `ir.attachment` | Integrity fingerprint (not legal seal) |
| Linked record | `res_model` / `res_id` | Primary link |
| Description | Native | Free text / category tag in description SOP |
| Creator / dates | Native | Audit who uploaded |
| Category code | **Custom optional** | Many2one/selection on thin registry or `description` convention until module |
| Document date / expiry | **Custom optional** | Contracts, licenses |
| Retention class | **Custom optional** | Maps to §5 classes |
| Version label | SOP / custom | “v2 replaces v1” note in chatter |
| Legal hold | **Custom optional** | Block purge when litigation (DOC-HOLD-1) |

### 3.4 Numbering

| Approach | Recommendation |
|----------|----------------|
| Rely on parent sequence (invoice number, payment name, PO name) | **Default** |
| Separate company-wide DMS number | Only if DOC-NUM-1 approved; do not invent statutory numbering |

### 3.5 Lifecycle states (working)

| State | Meaning | Enforcement |
|-------|---------|-------------|
| `draft` | Uploaded on draft record | Freely replace/unlink per ACL |
| `active` | Supporting posted/approved record | Soft-delete restricted (policy) |
| `superseded` | Replaced by newer file; keep old if retention requires | Chatter note + optional flag |
| `archived` | Past operational use; retain per class | Hide from default views |
| `purged` | Physically removed after retention + approval | Rare; dual control (DOC-PURGE-1) |

Native Odoo has no first-class attachment lifecycle enum — implement via **SOP** first; thin custom flags if P4+ proves need (DOC-MOD-1).

### 3.6 Version history

1. Prefer **chatter**: “Replaced bank statement PDF — see attachment X”.  
2. Keep prior binary if retention class still open (do not unlink).  
3. Optional custom `previous_attachment_id` only if auditors require structured chain.

---

## 4. Document workflows by domain

### 4.1 Customer & supplier invoices (WF-DOC-INV)

| Step | Actor | Evidence |
|------|-------|----------|
| Draft invoice/bill | Accountant | Optional draft PDF |
| Before post (policy) | Accountant | Vendor tax invoice scan / customer PO ref attachment when required |
| After post / send | System / user | Native `invoice_pdf_report_id` |
| Credit notes | Accountant | Linked CN + original invoice reference in chatter |

### 4.2 Receipts & payment vouchers (WF-DOC-PAY)

Attach remittance advice, cash receipt, or bank transfer proof on `account.payment`. Align SoD-PAY-1 (approver ≠ payer for material amounts).

### 4.3 Bank statements & recon (WF-DOC-BANK)

Attach bank PDF to `account.bank.statement` (or period close misc entry). Month-end recon pack (WF-TREAS-001) stored as DOC-BANK + DOC-MIG-style sign-off PDF.

### 4.4 Purchase orders & contracts (WF-DOC-PO)

PO PDF + signed contract on `purchase.order` / partner. Expiry date on contract → DOC-EXPIRY report.

### 4.5 Advances & expenses (WF-DOC-ADV)

Mandatory attachments for advance issue/settlement (align ADV / SEC BR-SEC-08). Expense lines: receipt images on `hr.expense`.

### 4.6 Payroll confidentiality (WF-DOC-PAYROLL)

| Rule | Design |
|------|--------|
| Store on payroll run / employee records with HR groups only | Align payroll security design |
| Never put wage registers on public attachments | `public=False`; no portal token |
| Exports | Same ACL as wage fields (R10/R8) |

### 4.7 Fixed assets (WF-DOC-FA)

Capitalization invoice + title; disposal/impairment **mandatory** attachments (FA-DOC-1).

### 4.8 Inventory receiving (WF-DOC-STK)

GRN / vendor DN on picking or bill. Count sheets for adjustments.

### 4.9 Project contracts (WF-DOC-PROJ)

Contract, variations, acceptance certificates on project; link billing invoices via chatter.

### 4.10 Tax & statutory (WF-DOC-TAX)

Filing pack per period: return PDF, payment proof, stamp, GESS — tax design §8.6. Retention → TAX-RET-1 / DOC-LEGAL-1.

### 4.11 Opening balances / migration (WF-DOC-MIG)

Store TB extracts, aged AR/AP, bank confirmations, inventory counts, asset register, sign-off checklist as attachments on opening move and/or a dedicated migration checklist record (native attachments; no custom storage). Align A-MIG-* evidence.

---

## 5. Retention and legal compliance

### 5.1 Confidence tags

| Tag | Meaning |
|-----|---------|
| **FRAMEWORK-VERIFIED** | Cited from primary law text available to this task |
| **CONDITIONALLY APPLICABLE** | Law exists; Daftar fit needs adviser |
| **UNVERIFIED** | Not established for Daftar; do not hard-code as policy |

### 5.2 Syrian research (authoritative sources)

| Topic | Finding | Source | Confidence | Daftar action |
|-------|---------|--------|------------|-------------|
| Commercial books retention | Trader must keep commercial books **ten years after closing** | Commercial Code **Law 33/2007** Art. **19**(1) — [parliament.gov.sy](http://parliament.gov.sy/arabic/eindex.php?cat=4864&nid=4864&node=55114&pm=1&print=1); also WIPO Lex | **FRAMEWORK-VERIFIED** for *commercial books* | Baseline for journal books / mandatory commercial books class |
| Electronic copy of books | Allowed for institutions **designated** by Minister of Economy & Trade; electronic means **approved** by Ministry; copy has force of original | Law 33/2007 Art. **19**(2) | **CONDITIONALLY APPLICABLE** — Daftar designation & approved means **UNVERIFIED** | DOC-ELEC-1 legal sign-off before claiming e-archive equivalence |
| Electronic accounting | Permitted per executive instructions of Ministry | Law 33/2007 Art. **22** | **FRAMEWORK-VERIFIED** existence; instructions content **UNVERIFIED** | Adviser to confirm operative instructions |
| Correspondence | Keep and organize received correspondence and copies of sent | Law 33/2007 Art. **16**(2) | **FRAMEWORK-VERIFIED** duty; duration not separately stated as “10 years” for all mail | Map contracts/letters to retention classes with legal advice |
| Employee personal file | Keep file **at least one year** after employment contract ends; access only to legally authorized persons | Labor Law **17/2010** Art. **91** — [parliament.gov.sy](http://parliament.gov.sy/arabic/index.php?cat=4598&node=5589); WIPO Lex | **FRAMEWORK-VERIFIED** minimum for *worker files* | HR class ≥ 1 year post-termination; may keep longer by policy |
| Tax return retention years | Broader tax archive period | — | **UNVERIFIED** (TAX-RET-1) | Do not invent |
| Whether Odoo filestore = Ministry-approved e-books | — | — | **UNVERIFIED** | Never claim without DOC-LEGAL-1 |

### 5.3 Configurable retention classes (working — not legal approval)

| Class | Illustrative purpose | Working default hint | Legal status |
|-------|----------------------|----------------------|--------------|
| RET-BOOKS | Commercial books / GL exports / TB | **10 years** from period close | Align Art. 19(1); adviser confirms start event |
| RET-TAX | Tax filings & remittance proofs | **Open** until TAX-RET-1 | UNVERIFIED |
| RET-HR | Employee files / payroll | **≥ 1 year** after termination; often longer for payroll tax | Art. 91 minimum; extended period UNVERIFIED |
| RET-CONTRACT | Commercial contracts | Open (often ≥ books baseline) | UNVERIFIED exact |
| RET-BANK | Statements / recon packs | Align books class pending advice | UNVERIFIED exact |
| RET-MIG | Cutover evidence | Align books / permanent pack | Policy |
| RET-HOLD | Litigation / investigation hold | Indefinite until release | DOC-HOLD-1 |

System stores **class + retain_until** as metadata when custom module exists; until then, SOP spreadsheet / Controller calendar.

### 5.4 Explicit non-claims

- Community attachments are **not** proven WORM / court-immutable.  
- SHA1 checksum ≠ qualified electronic signature.  
- Art. 19 electronic route does **not** automatically validate Daftar Odoo storage.

---

## 6. Security and audit

### 6.1 Access model

| Principle | Design |
|-----------|--------|
| Attachment visibility | Inherit parent record ACL (`res_access_read`) |
| Attachment create/unlink | Inherit parent write (`res_access_write`) unless custom restrict |
| Payroll / wage docs | Only HR/payroll groups; Internal Auditor read if granted |
| Public flag | Default **False** for accounting evidence |
| Access tokens | Avoid for confidential classes; revoke on role change |
| API / export | Same groups as UI; no anonymous filestore URLs |
| Journal-level segregation | Optional later (SEC-JRNL-1); not required for single-company pilot |

Align roles R1–R12 from security design; cashiers see payment evidence for their journals; employees see own advances/expenses only.

### 6.2 Deletion and replacement

| Policy | Working recommendation | Native / custom |
|--------|------------------------|-----------------|
| Unlink on **draft** | Allowed for uploader / accountant | Native |
| Unlink on **posted** accounting doc | **Forbidden** without Controller + reason (DOC-DEL-1) | SOP + optional constrain |
| Replace file | Upload new; mark old superseded; chatter | SOP / thin custom |
| Purge after retention | Dual control + legal clearance | Custom wizard optional |

### 6.3 Approval evidence

- Chatter tracking on moves/payments (native).  
- Activity “Attach supporting document” before approve/post when matrix `require_attachment` (SEC approval matrix).  
- Restrictive audit trail / hash on moves — **not** attachment immutability (SEC-AUDIT-1).

### 6.4 Backup and restore

| Item | Requirement |
|------|-------------|
| PostgreSQL dump | Includes `ir_attachment` metadata and `db_datas` if used |
| Filestore directory | Must be backed up with DB (DOC-BK-1) |
| Restore test | Periodic restore drill; verify random attachment checksum |
| Offsite copy | IT policy; encryption at rest **UNVERIFIED** until IT standard |

---

## 7. Native vs custom (`daftar_document_archive`)

### 7.1 Prefer native

- Upload on form attachment widget / chatter.  
- Invoice PDF generation.  
- Activities for missing docs.  
- Record rules via parent models.  
- Filestore + DB backup.

### 7.2 Thin custom — **justified if** DOC-MOD-1 = yes after pilot

Proposed optional module **`daftar_document_archive`** (`design` / conditional):

| Feature | Why not pure SOP |
|---------|------------------|
| Document requirement checklist by model/type | Enforce BR-DOC-02 at scale |
| Block post/approve when required category missing | Automate BR-SEC-08 |
| Category + retention_class + expiry fields | Structured reports |
| Soft-block unlink on posted parents | DOC-DEL-1 |
| Missing / expiring / superseded reports | BR-DOC-06 |
| Legal hold flag | DOC-HOLD-1 |

**Must not:** reimplement filestore; clone Enterprise Documents workspaces; store binaries outside `ir.attachment` without DOC-STORE-1.

### 7.3 External / object storage

Only if DOC-STORE-1 proves filestore scale/HA need (S3-compatible via supported Odoo storage hooks / IT standard). Remains optional architecture note — **not** Phase 1 implementation.

---

## 8. Reports & dashboards

| Report | Source | Acceptance |
|--------|--------|------------|
| Missing supporting documents | Checklist vs attachments on posted records | Zero critical gaps at period lock (exceptions listed) |
| Documents by accounting record | `ir.attachment` grouped by `res_model`/`res_id` | Matches form attachment list |
| Expiring contracts/licenses | Custom expiry ≤ N days | Owner notified via activity |
| Pending documentation approvals | Open `mail.activity` of type “Document” | Ageing list |
| Deleted/replaced attachment audit | Chatter + optional custom log | Sample reconstructible |
| Confidential access test | Payroll attachment denied to AP clerk | ACL evidence |

All operational reports remain **management**; legal archive certification is out of scope.

---

## 9. Testing

| ID | Type | Scenario | Acceptance |
|----|------|----------|------------|
| T-DOC-01 | I | Attach vendor invoice PDF to bill; post | Attachment linked; visible to AP |
| T-DOC-02 | I | Generate customer invoice PDF | `invoice_pdf_report_id` set |
| T-DOC-03 | S | AP clerk cannot read payroll attachment | AccessError |
| T-DOC-04 | S | Portal/public cannot read private accounting file | Denied |
| T-DOC-05 | N | Unlink attachment on posted move without Controller | Blocked (SOP/custom) |
| T-DOC-06 | I | Replace bank statement PDF | Old retained or superseded per policy; chatter note |
| T-DOC-07 | R | Missing docs report at month-end | Matches manual checklist |
| T-DOC-08 | I | Migration pack attachments on opening move | A-MIG evidence complete |
| T-DOC-09 | S | Access token not issued for DOC-PAYROLL | Policy |
| T-DOC-10 | UAT | Backup/restore filestore + DB; checksum match | DOC-BK-1 |
| T-DOC-11 | N | Mark attachment `public=True` on tax pack | Detected / forbidden |
| T-DOC-12 | I | Activity closes when required docs uploaded | Workflow |

---

## 10. Open decisions

| ID | Topic | Options | Working recommendation | Blocks |
|----|-------|---------|------------------------|--------|
| DOC-MOD-1 | Build `daftar_document_archive`? | Defer / thin custom | **Native+SOP first**; thin custom after P4 checklist pain | P2/P4 |
| DOC-LEGAL-1 | Confirm Art. 19 applicability + e-archive | Lawyer | **Mandatory before GO claims** | GO |
| DOC-ELEC-1 | Ministry-approved electronic means | Adviser | Open | GO |
| DOC-DEL-1 | Hard-block unlink on posted | SOP / constrain | Soft SOP pilot → constrain if needed | P4 |
| DOC-NUM-1 | Separate DMS numbering | No / yes | **No** default | Low |
| DOC-HOLD-1 | Legal hold feature | SOP / custom | SOP until litigation volume | Low |
| DOC-STORE-1 | External object storage | Filestore / S3 | Filestore first | Scale |
| DOC-BK-1 | Backup RPO/RTO + restore drills | IT standard | Design in [BACKUP_AND_DISASTER_RECOVERY_DESIGN.md](../05-infrastructure/BACKUP_AND_DISASTER_RECOVERY_DESIGN.md); **drills not yet executed** | P0 / GO |
| TAX-RET-1 | Tax retention years | Adviser | Open — do not invent | GO |
| SEC-AUDIT-1 | Legal weight of trails | Adviser | Do not claim tamper-proof | GO |

---

## 11. Implementation notes (later — not executed)

1. P0: document filestore path + paired DB backup (DOC-BK-1 / ADR-024 BDR design); execute restore drills.  
2. P2/P4: SOP checklists + activities; optional matrix `require_attachment`.  
3. After pilot: DOC-MOD-1 decision for `daftar_document_archive`.  
4. GO: DOC-LEGAL-1 / TAX-RET-1 / DOC-ELEC-1 signed.  
5. Never restore `daftar_account_base`.

---

## 12. Change history

| Date | Change |
|------|--------|
| 2026-11-28 | Cross-link ADR-024 BDR design for DOC-BK-1; note observed local filestore path; drills still open. |
| 2026-11-28 | Initial design: Community attachment/mail source audit; document taxonomy & workflows; security; retention research (Law 33/2007 Art. 19; Labor 17/2010 Art. 91) with UNVERIFIED gaps; native-first + conditional `daftar_document_archive`; tests. **Not** finance/legal-approved. Documentation only. |
