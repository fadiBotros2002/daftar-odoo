from odoo import api, fields, models
from odoo.exceptions import AccessError, UserError


class DaftarLockDateWizard(models.TransientModel):
    """Controller-facing lock date UI over native company lock fields (W-LOCK-1).

    Community has no Closing Lock Dates menu. This wizard writes only lock fields
    after verifying the user holds the Finance Controller pack (or Settings).
    Uses a controlled sudo write because res.company CRUD is erp_manager-gated.
    """

    _name = 'daftar.lock.date.wizard'
    _description = 'Daftar Period Lock Date Wizard'

    company_id = fields.Many2one(
        'res.company',
        required=True,
        default=lambda self: self.env.company,
    )
    fiscalyear_lock_date = fields.Date(string='Global Soft Lock Date')
    tax_lock_date = fields.Date(string='Tax Lock Date')
    sale_lock_date = fields.Date(string='Sales Lock Date')
    purchase_lock_date = fields.Date(string='Purchase Lock Date')
    hard_lock_date = fields.Date(
        string='Hard Lock Date',
        help='Irreversible. Prefer soft locks for routine close. Confirm carefully.',
    )
    confirm_hard_lock = fields.Boolean(
        string='I confirm setting/extending the hard lock',
        help='Required when hard_lock_date is set or advanced.',
    )
    note = fields.Text(
        string='Chatter note',
        help='Posted on the company chatter when locks change.',
    )

    @api.model
    def default_get(self, fields_list):
        res = super().default_get(fields_list)
        company = self.env.company
        res.setdefault('company_id', company.id)
        res.setdefault('fiscalyear_lock_date', company.fiscalyear_lock_date)
        res.setdefault('tax_lock_date', company.tax_lock_date)
        res.setdefault('sale_lock_date', company.sale_lock_date)
        res.setdefault('purchase_lock_date', company.purchase_lock_date)
        res.setdefault('hard_lock_date', company.hard_lock_date)
        return res

    def _check_controller_rights(self):
        self.ensure_one()
        user = self.env.user
        if user.has_group('base.group_system'):
            return
        if user.has_group('daftar_security_access.group_daftar_controller'):
            return
        raise AccessError(
            self.env._('Only Finance Controllers (or System Administrators) may set period locks.')
        )

    def action_apply_locks(self):
        self.ensure_one()
        self._check_controller_rights()
        company = self.company_id
        vals = {
            'fiscalyear_lock_date': self.fiscalyear_lock_date,
            'tax_lock_date': self.tax_lock_date,
            'sale_lock_date': self.sale_lock_date,
            'purchase_lock_date': self.purchase_lock_date,
        }

        new_hard = self.hard_lock_date
        old_hard = company.hard_lock_date
        if new_hard:
            if old_hard and new_hard < old_hard:
                raise UserError(self.env._('Hard lock date cannot be moved backwards.'))
            if new_hard != old_hard and not self.confirm_hard_lock:
                raise UserError(
                    self.env._('Tick the hard-lock confirmation before setting or extending the hard lock.')
                )
            vals['hard_lock_date'] = new_hard

        # Controlled elevation: native res.company write ACL is erp_manager-only.
        company.sudo().write(vals)

        if self.note:
            company.sudo().message_post(
                body=self.env._(
                    'Daftar lock wizard by %(user)s: %(note)s',
                    user=self.env.user.display_name,
                    note=self.note,
                )
            )
        else:
            company.sudo().message_post(
                body=self.env._(
                    'Daftar lock wizard applied by %(user)s.',
                    user=self.env.user.display_name,
                )
            )
        return {'type': 'ir.actions.act_window_close'}
