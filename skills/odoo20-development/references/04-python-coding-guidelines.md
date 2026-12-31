# Python coding guidelines

## Names

- Model: dotted, singular (`plant.order`). Wizard: `<base_model>.<action>`; avoid the word "wizard". SQL report: `<base_model>.report.<action>`.
- Class: PascalCase. Recordset variables holding a model: `Partner = self.env['res.partner']`. `_id`/`_ids` suffixes mean integer ids in variables.
- Fields: Many2one ends `_id`; x2many ends `_ids`.
- Methods: `_compute_<f>`, `_search_<f>`, `_default_<f>`, `_selection_<f>`, `_onchange_<f>`, `_check_<constraint>`, `action_<verb>` (call `self.ensure_one()` if single-record).
- Files: one per main model, `models/<model>.py`; each inherited model in its own file; views in `<model>_views.xml`.

## Class order

Private attributes, default methods and `default_get`, fields, constraints and indexes, compute/inverse/search (field order), selection methods, `@api.constrains` and `@api.onchange`, CRUD overrides, actions, business methods.

## Imports

Three groups, alphabetized: Python libraries; `odoo`; other `odoo.addons` (rarely).

## Translations

```python
raise UserError(self.env._('Record %s cannot be modified!', record.display_name))
```

The argument to `_()` must be a literal; pass values as arguments. Never format before translating. Translate field values with `translate=True` on the field.

## Style

Readability over cleverness; `%(name)s` for multiple placeholders. In stable versions, do not reformat existing files; keep diffs minimal.

Source: [coding guidelines](https://www.odoo.com/documentation/20.0/contributing/development/coding_guidelines.html) (also covers XML, JS, SCSS and git). Related: [models](05-models-and-fields.md).
