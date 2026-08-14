"""هندسة الميزات"""
import pandas as pd
import numpy as np
from typing import Dict, List
import logging

logger = logging.getLogger(__name__)

class FeatureEngineer:
    """فئة هندسة الميزات"""
    
    def __init__(self):
        self.logger = logger
    
    def create_features(self, players_df: pd.DataFrame, 
                       matches_df: pd.DataFrame = None) -> pd.DataFrame:
        """إنشاء الميزات الرئيسية"""
        try:
            features_df = players_df.copy()
            
            # ميزات الأداء الأساسية
            features_df['goals_per_90'] = features_df['goals'] / (features_df['minutes'] + 1)
            features_df['assists_per_90'] = features_df['assists'] / (features_df['minutes'] + 1)
            
            # المتوسطات المتحركة
            features_df['points_avg_5'] = features_df.groupby('player_id')['points'].rolling(5).mean().values
            features_df['points_avg_10'] = features_df.groupby('player_id')['points'].rolling(10).mean().values
            
            # القيمة والسعر
            features_df['points_per_price'] = features_df['points'] / (features_df['price'] + 1)
            
            self.logger.info(f"تم إنشاء ميزات لـ {len(features_df)} لاعب")
            return features_df
        except Exception as e:
            self.logger.error(f"خطأ في هندسة الميزات: {e}")
            return players_df
    
    def create_time_series_features(self, df: pd.DataFrame) -> pd.DataFrame:
        """إنشاء ميزات السلاسل الزمنية"""
        try:
            df['trend'] = df.groupby('player_id')['points'].transform(
                lambda x: np.polyfit(range(len(x)), x, 1)[0]
            )
            df['volatility'] = df.groupby('player_id')['points'].transform('std')
            return df
        except Exception as e:
            self.logger.error(f"خطأ في ميزات السلاسل الزمنية: {e}")
            return df
    
    def create_opponent_features(self, df: pd.DataFrame) -> pd.DataFrame:
        """إنشاء ميزات الخصم"""
        try:
            # إضافة صعوبة الخصم (FDR - Fixture Difficulty Ranking)
            df['opponent_difficulty'] = df['opponent'].map(self._get_difficulty_map())
            return df
        except Exception as e:
            self.logger.error(f"خطأ في ميزات الخصم: {e}")
            return df
    
    def _get_difficulty_map(self) -> Dict[str, int]:
        """خريطة صعوبة الخصوم"""
        return {
            'فريق قوي': 5,
            'فريق متوسط': 3,
            'فريق ضعيف': 1
        }


if __name__ == "__main__":
    engineer = FeatureEngineer()
    sample_df = pd.DataFrame({
        'player_id': [1, 2, 3],
        'points': [5, 8, 10],
        'goals': [1, 2, 3],
        'assists': [0, 1, 2],
        'minutes': [90, 90, 45],
        'price': [50, 60, 70]
    })
    features = engineer.create_features(sample_df)
    print(features)