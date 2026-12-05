# -*- coding: utf-8 -*-
# Daftar — Employee advances MVP (F05 simplified)
{
    'name': 'سلف الموظفين — الدفتر',
    'version': '20.0.1.1.0',
    'category': 'Daftar',
    'summary': 'سلف موظفين مبسطة: مسودة → اعتماد → صرف → تسوية عبر account',
    'description': """
سلف الموظفين — Daftar (MVP)
=========================
* سلفة مرتبطة بموظف (hr)
* حالات: مسودة، معتمدة، مصروفة، مسوّاة
* الصرف محاسبياً ذمة على الموظف (111500) — ليس مصروف رواتب
* تسوية بخصم راتب معتمد أو برد نقدي
* منع التسوية/الصرف المزدوج
* لا Enterprise payroll — لا اختراع حدود قانونية
    """,
    'author': 'Daftar',
    'license': 'LGPL-3',
    'depends': [
        'account',
        'hr',
        'mail',
        'daftar_security_access',
        'daftar_accounting_ui',
    ],
    'data': [
        'security/daftar_advance_security.xml',
        'security/ir.access.csv',
        'views/employee_advance_views.xml',
        'views/advance_settle_wizard_views.xml',
        'views/menus.xml',
    ],
    'post_init_hook': 'post_init_hook',
    'installable': True,
    'application': False,
    'auto_install': False,
}
