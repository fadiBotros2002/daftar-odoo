# -*- coding: utf-8 -*-
from odoo import fields, models


class ResCompany(models.Model):
    _inherit = 'res.company'

    daftar_payroll_expense_account_id = fields.Many2one(
        'account.account',
        string='حساب مصروف الرواتب',
        domain="[('account_type', 'in', ('expense', 'expense_direct_cost')), ('active', '=', True)]",
        check_company=True,
        help='Working CoA 630000.',
    )
    daftar_payroll_payable_account_id = fields.Many2one(
        'account.account',
        string='حساب رواتب مستحقة',
        domain="[('account_type', '=', 'liability_current'), ('active', '=', True)]",
        check_company=True,
        help='Working CoA 230000.',
    )
    daftar_payroll_journal_id = fields.Many2one(
        'account.journal',
        string='دفتر مسير الرواتب',
        domain="[('type', '=', 'general'), ('company_id', '=', id)]",
        check_company=True,
    )

