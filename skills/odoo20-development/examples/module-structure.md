# Module structure

A minimal installable addon layout, shown by the tested module.

## Files

- [__manifest__.py](student_management/__manifest__.py)
- [__init__.py](student_management/__init__.py)
- [models/__init__.py](student_management/models/__init__.py)
- [security/student_groups.xml](student_management/security/student_groups.xml)
- [views/student_menus.xml](student_management/views/student_menus.xml)

## Decisions

Manifest `data` is in dependency order: groups, access, data, report, wizard, views, menus. A basic addon needs only the manifest, `__init__.py`, one model, `ir.access.csv`, a view, an action and a menu.

**Dependencies:** `base`

**Verify:** `odoo-bin -d db -i student_management --stop-after-init`

Related: [modules](../references/03-module-development.md)

Sources: [manifest](https://www.odoo.com/documentation/20.0/developer/reference/backend/module.html)
