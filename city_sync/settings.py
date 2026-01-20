import os
if os.name == 'nt':
    import platform
from pathlib import Path

# Build paths inside the project like this: BASE_DIR / 'subdir'.
BASE_DIR = Path(__file__).resolve().parent.parent


# Quick-start development settings - unsuitable for production
# See https://docs.djangoproject.com/en/6.0/howto/deployment/checklist/

# SECURITY WARNING: keep the secret key used in production secret!
SECRET_KEY = 'django-insecure-3^f-w(31wut1a3^xr_gzc%jy04b9m4@tjd-nv!3&0o-mcvill2'

# SECURITY WARNING: don't run with debug turned on in production!
DEBUG = True

ALLOWED_HOSTS = []


# Application definition

INSTALLED_APPS = [
    'django.contrib.admin',
    'django.contrib.auth',
    'django.contrib.contenttypes',
    'django.contrib.sessions',
    'django.contrib.messages',
    'django.contrib.staticfiles',
    'rest_framework',      # For the API
    'django.contrib.gis',  # The Geospatial engine
    'core',                # Your app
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

ROOT_URLCONF = 'city_sync.urls'

TEMPLATES = [
    {
        'BACKEND': 'django.template.backends.django.DjangoTemplates',
        'DIRS': [],
        'APP_DIRS': True,
        'OPTIONS': {
            'context_processors': [
                'django.template.context_processors.request',
                'django.contrib.auth.context_processors.auth',
                'django.contrib.messages.context_processors.messages',
            ],
        },
    },
]

WSGI_APPLICATION = 'city_sync.wsgi.application'


# Database
# https://docs.djangoproject.com/en/6.0/ref/settings/#databases

DATABASES = {
    'default': {
        'ENGINE': 'django.contrib.gis.db.backends.postgis',
        'NAME': 'postgis_36_sample', # The DB name you saw in pgAdmin
        'USER': 'postgres',
        'PASSWORD': '@joseIC211-0212/2022', # <--- PUT YOUR PASSWORD HERE
        'HOST': 'localhost',
        'PORT': '5432',
    }
}


# Password validation
# https://docs.djangoproject.com/en/6.0/ref/settings/#auth-password-validators

AUTH_PASSWORD_VALIDATORS = [
    {
        'NAME': 'django.contrib.auth.password_validation.UserAttributeSimilarityValidator',
    },
    {
        'NAME': 'django.contrib.auth.password_validation.MinimumLengthValidator',
    },
    {
        'NAME': 'django.contrib.auth.password_validation.CommonPasswordValidator',
    },
    {
        'NAME': 'django.contrib.auth.password_validation.NumericPasswordValidator',
    },
]


# Internationalization
# https://docs.djangoproject.com/en/6.0/topics/i18n/

LANGUAGE_CODE = 'en-us'

TIME_ZONE = 'UTC'

USE_I18N = True

USE_TZ = True


# Static files (CSS, JavaScript, Images)
# https://docs.djangoproject.com/en/6.0/howto/static-files/

STATIC_URL = 'static/'

# --- GEODJANGO CONFIGURATION FOR WINDOWS ---

if os.name == 'nt':
    # 1. Update this path to match your PostgreSQL version (16 or 17)
    POSTGRES_BIN_PATH = r'C:\Program Files\PostgreSQL\18\bin'

    # 2. Add this path to the Windows System Path so Python can see dependencies
    os.environ['PATH'] = POSTGRES_BIN_PATH + ';' + os.environ['PATH']

    # 3. Explicitly tell Django where the libraries are
    # REPLACE 'libgdal-34.dll' with the exact name you found in the bin folder!
    # Common names: libgdal-34.dll, libgdal-33.dll, libgdal-32.dll
    GDAL_LIBRARY_PATH = os.path.join(POSTGRES_BIN_PATH, 'libgdal-35.dll') 

    # This one is usually always named 'libgeos_c.dll'
    GEOS_LIBRARY_PATH = os.path.join(POSTGRES_BIN_PATH, 'libgeos_c.dll')