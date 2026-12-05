# -*- coding: utf-8 -*-
from odoo import fields, models


class DaftarOfficeExpenseType(models.Model):
    _name = 'daftar.office.expense.type'
    _description = 'نوع مصروف مكتب'
    _order = 'sequence, name'

    name = fields.Char(string='الاسم', required=True, translate=True)
    code = fields.Char(string='الرمز', required=True)
    sequence = fields.Integer(default=10)
    active = fields.Boolean(default=True)
    account_id = fields.Many2one(
        'account.account',
        string='حساب المصروف',
        required=True,
        domain="[('account_type', 'in', ('expense', 'expense_direct_cost')), ('active', '=', True)]",
        check_company=True,
    )
    company_id = fields.Many2one(
        'res.company',
        string='الشركة',
        required=True,
        default=lambda self: self.env.company,
    )
    note = fields.Char(string='ملاحظة')

    _daftar_office_expense_type_code_company_uniq = models.Constraint(
        'unique(code, company_id)',
        'رمز نوع المصروف يجب أن يكون فريداً داخل الشركة.',
    )

