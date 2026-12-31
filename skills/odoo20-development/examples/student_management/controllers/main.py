from odoo.http import Controller, request, route


class StudentController(Controller):

    @route('/student_management/my_courses', type='http', auth='user', methods=['GET'], readonly=True)
    def my_courses(self):
        # No sudo(): access rules of the logged-in user apply.
        courses = request.env['student.course'].search([('teacher_id', '=', request.env.uid)])
        return request.render('student_management.my_courses', {'courses': courses})

    @route('/student_management/count', type='jsonrpc', auth='user', methods=['POST'], readonly=True)
    def student_count(self, state=None):
        domain = [('state', '=', state)] if state else []
        return request.env['student.student'].search_count(domain)
