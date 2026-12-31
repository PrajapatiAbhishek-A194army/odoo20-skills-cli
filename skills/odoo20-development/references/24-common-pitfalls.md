# Common pitfalls

Messages marked * were reproduced on 20.0.

| Symptom | Cause and fix |
|---|---|
| *`Invalid view type: 'tree'` | use `<list>` |
| *`Since 17.0, the "attrs" and "states" attributes are no longer used` | expression attributes |
| *`Field "x" does not exist in model` | typo, missing dependency, or module not updated |
| *`Element '<xpath ...>' cannot be located in parent view` | anchor wrong; inspect parent arch |
| *`QWeb widgets do not work correctly on 'td' elements` | move `t-field` into a `span` |
| *`'...' object has no attribute 'check_access_rights'` / `name_get` / `groups_id` | removed APIs; see [ORM](06-orm-api.md) |
| *`No module named 'odoo.osv'` | use `fields.Domain` |
| External ID not found | file order in `data`, or missing `depends` |
| Model or field missing | `__init__.py` import chain |
| Data file has no effect | not listed in manifest, or `noupdate` |
| Non-admin gets AccessError | missing `ir.access` row (including wizards) |
| User sees nothing | restriction domains conflict, or no permission matches |
| Constraint never applied | `_sql_constraints` ignored; use `models.Constraint` |
| Compute raises for some records | a branch does not assign the field |
| Asset or component missing | bundle path, import, registry key, update module |
| Owl `useState` import fails | Owl 3; see [Owl](13-owl-and-frontend.md) |
| Upgrade script not run | version folder not between installed and manifest version |
| Slow lists or crons | queries in loops; see [performance](21-performance-and-optimization.md) |

Diagnose: read the first server traceback, reproduce with `-u` on a scratch database, then probe in `odoo-bin shell`.
