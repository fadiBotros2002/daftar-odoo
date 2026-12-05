# ASAS Ventures — Arabic-first Accounting workspace (Community)
# Feature: F04 UX redesign — Design System + App Shell + role home
{
    'name': 'محاسبة أساس',
    'version': '20.0.6.4.2',
    'category': 'ASAS Custom Modules',
    'summary': 'مساحة عمل OWL عربية دائمة: App Shell + رئيسية + عمليات أصلية',
    'description': """
محاسبة أساس - ASAS Accounting UI
================================
* Persistent OWL App Shell على WebClient — شريط RTL يبقى مع كل الشاشات
* رئيسية مهام (asas_workspace) داخل مخرج المحتوى
* عمليات يومية عبر إجراءات ASAS الأصلية داخل الـ Shell
* لا Enterprise — لا استرجاع asas_account_base — لا تعديل Core
    """,
    'author': 'ASAS Ventures',
    'license': 'LGPL-3',
    'depends': [
        'account',
        'asas_security_access',
        'asas_account_reports',
    ],
    'data': [
        'security/ir.access.csv',
        'report/asas_invoice_report.xml',
        'views/account_move_views.xml',
        'views/vendor_bill_views.xml',
        'views/asas_ops_views.xml',
        'views/asas_partner_views.xml',
        'views/asas_payment_views.xml',
        'views/asas_bank_views.xml',
        'views/asas_credit_je_views.xml',
        'views/asas_payment_register_views.xml',
        'views/asas_dashboard_views.xml',
        'views/asas_workspace_action.xml',
        'views/asas_ui_theme_views.xml',
        'views/asas_search_views.xml',
        'views/asas_accounting_menus.xml',
        'views/asas_v1_menus.xml',
        'views/asas_menu_group_fix.xml',
        'views/asas_native_menu_restrict.xml',
    ],
    'assets': {
        'web.assets_backend': [
            'asas_accounting_ui/static/src/scss/asas_design_system.scss',
            'asas_accounting_ui/static/src/scss/asas_invoice_form.scss',
            'asas_accounting_ui/static/src/shell/asas_shell_constants.js',
            'asas_accounting_ui/static/src/shell/asas_theme.js',
            'asas_accounting_ui/static/src/shell/asas_shell.js',
            'asas_accounting_ui/static/src/shell/asas_shell.xml',
            'asas_accounting_ui/static/src/shell/asas_shell.scss',
            'asas_accounting_ui/static/src/workspace/asas_workspace.js',
            'asas_accounting_ui/static/src/workspace/asas_workspace.xml',
            'asas_accounting_ui/static/src/workspace/asas_workspace.scss',
        ],
    },
    'installable': True,
    'application': True,
    'auto_install': False,
}
