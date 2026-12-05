# -*- coding: utf-8 -*-
from odoo import fields, models


class HrEmployee(models.Model):
    _inherit = 'hr.employee'

    # MVP simple salary — NOT statutory payroll; separate from full F08 structures
    asas_basic_salary = fields.Monetary(
        string='الراتب الأساسي',
        currency_field='asas_salary_currency_id',
        groups='asas_payroll_accounting.group_asas_payroll_user',
        tracking=True,
        help='راتب شهري مبسّط لـ MVP — بلا ضرائب أو تأمينات مخترعة.',
    )
    asas_salary_currency_id = fields.Many2one(
        'res.currency',
        string='عملة الراتب',
        default=lambda self: self.env.company.currency_id,
        groups='asas_payroll_accounting.group_asas_payroll_user',
    )
    asas_salary_effective_date = fields.Date(
        string='تاريخ سريان الراتب',
        groups='asas_payroll_accounting.group_asas_payroll_user',
        tracking=True,
    )
    asas_payroll_active = fields.Boolean(
        string='مدرج في المسير المبسط',
        default=True,
        groups='asas_payroll_accounting.group_asas_payroll_user',
        help='فعّل لإدراجه عند توليد مسير الرواتب الشهري.',
    )
