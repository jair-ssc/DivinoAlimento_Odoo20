# Divino Alimento para Odoo 20.0

Port completo do [DivinoAlimento_Mercados](https://github.com/AssociacaoAkarui/DivinoAlimento_Mercados)
(Node.js/Sequelize, AGPL-3.0) para módulos Odoo 20.0. Licença: AGPL-3.

## Módulos
| Módulo | Conteúdo |
|---|---|
| `divino_alimento` | Meta-módulo: instala todos os abaixo (`-i divino_alimento`) |
| `divino_base` | Mercados (cesta/lote/venda direta), pontos de entrega, preço por mercado, produtos comercializáveis, submissão de produtos (aprovar/reprovar), dados de Pix/banco do parceiro, grupos de acesso |
| `divino_ciclo` | Ciclos (oferta → composição → atribuição → finalizado), mercados do ciclo com períodos, ofertas dos fornecedores |
| `divino_cesta` | Cestas, cestas do ciclo, composição de cestas a partir das ofertas (valida que não se compõe mais do que foi ofertado) |
| `divino_pedido` | Pedidos de consumidores → **pedido de venda** (`sale.order`); ofertas → **pedido de compra** (`purchase.order`) |
| `divino_financeiro` | Pagamentos por ciclo (fornecedores e consumidores), totais/saldo, movimentações e tipos |
| `divino_portal` | Portal em `/my`: fornecedor oferta, consumidor pede, ambos veem pagamentos |

## Perfis → grupos
`admin`/`master` → *Divino Alimento: Administrador* · `adminmercado` → *Administrador de mercado*
(implica vendas e compras) · `fornecedor` → *Fornecedor* · `consumidor` → *Consumidor*.
Fornecedor/consumidor são usuários de **portal**; admin/adminmercado são usuários internos.

## Instalação
Crie o banco e instale o app **Divino Alimento**, ou: `odoo -d BANCO -i divino_alimento`.
Deploy no Dokploy: `compose.yml` + `Dockerfile` (volumes nomeados; defina `POSTGRES_PASSWORD`).

## Migração dos dados do sistema antigo
No servidor Odoo (container `web`), com os módulos já instalados:
```
# 1) simulação (não grava nada)
DIVINO_SRC_DSN="dbname=divino host=HOST user=USER password=SENHA" DIVINO_DRY_RUN=1 \
  odoo shell -d BANCO < /opt/divino/migracao/migrar_divino.py
# 2) migração real (idempotente: pode repetir sem duplicar)
DIVINO_SRC_DSN="..." odoo shell -d BANCO < /opt/divino/migracao/migrar_divino.py
```
Usuários migrados **não têm senha**: cada um usa "Redefinir senha" na tela de login.
Dados inconsistentes viram avisos no relatório final, sem interromper a migração.
Não migrados: sessões, `CicloProdutos`, tabelas sem dados úteis e as imagens das submissões
(só existia o link).

## Diferenças em relação ao original
* Totais de oferta/pedido = **quantidade × valor unitário**. O `pagamento-service.js` original
  somava só os valores unitários (sem multiplicar pela quantidade); aqui foi corrigido.
* Pagamentos só podem ser gerados uma vez por ciclo finalizado.
* A composição não pode usar mais de um produto do que foi ofertado (quantidade × nº de cestas).
* Permissões: `ir.access.csv` (padrão do Odoo 20) no lugar de `ir.model.access` + regras.
