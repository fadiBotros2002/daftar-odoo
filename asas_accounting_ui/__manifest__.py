# ASAS Ventures — simplified Accounting UI (Community)
# Feature link: F04 / F04-UI-1..6 (WF-ACC-002 draft + native post UX)
# Apps filter: use the same category string on every future asas_* module.
{
    'name': 'محاسبة أساس',
    'version': '20.0.2.7.0',
    'category': 'ASAS Custom Modules',
    'summary': 'واجهة محاسبة ASAS للمحاسب: لوحة، فواتير، دفعات، بنك، قيود',
    'description': """
محاسبة أساس (ASAS Accounting UI)
================================
طبقة واجهات عربية للمحاسب فوق Odoo 20 Community — بدون إعادة بناء محرك القيود.

* لوحة محاسب + أيقونة تطبيق
* فواتير العملاء + إشعارات دائن
* فواتير الموردين + مرتجعات
* مقبوضات / مدفوعات
* حركات البنك + مطابقة + كشوف مجمّعة
* قيود يومية مبسّطة + دليل الحسابات + الدفاتر
* لا Enterprise — لا استرجاع asas_account_base
    """,
    'author': 'ASAS Ventures',
    'license': 'LGPL-3',
    'depends': [
        'account',
    ],
    'data': [
        'security/ir.access.csv',
        'views/account_move_views.xml',
        'views/vendor_bill_views.xml',
        'views/asas_ops_views.xml',
        'views/asas_payment_views.xml',
        'views/asas_bank_views.xml',
        'views/asas_credit_je_views.xml',
        'views/asas_payment_register_views.xml',
        'views/asas_dashboard_views.xml',
        'views/asas_search_views.xml',
        'views/asas_accounting_menus.xml',
    ],
    'assets': {
        'web.assets_backend': [
            'asas_accounting_ui/static/src/scss/asas_invoice_form.scss',
        ],
    },
    'installable': True,
    'application': True,
    'auto_install': False,
}
