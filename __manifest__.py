# -*- coding: utf-8 -*-
{
    'name': "Autoescuela",

    'summary': "Gestion de autoescuelas, profesores, alumnos y examenes",

    'description': """
Aplicacion para gestionar autoescuelas, profesores, alumnos y examenes.
    """,

    'author': "Daniel Puerta",
    'website': "https://www.yourcompany.com",
    'application': True,

    # Categories can be used to filter modules in modules listing
    # Check https://github.com/odoo/odoo/blob/15.0/odoo/addons/base/data/ir_module_category_data.xml
    # for the full list
    'category': 'Administracion',
    'version': '0.1',

    # any module necessary for this one to work correctly
    'depends': ['base'],

    # always loaded
    'data': [
        # 'security/ir.model.access.csv',
        #'views/views.xml',
        #'views/templates.xml',
    ],
    # only loaded in demonstration mode
    'demo': [
        'demo/demo.xml',
    ],
}

