# Views, actions, menus

View types accepted by the server: `list, form, graph, pivot, calendar, kanban, search, card, qweb, activity`.

## VERSION-SPECIFIC syntax

- `<list>`, not `<tree>`.
- `invisible`, `readonly`, `required`, `column_invisible` take Python-like expressions: `invisible="state != 'draft'"`. `attrs` and `states` raise a validation error.
- Chatter: `<chatter/>`.
- Kanban card: `<templates><t t-name="card">`.
- 20.0: `date` search filters no longer accept `start_month`, `end_month`, `start_year`, `end_year`.

Full working list, form, search and kanban: [student_views.xml](../examples/student_management/views/student_views.xml). Attribute details for graph, pivot, calendar and activity are in the view architectures page; they are not reproduced or tested here.

## Common attributes

List: `editable="top|bottom"`, `decoration-*`, `default_order`; per field `optional="show|hide"`, `widget`, `sum`.
Form: `header` (buttons, `statusbar`), `sheet`, `group`, `notebook/page`.
Buttons: `type="object"` calls a method, `type="action"` runs an action; `groups`, `confirm`.

## Inheritance

```xml
<field name="inherit_id" ref="base.view_partner_form"/>
<field name="arch" type="xml">
    <xpath expr="//notebook" position="inside">...</xpath>
    <field name="email" position="after"><field name="ref"/></field>
</field>
```

Positions: `inside, after, before, replace, attributes, move`. Anchor on `name` attributes, not on labels or positions. Prefer additive changes to `replace`.

## Actions

| Model | Use |
|---|---|
| `ir.actions.act_window` | open views: `res_model`, `view_mode="list,form"`, `target`, `domain`, `context` |
| `ir.actions.server` | run server code; see [automation](17-automation-and-scheduled-actions.md) |
| `ir.actions.client` | run a JS component by `tag`; see [Owl](13-owl-and-frontend.md) |
| `ir.actions.report` | see [reports](15-reports-and-pdf.md) |
| `ir.actions.act_url` | open a URL |

`binding_model_id` adds an action to a model's action menu.

## Menus

`<menuitem id="..." parent="..." action="..." groups="..." sequence="10"/>`, or nest elements. Define after the actions they use.

## Diagnosing view errors

Read the last lines of the traceback: unknown field = field missing on the model or module not updated; "cannot be located in parent view" = XPath matches nothing (open the parent's combined arch in developer mode). Run `-u module` after every change, or `--dev=xml`.

Sources: [view architectures](https://www.odoo.com/documentation/20.0/developer/reference/user_interface/view_architectures.html), [view records](https://www.odoo.com/documentation/20.0/developer/reference/user_interface/view_records.html), [actions](https://www.odoo.com/documentation/20.0/developer/reference/backend/actions.html). Example: [XML views](../examples/xml-views.md).
