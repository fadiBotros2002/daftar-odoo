# -*- coding: utf-8 -*-
"""MVP V1 automated tests for Community financial reports."""

from odoo import fields
from odoo.tests import tagged
from odoo.addons.account.tests.common import AccountTestInvoicingCommon


@tagged('post_install', '-at_install', 'daftar_account_reports')
class TestDaftarV1Reports(AccountTestInvoicingCommon):

    def _wizard(self, report_type, **extra):
        return self.env['daftar.financial.report.wizard'].create({
            'report_type': report_type,
            'company_id': self.company_data['company'].id,
            'date_from': fields.Date.from_string('2026-01-01'),
            'date_to': fields.Date.from_string('2026-12-31'),
            'target_move': 'posted',
            **extra,
        })

    def test_trial_balance_after_invoice(self):
        invoice = self.init_invoice(
            'out_invoice',
            partner=self.partner_a,
            invoice_date='2026-06-15',
            post=True,
            products=self.product_a,
        )
        self.assertEqual(invoice.state, 'posted')
        wiz = self._wizard('trial_balance')
        wiz.action_compute()
        self.assertTrue(wiz.line_ids, 'Trial balance must produce lines after a posted invoice')
        account_lines = wiz.line_ids.filtered(lambda l: l.line_type == 'account')
        self.assertTrue(account_lines, 'Expected account rows in trial balance')

    def test_profit_loss_shows_income(self):
        self.init_invoice(
            'out_invoice',
            partner=self.partner_a,
            invoice_date='2026-07-01',
            post=True,
            products=self.product_a,
        )
        wiz = self._wizard('profit_loss')
        wiz.action_compute()
        total = wiz.line_ids.filtered(lambda l: l.name == 'صافي الربح / (الخسارة)')
        self.assertTrue(total)
        self.assertNotEqual(total.balance, 0.0)

    def test_balance_sheet_totals_present(self):
        self.init_invoice(
            'out_invoice',
            partner=self.partner_a,
            invoice_date='2026-08-01',
            post=True,
            products=self.product_a,
        )
        wiz = self._wizard('balance_sheet')
        wiz.action_compute()
        self.assertTrue(wiz.line_ids.filtered(lambda l: 'مجموع الأصول' in (l.name or '')))
        self.assertTrue(wiz.line_ids.filtered(lambda l: 'الالتزامات + حقوق الملكية' in (l.name or '')))

    def test_partner_ledger_for_customer(self):
        self.init_invoice(
            'out_invoice',
            partner=self.partner_a,
            invoice_date='2026-09-01',
            post=True,
            products=self.product_a,
        )
        wiz = self._wizard('partner_ledger', partner_id=self.partner_a.id)
        wiz.action_compute()
        self.assertTrue(
            wiz.line_ids.filtered(lambda l: l.partner_id == self.partner_a),
            'Partner ledger must include the customer lines',
        )
