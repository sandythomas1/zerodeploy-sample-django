"""WSGI entry point for the ZeroDeploy Django example.

ZeroDeploy detects the project package by finding the directory containing this
``wsgi.py`` and runs ``gunicorn helloproject.wsgi:application`` bound to ``$PORT``.
"""

import os

from django.core.wsgi import get_wsgi_application

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "helloproject.settings")

application = get_wsgi_application()
