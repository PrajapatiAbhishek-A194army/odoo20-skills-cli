# Architecture

Odoo is a three-tier application: a browser client (HTML, CSS, JavaScript; the web client is built with Owl), a Python application server, and PostgreSQL as the only supported database.

- **Module (addon):** a Python package with `__manifest__.py`. It can add models, extend existing ones, ship data, views, controllers and web assets.
- **Addons path:** directories searched for modules. Dependencies declared in `depends` load first.
- **Registry and environment:** models from all installed modules are combined per database. Code reaches them through `self.env['model.name']`.
- **Extension:** modules change each other with model inheritance, view inheritance, controller subclassing and JavaScript patching, not by editing files.
- **Editions:** Community is the base. Enterprise is additional modules loaded through the addons path alongside Community. Declare an Enterprise dependency only if the project has Enterprise. NOT VERIFIED IN OFFICIAL ODOO 20 DOCUMENTATION beyond this: which specific features are Enterprise-only.

Sources: [architecture tutorial](https://www.odoo.com/documentation/20.0/developer/tutorials/server_framework_101/01_architecture.html), [source install](https://www.odoo.com/documentation/20.0/administration/on_premise/source.html). Related: [modules](03-module-development.md), [models](05-models-and-fields.md).
