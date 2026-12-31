# Verification log

Date: 2026-12-28. Version: Odoo 20.0 final (`release.py`), Community source.

## Executed

- `student_management` installed on Python 3.12 / PostgreSQL 16; 10 tests, 0 failed, 0 errors.
- Probed: `tree`, `attrs`, `states`, bad field, bad XPath errors; removed APIs; `ir.model.access` and `ir.rule` absent.
- ORM example script run in `odoo-bin shell`.
- CLI command and option names from `--help`.
- `upgrade_code` ir.access script run on a small sample module.

## Not executed

Owl component in a browser; PDF generation; JSON-2 calls; mail sending; tours and Hoot tests; asset compilation; deployment and Odoo.sh; database upgrade; `models.Index`/`UniqueIndex`; multi-step wizard; multi-company behavior with two companies.

## Partial or not researched

- Partial: views other than list/form/search/kanban, frontend registries and hooks, mail, deployment, reports, release notes.
- Not researched: website themes, automation rules, Enterprise-specific APIs, mobile, spreadsheet, localization, IoT.

## Version findings

`ir.access`; new `read_group`; Owl 3; JSON-2 and RPC deprecation; `get_str`-style config API; `_table_query` removed; `BinaryValue`; `registry_test_mode` (the old `enter_registry_test_mode` is a deprecated alias).

## Documentation gaps

- Owl components page shows Owl 2 code while 20.0 ships Owl 3.
- ORM changelog lists `ir.access` under Online 19.4, not under 20.0; it applies to 20.0.

## Retrieval walkthrough

A manual check by the skill's author that each of 11 tasks routes from SKILL.md to a reference, source link and example (not an independent agent test): model, relations, access, views, onchange, wizard, controller, Owl, test, XML error, addon upgrade. All route. Weak spots: Owl has no runtime proof; upgrade has no worked end-to-end example.

## Structure inspection

The project's `.agents/skills/` was not available. Conventions were taken from the public github.com/prisma/skills repository; local copies may differ.
