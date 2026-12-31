from odoo import fields, models


class StudentCourse(models.Model):
    _name = 'student.course'
    _description = 'Course'
    _order = 'name'

    name = fields.Char(required=True, translate=True)
    code = fields.Char(required=True, copy=False)
    teacher_id = fields.Many2one('res.users', string='Teacher', index=True)
    company_id = fields.Many2one(
        'res.company', required=True, default=lambda self: self.env.company)
    enrollment_ids = fields.One2many('student.enrollment', 'course_id', string='Enrollments')

    _code_company_uniq = models.Constraint(
        'UNIQUE(code, company_id)',
        'The course code must be unique per company.',
    )
