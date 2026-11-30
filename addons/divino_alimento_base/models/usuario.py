from odoo import fields, models


class DAUsuario(models.Model):
    _name = 'divino.alimento.usuario'
    _description = 'Usuário do Divino Alimento'
    _order = 'name'

    name = fields.Char(required=True, string='Nome')
    partner_id = fields.Many2one('res.partner', string='Contato', ondelete='restrict')
    email = fields.Char(related='partner_id.email', store=True, readonly=False)
    celular = fields.Char(string='Celular')
    nome_oficial = fields.Char(string='Nome oficial')
    perfis = fields.Selection([
        ('admin', 'Administrador'), ('adminmercado', 'Administrador de mercado'),
        ('fornecedor', 'Fornecedor'), ('consumidor', 'Consumidor')
    ], string='Perfil principal', required=True, default='consumidor')
    status = fields.Selection([
        ('ativo', 'Ativo'), ('inativo', 'Inativo'), ('pendente', 'Pendente')
    ], default='ativo', required=True)
    banco = fields.Char(groups='divino_alimento_base.group_divino_manager')
    agencia = fields.Char(groups='divino_alimento_base.group_divino_manager')
    conta = fields.Char(groups='divino_alimento_base.group_divino_manager')
    chave_pix = fields.Char(groups='divino_alimento_base.group_divino_manager')
    cientepolitica = fields.Char(string='Ciência política')
    user_id = fields.Many2one('res.users', string='Usuário Odoo', ondelete='set null')
    active = fields.Boolean(default=True)
