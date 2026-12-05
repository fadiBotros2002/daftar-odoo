# -*- coding: utf-8 -*-
from odoo import fields, models


class HrEmployee(models.Model):
    _inherit = 'hr.employee'

    # MVP simple salary — NOT statutory payroll; separate from full F08 structures
    daftar_basic_salary = fields.Monetary(
        string='الراتب الأساسي',
        currency_field='daftar_salary_currency_id',
        groups='daftar_payroll_accounting.group_daftar_payroll_user',
        tracking=True,
        help='راتب شهري مبسّط لـ MVP — بلا ضرائب أو تأمينات مخترعة.',
    )
    daftar_salary_currency_id = fields.Many2one(
        'res.currency',
        string='عملة الراتب',
        default=lambda self: self.env.company.currency_id,
        groups='daftar_payroll_accounting.group_daftar_payroll_user',
    )
    daftar_salary_effective_date = fields.Date(
        string='تاريخ سريان الراتب',
        groups='daftar_payroll_accounting.group_daftar_payroll_user',
        tracking=True,
    )
    daftar_payroll_active = fields.Boolean(
        string='مدرج في المسير المبسط',
        default=True,
        groups='daftar_payroll_accounting.group_daftar_payroll_user',
        help='فعّل لإدراجه عند توليد مسير الرواتب الشهري.',
    )
