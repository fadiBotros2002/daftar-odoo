# -*- coding: utf-8 -*-
# ASAS Ventures — Simple payroll MVP (F08 simplified; no statutory rates)
{
    'name': 'الرواتب المبسطة — أساس',
    'version': '20.0.1.1.0',
    'category': 'ASAS Custom Modules',
    'summary': 'مسير رواتب شهري مبسّط: استحقاق ثم دفع عبر account — بلا ضرائب/تأمينات مخترعة',
    'description': """
الرواتب المبسطة — ASAS (MVP)
=============================
* شاشة موظفين بالحد الأدنى + راتب أساسي/عملة/سريان
* مسير رواتب شهري
* استحقاق (630000/230000) ثم دفع
* منع تكرار استحقاق نفس الموظف لنفس الشهر
* خصم سلف معتمد عبر asas_employee_advances
* صلاحيات لحماية بيانات الرواتب
* لا Enterprise hr_payroll — لا اختراع معدلات قانونية
    """,
    'author': 'ASAS Ventures',
    'license': 'LGPL-3',
    'depends': [
        'account',
        'hr',
        'mail',
        'asas_security_access',
        'asas_accounting_ui',
        'asas_employee_advances',
    ],
    'data': [
        'security/asas_payroll_security.xml',
        'security/ir.access.csv',
        'views/hr_employee_views.xml',
        'views/payroll_run_views.xml',
        'views/menus.xml',
    ],
    'post_init_hook': 'post_init_hook',
    'installable': True,
    'application': False,
    'auto_install': False,
}
