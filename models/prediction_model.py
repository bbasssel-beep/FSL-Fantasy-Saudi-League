"""نموذج التنبؤ بنقاط اللاعبين"""
import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from xgboost import XGBRegressor
from lightgbm import LGBMRegressor
from sklearn.preprocessing import StandardScaler
import logging
import pickle

logger = logging.getLogger(__name__)

class PlayerPointsPredictor:
    """فئة التنبؤ بنقاط اللاعبين"""
    
    def __init__(self, model_type: str = 'xgboost'):
        self.model_type = model_type
        self.model = None
        self.scaler = StandardScaler()
        self.feature_names = []
    
    def train(self, X: pd.DataFrame, y: pd.Series, test_size: float = 0.2):
        """تدريب النموذج"""
        try:
            self.feature_names = X.columns.tolist()
            
            # تقسيم البيانات
            X_train, X_test, y_train, y_test = train_test_split(
                X, y, test_size=test_size, random_state=42
            )
            
            # تطبيع البيانات
            X_train_scaled = self.scaler.fit_transform(X_train)
            X_test_scaled = self.scaler.transform(X_test)
            
            # اختيار النموذج
            if self.model_type == 'xgboost':
                self.model = XGBRegressor(
                    n_estimators=100,
                    max_depth=5,
                    learning_rate=0.1,
                    random_state=42
                )
            else:
                self.model = LGBMRegressor(
                    n_estimators=100,
                    max_depth=5,
                    learning_rate=0.1
                )
            
            # التدريب
            self.model.fit(X_train_scaled, y_train)
            
            # التقييم
            train_score = self.model.score(X_train_scaled, y_train)
            test_score = self.model.score(X_test_scaled, y_test)
            
            logger.info(f"تم التدريب بنجاح - Train R²: {train_score:.4f}, Test R²: {test_score:.4f}")
            
        except Exception as e:
            logger.error(f"خطأ في التدريب: {e}")
    
    def predict(self, X: pd.DataFrame) -> np.ndarray:
        """التنبؤ بنقاط اللاعبين"""
        try:
            X_scaled = self.scaler.transform(X)
            predictions = self.model.predict(X_scaled)
            return predictions
        except Exception as e:
            logger.error(f"خطأ في التنبؤ: {e}")
            return np.array([])
    
    def predict_gameweek(self, gameweek: int, players_df: pd.DataFrame) -> pd.DataFrame:
        """التنبؤ لجولة محددة"""
        try:
            # فلترة بيانات الجولة
            gw_data = players_df[players_df['gameweek'] == gameweek].copy()
            
            # التنبؤ
            predictions = self.predict(gw_data[self.feature_names])
            gw_data['predicted_points'] = predictions
            
            return gw_data[['player_id', 'player_name', 'predicted_points']].sort_values(
                'predicted_points', ascending=False
            )
        except Exception as e:
            logger.error(f"خطأ في التنبؤ للجولة: {e}")
            return pd.DataFrame()
    
    def save_model(self, path: str):
        """حفظ النموذج"""
        try:
            with open(path, 'wb') as f:
                pickle.dump(self.model, f)
            logger.info(f"تم حفظ النموذج في {path}")
        except Exception as e:
            logger.error(f"خطأ في حفظ النموذج: {e}")
    
    def load_model(self, path: str):
        """تحميل النموذج"""
        try:
            with open(path, 'rb') as f:
                self.model = pickle.load(f)
            logger.info(f"تم تحميل النموذج من {path}")
        except Exception as e:
            logger.error(f"خطأ في تحميل النموذج: {e}")


if __name__ == "__main__":
    # مثال
    X = pd.DataFrame({
        'goals': [1, 2, 3, 1, 2],
        'assists': [0, 1, 2, 1, 0],
        'minutes': [90, 90, 45, 90, 60]
    })
    y = pd.Series([5, 8, 10, 6, 7])
    
    predictor = PlayerPointsPredictor('xgboost')
    predictor.train(X, y)