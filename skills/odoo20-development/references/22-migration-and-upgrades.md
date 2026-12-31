# Migration and upgrades

| | Module update | Database upgrade |
|---|---|---|
| What | apply your new code/data | move a database to a new Odoo version |
| How | `-u my_module` | Odoo upgrade platform |

## Porting a custom module to 20.0

1. Commit everything. `upgrade_code` rewrites and deletes files.
2. Preview, then apply:
```bash
odoo-bin upgrade_code --from 19.0 --addons-path=/path/custom --dry-run
odoo-bin upgrade_code --script 19.4-00-ir-access --addons-path=/path/custom
```
3. IMPORTANT: review the diff. The ir.access script merges ACL CSV and rules into `security/ir.access.csv` and removes the old files. On a test with a one-line manifest it removed the old entries but could not add the new one ("please add manually"), which would ship a module without access rows.
4. Fix the [table in SKILL.md](../SKILL.md), set version `20.0.x.y.z`, add tests, install on an empty database, then upgrade a copy of real data.

Other scripts include `19.1-00-t-call`, `19.3-00-base64-in-xml`, `19.5-00-material-symbols-icons`, `19.5-00-tuple-rec_names_search`, `20.0-00-search-date-filters`, `owl3-migration`. None fixes everything.

## Data migration scripts

`my_module/migrations/<full_version>/{pre,post,end}-*.py` (or `upgrades/`):

```python
def migrate(cr, version):
    cr.execute("UPDATE my_table SET new_col = old_col")
```

Runs during `-u` only when `<full_version>` is above the installed version and not above the manifest version. `pre` runs before the module loads (rename columns here). The `odoo.upgrade.util` library comes from upgrade-utils and must be on `--upgrade-path`.

## Database upgrade rehearsal

Request a test database (upgrade.odoo.com, or `python <(curl -s https://upgrade.odoo.com/upgrade) test -d DB -t 20.0`), test with custom modules, then schedule production. That command runs a remote script: get the owner's approval first. Plan downtime, backups and rollback.

Sources: [upgrade](https://www.odoo.com/documentation/20.0/administration/upgrade.html), [upgrade custom DB](https://www.odoo.com/documentation/20.0/developer/howtos/upgrade_custom_db.html), [upgrade scripts](https://www.odoo.com/documentation/20.0/developer/reference/upgrades/upgrade_scripts.html), [upgrade utils](https://www.odoo.com/documentation/20.0/developer/reference/upgrades/upgrade_utils.html), [upgrade_code](https://github.com/odoo/odoo/blob/20.0/odoo/upgrade_code).
