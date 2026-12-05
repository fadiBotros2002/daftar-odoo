# -*- coding: utf-8 -*-
"""F04-UI-6 — post customer invoice via native action_post (no payment)."""

from odoo import Command
from odoo.exceptions import AccessError, UserError
from odoo.tests import tagged
from odoo.addons.account.tests.common import AccountTestInvoicingCommon


@tagged('post_install', '-at_install', 'daftar_accounting_ui')
class TestDaftarPostInvoice(AccountTestInvoicingCommon):
    """Verify Daftar UI posts through the native account.move engine only."""

    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        cls.daftar_form_view = cls.env.ref(
            'daftar_accounting_ui.view_daftar_out_invoice_form',
            raise_if_not_found=False,
        )

    def _create_draft_out_invoice(self):
        # Use Accounting common helper so income/receivable accounts are valid.
        return self.init_invoice(
            'out_invoice',
            partner=self.partner_a,
            invoice_date='2026-11-30',
            post=False,
            products=self.product_a,
        )

    def test_daftar_form_exposes_native_action_post_button(self):
        """Daftar form must call native action_post (not a custom post engine)."""
        self.assertTrue(
            self.daftar_form_view,
            'Daftar customer invoice form view must be installed',
        )
        arch = self.daftar_form_view.arch_db or ''
        self.assertIn('name="action_post"', arch)
        self.assertIn('اعتماد الفاتورة', arch)
        self.assertIn('confirm=', arch)
        self.assertNotIn('action_register_payment', arch)
        self.assertNotIn('sudo', arch.lower())

    def test_action_post_posts_draft_out_invoice_once(self):
        invoice = self._create_draft_out_invoice()
        self.assertEqual(invoice.state, 'draft')
        self.assertTrue(invoice.id)

        move_count_before = self.env['account.move'].search_count([])
        line_count_before = len(invoice.line_ids)

        invoice.with_context(
            validate_analytic=True,
            disable_abnormal_invoice_detection=False,
        ).action_post()

        self.assertEqual(invoice.state, 'posted')
        self.assertNotEqual(invoice.name, '/')
        self.assertEqual(
            self.env['account.move'].search_count([]),
            move_count_before,
            'Posting must not create an extra account.move',
        )
        self.assertGreaterEqual(
            len(invoice.line_ids),
            line_count_before,
            'Posting may complete receivable/tax lines on the same move only',
        )
        self.assertTrue(
            invoice.line_ids.filtered(lambda l: l.account_id.account_type == 'asset_receivable'),
            'Posted customer invoice must have a receivable line',
        )

    def test_action_post_rejects_already_posted(self):
        invoice = self._create_draft_out_invoice()
        invoice.action_post()
        posted_name = invoice.name
        line_ids = set(invoice.line_ids.ids)

        with self.assertRaises(UserError):
            invoice.action_post()

        self.assertEqual(invoice.state, 'posted')
        self.assertEqual(invoice.name, posted_name)
        self.assertEqual(set(invoice.line_ids.ids), line_ids)

    def test_action_post_requires_invoice_group(self):
        invoice = self._create_draft_out_invoice()
        user = self.env['res.users'].create({
            'name': 'Daftar No Invoice Rights',
            'login': 'daftar_ui6_no_invoice',
            'group_ids': [Command.set([self.env.ref('base.group_user').id])],
        })
        with self.assertRaises(AccessError):
            invoice.with_user(user).action_post()
        self.assertEqual(invoice.state, 'draft')
