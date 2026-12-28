from datetime import timedelta
from pathlib import Path

from decouple import config

from .distributed import *  # noqa: F403



BASE_DIR = Path(__file__).resolve().parent.parent.parent


SECRET_KEY = config("SECRET_KEY", default="django-insecure-dev-key-change-me")
DEBUG = config("DEBUG", default=True, cast=bool)

ALLOWED_HOSTS = config(
    "ALLOWED_HOSTS",
    default="localhost,127.0.0.1",
    cast=lambda value: [host.strip() for host in value.split(",")],
)


DJANGO_APPS = [
    "django.contrib.admin",
    "django.contrib.auth",
    "django.contrib.contenttypes",
    "django.contrib.sessions",
    "django.contrib.messages",
    "django.contrib.staticfiles",
]

THIRD_PARTY_APPS = [
    "rest_framework",
    "rest_framework_simplejwt",
    "corsheaders",
    "drf_spectacular",
]

LOCAL_APPS = [
    "apps.core",
    "apps.carts",
    "apps.reviews",
    "apps.users.apps.UsersConfig",
    "apps.regions",
    "apps.categories",
    "apps.sellers",
    "apps.products",
    "apps.orders",
    "apps.shipments",
    "apps.payments",
    "apps.favorites",
    "apps.questions",
    "apps.dashboards",
    "apps.complaints",
    "apps.notifications",
    "apps.aftersales",
]

INSTALLED_APPS = DJANGO_APPS + THIRD_PARTY_APPS + LOCAL_APPS


MIDDLEWARE = [
    "corsheaders.middleware.CorsMiddleware",
    "django.middleware.security.SecurityMiddleware",
    "whitenoise.middleware.WhiteNoiseMiddleware",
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


DATABASES = {
    "default": {
        "ENGINE": config(
            "DB_ENGINE",
            default="django.db.backends.sqlite3",
        ),
        "NAME": config(
            "DB_NAME",
            default=BASE_DIR / "db.sqlite3",
        ),
        "USER": config(
            "DB_USER",
            default="",
        ),
        "PASSWORD": config(
            "DB_PASSWORD",
            default="",
        ),
        "HOST": config(
            "DB_HOST",
            default="",
        ),
        "PORT": config(
            "DB_PORT",
            default="",
        ),
    }
}

AUTH_USER_MODEL = "users.User"


AUTH_PASSWORD_VALIDATORS = [
    {
        "NAME": "django.contrib.auth.password_validation.UserAttributeSimilarityValidator",
    },
    {
        "NAME": "django.contrib.auth.password_validation.MinimumLengthValidator",
    },
    {
        "NAME": "django.contrib.auth.password_validation.CommonPasswordValidator",
    },
    {
        "NAME": "django.contrib.auth.password_validation.NumericPasswordValidator",
    },
]


LANGUAGE_CODE = "es-ar"
TIME_ZONE = "America/Argentina/Mendoza"
USE_I18N = True
USE_TZ = True


STATIC_URL = "static/"
STATIC_ROOT = BASE_DIR / "staticfiles"

MEDIA_URL = "media/"
MEDIA_ROOT = BASE_DIR / "media"


DEFAULT_AUTO_FIELD = "django.db.models.BigAutoField"


REST_FRAMEWORK = {
    "DEFAULT_AUTHENTICATION_CLASSES": (
        "apps.users.authentication.SessionJWTAuthentication",
    ),
    "DEFAULT_PERMISSION_CLASSES": (
        "rest_framework.permissions.IsAuthenticatedOrReadOnly",
    ),
    "DEFAULT_SCHEMA_CLASS": "drf_spectacular.openapi.AutoSchema",
    "NUM_PROXIES": 0,
}


AUTH_THROTTLE_RATES = {
    "login_ip": config("AUTH_THROTTLE_LOGIN_IP_RATE", default="30/min"),
    "login_account": config("AUTH_THROTTLE_LOGIN_ACCOUNT_RATE", default="5/min"),
    "refresh_ip": config("AUTH_THROTTLE_REFRESH_IP_RATE", default="60/min"),
    "register_ip": config("AUTH_THROTTLE_REGISTER_IP_RATE", default="10/hour"),
    "logout_ip": config("AUTH_THROTTLE_LOGOUT_IP_RATE", default="60/min"),
}


SIMPLE_JWT = {
    "ACCESS_TOKEN_LIFETIME": timedelta(minutes=30),
    "REFRESH_TOKEN_LIFETIME": timedelta(days=7),
    "CHECK_REVOKE_TOKEN": True,
    "ROTATE_REFRESH_TOKENS": True,
    "BLACKLIST_AFTER_ROTATION": False,
    "AUTH_HEADER_TYPES": ("Bearer",),
}


SPECTACULAR_SETTINGS = {
    "TITLE": "AgroNexus API",
    "DESCRIPTION": "API REST para marketplace agroindustrial AgroNexus.",
    "VERSION": "1.0.0",
    "ENUM_NAME_OVERRIDES": {
        "CancellationStatusEnum": "apps.aftersales.models.CancellationRequest.Status",
        "CartStatusEnum": "apps.carts.models.Cart.Status",
        "ComplaintStatusEnum": "apps.complaints.models.Complaint.Status",
        "ReturnStatusEnum": "apps.complaints.models.ReturnRequest.Status",
        "OrderStatusEnum": "apps.orders.models.Order.Status",
        "PaymentStatusEnum": "apps.payments.models.Payment.Status",
        "ProductStatusEnum": "apps.products.models.Product.Status",
        "StockMovementTypeEnum": "apps.products.models.StockMovement.MovementType",
        "StockAdjustmentTypeEnum": ("RESTOCK", "MANUAL_ADJUSTMENT"),
        "QuestionStatusEnum": "apps.questions.models.ProductQuestion.Status",
        "ShipmentStatusEnum": "apps.shipments.models.Shipment.Status",
    },
}


CORS_ALLOWED_ORIGINS = config(
    "CORS_ALLOWED_ORIGINS",
    default="http://localhost:5173,http://127.0.0.1:5173",
    cast=lambda value: [origin.strip() for origin in value.split(",")],
)
