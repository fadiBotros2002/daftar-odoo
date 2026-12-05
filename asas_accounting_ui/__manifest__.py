# ASAS Ventures — Arabic-first Accounting workspace (Community)
# Feature: F04 UX redesign — Design System + App Shell + role home
{
    'name': 'محاسبة أساس',
    'version': '20.0.4.1.0',
    'category': 'ASAS Custom Modules',
    'summary': 'مساحة عمل محاسبية عربية: رئيسية حسب الدور، عمليات يومية، تقارير، تصميم موحّد',
    'description': """
محاسبة أساس - ASAS Accounting UI
================================
طبقة واجهات عربية فوق Odoo 20 Community — بدون إعادة بناء محرك القيود.

* Design System + قائمة مهام حسب الدور
* عملاء / موردون / مصاريف / صندوق وبنك / موظفون
* فواتير + مدفوعات + مطابقة + PDF عربي
* تقارير داخل نفس التطبيق (بدون تطبيق تقارير مكرر)
* لا Enterprise — لا استرجاع asas_account_base
    """,
    'author': 'ASAS Ventures',
    'license': 'LGPL-3',
    'depends': [
        'account',
        'asas_security_access',
        'asas_account_reports',
    ],
    'data': [
        'security/ir.access.csv',
        'report/asas_invoice_report.xml',
        'views/account_move_views.xml',
        'views/vendor_bill_views.xml',
        'views/asas_ops_views.xml',
        'views/asas_partner_views.xml',
        'views/asas_payment_views.xml',
        'views/asas_bank_views.xml',
        'views/asas_credit_je_views.xml',
        'views/asas_payment_register_views.xml',
        'views/asas_dashboard_views.xml',
        'views/asas_search_views.xml',
        'views/asas_accounting_menus.xml',
        'views/asas_v1_menus.xml',
        'views/asas_menu_group_fix.xml',
        'views/asas_native_menu_restrict.xml',
    ],
    'assets': {
        'web.assets_backend': [
            'asas_accounting_ui/static/src/scss/asas_design_system.scss',
            'asas_accounting_ui/static/src/scss/asas_invoice_form.scss',
        ],
    },
    'installable': True,
    'application': True,
    'auto_install': False,
}
