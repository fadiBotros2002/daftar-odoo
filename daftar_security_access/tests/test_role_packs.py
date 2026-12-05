from odoo.exceptions import AccessError, UserError
from odoo.tests import tagged, TransactionCase


@tagged('post_install', '-at_install', 'daftar_security')
class TestDaftarRolePacks(TransactionCase):
    """F02 smoke: imply graph, no Settings leak, grant + lock wizards."""

    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        cls.Users = cls.env['res.users'].with_context(no_reset_password=True)
        cls.group_system = cls.env.ref('base.group_system')
        cls.group_user = cls.env.ref('base.group_user')
        cls.group_account_user = cls.env.ref('account.group_account_user')
        cls.group_account_manager = cls.env.ref('account.group_account_manager')
        cls.group_account_invoice = cls.env.ref('account.group_account_invoice')
        cls.group_account_basic = cls.env.ref('account.group_account_basic')
        cls.group_account_readonly = cls.env.ref('account.group_account_readonly')

        cls.pack_accountant = cls.env.ref('daftar_security_access.group_daftar_accountant')
        cls.pack_accounting_admin = cls.env.ref('daftar_security_access.group_daftar_accounting_admin')
        cls.pack_controller = cls.env.ref('daftar_security_access.group_daftar_controller')
        cls.pack_auditor = cls.env.ref('daftar_security_access.group_daftar_auditor')
        cls.pack_ap = cls.env.ref('daftar_security_access.group_daftar_ap_clerk')
        cls.pack_ar = cls.env.ref('daftar_security_access.group_daftar_ar_clerk')
        cls.pack_treasury = cls.env.ref('daftar_security_access.group_daftar_treasury')

    def test_01_accountant_implies_account_user_not_system(self):
        implied = self.pack_accountant.all_implied_ids
        self.assertIn(self.group_account_user, implied)
        self.assertNotIn(self.group_system, implied)

    def test_02_accounting_admin_dual_grant_ki005(self):
        """Accounting Admin must carry manager + user without changing global manager imply."""
        implied = self.pack_accounting_admin.all_implied_ids
        self.assertIn(self.group_account_manager, implied)
        self.assertIn(self.group_account_user, implied)
        self.assertNotIn(self.group_system, implied)
        # Native manager still must NOT imply account_user (ADR-007 preserved).
        self.assertNotIn(self.group_account_user, self.group_account_manager.implied_ids)

    def test_03_clerks_have_invoice_not_user(self):
        ui_ar = self.env.ref('daftar_security_access.group_daftar_ui_ar')
        ui_ap = self.env.ref('daftar_security_access.group_daftar_ui_ap')
        for pack in (self.pack_ap, self.pack_ar):
            implied = pack.all_implied_ids
            self.assertIn(self.group_account_invoice, implied)
            self.assertNotIn(self.group_account_user, implied)
            self.assertNotIn(self.group_system, implied)
        self.assertIn(ui_ar, self.pack_ar.all_implied_ids)
        self.assertNotIn(ui_ap, self.pack_ar.all_implied_ids)
        self.assertIn(ui_ap, self.pack_ap.all_implied_ids)
        self.assertNotIn(ui_ar, self.pack_ap.all_implied_ids)

    def test_04_treasury_has_basic(self):
        implied = self.pack_treasury.all_implied_ids
        self.assertIn(self.group_account_basic, implied)
        self.assertNotIn(self.group_account_user, implied)

    def test_05_auditor_readonly_only(self):
        implied = self.pack_auditor.all_implied_ids
        self.assertIn(self.group_account_readonly, implied)
        self.assertNotIn(self.group_account_invoice, implied)
        self.assertNotIn(self.group_account_user, implied)

    def test_06_no_pack_implies_system(self):
        packs = [
            self.pack_accountant,
            self.pack_accounting_admin,
            self.pack_controller,
            self.pack_auditor,
            self.pack_ap,
            self.pack_ar,
            self.pack_treasury,
        ]
        for pack in packs:
            self.assertNotIn(
                self.group_system,
                pack.all_implied_ids,
                f'{pack.name} must not imply Settings',
            )

    def test_07_grant_wizard_applies_accountant(self):
        user = self.Users.create({
            'name': 'F02 Test Accountant',
            'login': 'f02_test_accountant',
            'group_ids': [(6, 0, [self.group_user.id])],
        })
        wiz = self.env['daftar.role.grant.wizard'].create({
            'user_id': user.id,
            'role_pack_id': self.pack_accountant.id,
        })
        wiz.action_apply()
        user.invalidate_recordset()
        self.assertIn(self.pack_accountant, user.group_ids)
        self.assertTrue(user.has_group('account.group_account_user'))
        self.assertFalse(user.has_group('base.group_system'))

    def test_08_grant_wizard_replaces_pack(self):
        user = self.Users.create({
            'name': 'F02 Test Replace',
            'login': 'f02_test_replace',
            'group_ids': [(6, 0, [self.group_user.id, self.pack_ap.id])],
        })
        wiz = self.env['daftar.role.grant.wizard'].create({
            'user_id': user.id,
            'role_pack_id': self.pack_ar.id,
            'clear_other_packs': True,
        })
        wiz.action_apply()
        user.invalidate_recordset()
        self.assertIn(self.pack_ar, user.group_ids)
        self.assertNotIn(self.pack_ap, user.group_ids)

    def test_09_non_controller_cannot_grant(self):
        clerk = self.Users.create({
            'name': 'F02 Clerk Granter',
            'login': 'f02_clerk_granter',
            'group_ids': [(6, 0, [self.group_user.id, self.pack_ap.id])],
        })
        target = self.Users.create({
            'name': 'F02 Target',
            'login': 'f02_target',
            'group_ids': [(6, 0, [self.group_user.id])],
        })
        # ACL blocks wizard create for non-controller (before action_apply).
        with self.assertRaises(AccessError):
            self.env['daftar.role.grant.wizard'].with_user(clerk).create({
                'user_id': target.id,
                'role_pack_id': self.pack_accountant.id,
            })

    def test_10_lock_wizard_requires_controller(self):
        clerk = self.Users.create({
            'name': 'F02 Lock Clerk',
            'login': 'f02_lock_clerk',
            'group_ids': [(6, 0, [self.group_user.id, self.pack_accountant.id])],
        })
        # ACL blocks lock wizard create for non-controller.
        with self.assertRaises(AccessError):
            self.env['daftar.lock.date.wizard'].with_user(clerk).create({
                'company_id': self.env.company.id,
                'fiscalyear_lock_date': '2020-01-01',
            })

    def test_11_controller_can_set_soft_lock(self):
        controller = self.Users.create({
            'name': 'F02 Controller',
            'login': 'f02_controller',
            'group_ids': [(6, 0, [self.group_user.id, self.pack_controller.id])],
        })
        wiz = self.env['daftar.lock.date.wizard'].with_user(controller).create({
            'company_id': self.env.company.id,
            'fiscalyear_lock_date': '2019-12-31',
            'note': 'F02 unit test soft lock',
        })
        wiz.action_apply_locks()
        self.assertEqual(self.env.company.fiscalyear_lock_date.isoformat(), '2019-12-31')

    def test_12_hard_lock_needs_confirmation(self):
        controller = self.Users.create({
            'name': 'F02 Hard Lock Ctrl',
            'login': 'f02_hard_lock_ctrl',
            'group_ids': [(6, 0, [self.group_user.id, self.pack_controller.id])],
        })
        wiz = self.env['daftar.lock.date.wizard'].with_user(controller).create({
            'company_id': self.env.company.id,
            'hard_lock_date': '2018-01-01',
            'confirm_hard_lock': False,
        })
        with self.assertRaises(UserError):
            wiz.action_apply_locks()

    def test_13_approval_matrix_placeholder_defaults(self):
        row = self.env['daftar.approval.matrix'].create({
            'name': 'Vendor bill interim SOP',
            'document_type': 'vendor_bill',
            'notes': 'SEC-THRESH-1 open',
        })
        self.assertFalse(row.threshold_set)
        self.assertTrue(row.block_self_approve)
