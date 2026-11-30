# ASAS Ventures — thin analytic seed (Community)
# Feature link: F03 / ADR-009
{
    'name': 'ASAS Analytic Accounting',
    'version': '20.0.1.0.0',
    'category': 'ASAS Custom Modules',
    'summary': 'Departments analytic plan seed + starter department accounts',
    'description': """
ASAS Analytic Accounting
========================
Thin seed/config layer for ASAS analytic dimensions.

* Seeds root **Departments** plan (default applicability: optional — D4 pilot)
* Seeds starter department analytic accounts (editable / archivable in UI)
* Does NOT replace native analytic / project engines
* Does NOT restore asas_account_base
* Project↔department uses native plan column after Departments plan exists
    """,
    'author': 'ASAS Ventures',
    'license': 'LGPL-3',
    'depends': [
        'analytic',
        'account',
        'project',
    ],
    'data': [
        'data/asas_analytic_departments_data.xml',
    ],
    'installable': True,
    'application': False,
    'auto_install': False,
}
