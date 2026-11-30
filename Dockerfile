FROM odoo:20.0

USER root
COPY addons /mnt/extra-addons
COPY config/odoo.conf /etc/odoo/odoo.conf
COPY docker-entrypoint.sh /usr/local/bin/divino-alimento-entrypoint
RUN chmod 755 /usr/local/bin/divino-alimento-entrypoint \
    && chown -R odoo:odoo /mnt/extra-addons /etc/odoo/odoo.conf
USER odoo

ENTRYPOINT ["/usr/local/bin/divino-alimento-entrypoint"]
