# 04 — Daftar Design System (Arabic-First)

**Purpose:** Unified visual and interaction language for `daftar_*` backend UIs on Odoo 20 Community.  
**References (usability only):** Linear (task queues, keyboard, calm density), Stripe (clear hierarchy, trustworthy forms), Ramp (ops lists, status clarity), Notion (progressive disclosure, readable empty states).  
**Not a clone:** Do not copy purple gradients, Stripe blush, or Notion editorial layouts. Stay operational and Arabic-first inside Odoo shell.

---

## 1. Design principles

1. **Arabic-first, RTL-correct** — labels, order, and reading flow start from the right; use CSS logical properties (`margin-inline`, `padding-inline`, `inset-inline`).  
2. **One primary action per screen** — secondary actions visually quieter.  
3. **Task over ledger** — clerks see work queues; ledgers stay behind accountant gates.  
4. **Consistency over decoration** — fewer cards, less shadow; more alignment and type scale.  
5. **Honesty** — no fake analytics; no sensitive totals on home.  
6. **Native engine respect** — Daftar styles the shell; Odoo posts the move.  
7. **Accessibility** — aim WCAG AA contrast; visible focus; don’t rely on color alone for status.

---

## 2. Foundations

### 2.1 Color tokens (proposed)

Implement later as SCSS variables under `daftar_accounting_ui/static/src/scss/_tokens.scss` (shared via assets).

| Token | Light value | Usage |
|-------|-------------|--------|
| `--daftar-bg` | `#F7F8FA` | App content wash (optional) |
| `--daftar-surface` | `#FFFFFF` | Sheets / panels |
| `--daftar-border` | `#E2E8F0` | Dividers, inputs |
| `--daftar-text` | `#0F172A` | Primary text |
| `--daftar-text-muted` | `#64748B` | Subtitles, hints |
| `--daftar-brand` | `#1D4F91` | Daftar primary (deep blue — professional, not purple) |
| `--daftar-brand-hover` | `#163A6B` | Hover |
| `--daftar-accent` | `#0F766E` | Success / paid (teal, not neon) |
| `--daftar-warning` | `#B45309` | Partial / attention |
| `--daftar-danger` | `#B91C1C` | Unpaid / error |
| `--daftar-info` | `#1E40AF` | Draft / info banners |

Avoid: purple-on-white AI cliché, cream+terracotta editorial theme, glow shadows.

### 2.2 Typography scale

Use Odoo backend font stack (no custom webfont requirement for MVP redesign). Scale:

| Name | Size | Weight | Use |
|------|------|--------|-----|
| Display | 1.5–1.75rem | 700 | Page title only |
| Title | 1.125rem | 700 | Section headers |
| Body | 0.9375–1rem | 400 | Fields, table cells |
| Label | 0.8125rem | 600 | Field labels |
| Meta | 0.75–0.8125rem | 400 | Hints, timestamps |

Line-height ≥ 1.4 for Arabic body. Prefer `start` alignment, not forced `right` in LTR sessions.

### 2.3 Spacing (8px grid)

`4 / 8 / 12 / 16 / 24 / 32`  
Form vertical rhythm: 16 between field groups, 24 between major sections.

### 2.4 Radius & elevation

| Token | Value | Use |
|-------|-------|-----|
| `--daftar-radius-sm` | 6px | Inputs, pills |
| `--daftar-radius-md` | 10px | Panels |
| Elevation | **none or 1 soft** | Prefer border over shadow |

### 2.5 Iconography

Font Awesome already in Odoo — use sparingly (queue type only). No emoji in production UI.

---

## 3. Components

### 3.1 PageHeader

```text
[ Title                    ] [ Primary CTA ]
[ One-line helper          ]
```

- Title = task name (“فواتير للعملاء”), not marketing.
- Helper ≤ 90 Arabic characters.
- No second subtitle paragraph.

### 3.2 QueueCard (home)

```text
┌─────────────────────────────┐
│ Label (مسودات فواتير)        │
│ 12                      →   │
└─────────────────────────────┘
```

- Large count, short label, entire card clickable.
- Max 6–8 queues on home.
- Keyboard: focusable button semantics (Odoo object buttons OK).

### 3.3 StatusPill

Map states to tokens + Arabic text:

| State | Label | Tone |
|-------|-------|------|
| draft | مسودة | info |
| posted | معتمدة | neutral/brand |
| cancel | ملغاة | muted |
| not_paid | غير مدفوعة | danger |
| partial | مدفوعة جزئياً | warning |
| in_payment | قيد التحصيل | warning |
| paid | مدفوعة | accent |
| unmatched | بانتظار التسوية | warning |
| matched | مسوّاة | accent |

### 3.4 FilterBar

Standard chips (search view): الكل · مسودة · بانتظار الدفع · اليوم · هذا الشهر  
Arabic string names; persist via Odoo search defaults where possible.

### 3.5 DataTable (list-first)

- Default view for operational docs = **list** (D-IA-2 recommended).
- Sticky header styling via Daftar class.
- Row density comfortable for Arabic (not ultra-compact).
- Optional columns for tax/analytic — **hidden by default** for clerks.

### 3.6 SimpleForm

Layout zones (top → bottom):

1. Header actions (primary end-aligned in RTL = visual start of action group per Odoo norms)  
2. Status banners (one at a time)  
3. PageHeader  
4. **Essentials** group (partner, date, currency) — 1 column on mobile, 2 on desktop  
5. **Lines** table  
6. **Totals** (end-aligned logically)  
7. Advanced notebook (optional) — narrative, accounting date, etc. for accountants only

Reduce decorative nested cards to **one surface** with section titles (Notion-like), unless separation aids scanning.

### 3.7 EmptyState

```text
Title: لا توجد فواتير مسودة
Body:  أنشئ فاتورة عندما تحتاج لإصدار مطالبة لعميل.
CTA:   إنشاء فاتورة
```

### 3.8 ConfirmDialog copy

| Audience | Post confirm example |
|----------|----------------------|
| Clerk | «هل تريد اعتماد هذه الفاتورة؟ بعد الاعتماد يثبت رقمها ولا يمكن تعديل البنود بسهولة.» |
| Accountant | May keep current more technical confirm |

### 3.9 Banner / Alert

| Kind | When |
|------|------|
| info | Draft guidance |
| success | Posted + next step (“سجّل القبض”) |
| warning | Partial payment / unmatched |
| danger | Blocking validation |

### 3.10 DEV watermark

Keep/non-block: visible DEV note where tax/legal unapproved — do not remove in redesign.

---

## 4. Motion

Subtle only (Odoo constraints):

- Prefer instant view transitions.
- Optional 150–200ms fade on dashboard queue refresh — not required for Phase 1 build.
- No decorative parallax or canvas animations.

---

## 5. Responsive

| Breakpoint | Behavior |
|------------|----------|
| ≥1200px | Home queues in 3–4 columns; form 2-col essentials |
| 768–1199 | Queues 2 columns; form single column essentials |
| &lt;768 | Queues 1 column; full-width primary buttons; list preferred over kanban |

Touch targets ≥ 44px for primary actions.

---

## 6. RTL rules

1. Prefer logical CSS; avoid `float: left/right`.  
2. Do not hardcode `direction: rtl` on wrappers if the user language is English — rely on `html[lang]` / Odoo dir.  
3. Status groups: use `justify-content: flex-start` with `gap` or `margin-inline` instead of `flex-end` hacks.  
4. Numbers/currency: keep Western digits unless company standard says otherwise (confirm with owner — **D-DS-1**).

---

## 7. Content style (Arabic UX writing)

- Verb-led buttons: أنشئ · اعتمد · سجّل القبض · طابِق · اطبع  
- Avoid English in clerk UI.  
- Error text: say what failed + what to do (“اختر العميل قبل الحفظ”).  
- No blamey tone.

---

## 8. Implementation surface (later)

| Layer | Location |
|-------|----------|
| Tokens + components SCSS | `daftar_accounting_ui/static/src/scss/` |
| Optional shared SCSS | Other `daftar_*` depend on UI module or duplicate import via assets |
| OWL | **Not required** for Phase 1 redesign — XML+SCSS first; OWL only if dashboard outgrows form view |

---

## 9. Open design decisions

| ID | Topic | Recommendation |
|----|-------|----------------|
| D-DS-1 | Arabic-Indic vs Western digits | Keep Western digits for finance clarity |
| D-DS-2 | Kanban retention | Keep as optional switch; list default |
| D-DS-3 | Brand blue exact hex | `#1D4F91` pending owner logo alignment |
