# -*- coding: utf-8 -*-
"""MVP V1 Community reports — aggregate posted account.move.line only."""

from collections import defaultdict
from datetime import date

from odoo import _, api, fields, models
from odoo.exceptions import UserError


ASSET_TYPES = {
    'asset_receivable', 'asset_cash', 'asset_current', 'asset_non_current',
    'asset_prepayments', 'asset_fixed',
}
LIABILITY_TYPES = {
    'liability_payable', 'liability_credit_card', 'liability_current',
    'liability_non_current',
}
EQUITY_TYPES = {'equity', 'equity_unaffected', 'equity_retained'}
INCOME_TYPES = {'income', 'income_other'}
EXPENSE_TYPES = {
    'expense', 'expense_other', 'expense_depreciation', 'expense_direct_cost',
}


class DaftarFinancialReportWizard(models.TransientModel):
    _name = 'daftar.financial.report.wizard'
    _description = 'معالج تقارير الدفتر'

    report_type = fields.Selection(
        selection=[
            ('trial_balance', 'ميزان مراجعة'),
            ('profit_loss', 'قائمة الدخل'),
            ('balance_sheet', 'الميزانية'),
            ('partner_ledger', 'كشف حساب شريك'),
        ],
        string='التقرير',
        required=True,
        default='trial_balance',
    )
    company_id = fields.Many2one(
        'res.company',
        string='الشركة',
        required=True,
        default=lambda self: self.env.company,
    )
    date_from = fields.Date(
        string='من تاريخ',
        required=True,
        default=lambda self: date(date.today().year, 1, 1),
    )
    date_to = fields.Date(
        string='إلى تاريخ',
        required=True,
        default=fields.Date.context_today,
    )
    partner_id = fields.Many2one(
        'res.partner',
        string='الشريك',
        help='لكشف الشريك فقط — اتركه فارغاً لعرض كل الشركاء ذوي الحركة.',
    )
    target_move = fields.Selection(
        selection=[
            ('posted', 'مرحّل فقط'),
            ('all', 'الكل (مسودة + مرحّل)'),
        ],
        string='الحالة',
        required=True,
        default='posted',
    )
    line_ids = fields.One2many(
        'daftar.financial.report.line',
        'wizard_id',
        string='بنود التقرير',
    )
    notes = fields.Text(
        string='ملاحظة',
        readonly=True,
        default='تقارير إدارة داخلية (Community) — ليست اعتماداً قانونياً/إنتاجياً.',
    )

    @api.depends('report_type')
    def _compute_display_name(self):
        """Breadcrumb/control panel: Arabic report title instead of model,NewId_…"""
        labels = dict(self._fields['report_type']._description_selection(self.env))
        for rec in self:
            rec.display_name = labels.get(rec.report_type) or _('تقرير الدفتر')

    def action_compute(self):
        self.ensure_one()
        if self.date_from > self.date_to:
            raise UserError(_('تاريخ البداية يجب أن يسبق تاريخ النهاية.'))
        self.line_ids.unlink()
        method = {
            'trial_balance': self._compute_trial_balance,
            'profit_loss': self._compute_profit_loss,
            'balance_sheet': self._compute_balance_sheet,
            'partner_ledger': self._compute_partner_ledger,
        }[self.report_type]
        vals_list = method()
        if vals_list:
            self.env['daftar.financial.report.line'].create(vals_list)
        return {
            'type': 'ir.actions.act_window',
            'name': dict(self._fields['report_type'].selection).get(self.report_type),
            'res_model': 'daftar.financial.report.wizard',
            'res_id': self.id,
            'view_mode': 'form',
            'target': 'current',
            'views': [(False, 'form')],
        }

    def action_print_pdf(self):
        self.ensure_one()
        if not self.line_ids:
            self.action_compute()
        return self.env.ref(
            'daftar_account_reports.action_report_daftar_financial'
        ).report_action(self)

    def _aml_domain(self, date_from=None, date_to=None, account_types=None, partners=None):
        domain = [
            ('company_id', '=', self.company_id.id),
            ('display_type', 'not in', ('line_section', 'line_subsection', 'line_note')),
        ]
        if self.target_move == 'posted':
            domain.append(('parent_state', '=', 'posted'))
        else:
            domain.append(('parent_state', '!=', 'cancel'))
        if date_from:
            domain.append(('date', '>=', date_from))
        if date_to:
            domain.append(('date', '<=', date_to))
        if account_types:
            domain.append(('account_id.account_type', 'in', list(account_types)))
        if partners is not None:
            if partners:
                domain.append(('partner_id', 'in', partners.ids))
            else:
                domain.append(('partner_id', '!=', False))
        return domain

    def _sum_by_account(self, domain):
        # Odoo 20: _read_group(domain, groupby, aggregates) → list of tuples
        groups = self.env['account.move.line']._read_group(
            domain,
            ['account_id'],
            ['debit:sum', 'credit:sum', 'balance:sum'],
        )
        result = {}
        for account, debit, credit, balance in groups:
            if not account:
                continue
            result[account.id] = {
                'debit': debit or 0.0,
                'credit': credit or 0.0,
                'balance': balance or 0.0,
            }
        return result

    def _account_map(self, account_ids):
        accounts = self.env['account.account'].browse(account_ids)
        return {a.id: a for a in accounts}

    def _section_line(self, sequence, name):
        return {
            'wizard_id': self.id,
            'sequence': sequence,
            'line_type': 'section',
            'name': name,
        }

    def _compute_trial_balance(self):
        period = self._sum_by_account(self._aml_domain(self.date_from, self.date_to))
        opening = self._sum_by_account(self._aml_domain(date_to=fields.Date.add(self.date_from, days=-1)))
        account_ids = set(period) | set(opening)
        accounts = self._account_map(account_ids)
        lines = [self._section_line(0, 'ميزان مراجعة')]
        seq = 10
        total_d = total_c = 0.0
        for acc_id in sorted(account_ids, key=lambda i: accounts[i].code or ''):
            acc = accounts[acc_id]
            op = opening.get(acc_id, {}).get('balance', 0.0)
            deb = period.get(acc_id, {}).get('debit', 0.0)
            cre = period.get(acc_id, {}).get('credit', 0.0)
            end = op + period.get(acc_id, {}).get('balance', 0.0)
            if not any(abs(x) > 1e-9 for x in (op, deb, cre, end)):
                continue
            lines.append({
                'wizard_id': self.id,
                'sequence': seq,
                'line_type': 'account',
                'name': f'{acc.code} {acc.name}',
                'account_id': acc.id,
                'debit': deb,
                'credit': cre,
                'balance': end,
                'balance_open': op,
            })
            total_d += deb
            total_c += cre
            seq += 10
        lines.append({
            'wizard_id': self.id,
            'sequence': seq,
            'line_type': 'total',
            'name': 'الإجمالي',
            'debit': total_d,
            'credit': total_c,
            'balance': total_d - total_c,
        })
        return lines

    def _compute_profit_loss(self):
        income = self._sum_by_account(
            self._aml_domain(self.date_from, self.date_to, account_types=INCOME_TYPES)
        )
        expense = self._sum_by_account(
            self._aml_domain(self.date_from, self.date_to, account_types=EXPENSE_TYPES)
        )
        accounts = self._account_map(set(income) | set(expense))
        lines = [self._section_line(0, 'الإيرادات')]
        seq = 10
        income_total = 0.0
        for acc_id in sorted(income, key=lambda i: accounts[i].code or ''):
            bal = income[acc_id]['balance']  # income normally credit → negative balance in Odoo
            amount = -bal
            income_total += amount
            acc = accounts[acc_id]
            lines.append({
                'wizard_id': self.id,
                'sequence': seq,
                'line_type': 'account',
                'name': f'{acc.code} {acc.name}',
                'account_id': acc.id,
                'balance': amount,
            })
            seq += 10
        lines.append({
            'wizard_id': self.id,
            'sequence': seq,
            'line_type': 'total',
            'name': 'مجموع الإيرادات',
            'balance': income_total,
        })
        seq += 10
        lines.append(self._section_line(seq, 'المصروفات'))
        seq += 10
        expense_total = 0.0
        for acc_id in sorted(expense, key=lambda i: accounts[i].code or ''):
            bal = expense[acc_id]['balance']
            expense_total += bal
            acc = accounts[acc_id]
            lines.append({
                'wizard_id': self.id,
                'sequence': seq,
                'line_type': 'account',
                'name': f'{acc.code} {acc.name}',
                'account_id': acc.id,
                'balance': bal,
            })
            seq += 10
        lines.append({
            'wizard_id': self.id,
            'sequence': seq,
            'line_type': 'total',
            'name': 'مجموع المصروفات',
            'balance': expense_total,
        })
        seq += 10
        lines.append({
            'wizard_id': self.id,
            'sequence': seq,
            'line_type': 'total',
            'name': 'صافي الربح / (الخسارة)',
            'balance': income_total - expense_total,
        })
        return lines

    def _compute_balance_sheet(self):
        # Cumulative to date_to for BS accounts; P&L net for current earnings.
        assets = self._sum_by_account(
            self._aml_domain(date_to=self.date_to, account_types=ASSET_TYPES)
        )
        liabilities = self._sum_by_account(
            self._aml_domain(date_to=self.date_to, account_types=LIABILITY_TYPES)
        )
        equity = self._sum_by_account(
            self._aml_domain(date_to=self.date_to, account_types=EQUITY_TYPES)
        )
        pl_income = self._sum_by_account(
            self._aml_domain(date_to=self.date_to, account_types=INCOME_TYPES)
        )
        pl_expense = self._sum_by_account(
            self._aml_domain(date_to=self.date_to, account_types=EXPENSE_TYPES)
        )
        net_income = sum(-v['balance'] for v in pl_income.values()) - sum(
            v['balance'] for v in pl_expense.values()
        )
        accounts = self._account_map(set(assets) | set(liabilities) | set(equity))
        lines = [self._section_line(0, 'الأصول')]
        seq = 10
        asset_total = 0.0
        for acc_id in sorted(assets, key=lambda i: accounts[i].code or ''):
            bal = assets[acc_id]['balance']
            if abs(bal) < 1e-9:
                continue
            asset_total += bal
            acc = accounts[acc_id]
            lines.append({
                'wizard_id': self.id,
                'sequence': seq,
                'line_type': 'account',
                'name': f'{acc.code} {acc.name}',
                'account_id': acc.id,
                'balance': bal,
            })
            seq += 10
        lines.append({
            'wizard_id': self.id,
            'sequence': seq,
            'line_type': 'total',
            'name': 'مجموع الأصول',
            'balance': asset_total,
        })
        seq += 10
        lines.append(self._section_line(seq, 'الالتزامات'))
        seq += 10
        liab_total = 0.0
        for acc_id in sorted(liabilities, key=lambda i: accounts[i].code or ''):
            bal = -liabilities[acc_id]['balance']
            if abs(bal) < 1e-9:
                continue
            liab_total += bal
            acc = accounts[acc_id]
            lines.append({
                'wizard_id': self.id,
                'sequence': seq,
                'line_type': 'account',
                'name': f'{acc.code} {acc.name}',
                'account_id': acc.id,
                'balance': bal,
            })
            seq += 10
        lines.append({
            'wizard_id': self.id,
            'sequence': seq,
            'line_type': 'total',
            'name': 'مجموع الالتزامات',
            'balance': liab_total,
        })
        seq += 10
        lines.append(self._section_line(seq, 'حقوق الملكية'))
        seq += 10
        equity_total = 0.0
        for acc_id in sorted(equity, key=lambda i: accounts[i].code or ''):
            bal = -equity[acc_id]['balance']
            if abs(bal) < 1e-9:
                continue
            equity_total += bal
            acc = accounts[acc_id]
            lines.append({
                'wizard_id': self.id,
                'sequence': seq,
                'line_type': 'account',
                'name': f'{acc.code} {acc.name}',
                'account_id': acc.id,
                'balance': bal,
            })
            seq += 10
        lines.append({
            'wizard_id': self.id,
            'sequence': seq,
            'line_type': 'account',
            'name': 'أرباح/(خسائر) الفترة (محسوبة)',
            'balance': net_income,
        })
        equity_total += net_income
        seq += 10
        lines.append({
            'wizard_id': self.id,
            'sequence': seq,
            'line_type': 'total',
            'name': 'مجموع حقوق الملكية',
            'balance': equity_total,
        })
        seq += 10
        lines.append({
            'wizard_id': self.id,
            'sequence': seq,
            'line_type': 'total',
            'name': 'الالتزامات + حقوق الملكية',
            'balance': liab_total + equity_total,
        })
        return lines

    def _compute_partner_ledger(self):
        partners = self.partner_id
        domain = self._aml_domain(
            self.date_from,
            self.date_to,
            partners=partners if partners else None,
        )
        # Restrict to receivable/payable for clearer AR/AP ledger; include others if partner set.
        if not partners:
            domain.append(
                ('account_id.account_type', 'in', ['asset_receivable', 'liability_payable'])
            )
        amls = self.env['account.move.line'].search(domain, order='partner_id, date, id')
        lines = [self._section_line(0, 'كشف حساب شريك')]
        seq = 10
        current_partner = False
        running = 0.0
        totals = defaultdict(float)
        for aml in amls:
            partner = aml.partner_id
            if partner != current_partner:
                if current_partner:
                    lines.append({
                        'wizard_id': self.id,
                        'sequence': seq,
                        'line_type': 'total',
                        'name': f'رصيد {current_partner.display_name}',
                        'partner_id': current_partner.id,
                        'balance': running,
                    })
                    seq += 10
                current_partner = partner
                running = 0.0
                lines.append(self._section_line(seq, partner.display_name if partner else 'بدون شريك'))
                seq += 10
            running += aml.balance
            totals[partner.id if partner else 0] = running
            lines.append({
                'wizard_id': self.id,
                'sequence': seq,
                'line_type': 'move',
                'name': aml.move_id.name or '/',
                'partner_id': partner.id if partner else False,
                'account_id': aml.account_id.id,
                'date': aml.date,
                'debit': aml.debit,
                'credit': aml.credit,
                'balance': running,
                'ref': aml.ref or aml.name or '',
            })
            seq += 10
        if current_partner:
            lines.append({
                'wizard_id': self.id,
                'sequence': seq,
                'line_type': 'total',
                'name': f'رصيد {current_partner.display_name}',
                'partner_id': current_partner.id,
                'balance': running,
            })
        return lines


class DaftarFinancialReportLine(models.TransientModel):
    _name = 'daftar.financial.report.line'
    _description = 'بند تقرير أساس'
    _order = 'sequence, id'

    wizard_id = fields.Many2one(
        'daftar.financial.report.wizard',
        required=True,
        ondelete='cascade',
    )
    sequence = fields.Integer(default=10)
    line_type = fields.Selection(
        selection=[
            ('section', 'قسم'),
            ('account', 'حساب'),
            ('move', 'قيد'),
            ('total', 'إجمالي'),
        ],
        required=True,
        default='account',
    )
    name = fields.Char(string='البيان', required=True)
    date = fields.Date(string='التاريخ')
    account_id = fields.Many2one('account.account', string='الحساب')
    partner_id = fields.Many2one('res.partner', string='الشريك')
    ref = fields.Char(string='المرجع')
    balance_open = fields.Monetary(string='افتتاحي', currency_field='currency_id')
    debit = fields.Monetary(string='مدين', currency_field='currency_id')
    credit = fields.Monetary(string='دائن', currency_field='currency_id')
    balance = fields.Monetary(string='الرصيد', currency_field='currency_id')
    currency_id = fields.Many2one(
        related='wizard_id.company_id.currency_id',
        store=True,
    )
