from odoo import api, fields, models
from odoo.exceptions import ValidationError


class StudentEnrollment(models.Model):
    _name = 'student.enrollment'
    _description = 'Course Enrollment'

    student_id = fields.Many2one('student.student', required=True, ondelete='cascade', index=True)
    course_id = fields.Many2one('student.course', required=True, ondelete='restrict', index=True)
    company_id = fields.Many2one(related='course_id.company_id', store=True, index=True)
    score = fields.Float()

    _student_course_uniq = models.Constraint(
        'UNIQUE(student_id, course_id)',
        'A student can only be enrolled once in a course.',
    )
    _score_range = models.Constraint(
        'CHECK(score >= 0 AND score <= 100)',
        'The score must be between 0 and 100.',
    )

    @api.constrains('student_id', 'course_id')
    def _check_company(self):
        for enrollment in self:
            if enrollment.student_id.company_id != enrollment.course_id.company_id:
                raise ValidationError(
                    self.env._('The student and the course must belong to the same company.'))
