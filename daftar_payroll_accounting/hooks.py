# -*- coding: utf-8 -*-
"""Link company to existing 630000 / 230000 (working CoA — not finance GO)."""


def post_init_hook(env):
    company = env.company
    Account = env['account.account']
    expense = Account.search([('code', '=', '630000')], limit=1)
    payable = Account.search([('code', '=', '230000')], limit=1)
    if expense and not company.daftar_payroll_expense_account_id:
        company.daftar_payroll_expense_account_id = expense
    if payable and not company.daftar_payroll_payable_account_id:
        company.daftar_payroll_payable_account_id = payable
    if not company.daftar_payroll_journal_id:
        journal = env['account.journal'].search([
            ('type', '=', 'general'),
            ('company_id', '=', company.id),
        ], limit=1)
        if journal:
            company.daftar_payroll_journal_id = journal
