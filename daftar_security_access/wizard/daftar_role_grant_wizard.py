from odoo import api, fields, models
from odoo.exceptions import AccessError, UserError
from odoo.fields import Command


class DaftarRoleGrantWizard(models.TransientModel):
    """Assign one Daftar role pack to a user without granting Settings admin."""

    _name = 'daftar.role.grant.wizard'
    _description = 'Daftar Role Pack Grant Wizard'

    user_id = fields.Many2one('res.users', required=True, string='User')
    role_pack_id = fields.Many2one(
        'res.groups',
        required=True,
        string='Daftar Role Pack',
        domain="[('privilege_id', '=', privilege_id)]",
    )
    privilege_id = fields.Many2one(
        'res.groups.privilege',
        default=lambda self: self.env.ref(
            'daftar_security_access.res_groups_privilege_daftar_role_pack'
        ),
        readonly=True,
    )
    current_pack_ids = fields.Many2many(
        'res.groups',
        string='Current Daftar Packs',
        compute='_compute_current_packs',
    )
    implied_preview = fields.Text(
        string='Native Groups Implied',
        compute='_compute_implied_preview',
    )
    clear_other_packs = fields.Boolean(
        string='Replace Other Daftar Packs',
        default=True,
        help='Recommended: keep a single primary Daftar role pack (user-form radio behaviour).',
    )

    @api.depends('user_id', 'privilege_id')
    def _compute_current_packs(self):
        for wiz in self:
            if not wiz.user_id or not wiz.privilege_id:
                wiz.current_pack_ids = False
                continue
            packs = self.env['res.groups'].search([
                ('privilege_id', '=', wiz.privilege_id.id),
            ])
            wiz.current_pack_ids = wiz.user_id.group_ids & packs

    @api.depends('role_pack_id')
    def _compute_implied_preview(self):
        for wiz in self:
            if not wiz.role_pack_id:
                wiz.implied_preview = ''
                continue
            implied = wiz.role_pack_id.all_implied_ids - wiz.role_pack_id
            names = implied.mapped('full_name')
            wiz.implied_preview = '\n'.join(sorted(names)) if names else ''

    def _check_grant_rights(self):
        self.ensure_one()
        user = self.env.user
        if user.has_group('base.group_system'):
            return
        if user.has_group('daftar_security_access.group_daftar_controller'):
            return
        raise AccessError(
            self.env._('Only System Administrators or Finance Controllers may grant Daftar role packs.')
        )

    def action_apply(self):
        self.ensure_one()
        self._check_grant_rights()
        pack = self.role_pack_id
        if pack.privilege_id != self.privilege_id:
            raise UserError(self.env._('Selected group is not an Daftar role pack.'))

        # Never grant Settings via this wizard.
        system = self.env.ref('base.group_system')
        if system in pack.all_implied_ids:
            raise UserError(
                self.env._(
                    'Refusing to apply pack %(pack)s because it implies Settings (Administration).',
                    pack=pack.display_name,
                )
            )

        user = self.user_id
        commands = []
        if self.clear_other_packs:
            other_packs = self.env['res.groups'].search([
                ('privilege_id', '=', self.privilege_id.id),
                ('id', '!=', pack.id),
            ])
            for other in other_packs:
                if other in user.group_ids:
                    commands.append(Command.unlink(other.id))
        if pack not in user.group_ids:
            commands.append(Command.link(pack.id))
        if commands:
            user.write({'group_ids': commands})
        return {'type': 'ir.actions.act_window_close'}
