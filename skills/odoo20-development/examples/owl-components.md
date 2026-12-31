# Owl 3 client action and asset registration

A counter that calls the JSON-RPC route.

## Files

- [static/src/student_counter/student_counter.js](student_management/static/src/student_counter/student_counter.js)
- [static/src/student_counter/student_counter.xml](student_management/static/src/student_counter/student_counter.xml)
- [views/student_menus.xml](student_management/views/student_menus.xml)
- [__manifest__.py](student_management/__manifest__.py)

## Decisions

NOT VERIFIED: imports and APIs were checked against 20.0 source, but the component was not run in a browser. `signal` holds the count, so the template calls `this.count()`. The registry key equals the action `tag`. Assets are added to `web.assets_backend`.

**Dependencies:** `web`

**Verify:** Open Students > Student Counter with `?debug=assets`; check the console; press Refresh. The count should match enrolled students.

Related: [Owl](../references/13-owl-and-frontend.md), [assets](../references/14-javascript-and-assets.md)

Sources: [Owl 3 types](https://github.com/odoo/odoo/blob/20.0/addons/web/static/lib/owl/owl.d.ts)
