# -*- coding: utf-8 -*-
from odoo import api, fields, models


class DaftarAccountingDashboard(models.TransientModel):
    """Daftar home — role-aware task queues (+ optional finance indicators)."""
    _name = 'daftar.accounting.dashboard'
    _description = 'Daftar Accounting Home'

    company_id = fields.Many2one(
        'res.company',
        string='الشركة',
        default=lambda self: self.env.company,
    )
    currency_id = fields.Many2one(
        related='company_id.currency_id',
        string='العملة',
    )
    draft_customer_invoices = fields.Integer(compute='_compute_counts')
    open_customer_invoices = fields.Integer(compute='_compute_counts')
    draft_vendor_bills = fields.Integer(compute='_compute_counts')
    open_vendor_bills = fields.Integer(compute='_compute_counts')
    unmatched_bank_lines = fields.Integer(compute='_compute_counts')
    draft_journal_entries = fields.Integer(compute='_compute_counts')
    draft_office_expenses = fields.Integer(compute='_compute_counts')
    # Authorized finance indicators (accountant+) — outstanding AR/AP only, not P&L
    open_ar_residual = fields.Monetary(compute='_compute_counts', currency_field='currency_id')
    open_ap_residual = fields.Monetary(compute='_compute_counts', currency_field='currency_id')

    show_ar = fields.Boolean(compute='_compute_role_flags')
    show_ap = fields.Boolean(compute='_compute_role_flags')
    show_treasury = fields.Boolean(compute='_compute_role_flags')
    show_expenses = fields.Boolean(compute='_compute_role_flags')
    show_advanced = fields.Boolean(compute='_compute_role_flags')
    show_reports = fields.Boolean(compute='_compute_role_flags')
    show_finance_indicators = fields.Boolean(compute='_compute_role_flags')
    can_create = fields.Boolean(compute='_compute_role_flags')

    @api.depends_context('uid', 'allowed_company_ids')
    def _compute_role_flags(self):
        user = self.env.user
        for rec in self:
            has_ui = user.has_group('daftar_security_access.group_daftar_ui_home')
            if has_ui:
                rec.show_ar = user.has_group('daftar_security_access.group_daftar_ui_ar')
                rec.show_ap = user.has_group('daftar_security_access.group_daftar_ui_ap')
                rec.show_treasury = user.has_group('daftar_security_access.group_daftar_ui_treasury')
                rec.show_expenses = user.has_group('daftar_security_access.group_daftar_ui_expenses')
                rec.show_advanced = user.has_group('daftar_security_access.group_daftar_ui_advanced')
                rec.show_reports = user.has_group('daftar_security_access.group_daftar_ui_reports')
            else:
                # Native-only users (no Daftar pack yet): keep usable home
                is_acct = user.has_group('account.group_account_user')
                is_inv = user.has_group('account.group_account_invoice')
                is_ro = user.has_group('account.group_account_readonly')
                rec.show_ar = is_inv or is_acct or is_ro
                rec.show_ap = is_inv or is_acct or is_ro
                rec.show_treasury = (
                    user.has_group('account.group_account_basic') or is_acct or is_ro
                )
                rec.show_expenses = is_inv or is_acct
                rec.show_advanced = is_acct or is_ro
                rec.show_reports = is_acct or is_ro
            rec.show_finance_indicators = (
                user.has_group('daftar_security_access.group_daftar_accountant')
                or user.has_group('daftar_security_access.group_daftar_accounting_admin')
                or user.has_group('daftar_security_access.group_daftar_controller')
                or user.has_group('account.group_account_user')
            )
            rec.can_create = user.has_group('account.group_account_invoice')

    @api.depends_context('uid', 'allowed_company_ids')
    def _compute_counts(self):
        Move = self.env['account.move']
        StLine = self.env['account.bank.statement.line']
        company = self.env.company
        Expense = self.env['daftar.office.expense'] if 'daftar.office.expense' in self.env else None
        for rec in self:
            rec.draft_customer_invoices = Move.search_count([
                ('move_type', '=', 'out_invoice'),
                ('state', '=', 'draft'),
                ('company_id', '=', company.id),
            ])
            open_ar = Move.search([
                ('move_type', '=', 'out_invoice'),
                ('state', '=', 'posted'),
                ('payment_state', 'in', ('not_paid', 'partial', 'in_payment')),
                ('company_id', '=', company.id),
            ])
            rec.open_customer_invoices = len(open_ar)
            rec.open_ar_residual = sum(open_ar.mapped('amount_residual'))

            rec.draft_vendor_bills = Move.search_count([
                ('move_type', '=', 'in_invoice'),
                ('state', '=', 'draft'),
                ('company_id', '=', company.id),
            ])
            open_ap = Move.search([
                ('move_type', '=', 'in_invoice'),
                ('state', '=', 'posted'),
                ('payment_state', 'in', ('not_paid', 'partial', 'in_payment')),
                ('company_id', '=', company.id),
            ])
            rec.open_vendor_bills = len(open_ap)
            rec.open_ap_residual = sum(open_ap.mapped('amount_residual'))

            rec.unmatched_bank_lines = StLine.search_count([
                ('is_reconciled', '=', False),
                ('company_id', '=', company.id),
            ])
            rec.draft_journal_entries = Move.search_count([
                ('move_type', '=', 'entry'),
                ('state', '=', 'draft'),
                ('company_id', '=', company.id),
            ])
            if Expense is not None:
                rec.draft_office_expenses = Expense.search_count([
                    ('state', '=', 'draft'),
                    ('company_id', '=', company.id),
                ])
            else:
                rec.draft_office_expenses = 0

    @api.model
    def action_open_dashboard(self):
        dash = self.create({})
        return {
            'type': 'ir.actions.act_window',
            'name': 'الرئيسية',
            'res_model': 'daftar.accounting.dashboard',
            'res_id': dash.id,
            'view_mode': 'form',
            'target': 'current',
            'views': [(False, 'form')],
        }

    def action_open_draft_customer_invoices(self):
        action = self.env['ir.actions.act_window']._for_xml_id(
            'daftar_accounting_ui.action_daftar_customer_invoice'
        )
        action['domain'] = [('move_type', '=', 'out_invoice'), ('state', '=', 'draft')]
        action['context'] = {
            **(action.get('context') or {}),
            'search_default_draft': 1,
            'default_move_type': 'out_invoice',
        }
        return action

    def action_open_open_customer_invoices(self):
        action = self.env['ir.actions.act_window']._for_xml_id(
            'daftar_accounting_ui.action_daftar_customer_invoice'
        )
        action['domain'] = [
            ('move_type', '=', 'out_invoice'),
            ('state', '=', 'posted'),
            ('payment_state', 'in', ('not_paid', 'partial', 'in_payment')),
        ]
        return action

    def action_open_draft_vendor_bills(self):
        action = self.env['ir.actions.act_window']._for_xml_id(
            'daftar_accounting_ui.action_daftar_vendor_bill'
        )
        action['domain'] = [('move_type', '=', 'in_invoice'), ('state', '=', 'draft')]
        return action

    def action_open_open_vendor_bills(self):
        action = self.env['ir.actions.act_window']._for_xml_id(
            'daftar_accounting_ui.action_daftar_vendor_bill'
        )
        action['domain'] = [
            ('move_type', '=', 'in_invoice'),
            ('state', '=', 'posted'),
            ('payment_state', 'in', ('not_paid', 'partial', 'in_payment')),
        ]
        return action

    def action_open_unmatched_bank(self):
        action = self.env['ir.actions.act_window']._for_xml_id(
            'daftar_accounting_ui.action_daftar_bank_transactions'
        )
        action['domain'] = [('is_reconciled', '=', False)]
        action['context'] = {
            **(action.get('context') or {}),
            'search_default_unreconciled': 1,
        }
        return action

    def action_open_draft_entries(self):
        action = self.env['ir.actions.act_window']._for_xml_id(
            'daftar_accounting_ui.action_daftar_journal_entries'
        )
        action['domain'] = [('move_type', '=', 'entry'), ('state', '=', 'draft')]
        return action

    def action_open_customer_payments(self):
        return self.env['ir.actions.act_window']._for_xml_id(
            'daftar_accounting_ui.action_daftar_customer_payments'
        )

    def action_open_vendor_payments(self):
        return self.env['ir.actions.act_window']._for_xml_id(
            'daftar_accounting_ui.action_daftar_vendor_payments'
        )

    def action_new_customer_invoice(self):
        action = self.env['ir.actions.act_window']._for_xml_id(
            'daftar_accounting_ui.action_daftar_customer_invoice'
        )
        action['views'] = [(False, 'form')]
        action['view_mode'] = 'form'
        action['target'] = 'current'
        return action

    def action_new_vendor_bill(self):
        action = self.env['ir.actions.act_window']._for_xml_id(
            'daftar_accounting_ui.action_daftar_vendor_bill'
        )
        action['views'] = [(False, 'form')]
        action['view_mode'] = 'form'
        action['target'] = 'current'
        return action

    def action_open_draft_expenses(self):
        if 'daftar.office.expense' not in self.env:
            return False
        try:
            action = self.env['ir.actions.act_window']._for_xml_id(
                'daftar_office_expenses.action_daftar_office_expense'
            )
        except ValueError:
            return False
        action['domain'] = [('state', '=', 'draft')]
        return action

    def action_open_trial_balance(self):
        return self.env['ir.actions.act_window']._for_xml_id(
            'daftar_account_reports.action_daftar_report_trial_balance'
        )

    def action_open_profit_loss(self):
        return self.env['ir.actions.act_window']._for_xml_id(
            'daftar_account_reports.action_daftar_report_profit_loss'
        )

    def action_open_balance_sheet(self):
        return self.env['ir.actions.act_window']._for_xml_id(
            'daftar_account_reports.action_daftar_report_balance_sheet'
        )

    def action_open_partner_ledger(self):
        return self.env['ir.actions.act_window']._for_xml_id(
            'daftar_account_reports.action_daftar_report_partner_ledger'
        )
