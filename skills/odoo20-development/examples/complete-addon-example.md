# Complete addon: student_management

Students, courses and enrollments, combining the concepts above.

## Files

- [__manifest__.py](student_management/__manifest__.py)
- [models/student_student.py](student_management/models/student_student.py)
- [security/ir.access.csv](student_management/security/ir.access.csv)
- [views/student_views.xml](student_management/views/student_views.xml)
- [tests/test_student.py](student_management/tests/test_student.py)

## Key code

```text
student_management/
  controllers/ data/ models/ report/ security/ static/src/ tests/ views/ wizard/
```

## Decisions

Teaching code: copy patterns, rename, and add `demo`, translations and a paper format as needed.

**Dependencies:** `base`, `web`, `mail`

**Verify:** Run the command in [automated tests](automated-tests.md). Installed and tested on Community source, branch 20.0.

Related: [topic index](../metadata/topic-index.md)

Sources: [tutorial](https://www.odoo.com/documentation/20.0/developer/tutorials/server_framework_101.html)
