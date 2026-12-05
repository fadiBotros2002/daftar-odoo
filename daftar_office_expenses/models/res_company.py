# -*- coding: utf-8 -*-
from odoo import fields, models


class ResCompany(models.Model):
    _inherit = 'res.company'

    daftar_office_expense_journal_id = fields.Many2one(
        'account.journal',
        string='دفتر مصاريف المكتب',
        domain="[('type', '=', 'general'), ('company_id', '=', id)]",
        check_company=True,
        help='دفتر القيود اليومية لاعتماد مصاريف المكتب (استحقاق).',
    )
    daftar_office_expense_account_id = fields.Many2one(
        'account.account',
        string='حساب مصاريف المكتب الافتراضي',
        domain="[('account_type', 'in', ('expense', 'expense_direct_cost')), ('active', '=', True)]",
        check_company=True,
        help='افتراضي: 614000 مصاريف مكتبية وإدارية (DEV working CoA).',
    )

