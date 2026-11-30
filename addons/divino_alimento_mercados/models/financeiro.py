from odoo import api, fields, models
from odoo.exceptions import ValidationError


class DAPagamento(models.Model):
    _name = 'divino.alimento.pagamento'
    _description = 'Pagamento do ciclo'
    _order = 'data_pagamento desc, id desc'

    name = fields.Char(required=True)
    tipo = fields.Selection([('fornecedor', 'Fornecedor'), ('consumidor', 'Consumidor')], required=True)
    valor_total = fields.Monetary(required=True)
    status = fields.Selection([('pendente', 'Pendente'), ('pago', 'Pago'), ('cancelado', 'Cancelado'), ('a_receber', 'A receber'), ('a_pagar', 'A pagar')], default='pendente', required=True)
    data_pagamento = fields.Date()
    ciclo_id = fields.Many2one('divino.alimento.ciclo', required=True, ondelete='restrict')
    mercado_id = fields.Many2one('divino.alimento.mercado', required=True, ondelete='restrict')
    usuario_id = fields.Many2one('divino.alimento.usuario', required=True, ondelete='restrict')
    observacao = fields.Text()
    currency_id = fields.Many2one('res.currency', default=lambda self: self.env.company.currency_id)

    @api.constrains('valor_total')
    def _check_value(self):
        for rec in self:
            if rec.valor_total < 0:
                raise ValidationError('O valor do pagamento não pode ser negativo.')

    def action_mark_paid(self):
        self.write({'status': 'pago', 'data_pagamento': fields.Date.today()})

    def action_cancel(self):
        self.write({'status': 'cancelado'})
