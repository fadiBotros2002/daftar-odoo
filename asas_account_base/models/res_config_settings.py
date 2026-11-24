# Part of ASAS Ventures custom ERP. License AGPL-3.

from odoo import fields, models


class ResConfigSettings(models.TransientModel):
    _inherit = 'res.config.settings'

    asas_localization_state = fields.Selection(
        related='company_id.asas_localization_state',
        readonly=False,
    )
    asas_accounting_notes = fields.Text(
        related='company_id.asas_accounting_notes',
        readonly=False,
    )
    asas_target_currency_code = fields.Char(
        related='company_id.asas_target_currency_code',
        readonly=True,
    )
    asas_is_syp_company_currency = fields.Boolean(
        related='company_id.asas_is_syp_company_currency',
        readonly=True,
    )
    asas_localization_ready = fields.Boolean(
        string='ASAS CoA Template Ready',
        compute='_compute_asas_localization_ready',
        help="True once a future ASAS chart template is registered.",
    )

    def _compute_asas_localization_ready(self):
        ChartTemplate = self.env['account.chart.template']
        ready = ChartTemplate._asas_localization_ready()
        for settings in self:
            settings.asas_localization_ready = ready

    def action_asas_open_grant_accounting_access(self):
        self.ensure_one()
        return {
            'type': 'ir.actions.act_window',
            'name': 'Grant ASAS Accounting Access',
            'res_model': 'asas.grant.accounting.access.wizard',
            'view_mode': 'form',
            'target': 'new',
        }
