from odoo import api, fields, models
from odoo.exceptions import ValidationError


class DAMercado(models.Model):
    _name = 'divino.alimento.mercado'
    _description = 'Mercado'

    name = fields.Char(required=True)
    tipo = fields.Selection([('cesta', 'Cesta'), ('lote', 'Lote'), ('venda_direta', 'Venda direta')], required=True)
    responsavel_id = fields.Many2one('divino.alimento.usuario', required=True, ondelete='restrict')
    taxa_administrativa = fields.Float(string='Taxa administrativa (%)')
    valor_maximo_cesta = fields.Monetary()
    currency_id = fields.Many2one('res.currency', default=lambda self: self.env.company.currency_id)
    status = fields.Selection([('ativo', 'Ativo'), ('inativo', 'Inativo')], default='ativo', required=True)
    ponto_entrega_ids = fields.One2many('divino.alimento.ponto.entrega', 'mercado_id')
    ciclo_mercado_ids = fields.One2many('divino.alimento.ciclo.mercado', 'mercado_id')
    preco_ids = fields.One2many('divino.alimento.preco.mercado', 'mercado_id')

    @api.constrains('taxa_administrativa', 'valor_maximo_cesta')
    def _check_values(self):
        for rec in self:
            if not 0 <= rec.taxa_administrativa <= 100:
                raise ValidationError('A taxa administrativa deve estar entre 0 e 100%.')
            if rec.valor_maximo_cesta < 0:
                raise ValidationError('O valor máximo da cesta não pode ser negativo.')
