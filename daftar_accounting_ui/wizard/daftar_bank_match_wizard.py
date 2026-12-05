# -*- coding: utf-8 -*-
from odoo import api, fields, models, _
from odoo.exceptions import UserError


class DaftarBankMatchWizard(models.TransientModel):
    """Match a bank statement line to an outstanding payment (Community path).

    Mirrors Odoo CE test pattern: change statement suspense AML to the payment
    outstanding account, then reconcile with the payment liquidity line.
    Clears OR/OP (e.g. 101403/101404) onto bank liquidity (e.g. 101401).
    """
    _name = 'daftar.bank.match.wizard'
    _description = 'Daftar Bank Match Wizard'

    statement_line_id = fields.Many2one(
        'account.bank.statement.line',
        string='حركة البنك',
        required=True,
        readonly=True,
    )
    journal_id = fields.Many2one(
        related='statement_line_id.journal_id',
        string='الدفتر',
    )
    amount = fields.Monetary(
        related='statement_line_id.amount',
        string='مبلغ الحركة',
        currency_field='currency_id',
    )
    currency_id = fields.Many2one(related='statement_line_id.currency_id')
    partner_id = fields.Many2one(related='statement_line_id.partner_id')
    payment_id = fields.Many2one(
        'account.payment',
        string='الدفعة المعلّقة',
        required=True,
        domain="[('state', 'in', ('paid', 'in_process', 'reconciled')),"
               " ('is_matched', '=', False),"
               " ('journal_id', '=', journal_id)]",
    )

    @api.onchange('statement_line_id')
    def _onchange_statement_line_id(self):
        if not self.statement_line_id:
            return
        st = self.statement_line_id
        domain = [
            ('state', 'in', ('paid', 'in_process', 'reconciled')),
            ('is_matched', '=', False),
            ('journal_id', '=', st.journal_id.id),
        ]
        if st.amount >= 0:
            domain.append(('payment_type', '=', 'inbound'))
        else:
            domain.append(('payment_type', '=', 'outbound'))
        if st.partner_id:
            domain.append(('partner_id', '=', st.partner_id.id))
        payments = self.env['account.payment'].search(domain, limit=20)
        # Prefer amount match
        amount_abs = abs(st.amount)
        exact = payments.filtered(
            lambda p: p.currency_id.compare_amounts(p.amount, amount_abs) == 0
        )
        if exact:
            self.payment_id = exact[0]
        elif len(payments) == 1:
            self.payment_id = payments[0]
        return {'domain': {'payment_id': domain}}

    def action_confirm(self):
        self.ensure_one()
        st_line = self.statement_line_id
        payment = self.payment_id

        if st_line.is_reconciled:
            raise UserError(_('هذه الحركة مطابقة مسبقاً.'))
        if payment.is_matched:
            raise UserError(_('هذه الدفعة مطابقة مسبقاً مع البنك.'))
        if payment.journal_id != st_line.journal_id:
            raise UserError(_('دفتر الدفعة يجب أن يطابق دفتر حركة البنك.'))

        amount_abs = abs(st_line.amount)
        if payment.currency_id.compare_amounts(payment.amount, amount_abs) != 0:
            raise UserError(_(
                'المبلغ غير متطابق: حركة البنك %s مقابل الدفعة %s.',
                amount_abs,
                payment.amount,
            ))

        # Community reconcile (Enterprise bank widget not available)
        _liq, st_suspense, _other = st_line.with_context(
            skip_account_move_synchronization=True
        )._seek_for_lines()
        if not st_suspense:
            raise UserError(_('لا يوجد بند معلّق (Suspense) على حركة البنك.'))

        pay_liquidity, _counterpart, _writeoff = payment._seek_for_lines()
        if not pay_liquidity:
            raise UserError(_('لا يوجد بند سيولة/معلّق على الدفعة.'))

        st_suspense.account_id = pay_liquidity.account_id
        (st_suspense + pay_liquidity).reconcile()

        return {
            'type': 'ir.actions.client',
            'tag': 'display_notification',
            'params': {
                'title': _('تمت المطابقة'),
                'message': _('طُوبقت حركة البنك مع الدفعة %s.', payment.name),
                'type': 'success',
                'next': {'type': 'ir.actions.act_window_close'},
            },
        }
