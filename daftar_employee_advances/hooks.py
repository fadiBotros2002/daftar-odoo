# -*- coding: utf-8 -*-
"""Seed 111500 Employee Advances (C-EMP-1 / ADR-013 working CoA — not finance GO)."""


def _ensure_account(env, code, name, account_type, reconcile=False):
    Account = env['account.account'].with_context(active_test=False)
    existing = Account.search([('code', '=', code)], limit=1)
    if existing:
        return existing
    return Account.create({
        'code': code,
        'name': name,
        'account_type': account_type,
        'reconcile': reconcile,
        'company_ids': [(6, 0, env.company.ids)],
    })


def post_init_hook(env):
    company = env.company
    advance_acc = _ensure_account(
        env,
        '111500',
        'Employee Advances / سلف الموظفين',
        'asset_receivable',
        reconcile=True,
    )
    if not company.daftar_employee_advance_account_id:
        company.daftar_employee_advance_account_id = advance_acc
    if not company.daftar_employee_advance_journal_id:
        journal = env['account.journal'].search([
            ('type', '=', 'general'),
            ('company_id', '=', company.id),
        ], limit=1)
        if journal:
            company.daftar_employee_advance_journal_id = journal
