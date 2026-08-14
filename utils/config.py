"""إعدادات التطبيق"""
import os
from dotenv import load_dotenv

load_dotenv()

class Config:
    """الإعدادات الأساسية"""
    
    # قاعدة البيانات
    DATABASE_URL = os.getenv('DATABASE_URL', 'sqlite:///fsl.db')
    MONGODB_URL = os.getenv('MONGODB_URL', 'mongodb://localhost:27017/fsl')
    
    # APIs
    KAGGLE_USERNAME = os.getenv('KAGGLE_USERNAME')
    KAGGLE_KEY = os.getenv('KAGGLE_KEY')
    
    # الإعدادات العامة
    DEBUG = os.getenv('DEBUG', 'True') == 'True'
    LOG_LEVEL = os.getenv('LOG_LEVEL', 'INFO')
    
    # البيانات
    DATA_PATH = 'data/'
    MODELS_PATH = 'models/'
    CACHE_PATH = 'data/cache/'
