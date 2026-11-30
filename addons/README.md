# Divino Alimento para Odoo 20.0

Esta árvore contém uma reimplementação nativa dos repositórios `DivinoAlimento_Cestas` e `DivinoAlimento_Mercados` para Odoo 20.0.

- `divino_alimento_base`: entidades e fluxos compartilhados de produtos, ciclos, ofertas, composições, pedidos, entrega e movimentações.
- `divino_alimento_mercados`: extensão para mercados, modalidades de venda, preços, submissão de produtos e pagamentos.

A versão legada Node.js/Sequelize permanece intacta. A carga histórica deve ser executada somente após validar os mapeamentos e os dados reais; o arquivo `docs/migracao.md` descreve os cuidados.

## Instalação

Adicione `addons` ao `addons_path`, atualize a lista de aplicativos e instale primeiro `Divino Alimento Base`, depois `Divino Alimento Mercados`. O módulo de Mercados depende dos módulos base e `contacts`.

## Validação

```bash
odoo-bin --addons-path=odoo/addons,DivinoAlimento_Odoo20/addons -d divino_test -i divino_alimento_base,divino_alimento_mercados --stop-after-init
```
