# -*- coding: utf-8 -*-
from odoo import api, fields, models, _
from odoo.exceptions import UserError, ValidationError
from odoo.fields import Command


class DaftarOfficeExpense(models.Model):
    _name = 'daftar.office.expense'
    _description = 'مصروف مكتب'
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
    date = fields.Date(
        string='التاريخ',
        required=True,
        default=fields.Date.context_today,
        tracking=True,
    )
    expense_type_id = fields.Many2one(
        'daftar.office.expense.type',
        string='نوع المصروف',
        required=True,
        tracking=True,
        check_company=True,
    )
    account_id = fields.Many2one(
        'account.account',
        string='حساب المصروف',
        required=True,
        domain="[('account_type', 'in', ('expense', 'expense_direct_cost')), ('active', '=', True)]",
        check_company=True,
        tracking=True,
    )
    partner_id = fields.Many2one(
        'res.partner',
        string='الجهة',
        required=True,
        tracking=True,
        check_company=True,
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
    company_currency_id = fields.Many2one(
        related='company_id.currency_id',
        string='عملة الشركة',
    )
    amount_company = fields.Monetary(
        string='المبلغ بعملة الشركة',
        currency_field='company_currency_id',
        compute='_compute_amount_company',
        store=True,
    )
    journal_id = fields.Many2one(
        'account.journal',
        string='دفتر الاستحقاق',
        required=True,
        domain="[('type', '=', 'general'), ('company_id', '=', company_id)]",
        check_company=True,
    )
    payment_journal_id = fields.Many2one(
        'account.journal',
        string='دفتر الدفع',
        domain="[('type', 'in', ('bank', 'cash')), ('company_id', '=', company_id)]",
        check_company=True,
        tracking=True,
    )
    description = fields.Char(string='البيان', tracking=True)
    state = fields.Selection(
        [
            ('draft', 'مسودة'),
            ('approved', 'معتمد'),
            ('paid', 'مدفوع'),
            ('cancelled', 'ملغى'),
        ],
        string='الحالة',
        default='draft',
        required=True,
        tracking=True,
        copy=False,
        index=True,
    )
    move_id = fields.Many2one(
        'account.move',
        string='قيد الاستحقاق',
        copy=False,
        readonly=True,
        check_company=True,
    )
    payment_id = fields.Many2one(
        'account.payment',
        string='دفعة',
        copy=False,
        readonly=True,
        check_company=True,
    )
    payment_move_id = fields.Many2one(
        related='payment_id.move_id',
        string='قيد الدفع',
        readonly=True,
    )
    attachment_ids = fields.Many2many(
        'ir.attachment',
        'daftar_office_expense_attachment_rel',
        'expense_id',
        'attachment_id',
        string='المرفقات',
    )
    notes = fields.Text(string='ملاحظات')

    _daftar_office_expense_amount_positive = models.Constraint(
        'CHECK(amount > 0)',
        'مبلغ المصروف يجب أن يكون أكبر من صفر.',
    )
    _daftar_office_expense_move_uniq = models.Constraint(
        'unique(move_id)',
        'لا يمكن ربط نفس القيد بأكثر من مصروف (منع الاحتساب المزدوج).',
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

    @api.onchange('expense_type_id')
    def _onchange_expense_type_id(self):
        if self.expense_type_id:
            self.account_id = self.expense_type_id.account_id

    @api.onchange('company_id')
    def _onchange_company_id(self):
        company = self.company_id or self.env.company
        if company.daftar_office_expense_journal_id:
            self.journal_id = company.daftar_office_expense_journal_id
        if not self.account_id and company.daftar_office_expense_account_id:
            self.account_id = company.daftar_office_expense_account_id

    @api.model_create_multi
    def create(self, vals_list):
        for vals in vals_list:
            if vals.get('name', _('جديد')) in (_('جديد'), 'جديد', '/'):
                vals['name'] = self.env['ir.sequence'].next_by_code('daftar.office.expense') or _('مصروف')
            company = self.env['res.company'].browse(vals.get('company_id')) or self.env.company
            if not vals.get('journal_id') and company.daftar_office_expense_journal_id:
                vals['journal_id'] = company.daftar_office_expense_journal_id.id
            if not vals.get('account_id') and vals.get('expense_type_id'):
                etype = self.env['daftar.office.expense.type'].browse(vals['expense_type_id'])
                vals['account_id'] = etype.account_id.id
        return super().create(vals_list)

    def action_approve(self):
        for rec in self:
            if rec.state != 'draft':
                raise UserError(_('يمكن اعتماد المسودات فقط.'))
            if rec.move_id:
                raise UserError(_('هذا المصروف مرتبط بقيد مسبقاً — منع الاحتساب المزدوج.'))
            if not rec.partner_id:
                raise UserError(_('الجهة مطلوبة قبل الاعتماد.'))
            payable = rec.partner_id.with_company(rec.company_id).property_account_payable_id
            if not payable:
                raise UserError(_('الجهة بلا حساب دائنون. أكمل بطاقة الشريك أولاً.'))
            company_amount = rec.amount_company
            amount_currency = rec.amount
            currency = rec.currency_id
            label = rec.description or rec.name
            move = self.env['account.move'].create({
                'move_type': 'entry',
                'journal_id': rec.journal_id.id,
                'date': rec.date,
                'ref': rec.name,
                'company_id': rec.company_id.id,
                'line_ids': [
                    Command.create({
                        'name': label,
                        'account_id': rec.account_id.id,
                        'partner_id': rec.partner_id.id,
                        'debit': company_amount,
                        'credit': 0.0,
                        'currency_id': currency.id,
                        'amount_currency': amount_currency,
                    }),
                    Command.create({
                        'name': label,
                        'account_id': payable.id,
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
                'state': 'approved',
            })
        return True

    def action_pay(self):
        for rec in self:
            if rec.state != 'approved':
                raise UserError(_('الدفع متاح للمصروف المعتمد فقط.'))
            if rec.payment_id:
                raise UserError(_('تم تسجيل دفعة مسبقاً — منع الدفع المزدوج.'))
            if not rec.payment_journal_id:
                raise UserError(_('اختر دفتر الدفع (بنك أو صندوق) قبل الدفع.'))
            if not rec.move_id or rec.move_id.state != 'posted':
                raise UserError(_('قيد الاستحقاق غير مرحّل.'))
            payment = self.env['account.payment'].create({
                'payment_type': 'outbound',
                'partner_type': 'supplier',
                'partner_id': rec.partner_id.id,
                'amount': rec.amount,
                'currency_id': rec.currency_id.id,
                'journal_id': rec.payment_journal_id.id,
                'date': fields.Date.context_today(rec),
                'memo': _('دفع مصروف مكتب %s') % rec.name,
                'company_id': rec.company_id.id,
            })
            payment.action_post()
            # Reconcile payable lines: expense move credit vs payment destination
            payable_lines = (rec.move_id.line_ids + payment.move_id.line_ids).filtered(
                lambda l: l.account_id.account_type == 'liability_payable'
                and l.partner_id == rec.partner_id
                and not l.reconciled
            )
            if payable_lines:
                payable_lines.reconcile()
            rec.write({
                'payment_id': payment.id,
                'state': 'paid',
            })
        return True

    def action_cancel(self):
        for rec in self:
            if rec.state == 'paid':
                raise UserError(_('لا يمكن إلغاء مصروف مدفوع دون إلغاء الدفعة أولاً من المحاسبة.'))
            if rec.move_id and rec.move_id.state == 'posted':
                raise UserError(_('ألغِ أو اعكس قيد الاستحقاق من المحاسبة قبل الإلغاء.'))
            rec.state = 'cancelled'
        return True

    def action_reset_draft(self):
        for rec in self:
            if rec.move_id or rec.payment_id:
                raise UserError(_('لا يمكن إعادة المسودة بعد إنشاء قيود محاسبية.'))
            if rec.state != 'cancelled':
                raise UserError(_('إعادة المسودة للحالة الملغاة فقط.'))
            rec.state = 'draft'
        return True

    def action_open_move(self):
        self.ensure_one()
        if not self.move_id:
            raise UserError(_('لا يوجد قيد استحقاق.'))
        return {
            'type': 'ir.actions.act_window',
            'res_model': 'account.move',
            'res_id': self.move_id.id,
            'view_mode': 'form',
            'target': 'current',
        }

    def action_open_payment(self):
        self.ensure_one()
        if not self.payment_id:
            raise UserError(_('لا توجد دفعة.'))
        return {
            'type': 'ir.actions.act_window',
            'res_model': 'account.payment',
            'res_id': self.payment_id.id,
            'view_mode': 'form',
            'target': 'current',
        }

    @api.constrains('amount')
    def _check_amount(self):
        for rec in self:
            if rec.amount <= 0:
                raise ValidationError(_('مبلغ المصروف يجب أن يكون أكبر من صفر.'))

