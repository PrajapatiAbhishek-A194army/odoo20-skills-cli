# External API

## VERSION-SPECIFIC / DEPRECATED

`/xmlrpc`, `/xmlrpc/2` and `/jsonrpc` are deprecated (since 19.0). Their `db` service was removed in Odoo 20; `common` and `object` are scheduled for removal in Odoo 22. This does not affect custom `@route(type='jsonrpc')` controllers.

## JSON-2

```bash
curl https://host/json/2/res.partner/search_read \
  -H "Authorization: bearer $ODOO_API_KEY" \
  -H "X-Odoo-Database: mydb" \
  -H "Content-Type: application/json" \
  -d '{"domain": [["is_company", "=", true]], "fields": ["name"], "limit": 80, "offset": 0}'
```

- Body: named arguments of the method, plus `ids` and `context` where relevant. Response: the return value; errors use HTTP status codes with a JSON error object.
- API keys: user preferences, Account Security. They expire, at most three months, so plan rotation (`res.users.apikeys/generate` and `/revoke`).
- Each call is its own transaction. For multi-step atomic work, add one server method that does it all.
- Paginate with `limit`/`offset` and a stable `order`. Retry only idempotent calls.
- SECURITY: dedicated low-privilege user, secrets in environment or a secret store, never in code or logs.
- Testing: `HttpCase.url_open` with a key. NOT VERIFIED by execution in this skill.

Sources: [JSON-2](https://www.odoo.com/documentation/20.0/developer/reference/external_api.html), [RPC (deprecated)](https://www.odoo.com/documentation/20.0/developer/reference/external_rpc_api.html).
