import os
from datetime import timedelta

class Config:
    SECRET_KEY = os.getenv('SECRET_KEY', 'dev-secret-key-change-in-production')
    JWT_SECRET_KEY = os.getenv('JWT_SECRET_KEY', 'jwt-secret-key-change-in-production')
    JWT_ACCESS_TOKEN_EXPIRES = timedelta(days=30)
    
    # MongoDB
    MONGO_URI = os.getenv('MONGO_URI', 'mongodb://localhost:27017/phonepe_splitbill')
    
    # Redis
    REDIS_URL = os.getenv('REDIS_URL', 'redis://localhost:6379/0')
    
    # PhonePe API
    PHONEPE_API_KEY = os.getenv('PHONEPE_API_KEY', 'test-api-key')
    PHONEPE_MERCHANT_ID = os.getenv('PHONEPE_MERCHANT_ID', 'test-merchant')
    
    # Rate Limiting
    RATE_LIMIT_DEFAULT = '100/minute'
    RATE_LIMIT_PAYMENT = '10/minute'
    
    # File Upload
    MAX_RECEIPT_SIZE = 5 * 1024 * 1024  # 5MB
    ALLOWED_RECEIPT_EXTENSIONS = {'jpg', 'jpeg', 'png', 'pdf'}
    
    # Notifications
    FCM_SERVER_KEY = os.getenv('FCM_SERVER_KEY', 'test-fcm-key')
