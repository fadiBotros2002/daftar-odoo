# -*- coding: utf-8 -*-
from odoo import fields
from odoo.exceptions import AccessError, UserError
from odoo.fields import Command
from odoo.tests import tagged
from odoo.addons.account.tests.common import AccountTestInvoicingCommon


@tagged('post_install', '-at_install', 'daftar_office_expenses')
class TestDaftarOfficeExpense(AccountTestInvoicingCommon):

    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        cls.company = cls.company_data['company']
        cls.expense_account = cls.company_data['default_account_expense']
        cls.misc_journal = cls.company_data['default_journal_misc']
        cls.bank_journal = cls.company_data['default_journal_bank']
        cls.expense_type = cls.env['daftar.office.expense.type'].create({
            'name': 'TEST Office',
            'code': 'TSTOFF',
            'account_id': cls.expense_account.id,
            'company_id': cls.company.id,
        })
        cls.syp = cls.env.ref('base.SYP', raise_if_not_found=False) or cls.env['res.currency'].search([
            ('name', '=', 'SYP'),
        ], limit=1)
        if cls.syp and not cls.syp.active:
            cls.syp.active = True
        if cls.syp:
            cls.env['res.currency.rate'].create({
                'name': '2026-01-01',
                'currency_id': cls.syp.id,
                'company_id': cls.company.id,
                'rate': 10000.0,
            })

    def _create_expense(self, amount=100.0, currency=None):
        return self.env['daftar.office.expense'].create({
            'date': fields.Date.from_string('2026-06-15'),
            'expense_type_id': self.expense_type.id,
            'account_id': self.expense_account.id,
            'partner_id': self.partner_a.id,
            'amount': amount,
            'currency_id': (currency or self.company.currency_id).id,
            'company_id': self.company.id,
            'journal_id': self.misc_journal.id,
            'payment_journal_id': self.bank_journal.id,
            'description': 'TEST office expense',
        })

    def test_approve_creates_single_move(self):
        expense = self._create_expense()
        moves_before = self.env['account.move'].search_count([])
        expense.action_approve()
        self.assertEqual(expense.state, 'approved')
        self.assertTrue(expense.move_id)
        self.assertEqual(expense.move_id.state, 'posted')
        self.assertEqual(self.env['account.move'].search_count([]), moves_before + 1)
        expense_line = expense.move_id.line_ids.filtered(lambda l: l.debit > 0)
        self.assertEqual(expense_line.account_id, self.expense_account)
        with self.assertRaises(UserError):
            expense.action_approve()

    def test_pay_and_double_pay_blocked(self):
        expense = self._create_expense()
        expense.action_approve()
        expense.action_pay()
        self.assertEqual(expense.state, 'paid')
        self.assertTrue(expense.payment_id)
        self.assertEqual(expense.payment_id.state, 'paid')
        with self.assertRaises(UserError):
            expense.action_pay()

    def test_syp_expense_converts_to_company_currency(self):
        if not self.syp:
            self.skipTest('SYP currency not available')
        expense = self._create_expense(amount=1000000.0, currency=self.syp)
        expense.action_approve()
        # 1,000,000 SYP / 10000 = 100 USD
        self.assertAlmostEqual(expense.amount_company, 100.0, places=2)
        debit = sum(expense.move_id.line_ids.mapped('debit'))
        self.assertAlmostEqual(debit, 100.0, places=2)

    def test_invoice_group_can_create(self):
        user = self.env['res.users'].create({
            'name': 'Office Clerk',
            'login': 'daftar_office_clerk_test',
            'group_ids': [Command.set([
                self.env.ref('base.group_user').id,
                self.env.ref('account.group_account_invoice').id,
            ])],
        })
        expense = self.env['daftar.office.expense'].with_user(user).create({
            'date': fields.Date.from_string('2026-06-16'),
            'expense_type_id': self.expense_type.id,
            'account_id': self.expense_account.id,
            'partner_id': self.partner_a.id,
            'amount': 50.0,
            'currency_id': self.company.currency_id.id,
            'company_id': self.company.id,
            'journal_id': self.misc_journal.id,
            'description': 'clerk expense',
        })
        self.assertEqual(expense.state, 'draft')

    def test_plain_user_cannot_create(self):
        user = self.env['res.users'].create({
            'name': 'No Acc',
            'login': 'daftar_office_noacc_test',
            'group_ids': [Command.set([self.env.ref('base.group_user').id])],
        })
        with self.assertRaises(AccessError):
            self.env['daftar.office.expense'].with_user(user).create({
                'date': fields.Date.from_string('2026-06-16'),
                'expense_type_id': self.expense_type.id,
                'account_id': self.expense_account.id,
                'partner_id': self.partner_a.id,
                'amount': 50.0,
                'currency_id': self.company.currency_id.id,
                'company_id': self.company.id,
                'journal_id': self.misc_journal.id,
            })
