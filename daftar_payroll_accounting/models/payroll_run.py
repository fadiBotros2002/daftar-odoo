# -*- coding: utf-8 -*-
from calendar import monthrange
from datetime import date

from odoo import api, fields, models, _
from odoo.exceptions import UserError, ValidationError
from odoo.fields import Command
from odoo.tools import float_compare, float_is_zero


class DaftarPayrollRun(models.Model):
    _name = 'daftar.payroll.run'
    _description = 'مسير رواتب شهري مبسّط'
    _inherit = ['mail.thread', 'mail.activity.mixin']
    _order = 'year desc, month desc, id desc'
    _check_company_auto = True

    name = fields.Char(
        string='المرجع',
        required=True,
        copy=False,
        readonly=True,
        default=lambda self: _('جديد'),
        tracking=True,
    )
    year = fields.Integer(
        string='السنة',
        required=True,
        default=lambda self: fields.Date.context_today(self).year,
        tracking=True,
    )
    month = fields.Selection(
        [(str(i), str(i).zfill(2)) for i in range(1, 13)],
        string='الشهر',
        required=True,
        default=lambda self: str(fields.Date.context_today(self).month),
        tracking=True,
    )
    date_start = fields.Date(string='من', compute='_compute_period_dates', store=True)
    date_end = fields.Date(string='إلى', compute='_compute_period_dates', store=True)
    period_key = fields.Char(
        string='مفتاح الفترة',
        compute='_compute_period_key',
        store=True,
        index=True,
    )
    company_id = fields.Many2one(
        'res.company',
        required=True,
        default=lambda self: self.env.company,
        index=True,
    )
    currency_id = fields.Many2one(
        related='company_id.currency_id',
        string='عملة الشركة',
    )
    state = fields.Selection(
        [
            ('draft', 'مسودة'),
            ('accrued', 'مستحق'),
            ('paid', 'مدفوع'),
            ('cancelled', 'ملغى'),
        ],
        default='draft',
        required=True,
        tracking=True,
        copy=False,
        index=True,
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
    )
    expense_account_id = fields.Many2one(
        'account.account',
        string='حساب المصروف',
        required=True,
        check_company=True,
        groups='daftar_payroll_accounting.group_daftar_payroll_user',
    )
    payable_account_id = fields.Many2one(
        'account.account',
        string='حساب المستحق',
        required=True,
        check_company=True,
        groups='daftar_payroll_accounting.group_daftar_payroll_user',
    )
    line_ids = fields.One2many('daftar.payroll.run.line', 'run_id', string='البنود', copy=True)
    move_id = fields.Many2one('account.move', string='قيد الاستحقاق', copy=False, readonly=True)
    payment_move_id = fields.Many2one('account.move', string='قيد الدفع', copy=False, readonly=True)
    amount_gross = fields.Monetary(
        string='الإجمالي',
        currency_field='currency_id',
        compute='_compute_totals',
        store=True,
    )
    amount_deduction = fields.Monetary(
        string='الخصومات (سلف)',
        currency_field='currency_id',
        compute='_compute_totals',
        store=True,
    )
    amount_net = fields.Monetary(
        string='الصافي',
        currency_field='currency_id',
        compute='_compute_totals',
        store=True,
    )
    notes = fields.Text(string='ملاحظات')
    no_statutory_notice = fields.Char(
        default=lambda self: _(
            'تنبيه DEV: لا ضرائب دخل ولا تأمينات اجتماعية في هذا المسير — سياسات غير معتمدة.'
        ),
        readonly=True,
    )

    _daftar_payroll_run_period_company_uniq = models.Constraint(
        'unique(company_id, period_key)',
        'يوجد مسير رواتب لنفس الشركة ونفس الشهر مسبقاً.',
    )
    _daftar_payroll_run_move_uniq = models.Constraint(
        'unique(move_id)',
        'لا يمكن ربط نفس قيد الاستحقاق بأكثر من مسير.',
    )

    @api.depends('year', 'month')
    def _compute_period_dates(self):
        for rec in self:
            if rec.year and rec.month:
                m = int(rec.month)
                last = monthrange(rec.year, m)[1]
                rec.date_start = date(rec.year, m, 1)
                rec.date_end = date(rec.year, m, last)
            else:
                rec.date_start = False
                rec.date_end = False

    @api.depends('year', 'month')
    def _compute_period_key(self):
        for rec in self:
            if rec.year and rec.month:
                rec.period_key = '%04d-%02d' % (rec.year, int(rec.month))
            else:
                rec.period_key = False

    @api.depends('line_ids.gross_amount_company', 'line_ids.deduction_amount_company', 'line_ids.net_amount_company')
    def _compute_totals(self):
        for rec in self:
            rec.amount_gross = sum(rec.line_ids.mapped('gross_amount_company'))
            rec.amount_deduction = sum(rec.line_ids.mapped('deduction_amount_company'))
            rec.amount_net = sum(rec.line_ids.mapped('net_amount_company'))

    @api.onchange('company_id')
    def _onchange_company_id(self):
        company = self.company_id or self.env.company
        if company.daftar_payroll_journal_id:
            self.journal_id = company.daftar_payroll_journal_id
        if company.daftar_payroll_expense_account_id:
            self.expense_account_id = company.daftar_payroll_expense_account_id
        if company.daftar_payroll_payable_account_id:
            self.payable_account_id = company.daftar_payroll_payable_account_id

    @api.model_create_multi
    def create(self, vals_list):
        for vals in vals_list:
            if vals.get('name', _('جديد')) in (_('جديد'), 'جديد', '/'):
                vals['name'] = self.env['ir.sequence'].next_by_code('daftar.payroll.run') or _('مسير')
            company = self.env['res.company'].browse(vals.get('company_id')) or self.env.company
            if not vals.get('journal_id') and company.daftar_payroll_journal_id:
                vals['journal_id'] = company.daftar_payroll_journal_id.id
            if not vals.get('expense_account_id') and company.daftar_payroll_expense_account_id:
                vals['expense_account_id'] = company.daftar_payroll_expense_account_id.id
            if not vals.get('payable_account_id') and company.daftar_payroll_payable_account_id:
                vals['payable_account_id'] = company.daftar_payroll_payable_account_id.id
        return super().create(vals_list)

    def action_generate_lines(self):
        """Fill lines from active employees with Daftar simple salary."""
        self.ensure_one()
        if self.state != 'draft':
            raise UserError(_('توليد البنود للمسودات فقط.'))
        employees = self.env['hr.employee'].search([
            ('company_id', 'in', [False, self.company_id.id]),
            ('daftar_payroll_active', '=', True),
            ('daftar_basic_salary', '>', 0),
        ])
        self.line_ids.unlink()
        lines = []
        for emp in employees:
            partner = emp.work_contact_id
            if not partner:
                raise UserError(_('الموظف %s بلا جهة اتصال عمل.') % emp.name)
            # Open salary advance for this employee (optional link)
            advance = self.env['daftar.employee.advance'].search([
                ('employee_id', '=', emp.id),
                ('state', '=', 'disbursed'),
                ('remaining_amount', '>', 0),
                ('company_id', '=', self.company_id.id),
            ], limit=1, order='date asc, id asc')
            deduction = 0.0
            advance_id = False
            currency = emp.daftar_salary_currency_id or self.company_id.currency_id
            if advance and advance.currency_id == currency:
                # Deduct min(remaining, gross) — policy open ADV-LEGAL-1; no invented % cap
                deduction = min(advance.remaining_amount, emp.daftar_basic_salary)
                advance_id = advance.id
            lines.append(Command.create({
                'employee_id': emp.id,
                'partner_id': partner.id,
                'currency_id': currency.id,
                'gross_amount': emp.daftar_basic_salary,
                'deduction_amount': deduction,
                'advance_id': advance_id,
            }))
        self.line_ids = lines
        return True

    def action_accrue(self):
        for rec in self:
            if rec.state != 'draft':
                raise UserError(_('الاستحقاق للمسودات فقط.'))
            if not rec.line_ids:
                raise UserError(_('أضف بنوداً أو ولّدها من الموظفين أولاً.'))
            if rec.move_id:
                raise UserError(_('تم إنشاء قيد الاستحقاق مسبقاً.'))
            # Duplicate employee in other accrued/paid runs same period blocked by run unique;
            # also block same employee twice in lines
            emp_ids = rec.line_ids.mapped('employee_id').ids
            if len(emp_ids) != len(set(emp_ids)):
                raise UserError(_('لا يمكن تكرار نفس الموظف داخل المسير.'))
            # Cross-run duplicate employee+period for accrued/paid
            conflict = self.env['daftar.payroll.run.line'].search([
                ('employee_id', 'in', emp_ids),
                ('run_id.company_id', '=', rec.company_id.id),
                ('run_id.period_key', '=', rec.period_key),
                ('run_id.state', 'in', ('accrued', 'paid')),
                ('run_id', '!=', rec.id),
            ], limit=1)
            if conflict:
                raise UserError(_(
                    'الموظف %s مستحق مسبقاً لفترة %s.'
                ) % (conflict.employee_id.name, rec.period_key))

            line_cmds = []
            label = _('استحقاق رواتب %s') % rec.period_key
            total_expense = 0.0
            total_payable = 0.0
            total_advance = 0.0

            for line in rec.line_ids:
                if float_compare(line.net_amount, 0.0, precision_rounding=line.currency_id.rounding) < 0:
                    raise UserError(_('صافي الراتب لا يمكن أن يكون سالباً (%s).') % line.employee_id.name)
                gross_co = line.gross_amount_company
                ded_co = line.deduction_amount_company
                net_co = line.net_amount_company
                total_expense += gross_co
                total_payable += net_co
                total_advance += ded_co
                # Per-employee analytic-ready expense line
                line_cmds.append(Command.create({
                    'name': _('%s — %s') % (label, line.employee_id.name),
                    'account_id': rec.expense_account_id.id,
                    'partner_id': line.partner_id.id,
                    'debit': gross_co,
                    'credit': 0.0,
                    'currency_id': line.currency_id.id,
                    'amount_currency': line.gross_amount,
                }))
                if not float_is_zero(ded_co, precision_rounding=rec.currency_id.rounding):
                    if not line.advance_id:
                        raise UserError(_('خصم سلفة بلا سلفة مرتبطة للموظف %s.') % line.employee_id.name)
                    line_cmds.append(Command.create({
                        'name': _('خصم سلفة %s — %s') % (line.advance_id.name, line.employee_id.name),
                        'account_id': line.advance_id.advance_account_id.id,
                        'partner_id': line.partner_id.id,
                        'debit': 0.0,
                        'credit': ded_co,
                        'currency_id': line.currency_id.id,
                        'amount_currency': -line.deduction_amount,
                    }))
                line_cmds.append(Command.create({
                    'name': _('صافي مستحق — %s') % line.employee_id.name,
                    'account_id': rec.payable_account_id.id,
                    'partner_id': line.partner_id.id,
                    'debit': 0.0,
                    'credit': net_co,
                    'currency_id': line.currency_id.id,
                    'amount_currency': -line.net_amount,
                }))

            move = self.env['account.move'].create({
                'move_type': 'entry',
                'journal_id': rec.journal_id.id,
                'date': rec.date_end,
                'ref': rec.name,
                'company_id': rec.company_id.id,
                'line_ids': line_cmds,
            })
            move.action_post()

            # Register advance settlements (no second expense)
            for line in rec.line_ids.filtered(lambda l: l.advance_id and l.deduction_amount > 0):
                line.advance_id._register_settlement(
                    amount=line.deduction_amount,
                    settlement_type='payroll',
                    move=move,
                    date=rec.date_end,
                    note=_('خصم من مسير %s') % rec.name,
                    extra_vals={'payroll_line_id': line.id},
                )

            rec.write({
                'move_id': move.id,
                'state': 'accrued',
            })
        return True

    def action_pay(self):
        for rec in self:
            if rec.state != 'accrued':
                raise UserError(_('الدفع للمسير المستحق فقط.'))
            if rec.payment_move_id:
                raise UserError(_('تم دفع هذا المسير مسبقاً.'))
            if not rec.payment_journal_id:
                raise UserError(_('اختر دفتر الدفع.'))
            liquidity = rec.payment_journal_id.default_account_id
            if not liquidity:
                raise UserError(_('دفتر الدفع بلا حساب افتراضي.'))
            if float_is_zero(rec.amount_net, precision_rounding=rec.currency_id.rounding):
                raise UserError(_('صافي المسير صفر — لا دفعة.'))

            label = _('دفع رواتب %s') % rec.period_key
            move = self.env['account.move'].create({
                'move_type': 'entry',
                'journal_id': rec.journal_id.id,
                'date': fields.Date.context_today(rec),
                'ref': _('PAY %s') % rec.name,
                'company_id': rec.company_id.id,
                'line_ids': [
                    Command.create({
                        'name': label,
                        'account_id': rec.payable_account_id.id,
                        'debit': rec.amount_net,
                        'credit': 0.0,
                    }),
                    Command.create({
                        'name': label,
                        'account_id': liquidity.id,
                        'debit': 0.0,
                        'credit': rec.amount_net,
                    }),
                ],
            })
            move.action_post()
            # Reconcile payable if possible
            pay_lines = (rec.move_id.line_ids + move.line_ids).filtered(
                lambda l: l.account_id == rec.payable_account_id and not l.reconciled
            )
            if len(pay_lines) >= 2:
                try:
                    pay_lines.reconcile()
                except Exception:
                    # 230000 may be non-reconcilable; ignore
                    pass
            rec.write({
                'payment_move_id': move.id,
                'state': 'paid',
            })
        return True

    def action_cancel(self):
        for rec in self:
            if rec.state in ('accrued', 'paid'):
                raise UserError(_('لا يمكن إلغاء مسير مستحق/مدفوع من هنا.'))
            rec.state = 'cancelled'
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
        }

    def action_open_payment_move(self):
        self.ensure_one()
        if not self.payment_move_id:
            raise UserError(_('لا يوجد قيد دفع.'))
        return {
            'type': 'ir.actions.act_window',
            'res_model': 'account.move',
            'res_id': self.payment_move_id.id,
            'view_mode': 'form',
        }


class DaftarPayrollRunLine(models.Model):
    _name = 'daftar.payroll.run.line'
    _description = 'بند مسير رواتب'
    _check_company_auto = True

    run_id = fields.Many2one(
        'daftar.payroll.run',
        string='المسير',
        required=True,
        ondelete='cascade',
        index=True,
    )
    company_id = fields.Many2one(related='run_id.company_id', store=True, index=True)
    employee_id = fields.Many2one('hr.employee', string='الموظف', required=True, check_company=True)
    partner_id = fields.Many2one('res.partner', string='الشريك', required=True, check_company=True)
    currency_id = fields.Many2one('res.currency', string='العملة', required=True)
    gross_amount = fields.Monetary(string='الراتب', currency_field='currency_id', required=True)
    deduction_amount = fields.Monetary(string='خصم سلفة', currency_field='currency_id', default=0.0)
    net_amount = fields.Monetary(
        string='الصافي',
        currency_field='currency_id',
        compute='_compute_net',
        store=True,
    )
    company_currency_id = fields.Many2one(related='run_id.company_id.currency_id')
    gross_amount_company = fields.Monetary(
        currency_field='company_currency_id',
        compute='_compute_company_amounts',
        store=True,
    )
    deduction_amount_company = fields.Monetary(
        currency_field='company_currency_id',
        compute='_compute_company_amounts',
        store=True,
    )
    net_amount_company = fields.Monetary(
        currency_field='company_currency_id',
        compute='_compute_company_amounts',
        store=True,
    )
    advance_id = fields.Many2one(
        'daftar.employee.advance',
        string='السلفة',
        domain="[('employee_id', '=', employee_id), ('state', '=', 'disbursed')]",
        check_company=True,
    )
    note = fields.Char(string='ملاحظة')

    _daftar_payroll_line_employee_run_uniq = models.Constraint(
        'unique(run_id, employee_id)',
        'لا يمكن تكرار نفس الموظف في مسير واحد.',
    )

    @api.depends('gross_amount', 'deduction_amount')
    def _compute_net(self):
        for line in self:
            line.net_amount = line.gross_amount - line.deduction_amount

    @api.depends('gross_amount', 'deduction_amount', 'net_amount', 'currency_id', 'run_id.date_end', 'run_id.company_id')
    def _compute_company_amounts(self):
        for line in self:
            company = line.run_id.company_id
            date = line.run_id.date_end or fields.Date.context_today(line)
            if not line.currency_id or not company:
                line.gross_amount_company = 0.0
                line.deduction_amount_company = 0.0
                line.net_amount_company = 0.0
                continue
            line.gross_amount_company = line.currency_id._convert(
                line.gross_amount, company.currency_id, company, date
            )
            line.deduction_amount_company = line.currency_id._convert(
                line.deduction_amount, company.currency_id, company, date
            )
            line.net_amount_company = line.currency_id._convert(
                line.net_amount, company.currency_id, company, date
            )

    @api.onchange('employee_id')
    def _onchange_employee_id(self):
        if self.employee_id:
            self.partner_id = self.employee_id.work_contact_id
            self.currency_id = self.employee_id.daftar_salary_currency_id or self.env.company.currency_id
            self.gross_amount = self.employee_id.daftar_basic_salary

    @api.constrains('gross_amount', 'deduction_amount')
    def _check_amounts(self):
        for line in self:
            if line.gross_amount <= 0:
                raise ValidationError(_('الراتب يجب أن يكون أكبر من صفر.'))
            if line.deduction_amount < 0:
                raise ValidationError(_('الخصم لا يمكن أن يكون سالباً.'))
            if float_compare(line.deduction_amount, line.gross_amount, precision_rounding=line.currency_id.rounding) > 0:
                raise ValidationError(_('خصم السلفة لا يتجاوز الراتب في المسير المبسط.'))
