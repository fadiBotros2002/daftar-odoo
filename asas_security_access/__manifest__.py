# ASAS Ventures — thin security / role packs (Community)
# Feature link: F02 / ADR-019 / SEC-MOD-1
{
    'name': 'ASAS Security Access',
    'version': '20.0.1.3.0',
    'category': 'ASAS Custom Modules',
    'summary': 'Role packs, grant wizard, lock-date UI, approval matrix skeleton',
    'description': """
ASAS Security Access
====================
Thin cross-cutting security layer for Odoo 20 Community.

* ASAS role packs that compose native account groups (KI-005 / ADR-007 preserved)
* Grant wizard for consistent pack assignment
* Controller lock-date wizard (native lock engine; W-LOCK-1)
* Approval matrix config skeleton (thresholds finance-owned — SEC-THRESH-1)
* Does NOT reimplement ACL engines; does NOT restore asas_account_base
* Does NOT grant base.group_system to clerks
* No Enterprise Approvals / Studio / auditlog
    """,
    'author': 'ASAS Ventures',
    'license': 'LGPL-3',
    'depends': [
        'account',
        'mail',
    ],
    'data': [
        'security/asas_security_groups.xml',
        'security/asas_ui_visibility_groups.xml',
        'security/ir.access.csv',
        'data/asas_approval_matrix_sop.xml',
        'views/asas_approval_matrix_views.xml',
        'views/asas_role_grant_wizard_views.xml',
        'views/asas_lock_date_wizard_views.xml',
        'views/asas_security_menus.xml',
    ],
    'installable': True,
    'application': False,
    'auto_install': False,
}
