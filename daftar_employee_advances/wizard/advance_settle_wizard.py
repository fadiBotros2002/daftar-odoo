# -*- coding: utf-8 -*-
from odoo import api, fields, models, _
from odoo.exceptions import UserError
from odoo.fields import Command
from odoo.tools import float_compare


class DaftarEmployeeAdvanceSettleWizard(models.TransientModel):
    _name = 'daftar.employee.advance.settle.wizard'
    _description = 'معالج تسوية سلفة'

    advance_id = fields.Many2one('daftar.employee.advance', required=True)
    settlement_type = fields.Selection(
        [
            ('cash', 'رد نقدي/بنكي'),
            ('payroll', 'خصم من الراتب (لاحقاً عبر المسير)'),
        ],
        string='طريقة التسوية',
        required=True,
        default='cash',
    )
    amount = fields.Monetary(required=True, currency_field='currency_id')
    currency_id = fields.Many2one('res.currency', required=True)
    payment_journal_id = fields.Many2one(
        'account.journal',
        string='دفتر الاستلام',
        domain="[('type', 'in', ('bank', 'cash'))]",
    )
    date = fields.Date(required=True, default=fields.Date.context_today)
    note = fields.Char(string='ملاحظة')

    @api.onchange('advance_id')
    def _onchange_advance_id(self):
        if self.advance_id:
            self.currency_id = self.advance_id.currency_id
            self.amount = self.advance_id.remaining_amount

    def action_confirm(self):
        self.ensure_one()
        advance = self.advance_id
        if self.settlement_type == 'payroll':
            raise UserError(_(
                'خصم الراتب يتم تلقائياً عند استحقاق مسير الرواتب المرتبط بالسلفة. '
                'استخدم الرد النقدي هنا، أو اربط السلفة في بند المسير.'
            ))
        if float_compare(self.amount, advance.remaining_amount, precision_rounding=advance.currency_id.rounding) > 0:
            raise UserError(_('المبلغ يتجاوز المتبقي.'))
        if not self.payment_journal_id:
            raise UserError(_('اختر دفتر الاستلام.'))
        liquidity = self.payment_journal_id.default_account_id
        if not liquidity:
            raise UserError(_('دفتر الاستلام بلا حساب افتراضي.'))

        company_amount = advance.currency_id._convert(
            self.amount,
            advance.company_id.currency_id,
            advance.company_id,
            self.date,
        )
        label = _('تسوية سلفة %s') % advance.name
        # Dr Bank / Cr 111500
        move = self.env['account.move'].create({
            'move_type': 'entry',
            'journal_id': advance.journal_id.id,
            'date': self.date,
            'ref': _('Settle %s') % advance.name,
            'company_id': advance.company_id.id,
            'line_ids': [
                Command.create({
                    'name': label,
                    'account_id': liquidity.id,
                    'partner_id': advance.partner_id.id,
                    'debit': company_amount,
                    'credit': 0.0,
                    'currency_id': advance.currency_id.id,
                    'amount_currency': self.amount,
                }),
                Command.create({
                    'name': label,
                    'account_id': advance.advance_account_id.id,
                    'partner_id': advance.partner_id.id,
                    'debit': 0.0,
                    'credit': company_amount,
                    'currency_id': advance.currency_id.id,
                    'amount_currency': -self.amount,
                }),
            ],
        })
        move.action_post()
        # Reconcile advance receivable lines if possible
        adv_lines = (advance.move_id.line_ids + move.line_ids).filtered(
            lambda l: l.account_id == advance.advance_account_id
            and l.partner_id == advance.partner_id
            and not l.reconciled
        )
        if len(adv_lines) >= 2:
            adv_lines.reconcile()
        advance._register_settlement(
            amount=self.amount,
            settlement_type='cash',
            move=move,
            date=self.date,
            note=self.note,
        )
        return {'type': 'ir.actions.act_window_close'}
