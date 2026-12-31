# Models and fields

## Model kinds

| Base | Storage | Use |
|---|---|---|
| `models.Model` | table | business data |
| `models.TransientModel` | table, rows purged periodically | wizards |
| `models.AbstractModel` | none | mixins |

## Inheritance

| Declaration | Effect |
|---|---|
| `_inherit = 'x'` | extend `x` in place |
| `_name = 'y'`, `_inherit = 'x'` | new model copying `x` (classical) |
| `_inherit = ['mail.thread']` with `_name` | add mixin behavior |
| `_inherits = {'x': 'x_id'}` | delegation: `y` exposes `x`'s fields through a required Many2one |

## Fields

Basic: `Boolean, Char, Text, Html, Integer, Float, Monetary, Date, Datetime, Binary, Image, Selection, Reference, Json, Properties`. Relational: `Many2one, One2many, Many2many`.

Common arguments: `string, required, readonly, default, index, copy, store, groups, tracking` (needs mail), `translate, help, aggregator, ondelete` (Many2one: `set null`, `restrict`, `cascade`).

Automatic: `id, display_name, create_uid, create_date, write_uid, write_date`. Special: `active` (archiving), `company_id`, `sequence`.

VERSION-SPECIFIC: since 19.3 Binary values are `BinaryValue` objects rather than base64 strings in Python; 20.0 changed the RPC format and added `filename`. Check the ORM changelog before touching binary code.

## Compute, inverse, related

```python
total = fields.Float(compute='_compute_total', store=True)

@api.depends('line_ids.amount')
def _compute_total(self):
    for record in self:                       # must assign every record
        record.total = sum(record.line_ids.mapped('amount'))
```

- Without `store=True` a field is not searchable unless you give `search=`.
- `inverse=` makes a computed field writable; `store=True, readonly=False` makes an editable default.
- `related='course_id.company_id'` follows a path; add `store=True` to filter or group on it.
- List every dependency, including dotted ones.

## Constraints and indexes

```python
_code_uniq = models.Constraint('UNIQUE(code, company_id)', 'Code must be unique.')
_date_idx = models.Index('(company_id, date_order)')
_name_uniq = models.UniqueIndex('(lower(name))', 'Name must be unique.')

@api.constrains('birthdate')
def _check_birthdate(self):
    ...  # raise ValidationError
```

`@api.constrains` only fires when a listed field is in `create`/`write`, and does not accept dotted paths. NOT VERIFIED here by execution: `models.Index` and `UniqueIndex` (signatures read from source). COMMON MISTAKE: `_sql_constraints` is ignored with a warning. Do not end a constraint name with `_not_null`.

## Onchange

`@api.onchange('partner_id')` runs in the form view only, on a pseudo-record. It never runs on `create`/`write` from code. Prefer a stored computed field with `readonly=False` when the value must also apply outside the UI.

## Delete guards

```python
@api.ondelete(at_uninstall=False)
def _unlink_except_done(self):
    if any(r.state == 'done' for r in self):
        raise UserError(...)
```

Use this instead of overriding `unlink` for checks.

Sources: [ORM reference](https://www.odoo.com/documentation/20.0/developer/reference/backend/orm.html), [changelog](https://www.odoo.com/documentation/20.0/developer/reference/backend/orm/changelog.html), [table_objects.py](https://github.com/odoo/odoo/blob/20.0/odoo/orm/table_objects.py). Related: [ORM](06-orm-api.md), [security](07-security-and-access-control.md). Example: [models](../examples/models-and-fields.md).
