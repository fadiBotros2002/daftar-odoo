# -*- coding: utf-8 -*-
from odoo import fields, models


class DaftarEmployeeAdvanceSettlement(models.Model):
    _inherit = 'daftar.employee.advance.settlement'

    payroll_line_id = fields.Many2one(
        'daftar.payroll.run.line',
        string='بند مسير الرواتب',
        copy=False,
        readonly=True,
        ondelete='set null',
        index=True,
    )

    _daftar_adv_settle_payroll_line_uniq = models.Constraint(
        'unique(payroll_line_id)',
        'لا يمكن خصم نفس بند الراتب مرتين ضد سلفة.',
    )
