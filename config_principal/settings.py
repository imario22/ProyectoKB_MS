from pathlib import Path
import os
import dj_database_url
from dotenv import load_dotenv

# 1. Definimos la ruta base
BASE_DIR = Path(__file__).resolve().parent.parent

# 2. Cargar el .env de la forma sencilla (¡la que sabemos que funciona!)
load_dotenv()

# --- VARIABLES OBLIGATORIAS DE DJANGO ---
SECRET_KEY = 'django-insecure-krellboynes-manga-secreta'
DEBUG = True
ALLOWED_HOSTS = ['*']
ROOT_URLCONF = 'config_principal.urls'
# ----------------------------------------


# 3. Conectar la base de datos
DATABASES = {
    'default': dj_database_url.config(
        default=os.getenv('DATABASE_URL'),
        conn_max_age=600,
        conn_health_checks=True,
    )
}

INSTALLED_APPS = [
    'django.contrib.admin',
    'django.contrib.auth',
    'django.contrib.contenttypes',
    'django.contrib.sessions',
    'django.contrib.messages',
    'django.contrib.staticfiles',
]


MIDDLEWARE = [
    'django.middleware.security.SecurityMiddleware',
    'django.contrib.sessions.middleware.SessionMiddleware',
    'django.middleware.common.CommonMiddleware',
    'django.middleware.csrf.CsrfViewMiddleware',
    'django.contrib.auth.middleware.AuthenticationMiddleware',
    'django.contrib.messages.middleware.MessageMiddleware',
    'django.middleware.clickjacking.XFrameOptionsMiddleware',
]


TEMPLATES = [
    {
        'BACKEND': 'django.template.backends.django.DjangoTemplates',
        'DIRS': [],
        'APP_DIRS': True,
        'OPTIONS': {
            'context_processors': [
                'django.template.context_processors.debug',
                'django.template.context_processors.request',
                'django.contrib.auth.context_processors.auth',
                'django.contrib.messages.context_processors.messages',
            ],
        },
    },
]

STATIC_URL = 'static/'
