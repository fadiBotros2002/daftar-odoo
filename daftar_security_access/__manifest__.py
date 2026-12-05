# Daftar — thin security / role packs (Community)
# Feature link: F02 / ADR-019 / SEC-MOD-1
{
    'name': 'Daftar Security Access',
    'version': '20.0.1.3.0',
    'category': 'Daftar',
    'summary': 'Role packs, grant wizard, lock-date UI, approval matrix skeleton',
    'description': """
Daftar Security Access
====================
Thin cross-cutting security layer for Odoo 20 Community.

* Daftar role packs that compose native account groups (KI-005 / ADR-007 preserved)
* Grant wizard for consistent pack assignment
* Controller lock-date wizard (native lock engine; W-LOCK-1)
* Approval matrix config skeleton (thresholds finance-owned — SEC-THRESH-1)
* Does NOT reimplement ACL engines; does NOT restore daftar_account_base
* Does NOT grant base.group_system to clerks
* No Enterprise Approvals / Studio / auditlog
    """,
    'author': 'Daftar',
    'license': 'LGPL-3',
    'depends': [
        'account',
        'mail',
    ],
    'data': [
        'security/daftar_security_groups.xml',
        'security/daftar_ui_visibility_groups.xml',
        'security/ir.access.csv',
        'data/daftar_approval_matrix_sop.xml',
        'views/daftar_approval_matrix_views.xml',
        'views/daftar_role_grant_wizard_views.xml',
        'views/daftar_lock_date_wizard_views.xml',
        'views/daftar_security_menus.xml',
    ],
    'installable': True,
    'application': False,
    'auto_install': False,
}
