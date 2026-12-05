# F04-UI-4 — Modern Full-Width Daftar Invoice UI (code-only)

**Status:** code ready only — no `-u` yet on `odoo_20`  
**Module:** `daftar_accounting_ui`  
**Version in code:** `20.0.1.6.0`

---

## Design goal applied

Move from a centered paper-like form to a modern full-width RTL layout with clear cards:

1. Page title: **فاتورة عميل جديدة**
2. Customer card: partner selection
3. Invoice details card: date, currency, document number, status
4. Services/products card: invoice lines area
5. Financial summary card: untaxed/tax/total
6. Large **حفظ كمسودة** button

---

## Implementation details

- Kept native model: `account.move` only
- Kept native draft save behavior: `special="save"`
- No OWL/JS; XML + SCSS only
- No changes to posting logic, permissions, taxes, or core modules
- Responsive behavior via media queries (`1200px`, `768px`)
- Existing invoice data remains untouched (including current 500 USD draft)

---

## Changed files

- `views/account_move_views.xml`
  - Reworked form structure into full-width card sections
  - Added explicit modern title/subtitle area
  - Preserved required hidden technical fields
  - Preserved invoice lines and totals fields
  - Added modern **Kanban** view for customer invoices (action `589`) and made it the first view

- `static/src/scss/daftar_invoice_form.scss`
  - Full-width sheet styles
  - Card styling, spacing, stronger input visibility
  - Larger draft button
  - RTL-friendly logical layout and responsive behavior
  - UI-4c: denser responsive Kanban grid to reduce empty screen space

- `__manifest__.py`
  - Version bump to `20.0.1.6.0`
  - Description updated for UI-4/4b/4c

---

## Out of scope (intentionally unchanged)

- No update to DB/module state (`-u` not executed)
- No invoice creation/edit/post/payment operations
- No finance/security/tax workflow changes
