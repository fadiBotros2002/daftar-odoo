# Part of ASAS Ventures custom ERP. License AGPL-3.

from odoo import api, fields, models


class ResCompany(models.Model):
    _inherit = 'res.company'

    asas_localization_state = fields.Selection(
        selection=[
            ('foundation', 'Foundation Only'),
            ('coa_pending', 'Chart of Accounts Pending'),
            ('localized', 'Localized'),
        ],
        string='ASAS Localization State',
        default='foundation',
        help="Tracks progress of ASAS / Syria accounting localization. "
             "Phase 1A installs the foundation only; CoA and taxes come later.",
    )
    asas_accounting_notes = fields.Text(
        string='ASAS Accounting Notes',
        help="Internal notes for finance setup (not used by accounting engine).",
    )
    asas_target_currency_code = fields.Char(
        string='ASAS Target Currency',
        compute='_compute_asas_currency_info',
        help="Informational. ASAS books target SYP; this field does not change "
             "the company currency.",
    )
    asas_is_syp_company_currency = fields.Boolean(
        string='Company Currency Is SYP',
        compute='_compute_asas_currency_info',
        help="True when the company currency is Syrian Pound (SYP).",
    )

    @api.depends('currency_id', 'currency_id.name')
    def _compute_asas_currency_info(self):
        for company in self:
            code = company.currency_id.name if company.currency_id else False
            company.asas_target_currency_code = 'SYP'
            company.asas_is_syp_company_currency = code == 'SYP'
