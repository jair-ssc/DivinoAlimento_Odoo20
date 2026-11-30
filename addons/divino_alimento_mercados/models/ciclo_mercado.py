from odoo import api, fields, models
from odoo.exceptions import ValidationError


class DACicloMercado(models.Model):
    _name = 'divino.alimento.ciclo.mercado'
    _description = 'Mercado associado ao ciclo'

    ciclo_id = fields.Many2one('divino.alimento.ciclo', required=True, ondelete='cascade')
    mercado_id = fields.Many2one('divino.alimento.mercado', required=True, ondelete='restrict')
    tipo_venda = fields.Selection(related='mercado_id.tipo', store=True, readonly=False)
    ordem_atendimento = fields.Integer(default=1, required=True)
    quantidade_cestas = fields.Integer()
    valor_alvo_cesta = fields.Monetary()
    valor_alvo_lote = fields.Monetary()
    ponto_entrega_id = fields.Many2one('divino.alimento.ponto.entrega', ondelete='restrict')
    entrega_fornecedor_inicio = fields.Datetime()
    entrega_fornecedor_fim = fields.Datetime()
    retirada_inicio = fields.Datetime()
    retirada_fim = fields.Datetime()
    compras_inicio = fields.Datetime()
    compras_fim = fields.Datetime()
    status = fields.Selection([('ativo', 'Ativo'), ('inativo', 'Inativo')], default='ativo', required=True)
    currency_id = fields.Many2one('res.currency', default=lambda self: self.env.company.currency_id)
    _sql_constraints = [('ciclo_mercado_unique', 'unique(ciclo_id, mercado_id)', 'O mercado já está associado a este ciclo.')]

    @api.constrains('tipo_venda', 'quantidade_cestas', 'valor_alvo_cesta', 'valor_alvo_lote', 'ordem_atendimento', 'entrega_fornecedor_inicio', 'entrega_fornecedor_fim', 'retirada_inicio', 'retirada_fim', 'compras_inicio', 'compras_fim')
    def _check_rules(self):
        for rec in self:
            if rec.ordem_atendimento < 1:
                raise ValidationError('A ordem de atendimento deve ser no mínimo 1.')
            if rec.tipo_venda == 'cesta' and (rec.quantidade_cestas <= 0 or rec.valor_alvo_cesta <= 0):
                raise ValidationError('Tipo cesta exige quantidade e valor alvo positivos.')
            if rec.tipo_venda == 'lote' and rec.valor_alvo_lote <= 0:
                raise ValidationError('Tipo lote exige valor alvo positivo.')
            for start, end, label in [(rec.entrega_fornecedor_inicio, rec.entrega_fornecedor_fim, 'entrega'), (rec.retirada_inicio, rec.retirada_fim, 'retirada'), (rec.compras_inicio, rec.compras_fim, 'compras')]:
                if start and end and end <= start:
                    raise ValidationError('O fim do período de %s deve ser posterior ao início.' % label)
