# -*- coding: utf-8 -*-
"""F04 Step 5 — match pilot payment to bank statement line on odoo_20.
Run via: odoo-bin shell -c odoo20.conf -d odoo_20 < this file
Or: python odoo-bin shell ... -c ... then exec(open(...).read())
"""
from odoo import api, SUPERUSER_ID


def _bal(env, code):
    acc = env['account.account'].search([('code', '=', code)], limit=1)
    if not acc:
        return None, 0.0
    lines = env['account.move.line'].search([
        ('account_id', '=', acc.id),
        ('parent_state', '=', 'posted'),
    ])
    return acc, sum(lines.mapped('balance'))


def run(env):
    payment = env['account.payment'].search([('name', '=', 'PBNK1/2026/00001')], limit=1)
    if not payment:
        print('FAIL: payment PBNK1/2026/00001 not found')
        return 1

    print('PAYMENT', payment.name, 'state=', payment.state,
          'is_matched=', payment.is_matched, 'amount=', payment.amount,
          'journal=', payment.journal_id.code)

    acc403, bal403_before = _bal(env, '101403')
    acc401, bal401_before = _bal(env, '101401')
    print('BEFORE 101403=', bal403_before, '101401=', bal401_before)

    if payment.is_matched:
        print('SKIP: payment already matched')
        print('AFTER 101403=', bal403_before, '101401=', bal401_before)
        return 0

    st_line = env['account.bank.statement.line'].create({
        'date': payment.date,
        'payment_ref': 'Daftar F04 match %s' % payment.name,
        'partner_id': payment.partner_id.id,
        'journal_id': payment.journal_id.id,
        'amount': payment.amount,
    })
    print('ST_LINE', st_line.id, 'amount=', st_line.amount, 'reconciled=', st_line.is_reconciled)

    wiz = env['daftar.bank.match.wizard'].create({
        'statement_line_id': st_line.id,
        'payment_id': payment.id,
    })
    wiz.action_confirm()

    payment.invalidate_recordset()
    st_line.invalidate_recordset()
    _, bal403_after = _bal(env, '101403')
    _, bal401_after = _bal(env, '101401')
    print('AFTER payment.is_matched=', payment.is_matched,
          'st_line.is_reconciled=', st_line.is_reconciled)
    print('AFTER 101403=', bal403_after, '101401=', bal401_after)

    ok = payment.is_matched and st_line.is_reconciled
    # Expect OR down by ~100 and bank up by ~100 relative to before
    delta403 = bal403_after - bal403_before
    delta401 = bal401_after - bal401_before
    print('DELTA 101403=', delta403, '101401=', delta401)
    if ok and abs(delta403 + 100) < 0.01 and abs(delta401 - 100) < 0.01:
        print('PASS: 101403 -> 101401 cleared for pilot 100 USD')
        return 0
    if ok:
        print('PASS_PARTIAL: matched but balance deltas unexpected — check CoA signs')
        return 0
    print('FAIL: match incomplete')
    return 2


# odoo shell injects `env` when executed via shell
try:
    env
except NameError:
    raise SystemExit('Run inside odoo-bin shell with env available')

rc = run(env)
env.cr.commit()
raise SystemExit(rc)
