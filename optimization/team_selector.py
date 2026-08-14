"""اختيار الفريق الأمثل باستخدام البرمجة الخطية"""
import pandas as pd
from pulp import *
import logging

logger = logging.getLogger(__name__)

class OptimalTeamSelector:
    """فئة اختيار الفريق الأمثل"""
    
    def __init__(self, budget: float = 100.0, squad_size: int = 15):
        self.budget = budget
        self.squad_size = squad_size
    
    def select_optimal_team(self, players_df: pd.DataFrame, 
                          predictions: dict = None) -> pd.DataFrame:
        """اختيار الفريق الأمثل"""
        try:
            # إنشاء مسألة البرمجة الخطية
            prob = LpProblem("FSL_Team_Selection", LpMaximize)
            
            # المتغيرات الثنائية (لاعب مختار أم لا)
            players = {}
            for idx, row in players_df.iterrows():
                players[idx] = LpVariable(f"player_{idx}", cat='Binary')
            
            # الدالة الهدف (تعظيم النقاط المتوقعة)
            points = {idx: (predictions[idx] if predictions else row['predicted_points']) 
                     for idx, row in players_df.iterrows()}
            prob += lpSum([points[i] * players[i] for i in players])
            
            # القيود
            # 1. الميزانية
            prob += lpSum([players_df.loc[i, 'price'] * players[i] 
                          for i in players]) <= self.budget
            
            # 2. عدد اللاعبين
            prob += lpSum([players[i] for i in players]) == self.squad_size
            
            # 3. الحد الأقصى من لاعبي نفس الفريق (3 لاعبين)
            for team in players_df['team'].unique():
                team_players = players_df[players_df['team'] == team].index
                prob += lpSum([players[i] for i in team_players]) <= 3
            
            # 4. توازن الأدوار (6 دفاع، 5 وسط، 4 مهاجم)
            defenders = players_df[players_df['position'] == 'DEF'].index
            midfielders = players_df[players_df['position'] == 'MID'].index
            forwards = players_df[players_df['position'] == 'FWD'].index
            
            prob += lpSum([players[i] for i in defenders]) == 6
            prob += lpSum([players[i] for i in midfielders]) == 5
            prob += lpSum([players[i] for i in forwards]) == 4
            
            # حل المسألة
            prob.solve(PULP_CBC_CMD(msg=0))
            
            # استخراج النتيجة
            selected = [i for i in players if players[i].varValue == 1]
            result = players_df.loc[selected].copy()
            
            logger.info(f"تم اختيار {len(result)} لاعب بإجمالي نقاط متوقعة: {value(prob.objective):.2f}")
            return result
            
        except Exception as e:
            logger.error(f"خطأ في اختيار الفريق: {e}")
            return pd.DataFrame()
    
    def suggest_captain(self, team_df: pd.DataFrame) -> dict:
        """اقتراح الكابتن (ضعف النقاط)"""
        try:
            captain = team_df.loc[team_df['predicted_points'].idxmax()]
            return {
                'player_id': captain['player_id'],
                'player_name': captain['player_name'],
                'predicted_points': captain['predicted_points'] * 2  # مضاعف
            }
        except Exception as e:
            logger.error(f"خطأ في اقتراح الكابتن: {e}")
            return {}


if __name__ == "__main__":
    # مثال
    selector = OptimalTeamSelector(budget=100, squad_size=15)
    # يتم استخدامه مع بيانات حقيقية