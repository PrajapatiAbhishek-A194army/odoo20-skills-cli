# ORM API

## Environment

`self.env` gives `cr`, `uid`, `user`, `context`, `company`, `companies`, `ref(xmlid)`, `_()`.
`with_user(u)`, `with_context(key=v)`, `with_company(c)`, `sudo()` return new recordsets.

SECURITY: `sudo()` bypasses access rights and `ir.access` restrictions, including multi-company ones. Scope it to the single operation, after your own check.

## CRUD and search

| Call | Notes |
|---|---|
| `browse(ids)` | no query by itself |
| `search(domain, offset=0, limit=None, order=None)` | |
| `search_fetch(domain, field_names, ...)` | search and load fields in one go |
| `search_count(domain, limit=None)` | |
| `create(vals_list)` | override with `@api.model_create_multi` |
| `write(vals)`, `unlink()` | operate on the whole recordset |
| `read(fields)` | returns dicts, mainly for RPC |
| `exists()`, `ensure_one()` | |
| `lock_for_update()`, `try_lock_for_update()` | row locks |

x2many commands: `Command.create(vals)`, `update(id, vals)`, `delete(id)`, `unlink(id)`, `link(id)`, `clear()`, `set(ids)`.

## Recordsets

`filtered(func | 'field' | Domain)`, `filtered_domain(domain)`, `mapped('a.b')`, `sorted(key, reverse)`, `grouped('field')`, set operators `| & -`, `+` for concatenation.

## Domains

```python
from odoo.fields import Domain
domain = Domain('state', '=', 'done') & Domain('amount', '>', 0)
domain |= Domain(user_domain)
```

Use `Domain` to combine; never concatenate untrusted lists (an injected `'|'` widens results). `odoo.osv` no longer exists.

## Aggregation

```python
for partner, count, total in self.env['sale.order'].read_group(
        [('state', '=', 'sale')], ['partner_id'], ['__count', 'amount_total:sum']):
    ...
```

VERSION-SPECIFIC: `read_group(domain, groupby, aggregates, having, offset, limit, order)` returns a list of tuples; relational group values are recordsets. Server code in the docs often uses `_read_group` (same shape). `formatted_read_group` (in `web`) is for the client.

## Access checks

`records.check_access('write')` raises; `records.has_access('read')` returns bool. Operations: `read, write, create, unlink`. `check_access_rights`, `check_access_rule` do not exist; `_check_access` is deprecated.

## Removed or renamed

`name_get` (use `_compute_display_name`), `res.users.groups_id` (now `group_ids`), `_cr/_uid/_context` (deprecated), `ir.config_parameter.get_param/set_param` (use `get_str/get_int/get_float/get_bool` and `set_*`), `_table_query` (removed in 20.0).

## Cache, transactions, SQL

- The ORM batches and prefetches. Before raw SQL call `flush_model`/`flush_recordset`; after raw writes call `invalidate_model`/`invalidate_recordset` and `modified()`.
- Do not call `cr.commit()` in business code. Cron uses `_commit_progress`.
- PERFORMANCE/SECURITY: SQL only when the ORM cannot do it; it skips access rules.

```python
from odoo.tools import SQL
rows = self.env.execute_query(SQL("SELECT id FROM res_partner WHERE name = %s", name))
```

Method decorators: `@api.model`, `@api.private` (not RPC-callable), `@api.readonly`, `@api.autovacuum`, `@api.depends_context`.

Sources: [ORM reference](https://www.odoo.com/documentation/20.0/developer/reference/backend/orm.html), [models.py](https://github.com/odoo/odoo/blob/20.0/odoo/orm/models.py), [security pitfalls](https://www.odoo.com/documentation/20.0/developer/reference/backend/security.html). Related: [performance](21-performance-and-optimization.md). Example: [ORM](../examples/orm-operations.md).
