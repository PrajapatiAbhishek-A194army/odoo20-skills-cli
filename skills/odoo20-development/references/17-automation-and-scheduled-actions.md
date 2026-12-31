# Automation

## Scheduled actions (`ir.cron`)

[Tested record](../examples/student_management/data/ir_cron_data.xml) and `_cron_graduate` in [the model](../examples/student_management/models/student_student.py). Fields: `model_id`, `state=code`, `code`, `interval_number`, `interval_type` (`minutes, hours, days, weeks, months`), `nextcall`, `priority`, `user_id`, `active`.

```python
@api.model
def _cron_process(self, batch_size=100):
    domain = [('state', '=', 'pending')]
    records = self.search(domain, limit=batch_size)
    remaining = self.search_count(domain) - len(records)
    records._process()
    self.env['ir.cron']._commit_progress(len(records), remaining=remaining)
```

- Work in batches and be idempotent. `_commit_progress` commits and returns remaining seconds; `_notify_progress` is deprecated.
- A job reporting remaining work is rescheduled soon.
- `ir.cron.trigger` / `cron._trigger()` schedules an extra run.
- Testing: wrap `method_direct_trigger()` in `self.registry_test_mode()`.

## Server actions

`state`: `code`, `object_create`, `object_write`, `multi` (read the actions page for the full current list). Code context: `env, model, record, records, UserError, log, datetime, dateutil, time, timezone`; set `action` to return a client action.

SECURITY: code actions run arbitrary Python; restrict who edits them.

## Automation rules

Record-triggered automation comes from the `base_automation` module. NOT VERIFIED IN OFFICIAL ODOO 20 DOCUMENTATION: its developer API was not researched; inspect the module source before defining rules in data.

Sources: [actions](https://www.odoo.com/documentation/20.0/developer/reference/backend/actions.html), [ir_cron.py](https://github.com/odoo/odoo/blob/20.0/odoo/addons/base/models/ir_cron.py).
