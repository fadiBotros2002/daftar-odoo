# Daftar — Community financial reports (MVP V1)
# Reads native posted account.move.line only — no GL rewrite — no Enterprise.
{
    'name': 'تقارير الدفتر',
    'version': '20.0.1.1.0',
    'category': 'Daftar',
    'summary': 'تقارير مالية أساسية: ميزان مراجعة، قائمة دخل، ميزانية، كشف شريك',
    'description': """
تقارير الدفتر - Daftar Account Reports MVP V1
=========================================
* ميزان مراجعة (Trial Balance)
* قائمة الدخل (P&L)
* الميزانية (Balance Sheet)
* كشف حساب شريك (Partner Ledger)
* قراءة فقط من القيود المرحّلة الأصلية
* بدون Enterprise account_reports — بدون daftar_account_base
    """,
    'author': 'Daftar',
    'license': 'LGPL-3',
    'depends': [
        'account',
    ],
    'data': [
        'security/ir.access.csv',
        'views/daftar_report_wizard_views.xml',
        'views/daftar_report_menus.xml',
        'report/daftar_financial_report.xml',
    ],
    'installable': True,
    'application': False,
    'auto_install': False,
}
