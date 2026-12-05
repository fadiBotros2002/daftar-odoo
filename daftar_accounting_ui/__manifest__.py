# Daftar — Arabic-first Accounting workspace (Community)
# Feature: F04 UX redesign — Design System + App Shell + role home
{
    'name': 'الدفتر',
    'version': '20.0.6.4.5',
    'category': 'Daftar',
    'summary': 'مساحة عمل OWL عربية دائمة: App Shell + رئيسية + عمليات أصلية',
    'description': """
الدفتر - Daftar Accounting UI
================================
* Persistent OWL App Shell على WebClient — شريط RTL يبقى مع كل الشاشات
* رئيسية مهام (daftar_workspace) داخل مخرج المحتوى
* عمليات يومية عبر إجراءات Daftar الأصلية داخل الـ Shell
* لا Enterprise — لا استرجاع daftar_account_base — لا تعديل Core
    """,
    'author': 'Daftar',
    'license': 'LGPL-3',
    'depends': [
        'account',
        'daftar_security_access',
        'daftar_account_reports',
    ],
    'data': [
        'security/ir.access.csv',
        'report/daftar_invoice_report.xml',
        'views/account_move_views.xml',
        'views/vendor_bill_views.xml',
        'views/daftar_ops_views.xml',
        'views/daftar_partner_views.xml',
        'views/daftar_payment_views.xml',
        'views/daftar_bank_views.xml',
        'views/daftar_credit_je_views.xml',
        'views/daftar_payment_register_views.xml',
        'views/daftar_dashboard_views.xml',
        'views/daftar_workspace_action.xml',
        'views/daftar_ui_theme_views.xml',
        'views/daftar_search_views.xml',
        'views/daftar_accounting_menus.xml',
        'views/daftar_v1_menus.xml',
        'views/daftar_menu_group_fix.xml',
        'views/daftar_native_menu_restrict.xml',
    ],
    'assets': {
        'web.assets_backend': [
            'daftar_accounting_ui/static/src/scss/daftar_design_system.scss',
            'daftar_accounting_ui/static/src/scss/daftar_invoice_form.scss',
            'daftar_accounting_ui/static/src/shell/daftar_shell_constants.js',
            'daftar_accounting_ui/static/src/shell/daftar_theme.js',
            'daftar_accounting_ui/static/src/shell/daftar_shell.js',
            'daftar_accounting_ui/static/src/shell/daftar_shell.xml',
            'daftar_accounting_ui/static/src/shell/daftar_shell.scss',
            'daftar_accounting_ui/static/src/workspace/daftar_workspace.js',
            'daftar_accounting_ui/static/src/workspace/daftar_workspace.xml',
            'daftar_accounting_ui/static/src/workspace/daftar_workspace.scss',
            'daftar_accounting_ui/static/src/mail/im_status_click_only.js',
        ],
    },
    'installable': True,
    'application': True,
    'auto_install': False,
}
