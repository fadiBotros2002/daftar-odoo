# Daftar — thin analytic seed (Community)
# Feature link: F03 / ADR-009
{
    'name': 'Daftar Analytic Accounting',
    'version': '20.0.1.0.0',
    'category': 'Daftar',
    'summary': 'Departments analytic plan seed + starter department accounts',
    'description': """
Daftar Analytic Accounting
========================
Thin seed/config layer for Daftar analytic dimensions.

* Seeds root **Departments** plan (default applicability: optional — D4 pilot)
* Seeds starter department analytic accounts (editable / archivable in UI)
* Does NOT replace native analytic / project engines
* Does NOT restore daftar_account_base
* Project↔department uses native plan column after Departments plan exists
    """,
    'author': 'Daftar',
    'license': 'LGPL-3',
    'depends': [
        'analytic',
        'account',
        'project',
    ],
    'data': [
        'data/daftar_analytic_departments_data.xml',
    ],
    'installable': True,
    'application': False,
    'auto_install': False,
}
