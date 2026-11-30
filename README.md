# Template Dokploy — Divino Alimento / Odoo 20.0

Este projeto sobe Odoo 20.0 e PostgreSQL 17.0 no mesmo Compose. O código dos módulos é copiado para a imagem em `/mnt/extra-addons`; o filestore e o banco usam volumes nomeados persistentes.

## Configuração no Dokploy

1. Crie um projeto e um serviço do tipo Compose apontando para este diretório/repositório.
2. Cadastre `POSTGRES_PASSWORD` e `ODOO_ADMIN_PASSWORD` como secrets/variáveis do ambiente. Use valores diferentes, longos e aleatórios.
3. Opcionalmente ajuste `ODOO_DB_NAME`; o padrão é `divinoalimento`.
4. Faça o primeiro deploy.
5. No painel de domínio do Dokploy, associe `divinoalimento.smartsocialcontract.com` ao serviço `web`, porta interna `8069`, com HTTPS automático.
6. Crie o banco `divinoalimento` na tela inicial do Odoo usando a senha de administrador definida em `ODOO_ADMIN_PASSWORD`.
7. Em Apps, atualize a lista de aplicativos e instale `Divino Alimento Base` e depois `Divino Alimento Mercados`.

O `proxy_mode` está habilitado porque o Odoo ficará atrás do proxy reverso do Dokploy. Não publique a porta do PostgreSQL. Não remova os volumes nomeados sem um backup.

## Atualização dos módulos

Depois de alterar os addons e redeployar a imagem, atualize os módulos com uma execução controlada:

```bash
docker compose run --rm web odoo --config=/etc/odoo/odoo.conf \
  -d divinoalimento -u divino_alimento_base,divino_alimento_mercados --stop-after-init
```

No Dokploy, prefira executar o comando equivalente pelo terminal do serviço ou por um job de deploy, depois reinicie o serviço `web`.

## Backup mínimo antes de atualizações

Faça dump do PostgreSQL e preserve o volume do filestore antes de instalar ou atualizar módulos:

```bash
docker compose exec -T db pg_dump -U "$POSTGRES_USER" -d "$ODOO_DB_NAME" > backup-divinoalimento.sql
docker run --rm -v divinoalimento-odoo-web-data:/data -v "$PWD":/backup alpine \
  tar czf /backup/filestore-divinoalimento.tgz -C /data .
```
