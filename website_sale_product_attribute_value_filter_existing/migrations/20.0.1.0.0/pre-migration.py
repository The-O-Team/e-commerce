# Copyright 2026 The O-Team (https://the-o-team.com)
# License LGPL-3.0 or later (https://www.gnu.org/licenses/lgpl).

MODULE = "website_sale_product_attribute_value_filter_existing"

# Views of the previous version that this version no longer defines.
OBSOLETE_VIEWS = (
    "products_attributes",
    "o_wsale_offcanvas",
    "o_wsale_offcanvas_color_attribute",
)


def migrate(cr, version):
    """Switch off the views of the previous version this module no longer defines.

    Until the update ends, they stay in the database and still extend their
    parent views, whose new arch they may no longer fit: the update then fails
    on their xpath. Their website-specific copies share their key and have no
    XML id: Odoo would keep those, so they are switched off too. Odoo deletes
    the generic views itself at the end of the update.
    """
    cr.execute(
        """
        UPDATE ir_ui_view
           SET active = FALSE
         WHERE key IN %s
        """,
        (tuple(f"{MODULE}.{name}" for name in OBSOLETE_VIEWS),),
    )
