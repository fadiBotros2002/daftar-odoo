# -*- coding: utf-8 -*-
# Daftar — Simple payroll MVP (F08 simplified; no statutory rates)
{
    'name': 'الرواتب المبسطة — الدفتر',
    'version': '20.0.1.1.0',
    'category': 'Daftar',
    'summary': 'مسير رواتب شهري مبسّط: استحقاق ثم دفع عبر account — بلا ضرائب/تأمينات مخترعة',
    'description': """
الرواتب المبسطة — Daftar (MVP)
=============================
* شاشة موظفين بالحد الأدنى + راتب أساسي/عملة/سريان
* مسير رواتب شهري
* استحقاق (630000/230000) ثم دفع
* منع تكرار استحقاق نفس الموظف لنفس الشهر
* خصم سلف معتمد عبر daftar_employee_advances
* صلاحيات لحماية بيانات الرواتب
* لا Enterprise hr_payroll — لا اختراع معدلات قانونية
    """,
    'author': 'Daftar',
    'license': 'LGPL-3',
    'depends': [
        'account',
        'hr',
        'mail',
        'daftar_security_access',
        'daftar_accounting_ui',
        'daftar_employee_advances',
    ],
    'data': [
        'security/daftar_payroll_security.xml',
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
