INSTALLED_APPS = [
    ...
    'rest_framework',
    'core',
]

AUTH_USER_MODEL = 'core.User'
REST_FRAMEWORK = {
    'DEFAULT_AUTHENTICATION_CLASSES': [],
}

PASSWORD_HASHERS = [
    'django.contrib.auth.hashers.BCryptSHA256PasswordHasher',
]

SECRET_KEY = 'your_secret_key_here'
