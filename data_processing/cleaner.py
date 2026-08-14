"""تنظيف ومعالجة البيانات"""
import pandas as pd
import numpy as np
from typing import Dict, List
import logging

logger = logging.getLogger(__name__)

class DataCleaner:
    """فئة تنظيف البيانات"""
    
    def __init__(self):
        self.logger = logger
    
    def clean_player_data(self, df: pd.DataFrame) -> pd.DataFrame:
        """تنظيف بيانات اللاعبين"""
        try:
            # إزالة الصفوف الفارغة
            df = df.dropna(thresh=0.5*len(df.columns))
            
            # تحويل الأنواع
            df['price'] = pd.to_numeric(df['price'], errors='coerce')
            df['points'] = pd.to_numeric(df['points'], errors='coerce')
            
            self.logger.info(f"تم تنظيف {len(df)} لاعب")
            return df
        except Exception as e:
            self.logger.error(f"خطأ في تنظيف البيانات: {e}")
            return df
    
    def clean_match_data(self, df: pd.DataFrame) -> pd.DataFrame:
        """تنظيف بيانات المباريات"""
        try:
            df = df.dropna()
            df['date'] = pd.to_datetime(df['date'], errors='coerce')
            self.logger.info(f"تم تنظيف {len(df)} مباراة")
            return df
        except Exception as e:
            self.logger.error(f"خطأ في تنظيف المباريات: {e}")
            return df
    
    def handle_missing_values(self, df: pd.DataFrame, strategy: str = 'mean') -> pd.DataFrame:
        """التعامل مع القيم المفقودة"""
        if strategy == 'mean':
            return df.fillna(df.mean())
        elif strategy == 'median':
            return df.fillna(df.median())
        elif strategy == 'drop':
            return df.dropna()
        return df


if __name__ == "__main__":
    cleaner = DataCleaner()
    # مثال
    sample_df = pd.DataFrame({'name': ['أحمد', 'علي', None], 
                             'points': [5, 8, 10]})
    clean_df = cleaner.clean_player_data(sample_df)
    print(clean_df)