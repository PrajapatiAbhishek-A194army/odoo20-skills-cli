{
    'name': 'Student Management',
    'version': '20.0.1.0.0',
    'category': 'Services',
    'summary': 'Teaching example: students, courses, enrollments',
    'author': 'Example',
    'license': 'LGPL-3',
    'depends': ['base', 'web', 'mail'],
    'data': [
        'security/student_groups.xml',
        'security/ir.access.csv',
        'data/ir_sequence_data.xml',
        'data/ir_cron_data.xml',
        'report/student_report.xml',
        'wizard/student_enroll_views.xml',
        'views/student_views.xml',
        'views/student_course_views.xml',
        'views/res_partner_views.xml',
        'views/student_templates.xml',
        'views/student_menus.xml',
    ],
    'assets': {
        'web.assets_backend': [
            'student_management/static/src/**/*',
        ],
    },
    'application': True,
}
