# -*- coding: utf-8 -*-
from odoo import api, fields, models, _
from odoo.exceptions import UserError, ValidationError
from odoo.fields import Command
from odoo.tools import float_compare, float_is_zero


class DaftarEmployeeAdvance(models.Model):
    _name = 'daftar.employee.advance'
    _description = 'سلفة موظف'
    _inherit = ['mail.thread', 'mail.activity.mixin']
    _order = 'date desc, id desc'
    _check_company_auto = True

    name = fields.Char(
        string='المرجع',
        required=True,
        copy=False,
        readonly=True,
        default=lambda self: _('جديد'),
        tracking=True,
    )
    employee_id = fields.Many2one(
        'hr.employee',
        string='الموظف',
        required=True,
        tracking=True,
        check_company=True,
    )
    partner_id = fields.Many2one(
        'res.partner',
        string='شريك الموظف',
        required=True,
        tracking=True,
        check_company=True,
    )
    advance_type = fields.Selection(
        [
            ('salary', 'سلفة راتب'),
            ('expense', 'سلفة مصروف'),
        ],
        string='النوع',
        default='salary',
        required=True,
        tracking=True,
    )
    date = fields.Date(
        string='التاريخ',
        required=True,
        default=fields.Date.context_today,
        tracking=True,
    )
    amount = fields.Monetary(
        string='المبلغ',
        required=True,
        currency_field='currency_id',
        tracking=True,
    )
    currency_id = fields.Many2one(
        'res.currency',
        string='العملة',
        required=True,
        default=lambda self: self.env.company.currency_id,
        tracking=True,
    )
    company_id = fields.Many2one(
        'res.company',
        string='الشركة',
        required=True,
        default=lambda self: self.env.company,
        index=True,
    )
    company_currency_id = fields.Many2one(related='company_id.currency_id')
    amount_company = fields.Monetary(
        string='بعملة الشركة',
        currency_field='company_currency_id',
        compute='_compute_amount_company',
        store=True,
    )
    reason = fields.Char(string='السبب', tracking=True)
    state = fields.Selection(
        [
            ('draft', 'مسودة'),
            ('approved', 'معتمدة'),
            ('disbursed', 'مصروفة'),
            ('settled', 'مسوّاة'),
            ('cancelled', 'ملغاة'),
        ],
        string='الحالة',
        default='draft',
        required=True,
        tracking=True,
        copy=False,
        index=True,
    )
    journal_id = fields.Many2one(
        'account.journal',
        string='دفتر القيد',
        required=True,
        domain="[('type', '=', 'general'), ('company_id', '=', company_id)]",
        check_company=True,
    )
    payment_journal_id = fields.Many2one(
        'account.journal',
        string='دفتر الصرف',
        domain="[('type', 'in', ('bank', 'cash')), ('company_id', '=', company_id)]",
        check_company=True,
    )
    advance_account_id = fields.Many2one(
        'account.account',
        string='حساب السلفة',
        required=True,
        domain="[('account_type', '=', 'asset_receivable'), ('active', '=', True)]",
        check_company=True,
        groups='account.group_account_user',
    )
    move_id = fields.Many2one(
        'account.move',
        string='قيد الصرف',
        copy=False,
        readonly=True,
        check_company=True,
    )
    settled_amount = fields.Monetary(
        string='المسوّى',
        currency_field='currency_id',
        compute='_compute_balances',
        store=True,
    )
    remaining_amount = fields.Monetary(
        string='المتبقي',
        currency_field='currency_id',
        compute='_compute_balances',
        store=True,
    )
    settlement_ids = fields.One2many(
        'daftar.employee.advance.settlement',
        'advance_id',
        string='التسويات',
        copy=False,
    )
    notes = fields.Text(string='ملاحظات')

    _daftar_adv_amount_positive = models.Constraint(
        'CHECK(amount > 0)',
        'مبلغ السلفة يجب أن يكون أكبر من صفر.',
    )
    _daftar_adv_move_uniq = models.Constraint(
        'unique(move_id)',
        'لا يمكن ربط نفس قيد الصرف بأكثر من سلفة.',
    )

    @api.depends('amount', 'currency_id', 'company_id', 'date')
    def _compute_amount_company(self):
        for rec in self:
            if not rec.currency_id or not rec.company_id:
                rec.amount_company = 0.0
                continue
            rec.amount_company = rec.currency_id._convert(
                rec.amount,
                rec.company_id.currency_id,
                rec.company_id,
                rec.date or fields.Date.context_today(rec),
            )

    @api.depends('amount', 'settlement_ids.amount', 'settlement_ids.state')
    def _compute_balances(self):
        for rec in self:
            settled = sum(
                s.amount for s in rec.settlement_ids if s.state == 'done'
            )
            rec.settled_amount = settled
            rec.remaining_amount = rec.amount - settled

    @api.onchange('employee_id')
    def _onchange_employee_id(self):
        if self.employee_id:
            partner = self.employee_id.work_contact_id
            if not partner:
                raise UserError(_('الموظف بلا جهة اتصال عمل. أنشئ/اربط work contact أولاً.'))
            self.partner_id = partner

    @api.onchange('company_id')
    def _onchange_company_id(self):
        company = self.company_id or self.env.company
        if company.daftar_employee_advance_journal_id:
            self.journal_id = company.daftar_employee_advance_journal_id
        if company.daftar_employee_advance_account_id:
            self.advance_account_id = company.daftar_employee_advance_account_id

    @api.model_create_multi
    def create(self, vals_list):
        for vals in vals_list:
            if vals.get('name', _('جديد')) in (_('جديد'), 'جديد', '/'):
                vals['name'] = self.env['ir.sequence'].next_by_code('daftar.employee.advance') or _('سلفة')
            company = self.env['res.company'].browse(vals.get('company_id')) or self.env.company
            if not vals.get('journal_id') and company.daftar_employee_advance_journal_id:
                vals['journal_id'] = company.daftar_employee_advance_journal_id.id
            if not vals.get('advance_account_id') and company.daftar_employee_advance_account_id:
                vals['advance_account_id'] = company.daftar_employee_advance_account_id.id
            if vals.get('employee_id') and not vals.get('partner_id'):
                emp = self.env['hr.employee'].browse(vals['employee_id'])
                if emp.work_contact_id:
                    vals['partner_id'] = emp.work_contact_id.id
        return super().create(vals_list)

    def action_approve(self):
        for rec in self:
            if rec.state != 'draft':
                raise UserError(_('الاعتماد للمسودات فقط.'))
            if not rec.partner_id:
                raise UserError(_('شريك الموظف مطلوب.'))
            rec.state = 'approved'
        return True

    def action_disburse(self):
        for rec in self:
            if rec.state != 'approved':
                raise UserError(_('الصرف للسلف المعتمدة فقط.'))
            if rec.move_id:
                raise UserError(_('تم صرف هذه السلفة مسبقاً — منع الصرف المزدوج.'))
            if not rec.payment_journal_id:
                raise UserError(_('اختر دفتر الصرف (بنك/صندوق).'))
            liquidity = rec.payment_journal_id.default_account_id
            if not liquidity:
                raise UserError(_('دفتر الصرف بلا حساب افتراضي.'))
            company_amount = rec.amount_company
            amount_currency = rec.amount
            currency = rec.currency_id
            label = _('صرف سلفة %s — %s') % (rec.name, rec.employee_id.name)
            # Dr 111500 / Cr Bank — NOT salary expense
            move = self.env['account.move'].create({
                'move_type': 'entry',
                'journal_id': rec.journal_id.id,
                'date': rec.date,
                'ref': rec.name,
                'company_id': rec.company_id.id,
                'line_ids': [
                    Command.create({
                        'name': label,
                        'account_id': rec.advance_account_id.id,
                        'partner_id': rec.partner_id.id,
                        'debit': company_amount,
                        'credit': 0.0,
                        'currency_id': currency.id,
                        'amount_currency': amount_currency,
                    }),
                    Command.create({
                        'name': label,
                        'account_id': liquidity.id,
                        'partner_id': rec.partner_id.id,
                        'debit': 0.0,
                        'credit': company_amount,
                        'currency_id': currency.id,
                        'amount_currency': -amount_currency,
                    }),
                ],
            })
            move.action_post()
            rec.write({
                'move_id': move.id,
                'state': 'disbursed',
            })
        return True

    def action_open_settle_wizard(self):
        self.ensure_one()
        if self.state not in ('disbursed',):
            raise UserError(_('التسوية للسلف المصروفة فقط.'))
        if float_compare(self.remaining_amount, 0.0, precision_rounding=self.currency_id.rounding) <= 0:
            raise UserError(_('لا يوجد رصيد متبقي للتسوية.'))
        return {
            'type': 'ir.actions.act_window',
            'name': _('تسوية سلفة'),
            'res_model': 'daftar.employee.advance.settle.wizard',
            'view_mode': 'form',
            'target': 'new',
            'context': {
                'default_advance_id': self.id,
                'default_amount': self.remaining_amount,
                'default_currency_id': self.currency_id.id,
            },
        }

    def action_open_move(self):
        self.ensure_one()
        if not self.move_id:
            raise UserError(_('لا يوجد قيد صرف.'))
        return {
            'type': 'ir.actions.act_window',
            'res_model': 'account.move',
            'res_id': self.move_id.id,
            'view_mode': 'form',
            'target': 'current',
        }

    def action_cancel(self):
        for rec in self:
            if rec.state in ('disbursed', 'settled'):
                raise UserError(_('لا يمكن إلغاء سلفة مصروفة/مسوّاة من هنا.'))
            rec.state = 'cancelled'
        return True

    def _register_settlement(self, amount, settlement_type, move=None, date=None, note=None, extra_vals=None):
        """Create a done settlement and update state. Called by wizard/payroll."""
        self.ensure_one()
        if self.state not in ('disbursed',):
            raise UserError(_('التسوية للسلف المصروفة فقط.'))
        if float_compare(amount, 0.0, precision_rounding=self.currency_id.rounding) <= 0:
            raise UserError(_('مبلغ التسوية يجب أن يكون أكبر من صفر.'))
        if float_compare(amount, self.remaining_amount, precision_rounding=self.currency_id.rounding) > 0:
            raise UserError(_('مبلغ التسوية يتجاوز الرصيد المتبقي.'))
        vals = {
            'advance_id': self.id,
            'amount': amount,
            'currency_id': self.currency_id.id,
            'settlement_type': settlement_type,
            'date': date or fields.Date.context_today(self),
            'move_id': move.id if move else False,
            'note': note,
            'state': 'done',
            'company_id': self.company_id.id,
        }
        if extra_vals:
            vals.update(extra_vals)
        settlement = self.env['daftar.employee.advance.settlement'].create(vals)
        self.invalidate_recordset(['settled_amount', 'remaining_amount'])
        self._compute_balances()
        if float_is_zero(self.remaining_amount, precision_rounding=self.currency_id.rounding):
            self.state = 'settled'
        return settlement


class DaftarEmployeeAdvanceSettlement(models.Model):
    _name = 'daftar.employee.advance.settlement'
    _description = 'تسوية سلفة موظف'
    _order = 'date desc, id desc'

    advance_id = fields.Many2one(
        'daftar.employee.advance',
        string='السلفة',
        required=True,
        ondelete='cascade',
        index=True,
    )
    date = fields.Date(required=True, default=fields.Date.context_today)
    amount = fields.Monetary(required=True, currency_field='currency_id')
    currency_id = fields.Many2one('res.currency', required=True)
    settlement_type = fields.Selection(
        [
            ('cash', 'رد نقدي/بنكي'),
            ('payroll', 'خصم من الراتب'),
        ],
        string='طريقة التسوية',
        required=True,
    )
    move_id = fields.Many2one('account.move', string='القيد', copy=False, readonly=True)
    state = fields.Selection(
        [('done', 'منفّذة'), ('cancelled', 'ملغاة')],
        default='done',
        required=True,
    )
    note = fields.Char(string='ملاحظة')
    company_id = fields.Many2one('res.company', required=True, default=lambda self: self.env.company)

    _daftar_adv_settle_amount_positive = models.Constraint(
        'CHECK(amount > 0)',
        'مبلغ التسوية يجب أن يكون أكبر من صفر.',
    )

    @api.constrains('amount', 'advance_id')
    def _check_not_over_settle(self):
        for rec in self:
            if rec.state != 'done':
                continue
            others = rec.advance_id.settlement_ids.filtered(
                lambda s: s.state == 'done' and s.id != rec.id
            )
            total = sum(others.mapped('amount')) + rec.amount
            if float_compare(total, rec.advance_id.amount, precision_rounding=rec.currency_id.rounding) > 0:
                raise ValidationError(_('مجموع التسويات يتجاوز مبلغ السلفة.'))

