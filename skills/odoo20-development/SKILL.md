---
name: odoo20-development
description: Odoo 20.0 addon development reference. Use when creating, customizing, debugging, testing or upgrading Odoo 20 modules (models, ORM, ir.access security, XML views, wizards, controllers, QWeb, Owl 3, reports, mail, cron, migration). Triggers on "__manifest__.py", "_inherit", "ir.access", "ir.model.access.csv", "record rule", "odoo-bin", "Owl component", "xpath". Not for Odoo 19 or earlier.
license: MIT
metadata:
  version: "20.0"
  verified: "2026-12-28"
---

# Odoo 20 development

## When to apply

Any work on an Odoo 20.0 addon or database. First confirm the version (`odoo/release.py` `version_info`, or the manifest `version` prefix). For 19.0 or earlier, do not apply these rules.

## VERSION-SPECIFIC: your older Odoo knowledge is probably wrong here

| Old habit | Odoo 20 | Read |
|---|---|---|
| `ir.model.access.csv` + `ir.rule` XML | One model, `ir.access`, in `security/ir.access.csv` | [security](references/07-security-and-access-control.md) |
| `<tree>`, `attrs=`, `states=` | `<list>`, `invisible="expr"` (all three are hard errors) | [views](references/09-views-actions-and-menus.md) |
| `_sql_constraints` | `models.Constraint`, `models.Index` (old attribute is ignored with a warning) | [models](references/05-models-and-fields.md) |
| `read_group(domain, fields, groupby)` | `read_group(domain, groupby, aggregates)` returns tuples | [ORM](references/06-orm-api.md) |
| `check_access_rights/rule`, `name_get` | `check_access`/`has_access`, `_compute_display_name` | [ORM](references/06-orm-api.md) |
| `user.groups_id`, `odoo.osv.expression` | `user.group_ids`, `fields.Domain` | [ORM](references/06-orm-api.md) |
| `self._cr/_uid/_context` | `self.env.cr/uid/context` | [ORM](references/06-orm-api.md) |
| `get_param/set_param` | `get_str/get_int/get_bool/get_float`, `set_*` | [ORM](references/06-orm-api.md) |
| `@route(type='json')` | `type='jsonrpc'` | [controllers](references/11-controllers-and-http.md) |
| XML-RPC / `/jsonrpc` integrations | JSON-2 (`/json/2/<model>/<method>`) | [external API](references/20-external-api-and-integrations.md) |
| Owl 2 `useState`, `static props` | Owl 3 `signal`, `proxy`, `useProps`, `this.` in templates | [Owl](references/13-owl-and-frontend.md) |

## Mandatory rules

1. Inspect the existing project (manifests, dependencies, conventions) before changing it.
2. Confirm the exact Odoo version; use only 20.0 sources.
3. Follow existing project conventions, then the official coding guidelines.
4. Never invent methods, fields, attributes or options. Grep the 20.0 source if unsure.
5. Extend with `_inherit` and XPath; never edit core addons.
6. Keep diffs minimal, preserve behavior, add no unnecessary dependencies.
7. SECURITY: every new model needs `ir.access` rows. Treat public method arguments as untrusted. Justify each `sudo()`.
8. Handle multi-record recordsets and empty values.
9. Run the tests. Report what you ran and what you did not verify.
10. Never claim success without output as evidence.

## Retrieval workflow

1. Find your task in [metadata/topic-index.md](metadata/topic-index.md).
2. Read only the references and examples it lists.
3. Open the linked official page if something is still unclear.
4. Implement, then verify with the command below and check the log for `ERROR` and `WARNING`.

```bash
odoo-bin -d test_db --addons-path=addons,/path/custom -i my_module \
  --test-enable --test-tags /my_module --stop-after-init
```

## Source priority

1. [Odoo 20 developer documentation](https://www.odoo.com/documentation/20.0/developer.html)
2. [Odoo 20 release notes](https://www.odoo.com/odoo-20-release-notes)
3. [Odoo 20.0 source](https://github.com/odoo/odoo/tree/20.0), when documentation is silent or stale
4. The existing project, for local conventions only

If documentation and source disagree (the Owl docs do), say so, follow what runs on the installed version, and verify it.

## Tested example

[examples/student_management](examples/student_management) installs on Odoo 20.0 and passes its 10 tests. Copy patterns from it. Its Owl component was not run in a browser.
