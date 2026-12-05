# -*- coding: utf-8 -*-
"""DEV working CoA seed for office expenses (Preserve+Add — not finance GO)."""


def _ensure_account(env, code, name, account_type, reconcile=False):
    Account = env['account.account'].with_context(active_test=False)
    existing = Account.search([('code', '=', code)], limit=1)
    if existing:
        return existing
    vals = {
        'code': code,
        'name': name,
        'account_type': account_type,
        'reconcile': reconcile,
        'company_ids': [(6, 0, env.company.ids)],
    }
    return Account.create(vals)


def post_init_hook(env):
    company = env.company
    office_acc = _ensure_account(
        env,
        '614000',
        'Office & Administrative / مصاريف مكتبية وإدارية',
        'expense',
        reconcile=False,
    )
    rent_acc = env['account.account'].search([('code', '=', '612000')], limit=1) or office_acc
    if not company.daftar_office_expense_account_id:
        company.daftar_office_expense_account_id = office_acc
    if not company.daftar_office_expense_journal_id:
        journal = env['account.journal'].search([
            ('type', '=', 'general'),
            ('company_id', '=', company.id),
        ], limit=1)
        if journal:
            company.daftar_office_expense_journal_id = journal

    Type = env['daftar.office.expense.type']
    defaults = [
        ('OFFICE', 'مستلزمات مكتبية', office_acc),
        ('RENT', 'إيجار وإشغال', rent_acc),
        ('UTIL', 'خدمات ومرافق', office_acc),
        ('OTHER', 'مصاريف إدارية أخرى', office_acc),
    ]
    for code, name, account in defaults:
        if not Type.search([('code', '=', code), ('company_id', '=', company.id)], limit=1):
            Type.create({
                'code': code,
                'name': name,
                'account_id': account.id,
                'company_id': company.id,
            })
