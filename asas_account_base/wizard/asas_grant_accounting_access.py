# Part of ASAS Ventures custom ERP. License AGPL-3.

from odoo import _, api, fields, models
from odoo.exceptions import UserError
from odoo.fields import Command


class AsasGrantAccountingAccessWizard(models.TransientModel):
    """Grant Community full-accounting UI access without changing global group implications.

    Assigns ``asas_account_base.group_asas_accountant`` (which implies
    ``account.group_account_user``) to selected users. Does not modify
    ``account.group_account_manager`` implied groups.
    """

    _name = 'asas.grant.accounting.access.wizard'
    _description = 'Grant ASAS Accounting Access'

    user_ids = fields.Many2many(
        comodel_name='res.users',
        string='Users',
        required=True,
        domain="[('share', '=', False)]",
        help="Internal users who should see journal entries and full accounting menus.",
    )
    grant_manager = fields.Boolean(
        string='Also Grant Accounting Administrator',
        help="If set, also assign ASAS Accounting Administrator "
             "(implies account.group_account_manager).",
    )
    info = fields.Text(
        string='Info',
        compute='_compute_info',
        readonly=True,
    )

    @api.depends_context('uid')
    def _compute_info(self):
        message = _(
            "This assigns ASAS accountant groups that imply "
            "account.group_account_user (Show Full Accounting Features). "
            "Standard account.group_account_manager is left unchanged."
        )
        for wizard in self:
            wizard.info = message

    def action_grant(self):
        self.ensure_one()
        if not self.user_ids:
            raise UserError(_("Select at least one user."))

        accountant_group = self.env.ref('asas_account_base.group_asas_accountant')
        commands = [Command.link(accountant_group.id)]
        if self.grant_manager:
            admin_group = self.env.ref('asas_account_base.group_asas_accounting_admin')
            commands.append(Command.link(admin_group.id))

        self.user_ids.write({'group_ids': commands})
        return {'type': 'ir.actions.act_window_close'}
