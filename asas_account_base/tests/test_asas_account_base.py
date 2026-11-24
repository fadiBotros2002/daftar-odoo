# Part of ASAS Ventures custom ERP. License AGPL-3.

from odoo.tests import tagged, TransactionCase


@tagged('post_install', '-at_install', 'asas_account_base')
class TestAsasAccountBaseInstall(TransactionCase):
    """Installation / upgrade safety for asas_account_base (Phase 1A)."""

    def test_module_is_installed(self):
        module = self.env['ir.module.module'].search([('name', '=', 'asas_account_base')], limit=1)
        self.assertTrue(module)
        self.assertEqual(module.state, 'installed')

    def test_company_fields_exist_without_overwriting_currency(self):
        company = self.env.company
        currency_before = company.currency_id
        # Fields from asas_account_base must be readable.
        self.assertIn(
            company.asas_localization_state,
            ('foundation', 'coa_pending', 'localized', False),
        )
        self.assertEqual(company.asas_target_currency_code, 'SYP')
        # Installing/using the module must not change company currency.
        self.assertEqual(company.currency_id, currency_before)

    def test_does_not_create_moves_or_accounts_on_access(self):
        Move = self.env['account.move']
        Account = self.env['account.account']
        move_count = Move.search_count([])
        account_count = Account.search_count([])

        # Touch company / settings fields (no side-effect writes to accounting).
        company = self.env.company
        _ = company.asas_is_syp_company_currency
        settings = self.env['res.config.settings'].create({})
        _ = settings.asas_localization_ready

        self.assertEqual(Move.search_count([]), move_count)
        self.assertEqual(Account.search_count([]), account_count)

    def test_chart_template_extension_point_not_ready(self):
        ChartTemplate = self.env['account.chart.template']
        self.assertFalse(ChartTemplate._asas_localization_ready())
        self.assertEqual(ChartTemplate._asas_get_pending_localization_code(), 'asas_sy')

    def test_asas_groups_exist(self):
        accountant = self.env.ref('asas_account_base.group_asas_accountant')
        admin = self.env.ref('asas_account_base.group_asas_accounting_admin')
        self.assertTrue(accountant)
        self.assertTrue(admin)

    def test_localization_state_write_is_safe(self):
        company = self.env.company
        previous = company.asas_localization_state
        company.asas_localization_state = 'coa_pending'
        self.assertEqual(company.asas_localization_state, 'coa_pending')
        company.asas_localization_state = previous or 'foundation'
