# Data files and XML

```xml
<odoo noupdate="1">
    <record id="my_record" model="my.model">
        <field name="name">Value</field>
        <field name="partner_id" ref="base.main_partner"/>
        <field name="active" eval="False"/>
        <field name="tag_ids" eval="[Command.link(ref('my_tag'))]"/>
    </record>
</odoo>
```

| Element | Use |
|---|---|
| `record` | create or update by XML ID |
| `delete` | remove records (`model` with `id` or `search`) |
| `function` | call a method during loading |
| `menuitem`, `template`, `asset` | shortcuts |

- XML ID: `module.name`; the module prefix is optional inside the same module. `env.ref('module.name')` in Python.
- `noupdate="1"`: not overwritten by `-u`. Use for user-editable data (sequences, cron, templates). COMMON MISTAKE: editing such a record in XML and expecting an upgrade to apply it.
- `forcecreate` controls whether a deleted record is recreated on update.
- CSV files are named after the model (`ir.access.csv`); columns with `/id` take XML IDs.
- Put every file in manifest `data` (or `demo`).

Sources: [data files](https://www.odoo.com/documentation/20.0/developer/reference/backend/data.html), [module data tutorial](https://www.odoo.com/documentation/20.0/developer/tutorials/define_module_data.html). Related: [modules](03-module-development.md), [views](09-views-actions-and-menus.md).
