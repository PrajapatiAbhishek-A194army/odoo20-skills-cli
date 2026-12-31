# Performance

PERFORMANCE rules:

1. No `search`/`search_count` inside a loop: run one `_read_group` for the batch.
2. Collect values and call `create` once; `write` on recordsets, not per record.
3. Keep prefetching: do not `browse` one id at a time in a loop.
4. Store computed fields that are searched or grouped often; keep `@api.depends` narrow.
5. Index fields used in domains (`index=True`, `models.Index`). Indexes cost writes.
6. Use `search_fetch` when you know the fields.
7. Raw SQL last, with `SQL()`, flush before reading.

```python
counts = dict(self.env['student.enrollment']._read_group(
    [('course_id', 'in', self.ids)], ['course_id'], ['__count']))
for course in self:
    course.student_count = counts.get(course, 0)
```

Measure first: `from odoo.tools.profiler import Profiler` or the UI profiler; guard with `assertQueryCount`. `odoo-bin populate` creates volume data (new blueprints in 20.0). Field `compute_sql` (19.1) allows grouping and sorting on computed fields.

Sources: [performance](https://www.odoo.com/documentation/20.0/developer/reference/backend/performance.html), [populate](https://www.odoo.com/documentation/20.0/developer/reference/backend/populate.html), [changelog](https://www.odoo.com/documentation/20.0/developer/reference/backend/orm/changelog.html).
