# ASAS Ventures — simplified Accounting UI (Community)
# Feature link: F04 / F04-UI-1..6 (WF-ACC-002 draft + native post UX)
# Apps filter: use the same category string on every future asas_* module.
{
    'name': 'محاسبة أساس',
    'version': '20.0.2.2.0',
    'category': 'ASAS Custom Modules',
    'summary': 'واجهة محاسبة ASAS للمحاسب: فواتير، موردين، مقبوضات، مدفوعات، بنك، قيود',
    'description': """
محاسبة أساس (ASAS Accounting UI)
================================
طبقة واجهات عربية للمحاسب فوق Odoo 20 Community — بدون إعادة بناء محرك القيود.

* تطبيق مستقل: محاسبة أساس
* فواتير العملاء (واجهة مبسّطة + ترحيل أصلي)
* فواتير الموردين (واجهة مبسّطة + ترحيل أصلي)
* مقبوضات العملاء / مدفوعات الموردين (واجهات ASAS مبسّطة)
* حركات البنك + مطابقة الدفعة المعلّقة (Community، بدون ويدجت Enterprise)
* كشوف مجمّعة + قيود يومية + دليل الحسابات + الدفاتر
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
