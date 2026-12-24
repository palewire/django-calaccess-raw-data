"""Django settings for the test suite.

The tests load real CAL-ACCESS sample files with PostgreSQL's COPY command, so they
need a running PostgreSQL server. The defaults match the service container in the
GitHub Actions workflow. Set the CALACCESS_TEST_DB_* variables to point somewhere else.
"""

import os
from pathlib import Path

# The example project holds the sample data (test-data/) the tests read.
BASE_DIR = str(Path(__file__).resolve().parent.parent / "example")
SECRET_KEY = "calaccess-raw-tests"  # throwaway key for tests only
DEBUG = False
DATABASES = {
    "default": {
        "ENGINE": "django.db.backends.postgresql",
        "NAME": os.environ.get("CALACCESS_TEST_DB_NAME", "calaccess_raw"),
        "USER": os.environ.get("CALACCESS_TEST_DB_USER", "postgres"),
        "PASSWORD": os.environ.get("CALACCESS_TEST_DB_PASSWORD", "postgres"),
        "HOST": os.environ.get("CALACCESS_TEST_DB_HOST", "localhost"),
        "PORT": os.environ.get("CALACCESS_TEST_DB_PORT", "5432"),
    }
}
INSTALLED_APPS = [
    "django.contrib.admin",
    "django.contrib.auth",
    "django.contrib.contenttypes",
    "django.contrib.sessions",
    "django.contrib.messages",
    "calaccess_raw",
]
MIDDLEWARE = [
    "django.contrib.sessions.middleware.SessionMiddleware",
    "django.contrib.auth.middleware.AuthenticationMiddleware",
    "django.contrib.messages.middleware.MessageMiddleware",
]
TEMPLATES = [
    {
        "BACKEND": "django.template.backends.django.DjangoTemplates",
        "APP_DIRS": True,
        "OPTIONS": {
            "context_processors": [
                "django.template.context_processors.request",
                "django.contrib.auth.context_processors.auth",
                "django.contrib.messages.context_processors.messages",
            ],
        },
    }
]
CALACCESS_STORE_ARCHIVE = False
USE_TZ = True
LOGGING = {
    "version": 1,
    "disable_existing_loggers": False,
    "handlers": {"null": {"class": "logging.NullHandler"}},
    "loggers": {"calaccess_raw": {"handlers": ["null"], "level": "DEBUG"}},
}
