# Owl and frontend

## VERSION-SPECIFIC: Odoo 20.0 ships Owl 3.0

IMPORTANT: the Owl components documentation page still shows Owl 2 style (`useState`). The 20.0 library (`web/static/lib/owl/owl.js`, version `3.0.0-saas-19.4`) does not export `useState` from `@odoo/owl`. Copy patterns from the 20.0 `web` addon.

| Need | Owl 3 in 20.0 |
|---|---|
| Single value | `this.n = signal(0)`; read `this.n()`; write `this.n.set(1)` |
| Reactive object | `this.state = proxy({})` |
| Derived value | `computed(() => ...)` |
| DOM ref | `this.input = signal.ref()` with `t-ref="this.input"` |
| Props | `props = useProps({ name: t.string(), size: t.number().optional() })` |
| Templates | access the component with `this.`: `this.state.x`, `t-on-click="this.onClick"` |
| Effects | `useEffect(() => {...})`, `useListener` |
| Lifecycle | `onWillStart, onMounted, onPatched, onWillUnmount, onWillDestroy` |

`@web/owl2/utils` exists for legacy helpers (`useSubEnv`, `useEnv`, `useLayoutEffect`...). Do not use it in new code without a reason.

## Client action

```js
export class MyAction extends Component {
    static template = "my_module.MyAction";
    props = useProps({ ...standardActionServiceProps });   // @web/webclient/actions/action_plugin
    setup() { this.notification = useService("notification"); }
}
registry.category("actions").add("my_module.my_action", MyAction);
```

The `ir.actions.client` record's `tag` equals the registry key.

## Communication and services

Parent to child: props. Child to parent: callback props (`onChange.bind="this.onChange"`). Shared state: services. Services used here: `action`, `notification`, `ui`; others such as `orm` and `dialog` are in the services page. Load data with `rpc` from `@web/core/network/rpc` or the `orm` service.

## Field widgets

Register `{ component, supportedTypes }` in `registry.category("fields")`, spreading `standardFieldProps`; model it on `web/static/src/views/fields/boolean/boolean_field.js`. Use with `widget="key"`.

## Verification

Python tests cannot prove a component works. Open it with `?debug=assets`, check the console, or write a tour (`HttpCase.start_tour`). The bundled [example](../examples/owl-components.md) was NOT run in a browser.

Migration: `odoo-bin upgrade_code --script owl3-migration --dry-run`; review every change.

Sources: [Owl components](https://www.odoo.com/documentation/20.0/developer/reference/frontend/owl_components.html) (stale for Owl 3), [boolean_field.js](https://github.com/odoo/odoo/blob/20.0/addons/web/static/src/views/fields/boolean/boolean_field.js), [report_action.js](https://github.com/odoo/odoo/blob/20.0/addons/web/static/src/webclient/actions/reports/report_action.js), [owl.d.ts](https://github.com/odoo/odoo/blob/20.0/addons/web/static/lib/owl/owl.d.ts). Related: [assets](14-javascript-and-assets.md).
