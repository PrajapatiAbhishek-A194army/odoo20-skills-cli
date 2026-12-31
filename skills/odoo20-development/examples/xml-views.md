# XML views, actions, menus, inheritance

List, form, search, kanban, window and client actions, menus, partner form extension; also the wizard form, a QWeb report and a cron record.

## Files

- [views/student_views.xml](student_management/views/student_views.xml)
- [views/student_course_views.xml](student_management/views/student_course_views.xml)
- [views/res_partner_views.xml](student_management/views/res_partner_views.xml)
- [views/student_menus.xml](student_management/views/student_menus.xml)
- [wizard/student_enroll_views.xml](student_management/wizard/student_enroll_views.xml)
- [wizard/student_enroll.py](student_management/wizard/student_enroll.py)
- [report/student_report.xml](student_management/report/student_report.xml)
- [data/ir_cron_data.xml](student_management/data/ir_cron_data.xml)
- [data/ir_sequence_data.xml](student_management/data/ir_sequence_data.xml)

## Decisions

`invisible="state != 'enrolled'"` and `groups=` hide the button; `action_graduate` re-checks on the server. The partner extension adds a page at the end of the notebook. The cron ships inactive.

**Dependencies:** `base`, `mail`, `web`

**Verify:** Install (views are validated), `test_wizard_and_graduate`, `test_cron`, `test_report_html`. Layout itself was not checked visually.

Related: [views](../references/09-views-actions-and-menus.md), [reports](../references/15-reports-and-pdf.md), [wizards](../references/10-wizards-and-transient-models.md)

Sources: [view records](https://www.odoo.com/documentation/20.0/developer/reference/user_interface/view_records.html)
