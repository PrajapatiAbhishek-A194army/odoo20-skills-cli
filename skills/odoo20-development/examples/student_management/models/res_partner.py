from odoo import fields, models


class ResPartner(models.Model):
    _inherit = 'res.partner'

    student_ids = fields.One2many('student.student', 'partner_id', string='Students')
