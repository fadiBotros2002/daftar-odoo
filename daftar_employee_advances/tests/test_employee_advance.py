# -*- coding: utf-8 -*-
from odoo import fields
from odoo.exceptions import UserError
from odoo.tests import tagged
from odoo.addons.account.tests.common import AccountTestInvoicingCommon


@tagged('post_install', '-at_install', 'daftar_employee_advances')
class TestDaftarEmployeeAdvance(AccountTestInvoicingCommon):

    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        cls.company = cls.company_data['company']
        cls.misc_journal = cls.company_data['default_journal_misc']
        cls.bank_journal = cls.company_data['default_journal_bank']
        cls.advance_account = cls.env['account.account'].search([
            ('code', '=', '111500'),
        ], limit=1)
        if not cls.advance_account:
            cls.advance_account = cls.env['account.account'].create({
                'code': '111500',
                'name': 'Employee Advances TEST',
                'account_type': 'asset_receivable',
                'reconcile': True,
            })
        cls.env.user.group_ids = [(4, cls.env.ref('hr.group_hr_user').id)]
        cls.employee = cls.env['hr.employee'].sudo().create({
            'name': 'TEST Employee Advance',
            'company_id': cls.company.id,
        })
        if not cls.employee.work_contact_id:
            partner = cls.env['res.partner'].sudo().create({
                'name': 'TEST Employee Advance Partner',
                'company_id': cls.company.id,
            })
            cls.employee.sudo().write({'work_contact_id': partner.id})

    def _create_advance(self, amount=500.0):
        return self.env['daftar.employee.advance'].create({
            'employee_id': self.employee.id,
            'partner_id': self.employee.work_contact_id.id,
            'date': fields.Date.from_string('2026-06-01'),
            'amount': amount,
            'currency_id': self.company.currency_id.id,
            'company_id': self.company.id,
            'journal_id': self.misc_journal.id,
            'payment_journal_id': self.bank_journal.id,
            'advance_account_id': self.advance_account.id,
            'reason': 'TEST salary advance',
        })

    def test_disburse_posts_receivable_not_expense(self):
        adv = self._create_advance()
        adv.action_approve()
        self.assertEqual(adv.state, 'approved')
        adv.action_disburse()
        self.assertEqual(adv.state, 'disbursed')
        self.assertTrue(adv.move_id)
        self.assertEqual(adv.move_id.state, 'posted')
        debit = adv.move_id.line_ids.filtered(lambda l: l.debit > 0)
        self.assertEqual(debit.account_id, self.advance_account)
        self.assertEqual(debit.account_id.account_type, 'asset_receivable')
        # No salary expense
        expense_lines = adv.move_id.line_ids.filtered(
            lambda l: l.account_id.account_type in ('expense', 'expense_direct_cost')
        )
        self.assertFalse(expense_lines)
        with self.assertRaises(UserError):
            adv.action_disburse()

    def test_cash_settlement_and_double_blocked(self):
        adv = self._create_advance(amount=300.0)
        adv.action_approve()
        adv.action_disburse()
        wiz = self.env['daftar.employee.advance.settle.wizard'].create({
            'advance_id': adv.id,
            'settlement_type': 'cash',
            'amount': 300.0,
            'currency_id': adv.currency_id.id,
            'payment_journal_id': self.bank_journal.id,
            'date': fields.Date.from_string('2026-06-20'),
        })
        wiz.action_confirm()
        self.assertEqual(adv.state, 'settled')
        self.assertAlmostEqual(adv.remaining_amount, 0.0)
        self.assertEqual(len(adv.settlement_ids), 1)
        with self.assertRaises(UserError):
            adv.action_open_settle_wizard()

    def test_partial_settlement_keeps_disbursed(self):
        adv = self._create_advance(amount=400.0)
        adv.action_approve()
        adv.action_disburse()
        wiz = self.env['daftar.employee.advance.settle.wizard'].create({
            'advance_id': adv.id,
            'settlement_type': 'cash',
            'amount': 150.0,
            'currency_id': adv.currency_id.id,
            'payment_journal_id': self.bank_journal.id,
        })
        wiz.action_confirm()
        self.assertEqual(adv.state, 'disbursed')
        self.assertAlmostEqual(adv.remaining_amount, 250.0)
