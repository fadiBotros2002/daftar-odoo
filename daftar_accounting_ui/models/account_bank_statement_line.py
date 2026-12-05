# -*- coding: utf-8 -*-
from odoo import models, _
from odoo.exceptions import UserError


class AccountBankStatementLine(models.Model):
    _inherit = 'account.bank.statement.line'

    def action_daftar_open_match_wizard(self):
        """Open Daftar Community match wizard (Enterprise bank widget not used)."""
        self.ensure_one()
        if self.is_reconciled:
            raise UserError(_('هذه الحركة مطابقة مسبقاً.'))
        if self.state != 'posted':
            raise UserError(_('يجب أن تكون حركة البنك مرحّلة قبل المطابقة.'))
        return {
            'type': 'ir.actions.act_window',
            'name': _('مطابقة حركة بنك'),
            'res_model': 'daftar.bank.match.wizard',
            'view_mode': 'form',
            'target': 'new',
            'context': {
                'default_statement_line_id': self.id,
            },
        }
