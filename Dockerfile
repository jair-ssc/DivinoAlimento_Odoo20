FROM odoo:20.0

USER root
COPY addons /mnt/extra-addons
COPY config/odoo.conf /etc/odoo/odoo.conf
RUN chown -R odoo:odoo /mnt/extra-addons /etc/odoo/odoo.conf
USER odoo
