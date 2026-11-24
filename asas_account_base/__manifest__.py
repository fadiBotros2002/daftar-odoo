# Part of ASAS Ventures custom ERP. License AGPL-3.
{
    'name': 'ASAS Accounting Base',
    'version': '1.0.0',
    'category': 'Accounting/Accounting',
    'summary': 'Technical foundation for ASAS accounting on Odoo 20 Community',
    'description': """
ASAS Accounting Base (Phase 1A)
===============================

Technical foundation module for ASAS Ventures internal accounting.

* Extends company/settings with localization progress markers.
* Provides ASAS accountant security groups that grant Community
  ``account.group_account_user`` without changing global implications
  of ``account.group_account_manager``.
* Wizard to grant full accounting UI access to selected users.
* Extension hooks for a future Syrian Chart of Accounts / tax pack.

This module does **not** load a CoA, create journals, post moves,
change company currency, or install Enterprise features.
    """,
    'author': 'ASAS Ventures',
    'license': 'LGPL-3',
    'depends': [
        'account',
    ],
    'data': [
        'security/asas_account_security.xml',
        'security/ir.access.csv',
        'wizard/asas_grant_accounting_access_views.xml',
        'views/res_company_views.xml',
        'views/res_config_settings_views.xml',
        'views/asas_account_menus.xml',
    ],
    'installable': True,
    'application': False,
    'auto_install': False,
}
