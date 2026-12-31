from odoo import Command, api, fields, models


class StudentStudentEnroll(models.TransientModel):
    _name = 'student.student.enroll'
    _description = 'Enroll Students in a Course'

    student_ids = fields.Many2many('student.student', required=True)
    course_id = fields.Many2one('student.course', required=True)

    @api.model
    def default_get(self, fields):
        values = super().default_get(fields)
        if self.env.context.get('active_model') == 'student.student':
            values['student_ids'] = [Command.set(self.env.context.get('active_ids', []))]
        return values

    def action_enroll(self):
        self.ensure_one()
        to_enroll = self.student_ids.filtered(
            lambda s: self.course_id not in s.enrollment_ids.course_id)
        self.env['student.enrollment'].create([
            {'student_id': student.id, 'course_id': self.course_id.id}
            for student in to_enroll
        ])
        to_enroll.filtered(lambda s: s.state == 'draft').state = 'enrolled'
        return {'type': 'ir.actions.act_window_close'}
