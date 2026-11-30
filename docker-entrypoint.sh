#!/bin/sh
set -eu

: "${ODOO_ADMIN_PASSWORD:?Defina ODOO_ADMIN_PASSWORD no Dokploy}"

python3 - <<'PY'
from pathlib import Path
import os
import re

path = Path('/etc/odoo/odoo.conf')
text = path.read_text()
password = os.environ['ODOO_ADMIN_PASSWORD']
replacement = 'admin_passwd = ' + password
text, count = re.subn(r'^admin_passwd\s*=.*$', replacement, text, count=1, flags=re.MULTILINE)
if count == 0:
    text += '\n' + replacement + '\n'
path.write_text(text)
PY

exec odoo \
  --config=/etc/odoo/odoo.conf \
  --db-filter="^${ODOO_DB_NAME:-divinoalimento}$"
