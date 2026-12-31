# Models and fields

Custom model, relations, computed fields, constraints, onchange.

## Files

- [models/student_student.py](student_management/models/student_student.py)
- [models/student_course.py](student_management/models/student_course.py)
- [models/student_enrollment.py](student_management/models/student_enrollment.py)
- [models/res_partner.py](student_management/models/res_partner.py)

## Key code

```python
student_id = fields.Many2one('student.student', required=True, ondelete='cascade', index=True)
enrollment_ids = fields.One2many('student.enrollment', 'student_id')   # inverse of the line above
```

## Decisions

An explicit enrollment model (not Many2many) because each link carries a score. `company_id` on enrollments is stored and related so restrictions can filter on it. `email` is a stored editable compute, so it also applies outside the form.

**Dependencies:** `mail` for tracking

**Verify:** `test_compute_and_sequence`, `test_sql_constraint`, `test_onchange_form`

Related: [models](../references/05-models-and-fields.md)

Sources: [ORM](https://www.odoo.com/documentation/20.0/developer/reference/backend/orm.html)
