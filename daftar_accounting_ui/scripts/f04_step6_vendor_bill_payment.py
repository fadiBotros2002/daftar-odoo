# -*- coding: utf-8 -*-
"""F04 Step 6 — vendor bill + outbound payment pilot on odoo_20."""


def _bal(env, code):
    acc = env['account.account'].search([('code', '=', code)], limit=1)
    if not acc:
        return None, 0.0
    lines = env['account.move.line'].search([
        ('account_id', '=', acc.id),
        ('parent_state', '=', 'posted'),
    ])
    return acc, sum(lines.mapped('balance'))


def _expense_account(env):
    acc = env['account.account'].search([
        ('account_type', '=', 'expense'),
    ], limit=1)
    if not acc:
        raise SystemExit('FAIL: no expense account')
    return acc


def run(env):
    company = env.company
    journal_bill = env['account.journal'].search([
        ('type', '=', 'purchase'),
        ('company_id', '=', company.id),
    ], limit=1)
    journal_bank = env['account.journal'].search([
        ('code', '=', 'BNK1'),
        ('company_id', '=', company.id),
    ], limit=1)
    if not journal_bill or not journal_bank:
        print('FAIL: missing BILL or BNK1 journal')
        return 1

    vendor = env['res.partner'].search([
        ('name', '=', 'Daftar Pilot Vendor'),
        ('company_id', 'in', [False, company.id]),
    ], limit=1)
    if not vendor:
        vendor = env['res.partner'].create({
            'name': 'Daftar Pilot Vendor',
            'is_company': True,
            'supplier_rank': 1,
            'company_id': False,
        })
    elif vendor.supplier_rank < 1:
        vendor.supplier_rank = 1

    existing = env['account.move'].search([
        ('move_type', '=', 'in_invoice'),
        ('partner_id', '=', vendor.id),
        ('ref', '=', 'Daftar-F04-AP-1'),
    ], limit=1)
    if existing:
        bill = existing
        print('REUSE bill', bill.name, 'state=', bill.state)
    else:
        expense = _expense_account(env)
        bill = env['account.move'].create({
            'move_type': 'in_invoice',
            'partner_id': vendor.id,
            'invoice_date': fields.Date.context_today(env['account.move']),
            'journal_id': journal_bill.id,
            'ref': 'Daftar-F04-AP-1',
            'invoice_line_ids': [(0, 0, {
                'name': 'Daftar F04 pilot vendor service',
                'quantity': 1,
                'price_unit': 50.0,
                'account_id': expense.id,
                'tax_ids': [(6, 0, [])],
            })],
        })
        print('CREATED bill draft id=', bill.id)

    if bill.state == 'draft':
        bill.action_post()
    print('BILL', bill.name, 'state=', bill.state,
          'amount_total=', bill.amount_total,
          'payment_state=', bill.payment_state,
          'residual=', bill.amount_residual)

    _, bal404_before = _bal(env, '101404')
    _, bal401_before = _bal(env, '101401')
    print('BEFORE 101404=', bal404_before, '101401=', bal401_before)

    payment = env['account.payment'].search([
        ('memo', '=', 'Daftar-F04-AP-1'),
        ('partner_id', '=', vendor.id),
        ('payment_type', '=', 'outbound'),
    ], limit=1)
    if not payment:
        method = journal_bank.outbound_payment_method_line_ids[:1]
        payment = env['account.payment'].create({
            'payment_type': 'outbound',
            'partner_type': 'supplier',
            'partner_id': vendor.id,
            'amount': bill.amount_residual or bill.amount_total,
            'date': bill.invoice_date,
            'journal_id': journal_bank.id,
            'payment_method_line_id': method.id,
            'memo': 'Daftar-F04-AP-1',
        })
        # Link to bill via payment register pattern: reconcile payable
        payment.action_post()
        # Reconcile payment counterpart with bill payable
        bill_pay_lines = bill.line_ids.filtered(
            lambda l: l.account_id.account_type == 'liability_payable' and not l.reconciled
        )
        pay_counterpart = payment.move_id.line_ids.filtered(
            lambda l: l.account_id.account_type == 'liability_payable' and not l.reconciled
        )
        if bill_pay_lines and pay_counterpart:
            (bill_pay_lines + pay_counterpart).reconcile()
        print('CREATED payment', payment.name)
    else:
        print('REUSE payment', payment.name, 'state=', payment.state)

    bill.invalidate_recordset()
    payment.invalidate_recordset()
    _, bal404_after = _bal(env, '101404')
    _, bal401_after = _bal(env, '101401')
    print('AFTER BILL residual=', bill.amount_residual, 'payment_state=', bill.payment_state)
    print('AFTER PAYMENT', payment.name, 'state=', payment.state,
          'is_matched=', payment.is_matched, 'is_reconciled=', payment.is_reconciled)
    print('AFTER 101404=', bal404_after, '101401=', bal401_after)

    # Expect OP 101404 to hold ~50 (credit side for outbound outstanding → balance often negative)
    # and bill residual 0 / paid or in_payment
    ok_bill = bill.payment_state in ('paid', 'in_payment', 'partial') and bill.amount_residual == 0.0
    ok_pay = payment.state in ('paid', 'in_process', 'reconciled')
    if ok_bill and ok_pay:
        print('PASS: vendor bill posted + payment registered (OP path pending bank match)')
        return 0
    print('FAIL: AP pilot incomplete')
    return 2


from odoo import fields  # noqa: E402

try:
    env
except NameError:
    raise SystemExit('Run inside odoo-bin shell')

rc = run(env)
env.cr.commit()
raise SystemExit(rc)
