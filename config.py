import os

# Secret key for Flask session cookies
SECRET_KEY = os.environ.get('SECRET_KEY', 'pongal-festive-secret-key-2027')

# Google Cloud Project ID
PROJECT_ID = os.environ.get('GOOGLE_CLOUD_PROJECT', '[YOUR-PROJECT-ID]')

# Google Cloud Storage settings
CLOUD_STORAGE_BUCKET = os.environ.get(
    'CLOUD_STORAGE_BUCKET', '[YOUR-BUCKET-NAME]'
)
MAX_CONTENT_LENGTH = 8 * 1024 * 1024
ALLOWED_EXTENSIONS = {'png', 'jpg', 'jpeg', 'gif'}

# Application settings
DEBUG = os.environ.get('FLASK_DEBUG', 'False').lower() in ('true', '1', 't')
APP_TITLE = 'Sankranthi & Pongal Greetings'
