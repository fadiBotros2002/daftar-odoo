# -*- coding: utf-8 -*-
from odoo import fields, models


class ResCompany(models.Model):
    _inherit = 'res.company'

    daftar_employee_advance_account_id = fields.Many2one(
        'account.account',
        string='حساب سلف الموظفين',
        domain="[('account_type', '=', 'asset_receivable'), ('active', '=', True)]",
        check_company=True,
        help='Working CoA 111500 — ذمة مدينة على الموظف.',
    )
    daftar_employee_advance_journal_id = fields.Many2one(
        'account.journal',
        string='دفتر قيود السلف',
        domain="[('type', '=', 'general'), ('company_id', '=', id)]",
        check_company=True,
    )

