from odoo import api, fields, models
from odoo.exceptions import ValidationError


class DAPrecoMercado(models.Model):
    _name = 'divino.alimento.preco.mercado'
    _description = 'Preço de produto por mercado'

    mercado_id = fields.Many2one('divino.alimento.mercado', required=True, ondelete='cascade')
    produto_id = fields.Many2one('divino.alimento.produto', required=True, ondelete='restrict')
    preco = fields.Monetary(required=True)
    status = fields.Selection([('ativo', 'Ativo'), ('inativo', 'Inativo')], default='ativo', required=True)
    currency_id = fields.Many2one('res.currency', default=lambda self: self.env.company.currency_id)
    _sql_constraints = [('mercado_produto_unique', 'unique(mercado_id, produto_id)', 'Já existe preço para este produto no mercado.')]

    @api.constrains('preco')
    def _check_price(self):
        for rec in self:
            if rec.preco < 0:
                raise ValidationError('O preço não pode ser negativo.')


class DAProdutoComercializavel(models.Model):
    _name = 'divino.alimento.produto.comercializavel'
    _description = 'Produto comercializável'

    name = fields.Char(compute='_compute_name', store=True)
    produto_id = fields.Many2one('divino.alimento.produto', required=True, ondelete='restrict')
    medida = fields.Char(required=True)
    peso_kg = fields.Float(string='Peso (kg)')
    preco_base = fields.Monetary(required=True)
    status = fields.Selection([('ativo', 'Ativo'), ('inativo', 'Inativo')], default='ativo', required=True)
    currency_id = fields.Many2one('res.currency', default=lambda self: self.env.company.currency_id)

    @api.depends('produto_id.name', 'medida')
    def _compute_name(self):
        for rec in self:
            rec.name = '%s (%s)' % (rec.produto_id.name or 'Produto', rec.medida or '')


class DASubmissaoProduto(models.Model):
    _name = 'divino.alimento.submissao.produto'
    _description = 'Submissão de produto por fornecedor'

    name = fields.Char(required=True, string='Nome do produto')
    fornecedor_id = fields.Many2one('divino.alimento.usuario', required=True, ondelete='restrict')
    descricao = fields.Text()
    imagem_url = fields.Char()
    preco_unidade = fields.Monetary(required=True)
    medida = fields.Char(required=True)
    status = fields.Selection([('pendente', 'Pendente'), ('aprovado', 'Aprovado'), ('reprovado', 'Reprovado')], default='pendente', required=True)
    motivo_reprovacao = fields.Text()
    currency_id = fields.Many2one('res.currency', default=lambda self: self.env.company.currency_id)

    def action_approve(self):
        self.write({'status': 'aprovado'})

    def action_reject(self):
        self.write({'status': 'reprovado'})
