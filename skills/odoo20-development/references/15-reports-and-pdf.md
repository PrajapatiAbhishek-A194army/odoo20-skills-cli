# Reports

Parts: an `ir.actions.report` record, a wrapper template looping on `docs`, and a document template.

Tested: [student_report.xml](../examples/student_management/report/student_report.xml).

- `report_type`: `qweb-pdf`, `qweb-html`, `qweb-text`. `report_name` is the template XML ID.
- `web.html_container` wraps the whole report; `web.external_layout` adds company header and footer; `web.internal_layout` is the plain variant. Content goes in `<div class="page">`.
- `binding_model_id` shows it in the Print menu. `print_report_name` sets the filename. `group_ids` restricts it.
- Paper size and margins: `report.paperformat`, linked through `paperformat_id`.
- Custom data: an `AbstractModel` named `report.<module>.<template>` implementing `_get_report_values(docids, data=None)`.
- PDF needs wkhtmltopdf installed. The engine layer was modularized in 19.4; check the reports page before relying on engine specifics.

SECURITY: avoid `sudo()` in report values; the user could print records they cannot read.

Testing: `env['ir.actions.report']._render_qweb_html(report_name, ids)` checks templates without wkhtmltopdf. It does not test PDF layout.

Sources: [reports](https://www.odoo.com/documentation/20.0/developer/reference/backend/reports.html), [PDF tutorial](https://www.odoo.com/documentation/20.0/developer/tutorials/pdf_reports.html). Related: [QWeb](12-qweb-and-templates.md).
