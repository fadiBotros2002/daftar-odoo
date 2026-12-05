# -*- coding: utf-8 -*-
from odoo import models, _


class AccountMove(models.Model):
    _inherit = 'account.move'

    def action_daftar_register_payment(self):
        """Open native payment register with Daftar Arabic wizard view."""
        self.ensure_one()
        action = self.action_register_payment()
        if not isinstance(action, dict):
            return action
        view = self.env.ref(
            'daftar_accounting_ui.view_daftar_payment_register_form',
            raise_if_not_found=False,
        )
        if view:
            action = dict(action)
            action['name'] = _('تسجيل قبض / دفع')
            action['views'] = [(view.id, 'form')]
            action['view_mode'] = 'form'
            ctx = dict(action.get('context') or {})
            ctx['dont_redirect_to_payments'] = True
            action['context'] = ctx
        return action
