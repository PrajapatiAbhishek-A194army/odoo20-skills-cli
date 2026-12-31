# Controllers and HTTP

```python
from odoo.http import Controller, request, route

class MyController(Controller):
    @route('/my_module/items', type='http', auth='user', methods=['GET'], readonly=True)
    def items(self, **kw):
        return request.render('my_module.items', {'items': request.env['my.item'].search([])})
```

Import the controllers package from the module `__init__.py`.

## `route` arguments

| Argument | Values |
|---|---|
| `type` | `'http'` (query/form params) or `'jsonrpc'` (`'json'` is a deprecated alias) |
| `auth` | `'user'`, `'public'`, `'bearer'` (API key, falls back to session), `'none'` |
| `bearer_scope` | required with `auth='bearer'`, forbidden otherwise |
| `methods` | allowed verbs |
| `csrf` | on by default for `http`, off for `jsonrpc` |
| `cors` | Access-Control-Allow-Origin value |
| `readonly` | use a read-only cursor |
| `save_session`, `captcha`, `handle_params_access_error` | see source |

## Requests and responses

`request.env`, `request.params`, `request.httprequest` (headers, `files`), `request.render(xmlid, values)`, `request.make_response`, `request.make_json_response`, `request.redirect`, `request.not_found()`. Return value of a `jsonrpc` route is serialized as the result.

Uploads: `request.httprequest.files.getlist('file')`. Downloads: set headers with `content_disposition`. NOT VERIFIED by execution in this skill; check the request class docs before use.

## Extending

Subclass the controller, override, and decorate again with `@route()`; an undecorated override removes the route.

## SECURITY

- `auth='public'` + `sudo()` is the classic data leak. Validate ownership or a token first.
- Do not set `csrf=False` on session-authenticated state-changing routes.
- Parameters are strings from the client: convert and validate, whitelist field names, never pass a raw dict to `write`/`create`.
- Since 19.4 model code must not import `request`; pass values in or use `env.website`.

Testing: `HttpCase`, `authenticate`, `url_open`, `make_jsonrpc_request`. See [tested example](../examples/controllers.md).

Sources: [web controllers](https://www.odoo.com/documentation/20.0/developer/reference/backend/http.html), [routing_map.py](https://github.com/odoo/odoo/blob/20.0/odoo/http/routing_map.py). Related: [security](07-security-and-access-control.md).
