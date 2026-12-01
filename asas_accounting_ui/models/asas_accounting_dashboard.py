# -*- coding: utf-8 -*-
from odoo import api, fields, models


class AsasAccountingDashboard(models.TransientModel):
    """Arabic accountant home for محاسبة أساس — counts + shortcuts (no GL rewrite)."""
    _name = 'asas.accounting.dashboard'
    _description = 'ASAS Accounting Home'

    company_id = fields.Many2one(
        'res.company',
        string='الشركة',
        default=lambda self: self.env.company,
    )
    draft_customer_invoices = fields.Integer(compute='_compute_counts')
    open_customer_invoices = fields.Integer(compute='_compute_counts')
    draft_vendor_bills = fields.Integer(compute='_compute_counts')
    open_vendor_bills = fields.Integer(compute='_compute_counts')
    unmatched_bank_lines = fields.Integer(compute='_compute_counts')
    draft_journal_entries = fields.Integer(compute='_compute_counts')

    @api.depends_context('uid', 'allowed_company_ids')
    def _compute_counts(self):
        Move = self.env['account.move']
        StLine = self.env['account.bank.statement.line']
        company = self.env.company
        for rec in self:
            rec.draft_customer_invoices = Move.search_count([
                ('move_type', '=', 'out_invoice'),
                ('state', '=', 'draft'),
                ('company_id', '=', company.id),
            ])
            rec.open_customer_invoices = Move.search_count([
                ('move_type', '=', 'out_invoice'),
                ('state', '=', 'posted'),
                ('payment_state', 'in', ('not_paid', 'partial', 'in_payment')),
                ('company_id', '=', company.id),
            ])
            rec.draft_vendor_bills = Move.search_count([
                ('move_type', '=', 'in_invoice'),
                ('state', '=', 'draft'),
                ('company_id', '=', company.id),
            ])
            rec.open_vendor_bills = Move.search_count([
                ('move_type', '=', 'in_invoice'),
                ('state', '=', 'posted'),
                ('payment_state', 'in', ('not_paid', 'partial', 'in_payment')),
                ('company_id', '=', company.id),
            ])
            rec.unmatched_bank_lines = StLine.search_count([
                ('is_reconciled', '=', False),
                ('company_id', '=', company.id),
            ])
            rec.draft_journal_entries = Move.search_count([
                ('move_type', '=', 'entry'),
                ('state', '=', 'draft'),
                ('company_id', '=', company.id),
            ])

    @api.model
    def action_open_dashboard(self):
        dash = self.create({})
        return {
            'type': 'ir.actions.act_window',
            'name': 'لوحة المحاسب',
            'res_model': 'asas.accounting.dashboard',
            'res_id': dash.id,
            'view_mode': 'form',
            'target': 'current',
            'views': [(False, 'form')],
        }

    def action_open_draft_customer_invoices(self):
        action = self.env['ir.actions.act_window']._for_xml_id(
            'asas_accounting_ui.action_asas_customer_invoice'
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
            'asas_accounting_ui.action_asas_customer_invoice'
        )
        action['domain'] = [
            ('move_type', '=', 'out_invoice'),
            ('state', '=', 'posted'),
            ('payment_state', 'in', ('not_paid', 'partial', 'in_payment')),
        ]
        return action

    def action_open_draft_vendor_bills(self):
        action = self.env['ir.actions.act_window']._for_xml_id(
            'asas_accounting_ui.action_asas_vendor_bill'
        )
        action['domain'] = [('move_type', '=', 'in_invoice'), ('state', '=', 'draft')]
        return action

    def action_open_open_vendor_bills(self):
        action = self.env['ir.actions.act_window']._for_xml_id(
            'asas_accounting_ui.action_asas_vendor_bill'
        )
        action['domain'] = [
            ('move_type', '=', 'in_invoice'),
            ('state', '=', 'posted'),
            ('payment_state', 'in', ('not_paid', 'partial', 'in_payment')),
        ]
        return action

    def action_open_unmatched_bank(self):
        action = self.env['ir.actions.act_window']._for_xml_id(
            'asas_accounting_ui.action_asas_bank_transactions'
        )
        action['domain'] = [('is_reconciled', '=', False)]
        action['context'] = {
            **(action.get('context') or {}),
            'search_default_unreconciled': 1,
        }
        return action

    def action_open_draft_entries(self):
        action = self.env['ir.actions.act_window']._for_xml_id(
            'asas_accounting_ui.action_asas_journal_entries'
        )
        action['domain'] = [('move_type', '=', 'entry'), ('state', '=', 'draft')]
        return action

    def action_open_customer_payments(self):
        return self.env['ir.actions.act_window']._for_xml_id(
            'asas_accounting_ui.action_asas_customer_payments'
        )

    def action_open_vendor_payments(self):
        return self.env['ir.actions.act_window']._for_xml_id(
            'asas_accounting_ui.action_asas_vendor_payments'
        )
