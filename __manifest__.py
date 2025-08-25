{
    'name': 'Archive Option',
    'summary': 'Adds an archive option to the list view',
    'description': """
        This module adds an archive option to the list view of records.
        It allows users to archive records directly from the list view without needing to open each record individually.
    """,
    'depends': ['base', 'sale'],
    'template': [
        'views/custom_archive.xml',
    ],
    'data': [
            'views/search_view.xml',
        ],
    'installable': True,
    'application': False,
}