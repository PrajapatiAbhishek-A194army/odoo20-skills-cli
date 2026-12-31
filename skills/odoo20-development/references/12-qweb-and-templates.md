# QWeb templates

There is a server engine (Python: website, reports, mail) and a client engine (Owl templates). Directives overlap but are not identical.

| Directive | Meaning |
|---|---|
| `t-out` | output, HTML-escaped |
| `t-field` | server only: field with formatting and widget |
| `t-if`, `t-elif`, `t-else` | conditions |
| `t-foreach` + `t-as` | loop (client templates also need `t-key`) |
| `t-set` + `t-value` | variable |
| `t-att-x`, `t-attf-x` | dynamic attribute |
| `t-call` | include template |

Server template: `<template id="x">` in data files. Extend with `<template id="y" inherit_id="module.x"><xpath .../></template>`. Client template: `<t t-name="addon.Name">` in `static/src`, listed in assets.

SECURITY: never use `t-raw` with user data; pass safe HTML as `markupsafe.Markup` and output with `t-out`.

COMMON MISTAKE: `t-field` on `<td>` fails with "QWeb widgets do not work correctly on 'td' elements". Put it on an inner `<span>`.

Website themes and snippets are out of scope; see [website themes](https://www.odoo.com/documentation/20.0/developer/howtos/website_themes.html).

Source: [QWeb reference](https://www.odoo.com/documentation/20.0/developer/reference/frontend/qweb.html). Related: [reports](15-reports-and-pdf.md), [Owl](13-owl-and-frontend.md).
