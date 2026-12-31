# Access rights and record restrictions

Groups, model permissions, record-level domains, multi-company.

## Files

- [security/student_groups.xml](student_management/security/student_groups.xml)
- [security/ir.access.csv](student_management/security/ir.access.csv)
- [tests/test_student.py](student_management/tests/test_student.py)

## Decisions

Teachers: read their own students and courses list, update scores only on their courses (`ru`). Managers: full access. Rows without a group restrict everyone to their companies. Courses are readable by all teachers: that row has no domain, which is the model-level case; the student row is the record-level case. The wizard has its own row.

Limit: `ru` on enrollments also lets a teacher change `student_id`/`course_id` within the allowed domain; add field-level checks if that matters.

**Dependencies:** `base`

**Verify:** `test_teacher_access` asserts allowed and denied cases.

Related: [security](../references/07-security-and-access-control.md)

Sources: [security](https://www.odoo.com/documentation/20.0/developer/reference/backend/security.html)
