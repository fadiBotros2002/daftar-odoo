# -*- coding: utf-8 -*-
from odoo import fields
from odoo.exceptions import AccessError, UserError
from odoo.fields import Command
from odoo.tests import tagged
from odoo.addons.account.tests.common import AccountTestInvoicingCommon


@tagged('post_install', '-at_install', 'daftar_payroll_accounting')
class TestDaftarPayrollRun(AccountTestInvoicingCommon):

    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        cls.company = cls.company_data['company']
        cls.misc_journal = cls.company_data['default_journal_misc']
        cls.bank_journal = cls.company_data['default_journal_bank']
        cls.expense_account = cls.env['account.account'].search([
            ('code', '=', '630000'),
        ], limit=1) or cls.company_data['default_account_expense']
        cls.payable_account = cls.env['account.account'].search([
            ('code', '=', '230000'),
        ], limit=1)
        if not cls.payable_account:
            cls.payable_account = cls.env['account.account'].create({
                'code': '230000',
                'name': 'Salaries Payable TEST',
                'account_type': 'liability_current',
            })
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
        cls.company.write({
            'daftar_payroll_expense_account_id': cls.expense_account.id,
            'daftar_payroll_payable_account_id': cls.payable_account.id,
            'daftar_payroll_journal_id': cls.misc_journal.id,
            'daftar_employee_advance_account_id': cls.advance_account.id,
            'daftar_employee_advance_journal_id': cls.misc_journal.id,
        })
        cls.payroll_user_group = cls.env.ref('daftar_payroll_accounting.group_daftar_payroll_user')
        cls.payroll_manager_group = cls.env.ref('daftar_payroll_accounting.group_daftar_payroll_manager')
        cls.env.user.group_ids = [
            (4, cls.env.ref('hr.group_hr_user').id),
            (4, cls.payroll_manager_group.id),
        ]
        partner = cls.env['res.partner'].sudo().create({
            'name': 'TEST Payroll Partner',
            'company_id': cls.company.id,
        })
        cls.employee = cls.env['hr.employee'].sudo().create({
            'name': 'TEST Payroll Employee',
            'company_id': cls.company.id,
            'work_contact_id': partner.id,
            'daftar_basic_salary': 1000.0,
            'daftar_salary_currency_id': cls.company.currency_id.id,
            'daftar_salary_effective_date': fields.Date.from_string('2026-01-01'),
            'daftar_payroll_active': True,
        })

    def _create_run(self, year=2026, month='6'):
        return self.env['daftar.payroll.run'].create({
            'year': year,
            'month': month,
            'company_id': self.company.id,
            'journal_id': self.misc_journal.id,
            'payment_journal_id': self.bank_journal.id,
            'expense_account_id': self.expense_account.id,
            'payable_account_id': self.payable_account.id,
        })

    def test_accrue_and_pay_usd(self):
        run = self._create_run()
        run.action_generate_lines()
        self.assertTrue(run.line_ids)
        run.action_accrue()
        self.assertEqual(run.state, 'accrued')
        self.assertTrue(run.move_id)
        self.assertEqual(run.move_id.state, 'posted')
        expense_line = run.move_id.line_ids.filtered(
            lambda l: l.account_id == self.expense_account and l.debit > 0
        )
        self.assertTrue(expense_line)
        self.assertAlmostEqual(sum(expense_line.mapped('debit')), 1000.0)
        run.action_pay()
        self.assertEqual(run.state, 'paid')
        self.assertTrue(run.payment_move_id)
        with self.assertRaises(UserError):
            run.action_pay()

    def test_duplicate_period_blocked(self):
        run1 = self._create_run()
        run1.action_generate_lines()
        run1.action_accrue()
        with self.assertRaises(Exception):
            self._create_run()  # same company+period unique

    def test_duplicate_employee_accrual_blocked(self):
        # Two draft runs same period not allowed by unique period — use different approach:
        # same run with duplicate lines
        run = self._create_run(month='7')
        run.line_ids = [
            Command.create({
                'employee_id': self.employee.id,
                'partner_id': self.employee.work_contact_id.id,
                'currency_id': self.company.currency_id.id,
                'gross_amount': 1000.0,
            }),
        ]
        with self.assertRaises(Exception):
            run.write({
                'line_ids': [Command.create({
                    'employee_id': self.employee.id,
                    'partner_id': self.employee.work_contact_id.id,
                    'currency_id': self.company.currency_id.id,
                    'gross_amount': 1000.0,
                })],
            })

    def test_advance_deduction_on_accrual(self):
        adv = self.env['daftar.employee.advance'].create({
            'employee_id': self.employee.id,
            'partner_id': self.employee.work_contact_id.id,
            'date': fields.Date.from_string('2026-08-01'),
            'amount': 200.0,
            'currency_id': self.company.currency_id.id,
            'company_id': self.company.id,
            'journal_id': self.misc_journal.id,
            'payment_journal_id': self.bank_journal.id,
            'advance_account_id': self.advance_account.id,
        })
        adv.action_approve()
        adv.action_disburse()
        run = self._create_run(month='8')
        run.action_generate_lines()
        line = run.line_ids.filtered(lambda l: l.employee_id == self.employee)
        self.assertTrue(line)
        self.assertAlmostEqual(line.deduction_amount, 200.0)
        self.assertAlmostEqual(line.net_amount, 800.0)
        run.action_accrue()
        self.assertEqual(adv.state, 'settled')
        self.assertAlmostEqual(adv.remaining_amount, 0.0)
        # Deduction credits 111500, not double expense
        advance_credit = run.move_id.line_ids.filtered(
            lambda l: l.account_id == self.advance_account and l.credit > 0
        )
        self.assertTrue(advance_credit)

    def test_payroll_acl_blocks_plain_user(self):
        user = self.env['res.users'].create({
            'name': 'No Payroll',
            'login': 'daftar_no_payroll_test',
            'group_ids': [Command.set([
                self.env.ref('base.group_user').id,
                self.env.ref('account.group_account_invoice').id,
            ])],
        })
        with self.assertRaises(AccessError):
            self.env['daftar.payroll.run'].with_user(user).create({
                'year': 2026,
                'month': '9',
                'company_id': self.company.id,
                'journal_id': self.misc_journal.id,
                'expense_account_id': self.expense_account.id,
                'payable_account_id': self.payable_account.id,
            })

    def test_syp_salary_line(self):
        syp = self.env.ref('base.SYP', raise_if_not_found=False) or self.env['res.currency'].search([
            ('name', '=', 'SYP'),
        ], limit=1)
        if not syp:
            self.skipTest('SYP not available')
        if not syp.active:
            syp.active = True
        self.env['res.currency.rate'].search([
            ('currency_id', '=', syp.id),
            ('company_id', '=', self.company.id),
        ]).unlink()
        self.env['res.currency.rate'].create({
            'name': '2026-01-01',
            'currency_id': syp.id,
            'company_id': self.company.id,
            'rate': 10000.0,
        })
        emp = self.env['hr.employee'].create({
            'name': 'TEST SYP Employee',
            'company_id': self.company.id,
            'daftar_basic_salary': 5000000.0,
            'daftar_salary_currency_id': syp.id,
            'daftar_salary_effective_date': fields.Date.from_string('2026-01-01'),
            'daftar_payroll_active': True,
            'work_contact_id': self.env['res.partner'].create({
                'name': 'TEST SYP Partner',
                'company_id': self.company.id,
            }).id,
        })
        run = self._create_run(month='10')
        run.line_ids = [Command.create({
            'employee_id': emp.id,
            'partner_id': emp.work_contact_id.id,
            'currency_id': syp.id,
            'gross_amount': 5000000.0,
        })]
        run.action_accrue()
        # 5,000,000 / 10000 = 500 USD
        self.assertAlmostEqual(run.amount_gross, 500.0, places=2)
