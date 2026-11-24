# Part of ASAS Ventures custom ERP. License AGPL-3.

from odoo import models


class AccountChartTemplate(models.AbstractModel):
    """Extension point for future ASAS / Syria chart of accounts.

    Phase 1A does not register or load any chart template data.
    Later phases (e.g. Syrian CoA) should add ``@template`` methods here or in a
    dedicated localization module that depends on ``asas_account_base``.
    """

    _inherit = 'account.chart.template'

    def _asas_localization_ready(self):
        """Return whether an ASAS chart template is available for loading.

        Override or extend in Phase 1B+ when CoA XML/CSV templates exist.
        """
        return False

    def _asas_get_pending_localization_code(self):
        """Reserved template code for the future ASAS / Syria CoA.

        Must match the ``@template('...')`` code once implemented.
        """
        return 'asas_sy'
