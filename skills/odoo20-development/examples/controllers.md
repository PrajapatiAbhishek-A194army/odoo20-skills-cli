# Controller and server QWeb

One HTML route and one JSON-RPC route.

## Files

- [controllers/main.py](student_management/controllers/main.py)
- [views/student_templates.xml](student_management/views/student_templates.xml)

## Decisions

No `sudo()`, so access rows apply. Both routes require login and are read-only. The template uses `web.layout` and escaped `t-out`.

**Dependencies:** `web`

**Verify:** `TestStudentHttp.test_routes`

Related: [controllers](../references/11-controllers-and-http.md), [QWeb](../references/12-qweb-and-templates.md)

Sources: [controllers](https://www.odoo.com/documentation/20.0/developer/reference/backend/http.html)
