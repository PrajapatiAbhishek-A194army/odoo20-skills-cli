# Module development

## Layout

```text
my_module/
  __init__.py          # from . import controllers, models, wizard
  __manifest__.py
  controllers/  models/  wizard/   # each with __init__.py
  security/     # <module>_groups.xml, ir.access.csv
  data/  demo/  views/  report/
  static/src/   # js, xml, scss
  tests/        # __init__.py imports test_*.py
  migrations/   # only when upgrading data
```

A complete, tested instance: [student_management](../examples/student_management).

Scaffold: `odoo-bin scaffold my_module /path/custom` (templates `default`, `theme`). IMPORTANT: review generated files against this skill, especially security.

## Manifest

Keys: `name` (required), `version`, `summary`, `description`, `author`, `website`, `license` (default `LGPL-3`), `category`, `depends`, `data`, `demo`, `assets`, `application`, `installable`, `auto_install` (bool or list), `external_dependencies` (`{'python': [...], 'bin': [...]}`), `sequence`, `pre_init_hook`/`post_init_hook`/`uninstall_hook` (each receives `env`). `active` is deprecated.

Versions conventionally start with the series: `20.0.1.0.0`.

## Data load order

Files load in the order listed. An XML ID must exist before it is referenced:

1. groups, 2. `ir.access.csv`, 3. data, 4. reports and wizard views, 5. views and actions, 6. menus last.

Every module you reference (`model_res_partner`, `base.view_partner_form`, `mail.thread`) must be in `depends`.

## Install and update

```bash
odoo-bin -d db -i my_module --stop-after-init     # install
odoo-bin -d db -u my_module --stop-after-init     # apply code/data changes
odoo-bin -d db --reinit my_module --stop-after-init
```

Demo data is not loaded by default (changed in 18.3); use `--with-demo`.

Sources: [manifest](https://www.odoo.com/documentation/20.0/developer/reference/backend/module.html), [coding guidelines](https://www.odoo.com/documentation/20.0/contributing/development/coding_guidelines.html), [ORM changelog](https://www.odoo.com/documentation/20.0/developer/reference/backend/orm/changelog.html). Related: [data](08-data-files-and-xml.md), [CLI](19-cli-and-development-tools.md).
