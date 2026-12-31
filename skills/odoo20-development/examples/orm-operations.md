# ORM operations

Run in `odoo-bin shell -d db` with the module installed. This script was executed on 20.0 (without its comments).

## Files


## Key code

```python
from odoo import Command
from odoo.fields import Domain
Student = env['student.student']
course = env['student.course'].create({'name': 'Physics', 'code': 'P1'})
students = Student.create([{'name': 'A'}, {'name': 'B'}])          # batch create
students[0].write({'enrollment_ids': [Command.create({'course_id': course.id, 'score': 70})]})
found = Student.search(Domain('name', 'in', ['A', 'B']), order='name', limit=10)
found.mapped('name')                       # ['A', 'B']
found.filtered('enrollment_ids')           # only A
found.sorted('name', reverse=True)
for state, count in Student.read_group([('id', 'in', found.ids)], ['state'], ['__count']):
    print(state, count)                    # draft 2
found.has_access('read')
env.cr.rollback()
```

## Decisions

`create` takes a list; `read_group` returns tuples; the shell runs as superuser, so use `with_user` to check access.

**Dependencies:** the module

**Verify:** Compare printed values with the comments.

Related: [ORM](../references/06-orm-api.md)

Sources: [ORM](https://www.odoo.com/documentation/20.0/developer/reference/backend/orm.html)
