from odoo import fields, models


class DAPontoEntregaMercado(models.Model):
    _inherit = 'divino.alimento.ponto.entrega'

    mercado_id = fields.Many2one('divino.alimento.mercado', ondelete='set null')
