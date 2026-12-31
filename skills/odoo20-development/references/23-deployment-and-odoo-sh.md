# Deployment

## Odoo.sh

| Stage | Data | Notes |
|---|---|---|
| Development | fresh | feature work and tests |
| Staging | neutralized copy of production | crons and outgoing mail disabled; mail is caught |
| Production | real | one branch only |

- A push to production updates the server. To apply data/view changes, raise `version` in the manifest so the module is updated. A failed update rolls back.
- Unit tests are not run on production updates: run them on development first.
- Automatic backups: seven daily, four weekly, three monthly.
- Flow: development branch, staging, production.

## On-premise (Odoo.sh rules do not apply)

- `--workers` > 0 for multiprocessing; route `/websocket/` to `--gevent-port` in the reverse proxy.
- `--proxy-mode` behind a proxy; HTTPS.
- Set `dbfilter`, a strong `admin_passwd`, disable database listing (`list_db`), no demo data, no `--dev`.
- Back up database and filestore together (`odoo-bin db dump` includes the filestore).
- Use `odoo-bin neutralize` on any production copy used for testing.

Sources: [branches](https://www.odoo.com/documentation/20.0/administration/odoo_sh/getting_started/branches.html), [deploy](https://www.odoo.com/documentation/20.0/administration/on_premise/deploy.html).
