# -*- coding: utf-8 -*-

import datetime

from odoo import models
from odoo.http import request


class IrHttp(models.AbstractModel):
    _inherit = 'ir.http'

    def session_info(self):

        # Ejecuta lógica original (web + web_enterprise)
        result = super().session_info()

        # Aplicar override custom
        result.update(
            self._custom_enterprise_override(result)
        )

        return result


    def _custom_enterprise_override(self, result):

        # Si no existe warning, no tocar nada
        if 'warning' not in result:
            return {}

        return {
            'warning': False,
            'expiration_date': str(
                datetime.date.today()
                + datetime.timedelta(days=365 * 10)
            ),
            'expiration_reason': "Happy new year!",
        }