# -*- coding: utf-8 -*-
# Daftar — Office expenses MVP (Arabic UI over native account.move)
{
    'name': 'مصاريف المكتب — الدفتر',
    'version': '20.0.1.1.0',
    'category': 'Daftar',
    'summary': 'مصاريف مكتب بسيطة: مسودة → اعتماد → دفع عبر محرك account',
    'description': """
مصاريف المكتب — Daftar
====================
طبقة عملية بسيطة فوق Odoo 20 Community:

* أنواع مصاريف قابلة للإعداد
* مصروف بمبلغ/عملة/جهة/مرفق
* حالات: مسودة، معتمد، مدفوع
* قيد واعتماد ودفع عبر account.move / account.payment فقط
* منع احتساب المصروف مرتين
* لا Enterprise — لا استرجاع daftar_account_base
    """,
    'author': 'Daftar',
    'license': 'LGPL-3',
    'depends': [
        'account',
        'mail',
        'daftar_security_access',
        'daftar_accounting_ui',
    ],
    'data': [
        'security/daftar_office_expense_security.xml',
        'security/ir.access.csv',
        'data/account_data.xml',
        'data/office_expense_type_data.xml',
        'views/office_expense_views.xml',
        'views/menus.xml',
    ],
    'assets': {
        'web.assets_backend': [
            'daftar_office_expenses/static/src/scss/daftar_office_expense.scss',
        ],
    },
    'post_init_hook': 'post_init_hook',
    'installable': True,
    'application': False,
    'auto_install': False,
}
