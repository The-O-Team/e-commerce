# Copyright 2026 The O-Team
# License AGPL-3.0 or later (https://www.gnu.org/licenses/agpl).


def migrate(cr, version):
    """Bring back the settings view an upgraded database left switched off.

    The upgrade from 18.0 switches the view off because its 18.0 arch no longer
    fits the 20.0 settings form. Emptying its arch and switching it on lets the
    module update load and validate the 20.0 arch. The `payment` view is left as
    it is: it is optional and may be switched off on purpose.
    """
    cr.execute(
        """
        UPDATE ir_ui_view v
           SET active = TRUE,
               arch_db = jsonb_build_object('en_US', '<data/>')
          FROM ir_model_data d
         WHERE d.model = 'ir.ui.view'
           AND d.res_id = v.id
           AND d.module = 'website_sale_checkout_skip_payment'
           AND d.name = 'res_config_settings_view_form'
           AND NOT v.active
        """
    )
