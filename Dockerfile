FROM odoo:20.0
USER root
# Addons, script de migração e configuração ficam DENTRO da imagem: sem bind mounts
# relativos (evita o problema de arquivos ausentes na recriação do container no Dokploy).
COPY --chown=odoo:odoo divino_base       /mnt/extra-addons/divino_base
COPY --chown=odoo:odoo divino_ciclo      /mnt/extra-addons/divino_ciclo
COPY --chown=odoo:odoo divino_cesta      /mnt/extra-addons/divino_cesta
COPY --chown=odoo:odoo divino_pedido     /mnt/extra-addons/divino_pedido
COPY --chown=odoo:odoo divino_financeiro /mnt/extra-addons/divino_financeiro
COPY --chown=odoo:odoo divino_portal     /mnt/extra-addons/divino_portal
COPY --chown=odoo:odoo divino_alimento   /mnt/extra-addons/divino_alimento
COPY --chown=odoo:odoo migracao          /opt/divino/migracao
COPY --chown=odoo:odoo odoo.conf         /etc/odoo/odoo.conf
USER odoo
