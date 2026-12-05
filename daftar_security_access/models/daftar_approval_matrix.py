from odoo import api, fields, models
from odoo.exceptions import ValidationError


class DaftarApprovalMatrix(models.Model):
    """Configurable approval threshold skeleton (SEC-THRESH-1 finance-owned).

    This model stores policy rows only. Core AR/AP dual-control enforcement
    remains SOP + native review_state for the pilot (W-APPR-1 / SEC-APPR-1).
    Do not invent USD threshold amounts — leave empty until Finance sets them.
    """

    _name = 'daftar.approval.matrix'
    _description = 'Daftar Approval Matrix'
    _order = 'document_type, amount_min, id'

    name = fields.Char(required=True, translate=True)
    active = fields.Boolean(default=True)
    company_id = fields.Many2one(
        'res.company',
        required=True,
        default=lambda self: self.env.company,
        index=True,
    )
    document_type = fields.Selection(
        selection=[
            ('vendor_bill', 'Vendor Bill'),
            ('customer_invoice', 'Customer Invoice'),
            ('payment', 'Payment'),
            ('expense', 'Expense'),
            ('advance', 'Employee Advance'),
            ('supplier_advance', 'Supplier Advance'),
            ('po', 'Purchase Order'),
            ('stock_adjust', 'Stock Adjustment'),
            ('asset_capex', 'Asset Capitalize'),
            ('asset_disposal', 'Asset Disposal / Impairment'),
            ('payroll_run', 'Payroll Run'),
            ('budget', 'Budget Activate'),
            ('budget_exception', 'Budget Exception'),
            ('fx_rate', 'FX Rate Change'),
            ('other', 'Other'),
        ],
        required=True,
        index=True,
    )
    currency_id = fields.Many2one(
        'res.currency',
        required=True,
        default=lambda self: self.env.company.currency_id,
        help='Threshold currency — company books are USD (ADR-008).',
    )
    amount_min = fields.Monetary(
        currency_field='currency_id',
        help='Inclusive lower band. Leave 0 / empty until SEC-THRESH-1 is set by Finance.',
    )
    amount_max = fields.Monetary(
        currency_field='currency_id',
        help='Inclusive upper band. Empty = no upper limit. Do not invent production thresholds.',
    )
    approver_group_id = fields.Many2one(
        'res.groups',
        string='Approver Group',
        help='Preferred Daftar or native group that may approve in this band.',
    )
    require_attachment = fields.Boolean(default=False)
    require_dual = fields.Boolean(
        string='Require Dual Approval',
        default=False,
    )
    block_self_approve = fields.Boolean(default=True)
    notes = fields.Text(
        help='Interim SOP notes until finance fills SEC-THRESH-1 and SEC-APPR-1.',
    )
    threshold_set = fields.Boolean(
        string='Threshold Confirmed by Finance',
        default=False,
        help='Must stay False until Finance explicitly sets and confirms amounts (SEC-THRESH-1).',
    )

    @api.constrains('amount_min', 'amount_max')
    def _check_amount_band(self):
        for row in self:
            if row.amount_max and row.amount_min and row.amount_max < row.amount_min:
                raise ValidationError(
                    self.env._('Amount max must be greater than or equal to amount min.')
                )
