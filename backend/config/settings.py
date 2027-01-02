"""
Django settings for config project.
"""

import os
from pathlib import Path

import dj_database_url
from dotenv import load_dotenv

BASE_DIR = Path(__file__).resolve().parent.parent
load_dotenv(BASE_DIR / ".env")

SECRET_KEY = os.environ.get("DJANGO_SECRET_KEY")
DEBUG = os.environ.get("DJANGO_DEBUG", "True").lower() in {
    "1",
    "true",
    "yes",
}

if not SECRET_KEY:
    if DEBUG:
        SECRET_KEY = "django-insecure-development-only"
    else:
        raise RuntimeError("DJANGO_SECRET_KEY is required when DEBUG is false.")

ALLOWED_HOSTS = [
    host.strip()
    for host in os.environ.get(
        "DJANGO_ALLOWED_HOSTS",
        "localhost,127.0.0.1,.onrender.com",
    ).split(",")
    if host.strip()
]

INSTALLED_APPS = [
    "django.contrib.admin",
    "django.contrib.auth",
    "django.contrib.contenttypes",
    "django.contrib.sessions",
    "django.contrib.messages",
    "django.contrib.staticfiles",
    "corsheaders",
    "rest_framework",
    "storages",
    "content",
]

MIDDLEWARE = [
    "django.middleware.security.SecurityMiddleware",
    "whitenoise.middleware.WhiteNoiseMiddleware",
    "corsheaders.middleware.CorsMiddleware",
    "django.contrib.sessions.middleware.SessionMiddleware",
    "django.middleware.common.CommonMiddleware",
    "django.middleware.csrf.CsrfViewMiddleware",
    "django.contrib.auth.middleware.AuthenticationMiddleware",
    "django.contrib.messages.middleware.MessageMiddleware",
    "django.middleware.clickjacking.XFrameOptionsMiddleware",
]

ROOT_URLCONF = "config.urls"

TEMPLATES = [
    {
        "BACKEND": "django.template.backends.django.DjangoTemplates",
        "DIRS": [],
        "APP_DIRS": True,
        "OPTIONS": {
            "context_processors": [
                "django.template.context_processors.request",
                "django.contrib.auth.context_processors.auth",
                "django.contrib.messages.context_processors.messages",
            ],
        },
    },
]

WSGI_APPLICATION = "config.wsgi.application"

# ============================================================
# DATABASE
# ============================================================

DATABASE_URL = os.environ.get("DATABASE_URL")
USE_POSTGRES = os.environ.get("USE_POSTGRES", "false").lower() in {
    "1",
    "true",
    "yes",
}

if DATABASE_URL:
    if USE_POSTGRES and not DATABASE_URL.startswith(
        ("postgres://", "postgresql://")
    ):
        raise RuntimeError(
            "USE_POSTGRES requires a PostgreSQL DATABASE_URL."
        )

    DATABASES = {
        "default": dj_database_url.parse(
            DATABASE_URL,
            conn_max_age=600,
            conn_health_checks=True,
            ssl_require=not DEBUG,
        )
    }

elif USE_POSTGRES:
    raise RuntimeError("DATABASE_URL is required when USE_POSTGRES is enabled.")

elif DEBUG:

    # SQLite for local development
    DATABASES = {
        "default": {
            "ENGINE": "django.db.backends.sqlite3",
            "NAME": BASE_DIR / "db.sqlite3",
        }
    }

else:

    raise RuntimeError(
        "DATABASE_URL is required in production."
    )


# ============================================================
# PASSWORD VALIDATION
# ============================================================

AUTH_PASSWORD_VALIDATORS = [
    {
        "NAME":
        "django.contrib.auth.password_validation.UserAttributeSimilarityValidator",
    },
    {
        "NAME":
        "django.contrib.auth.password_validation.MinimumLengthValidator",
    },
    {
        "NAME":
        "django.contrib.auth.password_validation.CommonPasswordValidator",
    },
    {
        "NAME":
        "django.contrib.auth.password_validation.NumericPasswordValidator",
    },
]


# ============================================================
# INTERNATIONALIZATION
# ============================================================

LANGUAGE_CODE = "en-us"

TIME_ZONE = "UTC"

USE_I18N = True

USE_TZ = True


# ============================================================
# STATIC FILES
# ============================================================

STATIC_URL = "/static/"

STATIC_ROOT = BASE_DIR / "staticfiles"


# ============================================================
# MEDIA FILES
# ============================================================

MEDIA_URL = "/media/"

MEDIA_ROOT = BASE_DIR / "media"


# ============================================================
# CORS CONFIGURATION
# ============================================================

def configured_origins(env_name, default):
    origins = os.environ.get(env_name, default).split(",")
    origins.extend(
        [
            "https://soa-eng-cafe-one.vercel.app",
            "https://soa-english-cafe.vercel.app",
        ]
    )
    return list(
        dict.fromkeys(
            origin.strip().rstrip("/")
            for origin in origins
            if origin.strip()
        )
    )


CORS_ALLOWED_ORIGINS = configured_origins(
    "CORS_ALLOWED_ORIGINS",
    "http://localhost:5173,http://127.0.0.1:5173",
)

CORS_ALLOW_CREDENTIALS = False


# ============================================================
# CSRF CONFIGURATION
# ============================================================

CSRF_TRUSTED_ORIGINS = configured_origins(
    "CSRF_TRUSTED_ORIGINS",
    "http://localhost:5173,http://127.0.0.1:5173",
)


# ============================================================
# DJANGO REST FRAMEWORK
# ============================================================

REST_FRAMEWORK = {
    "DEFAULT_AUTHENTICATION_CLASSES": [],

    "DEFAULT_PERMISSION_CLASSES": [
        "rest_framework.permissions.AllowAny",
    ],

    "DEFAULT_RENDERER_CLASSES": [
        "rest_framework.renderers.JSONRenderer",
    ],

    "DEFAULT_THROTTLE_CLASSES": [
        "rest_framework.throttling.AnonRateThrottle",
    ],

    "DEFAULT_THROTTLE_RATES": {
        "anon": "60/minute",
    },
}


# ============================================================
# DEFAULT PRIMARY KEY
# ============================================================

DEFAULT_AUTO_FIELD = "django.db.models.BigAutoField"


# ============================================================
# SECURITY HEADERS
# ============================================================

SECURE_CONTENT_TYPE_NOSNIFF = True

SECURE_REFERRER_POLICY = "same-origin"

SECURE_CROSS_ORIGIN_OPENER_POLICY = "same-origin"

X_FRAME_OPTIONS = "DENY"


if not DEBUG:

    SECURE_SSL_REDIRECT = True

    SECURE_HSTS_SECONDS = 31536000

    SECURE_HSTS_INCLUDE_SUBDOMAINS = True

    SECURE_HSTS_PRELOAD = True

    SESSION_COOKIE_SECURE = True

    CSRF_COOKIE_SECURE = True

    SECURE_PROXY_SSL_HEADER = (
        "HTTP_X_FORWARDED_PROTO",
        "https"
    )


# ============================================================
# EMAIL
# ============================================================

# Email functionality is currently disabled.

EMAIL_BACKEND = (
    "django.core.mail.backends.dummy.EmailBackend"
)


# ============================================================
# STORAGE
# ============================================================

STORAGES = {
    "default": {
        "BACKEND": "django.core.files.storage.FileSystemStorage",
    },

    "staticfiles": {
        "BACKEND":
        "whitenoise.storage.CompressedManifestStaticFilesStorage",
    },
}


# ============================================================
# OPTIONAL SUPABASE STORAGE
# ============================================================

USE_SUPABASE_STORAGE = (
    os.environ.get(
        "USE_SUPABASE_STORAGE",
        "false"
    ).lower() in {"true", "1", "yes"}
)

if USE_SUPABASE_STORAGE:
    required_storage_settings = (
        "SUPABASE_S3_ACCESS_KEY",
        "SUPABASE_S3_SECRET_KEY",
        "SUPABASE_S3_ENDPOINT",
        "SUPABASE_S3_REGION",
    )
    missing_storage_settings = [
        key for key in required_storage_settings if not os.environ.get(key)
    ]
    if missing_storage_settings:
        raise RuntimeError(
            "USE_SUPABASE_STORAGE requires: "
            + ", ".join(missing_storage_settings)
        )

    STORAGES["default"] = {
        "BACKEND": "storages.backends.s3.S3Storage",

        "OPTIONS": {
            "access_key":
                os.environ.get("SUPABASE_S3_ACCESS_KEY"),

            "secret_key":
                os.environ.get("SUPABASE_S3_SECRET_KEY"),

            "bucket_name":
                os.environ.get(
                    "SUPABASE_S3_BUCKET",
                    "media"
                ),

            "endpoint_url":
                os.environ.get("SUPABASE_S3_ENDPOINT"),

            "region_name":
                os.environ.get(
                    "SUPABASE_S3_REGION"
                ),

            "addressing_style": "path",

            "signature_version": "s3v4",

            "default_acl": None,

            "querystring_auth": True,

            "file_overwrite": False,
        },
    }