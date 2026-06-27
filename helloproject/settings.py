"""Minimal Django settings for the ZeroDeploy example.

The generated Dockerfile sets ``ALLOWED_HOSTS=*`` in the environment so Cloud
Run's generated hostname is accepted; this settings module reads that env var.
Tighten ``ALLOWED_HOSTS`` and supply a real ``SECRET_KEY`` for production.
"""

import os
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent

# Demo-only secret. In production, inject via the environment / a secret manager.
SECRET_KEY = os.environ.get("SECRET_KEY", "zerodeploy-example-insecure-key")

DEBUG = os.environ.get("DEBUG", "false").lower() == "true"

# ZeroDeploy's generated Dockerfile sets ALLOWED_HOSTS=* so Cloud Run's host is
# accepted out of the box. Split on commas to support a tightened list later.
ALLOWED_HOSTS = os.environ.get("ALLOWED_HOSTS", "*").split(",")

ROOT_URLCONF = "helloproject.urls"

WSGI_APPLICATION = "helloproject.wsgi.application"

INSTALLED_APPS = [
    "django.contrib.contenttypes",
    "django.contrib.staticfiles",
]

MIDDLEWARE = [
    "django.middleware.common.CommonMiddleware",
]

TEMPLATES = [
    {
        "BACKEND": "django.template.backends.django.DjangoTemplates",
        "APP_DIRS": True,
        "DIRS": [],
        "OPTIONS": {},
    },
]

# No database is configured: this stateless example needs none. Deployed apps
# are treated as stateless by ZeroDeploy.

STATIC_URL = "static/"

DEFAULT_AUTO_FIELD = "django.db.models.BigAutoField"
