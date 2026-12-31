# JavaScript and assets

## Modules

Files in `static/src` are native ES modules. Import `@web/core/...` for `web/static/src/core/...`, and `@odoo/owl` for Owl.

## Bundles

| Bundle | For |
|---|---|
| `web.assets_backend` | web client |
| `web.assets_frontend` | public pages and portal |
| `web.assets_common` | shared |
| `web.assets_unit_tests` | JS unit tests |

```python
'assets': {'web.assets_backend': [
    'my_module/static/src/**/*',
    ('after', 'web/static/src/a.scss', 'my_module/static/src/b.scss'),
]},
```

Operations: `('prepend', p)`, `('before', target, p)`, `('after', target, p)`, `('include', bundle)`, `('remove', target)`, `('replace', target, p)`. Lazy loading: see the assets page.

## Services and registries

```js
export const myService = {
    dependencies: ["notification"],
    start(env, { notification }) { return { ping: () => notification.add("pong") }; },
};
registry.category("services").add("myService", myService);
```

## Patching

```js
import { patch } from "@web/core/utils/patch";
patch(SomeClass.prototype, {
    setup() { super.setup(...arguments); },
});
```

Use methods with `super`; prefer registries and inheritance when possible. Template inheritance: `<t t-inherit="web.X" t-inherit-mode="extension">` with XPath.

## Debugging

`?debug=assets`, browser console and network tab. A missing component is usually: file not in a bundle, bad import path, key mismatch, or module not updated.

Sources: [assets](https://www.odoo.com/documentation/20.0/developer/reference/frontend/assets.html), [modules](https://www.odoo.com/documentation/20.0/developer/reference/frontend/javascript_modules.html), [services](https://www.odoo.com/documentation/20.0/developer/reference/frontend/services.html), [registries](https://www.odoo.com/documentation/20.0/developer/reference/frontend/registries.html), [patching](https://www.odoo.com/documentation/20.0/developer/reference/frontend/patching_code.html).
