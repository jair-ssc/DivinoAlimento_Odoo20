from odoo import api, fields, models
from odoo.exceptions import ValidationError


class DACategoria(models.Model):
    _name = 'divino.alimento.categoria'
    _description = 'Categoria de produtos'
    _order = 'name'

    name = fields.Char(required=True)
    active = fields.Boolean(default=True)


class DAProduto(models.Model):
    _name = 'divino.alimento.produto'
    _description = 'Produto do Divino Alimento'
    _order = 'name'

    name = fields.Char(required=True, string='Nome')
    categoria_id = fields.Many2one('divino.alimento.categoria', string='Categoria', ondelete='restrict')
    medida = fields.Char(string='Medida')
    peso_grama = fields.Float(string='Peso (g)')
    valor_referencia = fields.Monetary(string='Valor de referência')
    currency_id = fields.Many2one('res.currency', default=lambda self: self.env.company.currency_id)
    descritivo = fields.Text(string='Descrição')
    status = fields.Selection([('ativo', 'Ativo'), ('inativo', 'Inativo')], default='ativo', required=True)
    active = fields.Boolean(default=True)

    @api.constrains('peso_grama', 'valor_referencia')
    def _check_positive_values(self):
        for rec in self:
            if rec.peso_grama < 0 or rec.valor_referencia < 0:
                raise ValidationError('Peso e valor de referência não podem ser negativos.')


class DACesta(models.Model):
    _name = 'divino.alimento.cesta'
    _description = 'Cesta'

    name = fields.Char(required=True)
    valor_maximo = fields.Monetary(string='Valor máximo')
    currency_id = fields.Many2one('res.currency', default=lambda self: self.env.company.currency_id)
    status = fields.Selection([('ativa', 'Ativa'), ('inativa', 'Inativa')], default='ativa', required=True)
    active = fields.Boolean(default=True)


class DAPontoEntrega(models.Model):
    _name = 'divino.alimento.ponto.entrega'
    _description = 'Ponto de entrega'

    name = fields.Char(required=True)
    endereco = fields.Char(required=True)
    ponto_referencia = fields.Char(string='Ponto de referência')
    status = fields.Selection([('ativo', 'Ativo'), ('inativo', 'Inativo')], default='ativo', required=True)
    active = fields.Boolean(default=True)
