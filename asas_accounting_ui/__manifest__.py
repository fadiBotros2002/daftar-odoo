# ASAS Ventures — simplified Accounting UI (Community)
# Feature link: F04 / F04-UI-1..6 (WF-ACC-002 draft + native post UX)
# Apps filter: use the same category string on every future asas_* module.
{
    'name': 'ASAS Accounting UI',
    'version': '20.0.1.8.0',
    'category': 'ASAS Custom Modules',
    'summary': 'Arabic simplified UI for draft/post customer invoices (native account.move)',
    'description': """
ASAS Accounting UI
==================
Thin presentation layer over Odoo Community ``account.move``.

* Apps category: ASAS Custom Modules (shared by all asas_* modules)
* Independent menu: ASAS Accounting → Customer Invoices
* F04-UI-4/4b/4c: full-width form + modern kanban cards with denser responsive layout
* F04-UI-5: RTL/responsive customer invoice cards + clearer search/actions + quick create disabled + libsass-safe CSS min()
* F04-UI-6: native ``action_post`` button (saved draft only) + ConfirmationDialog; no payment; no sudo; no core overrides
* No Enterprise
    """,
    'author': 'ASAS Ventures',
    'license': 'LGPL-3',
    'depends': [
        'account',
    ],
    'data': [
        'views/account_move_views.xml',
        'views/asas_accounting_menus.xml',
    ],
    'assets': {
        'web.assets_backend': [
            'asas_accounting_ui/static/src/scss/asas_invoice_form.scss',
        ],
    },
    'installable': True,
    # True: module owns a top-level app menu (ASAS Accounting). Not flipped from False;
    # evaluated as appropriate for a primary UI entry point.
    'application': True,
    'auto_install': False,
}
