import os

class Config:
    SECRET_KEY = os.environ.get('SECRET_KEY') or 'dev-secret-key-dprd-makassar-2024'
    SQLALCHEMY_DATABASE_URI = os.environ.get('DATABASE_URL') or 'sqlite:///dprd_travel.db'
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    UPLOAD_FOLDER = 'uploads'
    MAX_CONTENT_LENGTH = 16 * 1024 * 1024  # 16MB max file size
    ALLOWED_EXTENSIONS = {'xlsx', 'xls'}
    
    # WhatsApp API Configuration (can be changed to Twilio/Fonnte/etc)
    WHATSAPP_API_URL = os.environ.get('WHATSAPP_API_URL') or 'https://api.example.com/send'
    WHATSAPP_API_KEY = os.environ.get('WHATSAPP_API_KEY') or 'your-api-key-here'
    WHATSAPP_ENABLED = os.environ.get('WHATSAPP_ENABLED', 'False').lower() == 'true'
