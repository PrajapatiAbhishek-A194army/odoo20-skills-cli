from odoo import api, fields, models
from odoo.exceptions import UserError


class StudentStudent(models.Model):
    _name = 'student.student'
    _description = 'Student'
    _inherit = ['mail.thread', 'mail.activity.mixin']
    _order = 'name, id'

    name = fields.Char(required=True, tracking=True)
    reference = fields.Char(default='New', readonly=True, copy=False, index=True)
    partner_id = fields.Many2one('res.partner', string='Contact', ondelete='restrict')
    email = fields.Char(compute='_compute_email', store=True, readonly=False)
    birthdate = fields.Date()
    state = fields.Selection(
        [('draft', 'Draft'), ('enrolled', 'Enrolled'), ('graduated', 'Graduated')],
        default='draft', required=True, tracking=True, copy=False)
    company_id = fields.Many2one(
        'res.company', required=True, default=lambda self: self.env.company)
    active = fields.Boolean(default=True)
    enrollment_ids = fields.One2many('student.enrollment', 'student_id', string='Enrollments')
    course_count = fields.Integer(compute='_compute_scores', store=True)
    average_score = fields.Float(compute='_compute_scores', store=True, aggregator='avg')

    @api.depends('partner_id')
    def _compute_email(self):
        for student in self:
            student.email = student.partner_id.email or student.email

    @api.depends('enrollment_ids.score')
    def _compute_scores(self):
        for student in self:
            scores = student.enrollment_ids.mapped('score')
            student.course_count = len(scores)
            student.average_score = sum(scores) / len(scores) if scores else 0.0

    @api.constrains('birthdate')
    def _check_birthdate(self):
        today = fields.Date.context_today(self)
        for student in self:
            if student.birthdate and student.birthdate > today:
                raise UserError(self.env._('The birth date cannot be in the future.'))

    @api.onchange('partner_id')
    def _onchange_partner_id(self):
        if self.partner_id and not self.name:
            self.name = self.partner_id.name

    @api.model_create_multi
    def create(self, vals_list):
        for vals in vals_list:
            if vals.get('reference', 'New') == 'New':
                vals['reference'] = self.env['ir.sequence'].next_by_code('student.student') or 'New'
        return super().create(vals_list)

    @api.ondelete(at_uninstall=False)
    def _unlink_except_graduated(self):
        if any(student.state == 'graduated' for student in self):
            raise UserError(self.env._('Graduated students cannot be deleted.'))

    def action_graduate(self):
        # Public methods are callable over RPC: check state and access here.
        self.check_access('write')
        if any(student.state != 'enrolled' for student in self):
            raise UserError(self.env._('Only enrolled students can graduate.'))
        self.state = 'graduated'
        return True

    @api.model
    def _cron_graduate(self, batch_size=100):
        domain = [('state', '=', 'enrolled'), ('average_score', '>=', 50)]
        students = self.search(domain, limit=batch_size)
        remaining = self.search_count(domain) - len(students)
        students.state = 'graduated'
        self.env['ir.cron']._commit_progress(len(students), remaining=remaining)
