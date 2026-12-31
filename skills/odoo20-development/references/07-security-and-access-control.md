# Security and access control

## VERSION-SPECIFIC: `ir.access` replaces ACLs and record rules

`ir.model.access` and `ir.rule` do not exist in 20.0 (merged in 19.4). One row = model + optional group + operations + optional domain.

```csv
id,name,model_id,group_id/id,operation,domain
student_student_user,Teacher: own students,student.student,group_student_user,r,"[('enrollment_ids.course_id.teacher_id', '=', user.id)]"
student_student_manager,Manager: all,student.student,group_student_manager,crud,
student_student_company,Multi-company,student.student,,crud,"[('company_id', 'in', company_ids)]"
```

- `model_id` takes the model name. `operation` is an ordered subset of `crud` (`r`, `ru`, `crud`, `cd`...).
- Empty `domain` = all records.
- Domain variables: `user`, `time`, `company_id`, `company_ids`.

## Evaluation

| Row | Kind | Combines |
|---|---|---|
| with group | permission | OR: any one grants |
| without group | restriction | AND: all must hold, for everyone |

Access = (at least one group permission matches) AND (every restriction matches). No permission means no access.

- Model-level: does any row give this operation to my groups? Record-level: does the record satisfy the domains?
- COMMON MISTAKE: a restriction grants nothing by itself.
- COMMON MISTAKE: a manager row without domain widens access because permissions are ORed; it cannot escape restrictions.
- SECURITY: conflicting restrictions can lock everyone out.
- For shared records use `[('company_id', 'in', company_ids + [False])]`.

## Groups

```xml
<record id="res_groups_privilege_x" model="res.groups.privilege">
    <field name="name">My App</field>
</record>
<record id="group_x_user" model="res.groups">
    <field name="name">User</field>
    <field name="privilege_id" ref="res_groups_privilege_x"/>
    <field name="implied_ids" eval="[Command.link(ref('base.group_user'))]"/>
</record>
```

## Field level

`secret = fields.Char(groups='base.group_system')` removes the field from views and `fields_get` and blocks read/write for other users. `groups=` in a view only hides elements; it is not security for data.

## Code pitfalls

- Public methods (no `_` prefix) are callable over RPC with arbitrary ids and arguments. Access is checked on CRUD, not on method calls. Check, then act:

```python
def action_done(self):
    self.check_access('write')
    if any(r.state != 'draft' for r in self):
        raise UserError(...)
```

- Use `_` prefix or `@api.private` for internal methods.
- No string-built SQL; no `eval` on user data (`ast.literal_eval`); use `record[field]`, not `getattr`.
- XSS: build HTML with `markupsafe.Markup('<b>%s</b>') % value`; never `t-raw`, never f-strings inside `Markup`.

## Testing

Use `new_test_user` and `with_user`; assert both allowed and denied (`AccessError`). Tests run as superuser otherwise and hide missing rows.

Sources: [security reference](https://www.odoo.com/documentation/20.0/developer/reference/backend/security.html), [ir_access.py](https://github.com/odoo/odoo/blob/20.0/odoo/addons/base/models/ir_access.py), [restrict data access](https://www.odoo.com/documentation/20.0/developer/tutorials/restrict_data_access.html), [multi-company](https://www.odoo.com/documentation/20.0/developer/howtos/company.html). Related: [migration](22-migration-and-upgrades.md). Example: [security rules](../examples/security-rules.md).
