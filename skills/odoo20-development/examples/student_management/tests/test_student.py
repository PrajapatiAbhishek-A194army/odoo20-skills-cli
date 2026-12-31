from psycopg2 import IntegrityError

from odoo import Command
from odoo.exceptions import AccessError, UserError
from odoo.tests import Form, HttpCase, TransactionCase, new_test_user, tagged
from odoo.tools import mute_logger


class StudentCommon(TransactionCase):

    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        cls.teacher = new_test_user(
            cls.env, login='teacher', groups='student_management.group_student_user')
        cls.manager = new_test_user(
            cls.env, login='manager', groups='student_management.group_student_manager')
        cls.course = cls.env['student.course'].create(
            {'name': 'Math', 'code': 'M1', 'teacher_id': cls.teacher.id})
        cls.own, cls.other = cls.env['student.student'].create([
            {'name': 'Asha', 'enrollment_ids': [
                Command.create({'course_id': cls.course.id, 'score': 80})]},
            {'name': 'Ravi'},
        ])


@tagged('post_install', '-at_install')
class TestStudent(StudentCommon):

    def test_compute_and_sequence(self):
        self.assertEqual(self.own.average_score, 80)
        self.assertTrue(self.own.reference.startswith('STU'))

    def test_sql_constraint(self):
        with self.assertRaises(IntegrityError), mute_logger('odoo.sql_db'):
            with self.env.cr.savepoint():
                self.own.enrollment_ids.score = 150
                self.env.flush_all()

    def test_teacher_access(self):
        students = self.env['student.student'].with_user(self.teacher).search([])
        self.assertEqual(students, self.own.with_user(self.teacher))
        with self.assertRaises(AccessError):
            self.own.with_user(self.teacher).write({'name': 'X'})
        with self.assertRaises(AccessError):
            self.other.with_user(self.teacher).read(['name'])

    def test_wizard_and_graduate(self):
        with self.assertRaises(UserError):
            self.other.action_graduate()
        wizard = self.env['student.student.enroll'].with_user(self.manager).with_context(
            active_model='student.student', active_ids=self.other.ids,
        ).create({'course_id': self.course.id})
        wizard.action_enroll()
        self.assertEqual(self.other.state, 'enrolled')
        self.other.with_user(self.manager).action_graduate()
        with self.assertRaises(UserError):
            self.other.unlink()

    def test_onchange_form(self):
        partner = self.env['res.partner'].create({'name': 'Meera', 'email': 'm@example.com'})
        with Form(self.env['student.student']) as form:
            form.partner_id = partner
            self.assertEqual(form.name, 'Meera')
        self.assertEqual(form.record.email, 'm@example.com')

    def test_cron(self):
        self.own.state = 'enrolled'
        with self.registry_test_mode():
            self.env.ref('student_management.ir_cron_student_graduate').method_direct_trigger()
        self.own.invalidate_recordset()
        self.assertEqual(self.own.state, 'graduated')

    def test_report_html(self):
        html, _type = self.env['ir.actions.report']._render_qweb_html(
            'student_management.report_student', self.own.ids)
        self.assertIn(b'Asha', html)


@tagged('post_install', '-at_install')
class TestStudentHttp(HttpCase):

    def test_routes(self):
        new_test_user(self.env, login='http_teacher', password='http_teacher_pw',
                      groups='student_management.group_student_user')
        self.authenticate('http_teacher', 'http_teacher_pw')
        response = self.url_open('/student_management/my_courses')
        self.assertEqual(response.status_code, 200)
        self.assertIn('My courses', response.text)
        self.assertEqual(self.make_jsonrpc_request('/student_management/count', {}), 0)
