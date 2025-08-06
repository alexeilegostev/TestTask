# -*- coding: utf-8 -*-
{
    'name': "Getting ETP data",

    'summary': "Module gets lot's data from ETP",

    'description': """
The module receives the date from the ETP (Electronic Trading Platform) and allows you to work with this data.
    """,

    'author': "Aleksei Legostev",

    'category': 'Uncategorized',
    'version': '0.1',

    'depends': [
        'base',
    ],

    'data': [
        'security/ir.model.access.csv',
        'views/etp_notice_views.xml',
        'wizards/request_etp_notice_wizard_views.xml',
    ],
    'demo': [
        'demo/demo.xml',
    ],
}

