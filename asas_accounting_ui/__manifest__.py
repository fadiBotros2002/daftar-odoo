# ASAS Ventures — simplified Accounting UI (Community)
# Feature link: F04 / F04-UI-1..4 (WF-ACC-002 draft UX)
# Apps filter: use the same category string on every future asas_* module.
{
    'name': 'ASAS Accounting UI',
    'version': '20.0.1.4.0',
    'category': 'ASAS Custom Modules',
    'summary': 'Arabic simplified UI for draft customer invoices (native account.move)',
    'description': """
ASAS Accounting UI
==================
Thin presentation layer over Odoo Community ``account.move``.

* Apps category: ASAS Custom Modules (shared by all asas_* modules)
* Independent menu: ASAS Accounting → Customer Invoices
* F04-UI-4: modern full-width card layout (RTL), clearer inputs and responsive spacing
* No auto-post, no payments, no core overrides, no Enterprise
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
