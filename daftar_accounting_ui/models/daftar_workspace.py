# -*- coding: utf-8 -*-
"""Daftar OWL workspace payload — role-aware nav + task queues (no GL rewrite)."""
from odoo import api, models


class DaftarAccountingDashboard(models.TransientModel):
    _inherit = 'daftar.accounting.dashboard'

    @api.model
    def get_workspace_data(self):
        """Return JSON for the OWL App Shell homepage."""
        user = self.env.user
        company = self.env.company
        Move = self.env['account.move']
        StLine = self.env['account.bank.statement.line']
        flags = self._workspace_role_flags(user)

        queues = []
        if flags['show_ar']:
            queues.append({
                'id': 'ar_draft',
                'label': 'فواتير مبيعات — مسودة',
                'count': Move.search_count([
                    ('company_id', '=', company.id),
                    ('move_type', '=', 'out_invoice'),
                    ('state', '=', 'draft'),
                ]),
                'action_xmlid': 'daftar_accounting_ui.action_daftar_customer_invoice',
                'domain': [('move_type', '=', 'out_invoice'), ('state', '=', 'draft')],
                'tone': 'info',
            })
            queues.append({
                'id': 'ar_open',
                'label': 'فواتير مبيعات — غير مسدّدة',
                'count': Move.search_count([
                    ('company_id', '=', company.id),
                    ('move_type', '=', 'out_invoice'),
                    ('state', '=', 'posted'),
                    ('payment_state', 'in', ('not_paid', 'partial', 'in_payment')),
                ]),
                'action_xmlid': 'daftar_accounting_ui.action_daftar_customer_invoice',
                'domain': [
                    ('move_type', '=', 'out_invoice'),
                    ('state', '=', 'posted'),
                    ('payment_state', 'in', ('not_paid', 'partial', 'in_payment')),
                ],
                'tone': 'warning',
            })
        if flags['show_ap']:
            queues.append({
                'id': 'ap_draft',
                'label': 'فواتير مشتريات — مسودة',
                'count': Move.search_count([
                    ('company_id', '=', company.id),
                    ('move_type', '=', 'in_invoice'),
                    ('state', '=', 'draft'),
                ]),
                'action_xmlid': 'daftar_accounting_ui.action_daftar_vendor_bill',
                'domain': [('move_type', '=', 'in_invoice'), ('state', '=', 'draft')],
                'tone': 'info',
            })
            queues.append({
                'id': 'ap_open',
                'label': 'فواتير مشتريات — غير مسدّدة',
                'count': Move.search_count([
                    ('company_id', '=', company.id),
                    ('move_type', '=', 'in_invoice'),
                    ('state', '=', 'posted'),
                    ('payment_state', 'in', ('not_paid', 'partial', 'in_payment')),
                ]),
                'action_xmlid': 'daftar_accounting_ui.action_daftar_vendor_bill',
                'domain': [
                    ('move_type', '=', 'in_invoice'),
                    ('state', '=', 'posted'),
                    ('payment_state', 'in', ('not_paid', 'partial', 'in_payment')),
                ],
                'tone': 'warning',
            })
        if flags['show_treasury']:
            queues.append({
                'id': 'unmatched',
                'label': 'تسويات بنك/صندوق معلّقة',
                'count': StLine.search_count([
                    ('is_reconciled', '=', False),
                    ('company_id', '=', company.id),
                ]),
                'action_xmlid': 'daftar_accounting_ui.action_daftar_bank_transactions',
                'domain': [('is_reconciled', '=', False)],
                'tone': 'warning',
            })
        if flags['show_expenses'] and 'daftar.office.expense' in self.env and self._xmlid_ok(
            'daftar_office_expenses.action_daftar_office_expense'
        ):
            queues.append({
                'id': 'exp_draft',
                'label': 'مصاريف — مسودة',
                'count': self.env['daftar.office.expense'].search_count([
                    ('state', '=', 'draft'),
                    ('company_id', '=', company.id),
                ]),
                'action_xmlid': 'daftar_office_expenses.action_daftar_office_expense',
                'domain': [('state', '=', 'draft')],
                'tone': 'info',
            })
        if flags['show_advanced']:
            queues.append({
                'id': 'je_draft',
                'label': 'قيود يومية — مسودة',
                'count': Move.search_count([
                    ('company_id', '=', company.id),
                    ('move_type', '=', 'entry'),
                    ('state', '=', 'draft'),
                ]),
                'action_xmlid': 'daftar_accounting_ui.action_daftar_journal_entries',
                'domain': [('move_type', '=', 'entry'), ('state', '=', 'draft')],
                'tone': 'muted',
            })

        finance = None
        if flags['show_finance']:
            open_ar = Move.search([
                ('company_id', '=', company.id),
                ('move_type', '=', 'out_invoice'),
                ('state', '=', 'posted'),
                ('payment_state', 'in', ('not_paid', 'partial', 'in_payment')),
            ])
            open_ap = Move.search([
                ('company_id', '=', company.id),
                ('move_type', '=', 'in_invoice'),
                ('state', '=', 'posted'),
                ('payment_state', 'in', ('not_paid', 'partial', 'in_payment')),
            ])
            finance = {
                'currency_symbol': company.currency_id.symbol or company.currency_id.name,
                'open_ar': abs(sum(open_ar.mapped('amount_residual_signed'))),
                'open_ap': abs(sum(open_ap.mapped('amount_residual_signed'))),
                'open_ar_label': 'مستحق من العملاء',
                'open_ap_label': 'مستحق للموردين',
            }

        theme = self.env['daftar.ui.theme'].get_theme_payload()
        company_label = theme.get('brand_subtitle') or company.display_name
        currency_name = company.currency_id.name or ''
        return {
            'user_name': user.name,
            'company_name': company_label,
            'page_title': 'لوحة التشغيل',
            'page_subtitle': f'{company_label} · {currency_name}'.strip(' ·'),
            'flags': flags,
            'nav': self._workspace_nav(flags, user),
            'queues': queues,
            'quick_actions': self._workspace_quick_actions(flags),
            'finance': finance,
            'theme': theme,
        }

    @api.model
    def _xmlid_ok(self, xmlid):
        try:
            self.env.ref(xmlid)
            return True
        except ValueError:
            return False

    @api.model
    def _workspace_role_flags(self, user):
        has_ui = user.has_group('daftar_security_access.group_daftar_ui_home')
        if has_ui:
            return {
                'show_ar': user.has_group('daftar_security_access.group_daftar_ui_ar'),
                'show_ap': user.has_group('daftar_security_access.group_daftar_ui_ap'),
                'show_treasury': user.has_group('daftar_security_access.group_daftar_ui_treasury'),
                'show_expenses': user.has_group('daftar_security_access.group_daftar_ui_expenses'),
                'show_employees': user.has_group('daftar_security_access.group_daftar_ui_employees'),
                'show_advanced': user.has_group('daftar_security_access.group_daftar_ui_advanced'),
                'show_reports': user.has_group('daftar_security_access.group_daftar_ui_reports'),
                'show_admin': user.has_group('daftar_security_access.group_daftar_ui_admin'),
                'show_finance': (
                    user.has_group('daftar_security_access.group_daftar_accountant')
                    or user.has_group('daftar_security_access.group_daftar_accounting_admin')
                    or user.has_group('daftar_security_access.group_daftar_controller')
                ),
                'can_create': user.has_group('account.group_account_invoice'),
            }
        is_acct = user.has_group('account.group_account_user')
        is_mgr = user.has_group('account.group_account_manager')
        is_inv = user.has_group('account.group_account_invoice')
        is_ro = user.has_group('account.group_account_readonly')
        is_full = is_acct or is_mgr
        return {
            'show_ar': is_inv or is_full or is_ro,
            'show_ap': is_inv or is_full or is_ro,
            'show_treasury': user.has_group('account.group_account_basic') or is_full or is_ro,
            'show_expenses': is_inv or is_full,
            'show_employees': is_full,
            'show_advanced': is_full or is_ro,
            'show_reports': is_full or is_ro,
            'show_admin': is_mgr or user.has_group('base.group_system'),
            'show_finance': is_full,
            'can_create': is_inv or is_full,
        }

    @api.model
    def _nav_item(self, item):
        xmlid = item.get('action_xmlid')
        if not xmlid:
            return item
        try:
            action = self.env.ref(xmlid)
        except ValueError:
            return None
        item = dict(item)
        item['action_id'] = action.id
        return item

    @api.model
    def _workspace_nav(self, flags, user=None):
        user = user or self.env.user
        sections = [{
            'id': 'home',
            'label': 'التشغيل',
            'items': [{
                'id': 'home',
                'label': 'لوحة التشغيل',
                'icon': 'home',
                'kind': 'workspace',
            }],
        }]
        daily = []
        if flags['show_ar']:
            daily.append(self._nav_item({
                'id': 'customers',
                'label': 'العملاء',
                'icon': 'users',
                'kind': 'action',
                'action_xmlid': 'daftar_accounting_ui.action_daftar_customer_invoice',
            }))
        if flags['show_ap']:
            daily.append(self._nav_item({
                'id': 'vendors',
                'label': 'الموردون',
                'icon': 'truck',
                'kind': 'action',
                'action_xmlid': 'daftar_accounting_ui.action_daftar_vendor_bill',
            }))
        if flags['show_expenses']:
            daily.append(self._nav_item({
                'id': 'expenses',
                'label': 'المصاريف',
                'icon': 'receipt',
                'kind': 'action',
                'action_xmlid': 'daftar_office_expenses.action_daftar_office_expense',
            }))
        if flags['show_treasury']:
            daily.append(self._nav_item({
                'id': 'treasury',
                'label': 'الصندوق والبنك',
                'icon': 'bank',
                'kind': 'action',
                'action_xmlid': 'daftar_accounting_ui.action_daftar_bank_transactions',
            }))
        if flags['show_employees']:
            daily.append(self._nav_item({
                'id': 'employees',
                'label': 'الموظفون والسلف',
                'icon': 'badge',
                'kind': 'action',
                'action_xmlid': 'daftar_employee_advances.action_daftar_employee_advance',
            }))
        sections[0]['items'].extend([i for i in daily if i])

        finance_items = []
        if flags['show_reports']:
            for item in (
                {
                    'id': 'tb',
                    'label': 'ميزان مراجعة',
                    'icon': 'chart',
                    'kind': 'action',
                    'action_xmlid': 'daftar_account_reports.action_daftar_report_trial_balance',
                },
                {
                    'id': 'pl',
                    'label': 'قائمة الدخل',
                    'icon': 'chart',
                    'kind': 'action',
                    'action_xmlid': 'daftar_account_reports.action_daftar_report_profit_loss',
                },
                {
                    'id': 'bs',
                    'label': 'الميزانية',
                    'icon': 'chart',
                    'kind': 'action',
                    'action_xmlid': 'daftar_account_reports.action_daftar_report_balance_sheet',
                },
                {
                    'id': 'partner',
                    'label': 'كشف شريك',
                    'icon': 'chart',
                    'kind': 'action',
                    'action_xmlid': 'daftar_account_reports.action_daftar_report_partner_ledger',
                },
            ):
                finance_items.append(self._nav_item(item))
        if flags['show_advanced']:
            finance_items.append(self._nav_item({
                'id': 'je',
                'label': 'القيود اليومية',
                'icon': 'book',
                'kind': 'action',
                'action_xmlid': 'daftar_accounting_ui.action_daftar_journal_entries',
            }))
        finance_items = [i for i in finance_items if i]
        if finance_items:
            sections.append({'id': 'finance', 'label': 'الإدارة المالية', 'items': finance_items})

        if flags['show_admin']:
            admin_items = [
                self._nav_item({
                    'id': 'roles',
                    'label': 'منح صلاحيات',
                    'icon': 'shield',
                    'kind': 'action',
                    'action_xmlid': 'daftar_security_access.action_daftar_role_grant_wizard',
                }),
                self._nav_item({
                    'id': 'locks',
                    'label': 'تواريخ الإقفال',
                    'icon': 'lock',
                    'kind': 'action',
                    'action_xmlid': 'daftar_security_access.action_daftar_lock_date_wizard',
                }),
            ]
            admin_items = [i for i in admin_items if i]
            if admin_items:
                sections.append({'id': 'admin', 'label': 'الإدارة', 'items': admin_items})

        # Theme settings: managers/admins (not only UI-admin pack)
        theme_item = self._nav_item({
            'id': 'theme',
            'label': 'ألوان الواجهة',
            'icon': 'palette',
            'kind': 'action',
            'action_xmlid': 'daftar_accounting_ui.action_daftar_ui_theme_open',
        })
        if theme_item and (
            flags.get('show_admin')
            or user.has_group('account.group_account_manager')
            or user.has_group('base.group_system')
        ):
            # Attach under الإدارة if present, else own section
            admin_sec = next((s for s in sections if s['id'] == 'admin'), None)
            if admin_sec:
                admin_sec['items'].insert(0, theme_item)
            else:
                sections.append({'id': 'appearance', 'label': 'المظهر', 'items': [theme_item]})
        return sections

    @api.model
    def _workspace_quick_actions(self, flags):
        actions = []
        if flags['can_create'] and flags['show_ar']:
            actions.append({
                'id': 'new_invoice',
                'label': 'فاتورة مبيعات',
                'primary': True,
                'action_xmlid': 'daftar_accounting_ui.action_daftar_customer_invoice',
                'views_form': True,
            })
        if flags['can_create'] and flags['show_ap']:
            actions.append({
                'id': 'new_bill',
                'label': 'فاتورة مشتريات',
                'primary': False,
                'action_xmlid': 'daftar_accounting_ui.action_daftar_vendor_bill',
                'views_form': True,
            })
        if (
            flags['can_create']
            and flags['show_expenses']
            and self._xmlid_ok('daftar_office_expenses.action_daftar_office_expense')
        ):
            actions.append({
                'id': 'new_expense',
                'label': 'مصروف',
                'primary': False,
                'action_xmlid': 'daftar_office_expenses.action_daftar_office_expense',
                'views_form': True,
            })
        return actions
