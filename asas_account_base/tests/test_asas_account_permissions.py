# Part of ASAS Ventures custom ERP. License AGPL-3.

from odoo import Command
from odoo.tests import tagged, TransactionCase, new_test_user


@tagged('post_install', '-at_install', 'asas_account_base')
class TestAsasAccountPermissions(TransactionCase):
    """Permission behavior: do not alter global manager → user implications."""

    def test_manager_does_not_imply_account_user(self):
        """Community contract: Administrator does not imply Show Full Accounting Features."""
        manager = self.env.ref('account.group_account_manager')
        account_user = self.env.ref('account.group_account_user')
        self.assertNotIn(
            account_user,
            manager.all_implied_ids,
            "asas_account_base must not make group_account_manager imply group_account_user",
        )

    def test_asas_accountant_implies_account_user(self):
        asas_accountant = self.env.ref('asas_account_base.group_asas_accountant')
        account_user = self.env.ref('account.group_account_user')
        self.assertIn(account_user, asas_accountant.all_implied_ids)

    def test_asas_admin_implies_manager_and_accountant(self):
        asas_admin = self.env.ref('asas_account_base.group_asas_accounting_admin')
        asas_accountant = self.env.ref('asas_account_base.group_asas_accountant')
        manager = self.env.ref('account.group_account_manager')
        account_user = self.env.ref('account.group_account_user')
        self.assertIn(asas_accountant, asas_admin.all_implied_ids)
        self.assertIn(manager, asas_admin.all_implied_ids)
        self.assertIn(account_user, asas_admin.all_implied_ids)

    def test_grant_wizard_assigns_asas_accountant(self):
        user = new_test_user(
            self.env,
            login='asas_acct_wizard_user',
            groups='base.group_user',
        )
        account_user = self.env.ref('account.group_account_user')
        self.assertNotIn(account_user, user.all_group_ids)

        wizard = self.env['asas.grant.accounting.access.wizard'].create({
            'user_ids': [Command.set(user.ids)],
            'grant_manager': False,
        })
        wizard.action_grant()

        user.invalidate_recordset()
        asas_accountant = self.env.ref('asas_account_base.group_asas_accountant')
        self.assertIn(asas_accountant, user.all_group_ids)
        self.assertIn(account_user, user.all_group_ids)

    def test_invoice_user_without_asas_group_lacks_account_user(self):
        user = new_test_user(
            self.env,
            login='asas_invoice_only_user',
            groups='account.group_account_invoice',
        )
        account_user = self.env.ref('account.group_account_user')
        self.assertNotIn(account_user, user.all_group_ids)
