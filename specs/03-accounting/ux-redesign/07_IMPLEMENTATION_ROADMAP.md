# 07 — Prioritized Implementation Roadmap

**Feature ID:** F04 (UI redesign track) · touch F02 menus · F10 menu dedupe · F05/F08 menu placement only  
**Owner authorized autonomous UX execution 2026-12-05** (`00_OWNER_DECISIONS.md`).  
**DB:** `odoo_20` · backup before each impactful `-u` · no learn-DB · no core patches.

---

## Phase 0 — Design gate

| Item | Status |
|------|--------|
| UX audit + IA + roles + DS + wireframes + mapping + AC | **Done** |
| Owner decisions | **Accepted** (autonomous build authorized) |

---

## Phase 1 — Foundation (IA + Design System tokens) — **DONE 2026-12-05**

| Step | Work | Status |
|------|------|--------|
| 1.1 | SCSS tokens + shared components | **Done** |
| 1.2 | De-duplicate تقارير الدفتر app | **Done** |
| 1.3 | Restructure menus | **Done** |
| 1.4 | Soft-hide native Invoicing for clerks | **Done** |
| 1.5 | Arabic admin under Daftar الإدارة | **Done** |

Evidence: `09_IMPLEMENTATION_EVIDENCE_2026-12-05.md`

---

## Phase 2 — Role-based الرئيسية + navigation ACL — **DONE 2026-12-05**

| Step | Work | Status |
|------|------|--------|
| 2.1 | UI visibility groups | **Done** |
| 2.2 | Menu group_ids force-fix | **Done** |
| 2.3 | Role dashboard blocks | **Done** |
| 2.4 | Rename → الرئيسية | **Done** |
| 2.5 | Unit tests | **19/19 PASS** |

---

## Phase 3 — Daily ops form simplification

| Step | Work | Priority |
|------|------|----------|
| 3.1 | Customer invoice → SimpleForm + list-default + clerk copy | P0 |
| 3.2 | Vendor bill parity | P0 |
| 3.3 | Payment forms (in/out) + bank/cash method UX | P0 |
| 3.4 | Office expense simple form polish | P1 |
| 3.5 | Advance + payroll copy/DEV banners (no logic change) | P1 |
| 3.6 | Credit notes / refunds label pass | P2 |
| 3.7 | Collapse tax/analytic by default for clerks | P1 |

**Exit:** Clerk completes invoice path without seeing JE/CoA; confirm dialogs plain Arabic.

---

## Phase 4 — Treasury consolidation + states

| Step | Work |
|------|------|
| 4.1 | Merge treasury menus to 3 task entries |
| 4.2 | Unmatched-first list + filters |
| 4.3 | Match wizard microcopy |
| 4.4 | Standardize empty/success banners on payment & match |

**Exit:** Treasury user clears unmatched queue from اليوم without hunting five menus.

---

## Phase 5 — Consistency sweep + a11y

| Step | Work |
|------|------|
| 5.1 | Apply tokens to reports wizards / partners / JE lists |
| 5.2 | Contrast + focus pass on Daftar classes |
| 5.3 | RTL check ar + en language |
| 5.4 | UAT script update (employee journeys) |
| 5.5 | Regression: existing automated tests still PASS |

**Exit:** Owner UAT sign-off on UX criteria (§08) — still **not** finance/legal GO.

---

## Explicitly deferred (not in redesign)

- F06 assets · F07 inventory · F09 budgets · F11 dashboards · F12 cutover  
- Full F05/F08 legal/Pay-Split  
- OWL rewrite of dashboard  
- New report types / Excel export  
- Changing ACL power of native groups  

---

## Suggested owner command after approval

| Say | Effect |
|-----|--------|
| `وافق تصميم UX` / `نفذ Phase 1 للواجهات` | Start roadmap Phase 1 only |
| `كمل UX` | Next unfinished redesign phase |
| `وين وصلنا؟` | Status including this track |

Do **not** silently mix UAT bugfixes with redesign phases without labeling.
