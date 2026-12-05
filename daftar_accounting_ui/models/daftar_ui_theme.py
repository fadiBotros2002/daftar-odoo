# -*- coding: utf-8 -*-
"""Daftar UI theme — owner-editable colors/labels for App Shell chrome."""
import re

from odoo import api, fields, models
from odoo.exceptions import ValidationError

_HEX = re.compile(r"^#([0-9A-Fa-f]{3}|[0-9A-Fa-f]{6})$")

# Default palette = Odoo Community purple (#5A4F7F) + light content surfaces
DEFAULTS = {
    "brand_title": "الدفتر",
    "brand_subtitle": "",
    "color_navbar_bg": "#5A4F7F",
    "color_navbar_text": "#ffffff",
    "color_sidebar_bg": "#3d3658",
    "color_sidebar_text": "#f3f0f8",
    "color_sidebar_muted": "#c4bdd9",
    "color_sidebar_active": "#5A4F7F",
    "color_brand_mark": "#5A4F7F",
    "color_brand_primary": "#5A4F7F",
    "color_page_bg": "#f8f7fa",
    "color_surface": "#ffffff",
    "color_border": "#e6e2ef",
    "color_text": "#2e293d",
    "color_muted": "#6b657a",
}


class DaftarUiTheme(models.Model):
    _name = "daftar.ui.theme"
    _description = "مظهر واجهة الدفتر"
    _rec_name = "brand_title"

    company_id = fields.Many2one(
        "res.company",
        string="الشركة",
        required=True,
        default=lambda self: self.env.company,
        ondelete="cascade",
        index=True,
    )
    brand_title = fields.Char(
        string="اسم التطبيق",
        default=DEFAULTS["brand_title"],
        required=True,
        help="يظهر في الشريط الجانبي والشريط العلوي",
    )
    brand_subtitle = fields.Char(
        string="النص الثانوي",
        help="فارغ = اسم الشركة تلقائياً (مثل Daftar)",
    )

    color_navbar_bg = fields.Char(string="خلفية الشريط العلوي", default=DEFAULTS["color_navbar_bg"])
    color_navbar_text = fields.Char(string="نص الشريط العلوي", default=DEFAULTS["color_navbar_text"])
    color_sidebar_bg = fields.Char(string="خلفية الشريط الجانبي", default=DEFAULTS["color_sidebar_bg"])
    color_sidebar_text = fields.Char(string="نص الشريط الجانبي", default=DEFAULTS["color_sidebar_text"])
    color_sidebar_muted = fields.Char(string="نص باهت (أقسام)", default=DEFAULTS["color_sidebar_muted"])
    color_sidebar_active = fields.Char(string="عنصر نشط", default=DEFAULTS["color_sidebar_active"])
    color_brand_mark = fields.Char(string="شارة العلامة", default=DEFAULTS["color_brand_mark"])
    color_brand_primary = fields.Char(string="اللون الأساسي (أزرار)", default=DEFAULTS["color_brand_primary"])
    color_page_bg = fields.Char(string="خلفية الصفحات", default=DEFAULTS["color_page_bg"])
    color_surface = fields.Char(string="سطح البطاقات", default=DEFAULTS["color_surface"])
    color_border = fields.Char(string="الحدود", default=DEFAULTS["color_border"])
    color_text = fields.Char(string="لون النص", default=DEFAULTS["color_text"])
    color_muted = fields.Char(string="نص ثانوي", default=DEFAULTS["color_muted"])

    _company_uniq = models.Constraint(
        "unique(company_id)",
        "لكل شركة مظهر واحد فقط.",
    )

    @api.constrains(
        "color_navbar_bg",
        "color_navbar_text",
        "color_sidebar_bg",
        "color_sidebar_text",
        "color_sidebar_muted",
        "color_sidebar_active",
        "color_brand_mark",
        "color_brand_primary",
        "color_page_bg",
        "color_surface",
        "color_border",
        "color_text",
        "color_muted",
    )
    def _check_hex_colors(self):
        color_fields = [
            "color_navbar_bg",
            "color_navbar_text",
            "color_sidebar_bg",
            "color_sidebar_text",
            "color_sidebar_muted",
            "color_sidebar_active",
            "color_brand_mark",
            "color_brand_primary",
            "color_page_bg",
            "color_surface",
            "color_border",
            "color_text",
            "color_muted",
        ]
        for rec in self:
            for fname in color_fields:
                val = (rec[fname] or "").strip()
                if val and not _HEX.match(val):
                    raise ValidationError(
                        f"اللون «{rec._fields[fname].string}» يجب أن يكون بصيغة #RGB أو #RRGGBB."
                    )

    @api.model
    def _get_or_create(self, company=None):
        company = company or self.env.company
        theme = self.search([("company_id", "=", company.id)], limit=1)
        if not theme:
            theme = self.create({"company_id": company.id, **DEFAULTS})
        return theme

    @api.model
    def get_theme_payload(self):
        """Public read for shell (any Daftar UI user)."""
        theme = self._get_or_create()
        subtitle = (theme.brand_subtitle or "").strip() or theme.company_id.display_name
        return {
            "brand_title": theme.brand_title or DEFAULTS["brand_title"],
            "brand_subtitle": subtitle,
            "css": {
                "--daftar-navbar-bg": theme.color_navbar_bg or DEFAULTS["color_navbar_bg"],
                "--daftar-navbar-text": theme.color_navbar_text or DEFAULTS["color_navbar_text"],
                "--daftar-ws-sidebar": theme.color_sidebar_bg or DEFAULTS["color_sidebar_bg"],
                "--daftar-ws-sidebar-text": theme.color_sidebar_text or DEFAULTS["color_sidebar_text"],
                "--daftar-ws-sidebar-muted": theme.color_sidebar_muted or DEFAULTS["color_sidebar_muted"],
                "--daftar-sidebar-active": theme.color_sidebar_active or DEFAULTS["color_sidebar_active"],
                "--daftar-brand-mark": theme.color_brand_mark or DEFAULTS["color_brand_mark"],
                "--daftar-ws-brand": theme.color_brand_primary or DEFAULTS["color_brand_primary"],
                "--daftar-ws-bg": theme.color_page_bg or DEFAULTS["color_page_bg"],
                "--daftar-ws-surface": theme.color_surface or DEFAULTS["color_surface"],
                "--daftar-ws-border": theme.color_border or DEFAULTS["color_border"],
                "--daftar-ws-text": theme.color_text or DEFAULTS["color_text"],
                "--daftar-ws-muted": theme.color_muted or DEFAULTS["color_muted"],
            },
        }

    def action_reset_defaults(self):
        self.ensure_one()
        self.write(DEFAULTS)
        return True

    @api.model
    def action_open_theme(self):
        theme = self._get_or_create()
        return {
            "type": "ir.actions.act_window",
            "name": "مظهر الواجهة",
            "res_model": "daftar.ui.theme",
            "res_id": theme.id,
            "view_mode": "form",
            "views": [(False, "form")],
            "target": "current",
        }
