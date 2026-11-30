{
    'name': 'Divino Alimento Base',
    'version': '20.0.1.0.0',
    'summary': 'Ciclos, ofertas, cestas, produtos e pedidos do Divino Alimento',
    'category': 'Operations',
    'author': 'Associação Akarui',
    'license': 'AGPL-3',
    'depends': ['base', 'contacts'],
    'data': [
        'security/divino_alimento_security.xml',
        'security/ir.model.access.csv',
        'views/divino_alimento_views.xml',
    ],
    'installable': True,
    'application': True,
}
