# Testing and debugging

```python
from odoo.tests import Form, HttpCase, TransactionCase, new_test_user, tagged

@tagged('post_install', '-at_install')
class TestX(TransactionCase):
    @classmethod
    def setUpClass(cls):
        super().setUpClass()
```

Put files in `tests/test_*.py` and import them in `tests/__init__.py`, or they silently do not run. Defaults are `standard` and `at_install`. Each test method is rolled back.

Tools: `Form` (server-side form with onchanges), `new_test_user`, `with_user`, `assertQueryCount`, `freeze_time`, `users`, `warmup`; `HttpCase.url_open`, `authenticate`, `start_tour`, `browser_js`.

```bash
odoo-bin -d t -i my_module --test-tags /my_module --stop-after-init
odoo-bin -d t -u my_module --test-tags /my_module:TestX.test_y
```

`--test-tags` takes `[-][tag][/module][:Class][.method]`, comma-separated. Always confirm the summary line: `0 failed, 0 error(s) of N tests` with N above zero.

JavaScript unit tests use Hoot: [unit testing](https://www.odoo.com/documentation/20.0/developer/reference/frontend/unit_testing.html). Not exercised here.

## Debugging

`breakpoint()` in a single-process server; `--log-level=debug`, `--log-sql`, `--log-web`, `--log-handler=MODULE:LEVEL`; `--dev=access` for access traceback; `odoo-bin shell -d db` for probing (changes are not committed unless you call `env.cr.commit()`).

Sources: [testing](https://www.odoo.com/documentation/20.0/developer/reference/backend/testing.html), [common.py](https://github.com/odoo/odoo/blob/20.0/odoo/tests/common.py). Example: [tests](../examples/automated-tests.md).
