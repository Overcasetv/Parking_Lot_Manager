"""
Setup script for creating macOS application bundle
Usage: python3 setup.py py2app
"""

from setuptools import setup

APP = ['gui_app.py']
DATA_FILES = [
    ('', ['requirements.txt']),
]

OPTIONS = {
    'argv_emulation': True,
    'iconfile': 'app_icon.icns',
    'plist': {
        'CFBundleName': 'Parking Lot Manager',
        'CFBundleDisplayName': 'Parking Lot Manager',
        'CFBundleGetInfoString': "Professional Parking Management System",
        'CFBundleIdentifier': "com.parkingmanager.app",
        'CFBundleVersion': "1.0.0",
        'CFBundleShortVersionString': "1.0.0",
        'NSHumanReadableCopyright': "Copyright © 2025, All Rights Reserved",
        'NSHighResolutionCapable': True,
    },
    'packages': [
        'tkinter',
        'datetime',
        'pathlib',
        'json',
        'uuid',
        'dataclasses',
        'enum',
        'typing',
        'shutil',
        'logging',
        'csv',
    ],
    'includes': [
        'database',
        'models',
        'client_service',
        'garage_service',
        'subscription_service',
        'validators',
        'audit_logger',
        'data_exporter',
    ],
    'resources': [],
    'frameworks': [],
}

setup(
    name='Parking Lot Manager',
    app=APP,
    data_files=DATA_FILES,
    options={'py2app': OPTIONS},
    setup_requires=['py2app'],
    author='Parking Manager Team',
    description='Professional Parking Lot Management System',
    version='1.0.0',
)
