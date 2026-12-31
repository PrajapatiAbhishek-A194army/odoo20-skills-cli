# Wizards

A wizard is a `TransientModel` plus a form opened by an action with `target="new"`. Rows are stored but cleaned up automatically, so never keep business data in them.

SECURITY: transient models need `ir.access` rows too.

- Preselected records: context `active_model`, `active_id`, `active_ids`; read them in `default_get` or field defaults. Keys named `default_<field>` set defaults.
- Buttons: `type="object"` method returns an action dict or `{'type': 'ir.actions.act_window_close'}`; `special="cancel"` closes.
- Validate again in the action method; `default_get` values are client-editable.
- Multi-step: keep a `state` field and return an action reopening the same record:

```python
return {'type': 'ir.actions.act_window', 'res_model': self._name,
        'res_id': self.id, 'view_mode': 'form', 'target': 'new'}
```
(The multi-step pattern is not part of the tested example.)

Tested example: [model](../examples/student_management/wizard/student_enroll.py), [view and action](../examples/student_management/wizard/student_enroll_views.xml).

Sources: [ORM reference](https://www.odoo.com/documentation/20.0/developer/reference/backend/orm.html), [actions](https://www.odoo.com/documentation/20.0/developer/reference/backend/actions.html). Related: [views](09-views-actions-and-menus.md).
