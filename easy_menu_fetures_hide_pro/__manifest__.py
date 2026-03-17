{
    'name': 'Hide Menu & Feature Toggle',
    'version': '19.0.1.0.0',
    'category': 'Extra Tools',
    'summary': 'Hide Sales, Purchase, Inventory, and Accounting menus/features per user with easy checkboxes.',
    'author': 'NexvantaTech',
    'website': 'https://nexvantatech.com',
    'license': 'LGPL-3',
    'depends': ['base', 'sale', 'purchase', 'stock', 'account'],
    'data': [
        'security/ir.model.access.csv',
        'views/menu_config_views.xml',
    ],
    'installable': True,
    'application': True,
}