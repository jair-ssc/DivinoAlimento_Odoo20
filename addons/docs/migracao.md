# Migração de dados

A conversão não deve importar senhas do campo legado `Usuario.senha`. Usuários devem ser criados como `res.users`/`res.partner`, com convite ou redefinição de senha.

Mapeamento inicial:

- `Usuario` -> `divino.alimento.usuario`, ligado a `res.partner`.
- `CategoriaProdutos` -> `divino.alimento.categoria`.
- `Produto` -> `divino.alimento.produto`.
- `Cesta`, `PontoEntrega`, `Ciclo`, `Oferta`, `OfertaProdutos` e pedidos -> modelos correspondentes no módulo base.
- `Mercado`, `CicloMercados`, `PrecoMercado`, `ProdutoComercializavel`, `SubmissaoProduto` e `Pagamento` -> módulo de Mercados.

Antes da carga, validar chaves estrangeiras que eram apenas inteiros no Sequelize, estados livres, datas de períodos, duplicidade ciclo–mercado e a política de LGPD para banco, agência, conta e chave Pix. Pagamentos legados são controle operacional; integração com faturamento e conciliação contábil exige decisão funcional adicional.
