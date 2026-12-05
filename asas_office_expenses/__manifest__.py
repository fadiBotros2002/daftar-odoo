# -*- coding: utf-8 -*-
# ASAS Ventures — Office expenses MVP (Arabic UI over native account.move)
{
    'name': 'مصاريف المكتب — أساس',
    'version': '20.0.1.1.0',
    'category': 'ASAS Custom Modules',
    'summary': 'مصاريف مكتب بسيطة: مسودة → اعتماد → دفع عبر محرك account',
    'description': """
مصاريف المكتب — ASAS
====================
طبقة عملية بسيطة فوق Odoo 20 Community:

* أنواع مصاريف قابلة للإعداد
* مصروف بمبلغ/عملة/جهة/مرفق
* حالات: مسودة، معتمد، مدفوع
* قيد واعتماد ودفع عبر account.move / account.payment فقط
* منع احتساب المصروف مرتين
* لا Enterprise — لا استرجاع asas_account_base
    """,
    'author': 'ASAS Ventures',
    'license': 'LGPL-3',
    'depends': [
        'account',
        'mail',
        'asas_security_access',
        'asas_accounting_ui',
    ],
    'data': [
        'security/asas_office_expense_security.xml',
        'security/ir.access.csv',
        'data/account_data.xml',
        'data/office_expense_type_data.xml',
        'views/office_expense_views.xml',
        'views/menus.xml',
    ],
    'assets': {
        'web.assets_backend': [
            'asas_office_expenses/static/src/scss/asas_office_expense.scss',
        ],
    },
    'post_init_hook': 'post_init_hook',
    'installable': True,
    'application': False,
    'auto_install': False,
}
