from odoo import api, fields, models
from odoo.exceptions import ValidationError, UserError


class DACiclo(models.Model):
    _name = 'divino.alimento.ciclo'
    _description = 'Ciclo de venda e entrega'
    _order = 'oferta_inicio desc, id desc'

    name = fields.Char(required=True, string='Nome')
    oferta_inicio = fields.Datetime(required=True)
    oferta_fim = fields.Datetime(required=True)
    itens_adicionais_inicio = fields.Datetime()
    itens_adicionais_fim = fields.Datetime()
    retirada_inicio = fields.Datetime(string='Retirada: início')
    retirada_fim = fields.Datetime(string='Retirada: fim')
    ponto_entrega_id = fields.Many2one('divino.alimento.ponto.entrega', required=True, ondelete='restrict')
    observacao = fields.Text()
    status = fields.Selection([
        ('oferta', 'Em oferta'), ('composicao', 'Em composição'),
        ('atribuicao', 'Em atribuição'), ('finalizado', 'Finalizado')
    ], default='oferta', required=True)
    oferta_ids = fields.One2many('divino.alimento.oferta', 'ciclo_id')
    pedido_ids = fields.One2many('divino.alimento.pedido', 'ciclo_id')
    cesta_ids = fields.One2many('divino.alimento.ciclo.cesta', 'ciclo_id')

    @api.constrains('oferta_inicio', 'oferta_fim', 'itens_adicionais_inicio', 'itens_adicionais_fim', 'retirada_inicio', 'retirada_fim')
    def _check_periods(self):
        for rec in self:
            periods = [(rec.oferta_inicio, rec.oferta_fim, 'oferta'),
                       (rec.itens_adicionais_inicio, rec.itens_adicionais_fim, 'itens adicionais'),
                       (rec.retirada_inicio, rec.retirada_fim, 'retirada')]
            for start, end, label in periods:
                if start and end and end <= start:
                    raise ValidationError('O fim do período de %s deve ser posterior ao início.' % label)

    def action_start_composicao(self):
        self.write({'status': 'composicao'})

    def action_start_atribuicao(self):
        self.write({'status': 'atribuicao'})

    def action_finalize(self):
        self.write({'status': 'finalizado'})


class DACicloCesta(models.Model):
    _name = 'divino.alimento.ciclo.cesta'
    _description = 'Cesta disponível no ciclo'

    ciclo_id = fields.Many2one('divino.alimento.ciclo', required=True, ondelete='cascade')
    cesta_id = fields.Many2one('divino.alimento.cesta', required=True, ondelete='restrict')
    composicao_ids = fields.One2many('divino.alimento.composicao', 'ciclo_cesta_id')
    _sql_constraints = [('ciclo_cesta_unique', 'unique(ciclo_id, cesta_id)', 'A cesta já está vinculada a este ciclo.')]


class DAOferta(models.Model):
    _name = 'divino.alimento.oferta'
    _description = 'Oferta de fornecedor'

    name = fields.Char(compute='_compute_name', store=True)
    ciclo_id = fields.Many2one('divino.alimento.ciclo', required=True, ondelete='cascade')
    fornecedor_id = fields.Many2one('divino.alimento.usuario', required=True, ondelete='restrict')
    status = fields.Selection([('rascunho', 'Rascunho'), ('enviada', 'Enviada'), ('aprovada', 'Aprovada'), ('cancelada', 'Cancelada')], default='rascunho', required=True)
    observacao = fields.Text()
    linha_ids = fields.One2many('divino.alimento.oferta.linha', 'oferta_id')

    @api.depends('ciclo_id.name', 'fornecedor_id.name')
    def _compute_name(self):
        for rec in self:
            rec.name = '%s - %s' % (rec.ciclo_id.name or 'Oferta', rec.fornecedor_id.name or '')

    def action_submit(self):
        self.write({'status': 'enviada'})

    def action_approve(self):
        self.write({'status': 'aprovada'})


class DAOfertaLinha(models.Model):
    _name = 'divino.alimento.oferta.linha'
    _description = 'Produto ofertado'

    oferta_id = fields.Many2one('divino.alimento.oferta', required=True, ondelete='cascade')
    produto_id = fields.Many2one('divino.alimento.produto', required=True, ondelete='restrict')
    quantidade = fields.Float(required=True)
    valor_referencia = fields.Monetary()
    valor_oferta = fields.Monetary(required=True)
    currency_id = fields.Many2one('res.currency', default=lambda self: self.env.company.currency_id)

    @api.constrains('quantidade', 'valor_oferta')
    def _check_values(self):
        for rec in self:
            if rec.quantidade <= 0 or rec.valor_oferta < 0:
                raise ValidationError('Quantidade deve ser positiva e valor não pode ser negativo.')


class DAComposicao(models.Model):
    _name = 'divino.alimento.composicao'
    _description = 'Composição de cesta'

    name = fields.Char(required=True, default='Nova composição')
    ciclo_cesta_id = fields.Many2one('divino.alimento.ciclo.cesta', required=True, ondelete='cascade')
    status = fields.Selection([('rascunho', 'Rascunho'), ('aprovada', 'Aprovada')], default='rascunho', required=True)
    observacao = fields.Text()
    linha_ids = fields.One2many('divino.alimento.composicao.linha', 'composicao_id')

    def action_approve(self):
        self.write({'status': 'aprovada'})


class DAComposicaoLinha(models.Model):
    _name = 'divino.alimento.composicao.linha'
    _description = 'Linha da composição'

    composicao_id = fields.Many2one('divino.alimento.composicao', required=True, ondelete='cascade')
    produto_id = fields.Many2one('divino.alimento.produto', required=True, ondelete='restrict')
    oferta_linha_id = fields.Many2one('divino.alimento.oferta.linha', ondelete='set null')
    quantidade = fields.Float(required=True)
    valor = fields.Monetary()
    currency_id = fields.Many2one('res.currency', default=lambda self: self.env.company.currency_id)


class DAPedido(models.Model):
    _name = 'divino.alimento.pedido'
    _description = 'Pedido de consumidor'

    name = fields.Char(compute='_compute_name', store=True)
    ciclo_id = fields.Many2one('divino.alimento.ciclo', required=True, ondelete='restrict')
    consumidor_id = fields.Many2one('divino.alimento.usuario', required=True, ondelete='restrict')
    status = fields.Selection([('rascunho', 'Rascunho'), ('enviado', 'Enviado'), ('separado', 'Separado'), ('entregue', 'Entregue'), ('cancelado', 'Cancelado')], default='rascunho', required=True)
    observacao = fields.Text()
    linha_ids = fields.One2many('divino.alimento.pedido.linha', 'pedido_id')
    amount_total = fields.Monetary(compute='_compute_total', store=True)
    currency_id = fields.Many2one('res.currency', default=lambda self: self.env.company.currency_id)

    @api.depends('ciclo_id.name', 'consumidor_id.name')
    def _compute_name(self):
        for rec in self:
            rec.name = '%s - %s' % (rec.ciclo_id.name or 'Pedido', rec.consumidor_id.name or '')

    @api.depends('linha_ids.subtotal')
    def _compute_total(self):
        for rec in self:
            rec.amount_total = sum(rec.linha_ids.mapped('subtotal'))

    def action_send(self):
        for rec in self:
            if not rec.linha_ids:
                raise UserError('O pedido precisa ter ao menos um item.')
            rec.status = 'enviado'


class DAPedidoLinha(models.Model):
    _name = 'divino.alimento.pedido.linha'
    _description = 'Linha do pedido'

    pedido_id = fields.Many2one('divino.alimento.pedido', required=True, ondelete='cascade')
    produto_id = fields.Many2one('divino.alimento.produto', required=True, ondelete='restrict')
    quantidade = fields.Float(required=True)
    valor_oferta = fields.Monetary()
    valor_compra = fields.Monetary(required=True)
    subtotal = fields.Monetary(compute='_compute_subtotal', store=True)
    currency_id = fields.Many2one(related='pedido_id.currency_id', readonly=True)

    @api.depends('quantidade', 'valor_compra')
    def _compute_subtotal(self):
        for rec in self:
            rec.subtotal = rec.quantidade * rec.valor_compra

    @api.constrains('quantidade', 'valor_compra')
    def _check_values(self):
        for rec in self:
            if rec.quantidade <= 0 or rec.valor_compra < 0:
                raise ValidationError('Quantidade deve ser positiva e valor não pode ser negativo.')


class DATipoMovimentacao(models.Model):
    _name = 'divino.alimento.tipo.movimentacao'
    _description = 'Tipo de movimentação'

    name = fields.Char(required=True)
    natureza = fields.Selection([('credito', 'Crédito'), ('debito', 'Débito')], required=True)


class DAMovimentacao(models.Model):
    _name = 'divino.alimento.movimentacao'
    _description = 'Movimentação financeira/operacional'

    name = fields.Char(required=True)
    data = fields.Datetime(default=fields.Datetime.now, required=True)
    valor = fields.Monetary(required=True)
    tipo_id = fields.Many2one('divino.alimento.tipo.movimentacao', ondelete='restrict')
    usuario_id = fields.Many2one('divino.alimento.usuario', ondelete='restrict')
    link_arquivo = fields.Char()
    status = fields.Selection([('aberta', 'Aberta'), ('confirmada', 'Confirmada'), ('cancelada', 'Cancelada')], default='aberta', required=True)
    observacao = fields.Text()
    currency_id = fields.Many2one('res.currency', default=lambda self: self.env.company.currency_id)
