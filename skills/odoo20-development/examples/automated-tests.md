# Automated tests

Transaction, HTTP, access, form, cron and report tests.

## Files

- [tests/__init__.py](student_management/tests/__init__.py)
- [tests/test_student.py](student_management/tests/test_student.py)

## Key code

```bash
odoo-bin -d test_db --addons-path=addons,/path/examples -i student_management \
  --test-tags /student_management --stop-after-init
```

## Decisions

Shared fixtures in a base class; `post_install` so all dependencies are loaded; `mute_logger` for the expected SQL error.

**Dependencies:** PostgreSQL 16+

**Verify:** Last result: `0 failed, 0 error(s) of 10 tests` (2026-12-28).

Related: [testing](../references/18-testing-and-debugging.md)

Sources: [testing](https://www.odoo.com/documentation/20.0/developer/reference/backend/testing.html)
