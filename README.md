# FSL - Fantasy Saudi League 🇸🇦⚽

نظام ذكاء اصطناعي متقدم لتطبيق الفانتازي الدوري السعودي مع تنبؤات ذكية واختيار فريق محسّن.

---

## 📋 جدول المحتويات

1. [نظرة عامة](#نظرة-عامة)
2. [المتطلبات](#المتطلبات)
3. [المكتبات والأدوات](#المكتبات-والأدوات)
4. [خطوات التثبيت](#خطوات-التثبيت)
5. [خطوات التطوير](#خطوات-التطوير)
6. [معمارية المشروع](#معمارية-المشروع)
7. [الميزات الذكية](#الميزات-الذكية)
8. [مصادر البيانات](#مصادر-البيانات)
9. [النشر والتطبيق](#النشر-والتطبيق)
10. [أمثلة الكود](#أمثلة-الكود)

---

## 🎯 نظرة عامة

**FSL** هو تطبيق فانتازي ذكي للدوري السعودي يستخدم:
- ✅ تنبؤات دقيقة بأداء اللاعبين (XGBoost, LightGBM)
- ✅ اختيار فريق أمثل بالبرمجة الخطية
- ✅ توصيات نقل وكابتن ذكية
- ✅ تحليل الإصابات والأخبار بـ NLP
- ✅ لوحة تحكم تفاعلية

---

## 💻 المتطلبات

- **Python 3.8+**
- **pip** (مدير الحزم)
- **Git**
- حساب **GitHub** (للنشر)
- حساب **Kaggle** (اختياري - للبيانات)

---

## 📦 المكتبات والأدوات

### 1. **معالجة البيانات**
| المكتبة | الاستخدام | الإصدار |
|--------|----------|--------|
| `pandas` | معالجة وتنظيم البيانات | `>=1.3.0` |
| `numpy` | العمليات الحسابية السريعة | `>=1.21.0` |
| `requests` | جلب البيانات من APIs | `>=2.26.0` |
| `beautifulsoup4` | Web Scraping | `>=4.9.0` |
| `selenium` | تصفح الويب التلقائي | `>=3.141.0` |

### 2. **التعلم الآلي والتنبؤ**
| المكتبة | الاستخدام | الإصدار |
|--------|----------|--------|
| `scikit-learn` | نماذج ML تقليدية | `>=0.24.0` |
| `xgboost` | تعزيز التدرج (التنبؤ الدقيق) | `>=1.5.0` |
| `lightgbm` | تعزيز سريع خفيف الوزن | `>=3.2.0` |
| `statsmodels` | تحليل إحصائي متقدم | `>=0.12.0` |
| `fbprophet` | التنبؤ بالسلاسل الزمنية | `>=1.1.0` |

### 3. **التعلم العميق**
| المكتبة | الاستخدام | الإصدار |
|--------|----------|--------|
| `tensorflow` | الشبكات العصبية العميقة | `>=2.7.0` |
| `pytorch` | المرونة في النماذج | `>=1.9.0` |
| `keras` | واجهة سهلة للشبكات | `>=2.6.0` |

### 4. **معالجة اللغات الطبيعية (NLP)**
| المكتبة | الاستخدام | الإصدار |
|--------|----------|--------|
| `nltk` | معالجة النصوص الأساسية | `>=3.6.0` |
| `spacy` | معالجة نصوص متقدمة | `>=3.0.0` |
| `textblob` | تحليل المشاعر | `>=0.17.0` |
| `transformers` | نماذج BERT و GPT | `>=4.0.0` |

### 5. **البرمجة الخطية والتحسين**
| المكتبة | الاستخدام | الإصدار |
|--------|----------|--------|
| `pulp` | حل مسائل البرمجة الخطية | `>=2.6.0` |
| `ortools` | أدوات Google للتحسين | `>=9.0.0` |
| `scipy` | تحسين عددي | `>=1.7.0` |

### 6. **التصور والرسوم البيانية**
| المكتبة | الاستخدام | الإصدار |
|--------|----------|--------|
| `matplotlib` | رسوم بيانية ثابتة | `>=3.3.0` |
| `seaborn` | رسوم إحصائية جميلة | `>=0.11.0` |
| `plotly` | رسوم تفاعلية | `>=4.14.0` |
| `dash` | لوحات تحكم ويب | `>=1.20.0` |

### 7. **بناء واجهات المستخدم والتطبيقات**
| المكتبة | الاستخدام | الإصدار |
|--------|----------|--------|
| `streamlit` | تطبيقات ويب سريعة | `>=1.0.0` |
| `fastapi` | APIs حديثة وسريعة | `>=0.68.0` |
| `flask` | تطبيقات ويب خفيفة | `>=2.0.0` |
| `uvicorn` | خادم ASGI | `>=0.15.0` |

### 8. **مصادر البيانات الخاصة**
| المكتبة | الاستخدام | الإصدار |
|--------|----------|--------|
| `understat` | بيانات الإحصائيات المتقدمة | `>=0.1.0` |
| `statsbombpy` | بيانات StatsBomb | `>=1.0.0` |
| `fotmob` | بيانات Fotmob | `>=0.1.0` |
| `soccerway` | بيانات المباريات | - |

### 9. **إدارة البيانات والتخزين**
| المكتبة | الاستخدام | الإصدار |
|--------|----------|--------|
| `sqlalchemy` | ORM قاعدة البيانات | `>=1.4.0` |
| `pymongo` | قاعدة بيانات MongoDB | `>=3.12.0` |
| `redis` | تخزين مؤقت سريع | `>=3.5.0` |
| `postgresql` | قاعدة بيانات قوية | - |

### 10. **الأدوات المساعدة**
| المكتبة | الاستخدام | الإصدار |
|--------|----------|--------|
| `python-dotenv` | إدارة المتغيرات البيئية | `>=0.19.0` |
| `logging` | تسجيل الأخطاء | Built-in |
| `datetime` | التعامل مع التواريخ | Built-in |
| `json` | معالجة JSON | Built-in |

---

## 🚀 خطوات التثبيت

### الخطوة 1: استنساخ المستودع
```bash
git clone https://github.com/bbasssel-beep/FSL-Fantasy-Saudi-League.git
cd FSL-Fantasy-Saudi-League
```

### الخطوة 2: إنشاء بيئة افتراضية
```bash
# Windows
python -m venv venv
venv\Scripts\activate

# macOS/Linux
python3 -m venv venv
source venv/bin/activate
```

### الخطوة 3: تثبيت المكتبات
```bash
pip install -r requirements.txt
```

### الخطوة 4: إعداد المتغيرات البيئية
```bash
cp .env.example .env
# ثم عدّل ملف .env بمفاتيحك الخاصة
```

### الخطوة 5: إعداد قاعدة البيانات
```bash
python setup_database.py
```

---

## 🛠️ خطوات التطوير

### المرحلة 1: جمع البيانات
```python
# data_collection/scraper.py
from data_collection.scraper import FootballDataScraper

scraper = FootballDataScraper()
players_data = scraper.fetch_players()
matches_data = scraper.fetch_matches()
injuries_data = scraper.fetch_injuries()
```

### المرحلة 2: تنظيف معالجة البيانات
```python
# data_processing/cleaner.py
from data_processing.cleaner import DataCleaner

cleaner = DataCleaner()
clean_players = cleaner.clean_player_data(players_data)
clean_matches = cleaner.clean_match_data(matches_data)
```

### المرحلة 3: هندسة الميزات
```python
# feature_engineering/features.py
from feature_engineering.features import FeatureEngineer

engineer = FeatureEngineer()
features = engineer.create_features(clean_players, clean_matches)
```

### المرحلة 4: بناء نموذج التنبؤ
```python
# models/prediction_model.py
from models.prediction_model import PlayerPointsPredictor

model = PlayerPointsPredictor()
model.train(features, labels)
predictions = model.predict(test_data)
```

### المرحلة 5: اختيار الفريق الأمثل
```python
# optimization/team_selector.py
from optimization.team_selector import OptimalTeamSelector

selector = OptimalTeamSelector()
best_team = selector.select_team(predictions, budget=100)
```

### المرحلة 6: بناء التطبيق
```bash
streamlit run app/main.py
```

---

## 🏗️ معمارية المشروع

```
FSL-Fantasy-Saudi-League/
├── data/
│   ├── raw/                    # البيانات الخام
│   ├── processed/              # البيانات المعالجة
│   └── cache/                  # ملفات التخزين المؤقت
├── data_collection/
│   ├── scraper.py              # جمع البيانات
│   ├── apis.py                 # التواصل مع APIs
│   └── news_scraper.py         # جمع الأخبار
├── data_processing/
│   ├── cleaner.py              # تنظيف البيانات
│   ├── validator.py            # التحقق من صحة البيانات
│   └── transformer.py          # تحويل البيانات
├── feature_engineering/
│   ├── features.py             # إنشاء الميزات
│   ├── time_series.py          # ميزات السلاسل الزمنية
│   └── advanced_stats.py       # الإحصائيات المتقدمة
├── models/
│   ├── prediction_model.py     # نموذج التنبؤ الرئيسي
│   ├── injury_predictor.py     # التنبؤ بالإصابات
│   ├── form_analyzer.py        # تحليل الحالة
│   └── ensemble_model.py       # دمج نماذج متعددة
├── optimization/
│   ├── team_selector.py        # اختيار الفريق الأمثل
│   ├── transfer_recommender.py # توصيات النقل
│   └── captain_suggester.py    # اختيار الكابتن
├── nlp/
│   ├── news_analyzer.py        # تحليل الأخبار
│   ├── sentiment_analysis.py   # تحليل المشاعر
│   └── injury_detector.py      # كشف الإصابات من الأخبار
├── app/
│   ├── main.py                 # تطبيق Streamlit الرئيسي
│   ├── pages/                  # صفحات التطبيق
│   │   ├── predictions.py
│   │   ├── team_selector.py
│   │   ├── analysis.py
│   │   └── recommendations.py
│   └── components/             # مكونات قابلة لإعادة الاستخدام
├── api/
│   ├── main.py                 # API FastAPI
│   ├── routes/                 # مسارات API
│   │   ├── predictions.py
│   │   ├── teams.py
│   │   └── players.py
│   └── models/                 # نماذج Pydantic
├── database/
│   ├── connection.py           # الاتصال بقاعدة البيانات
│   ├── models.py               # نماذج SQLAlchemy
│   └── migrations/             # تحديثات قاعدة البيانات
├── utils/
│   ├── helpers.py              # دوال مساعدة
│   ├── config.py               # الإعدادات
│   ├── logger.py               # تسجيل الأخطاء
│   └── validators.py           # التحقق من البيانات
├── tests/
│   ├── test_models.py          # اختبار النماذج
│   ├── test_api.py             # اختبار API
│   └── test_optimization.py    # اختبار التحسين
├── notebooks/
│   ├── 01_exploratory_analysis.ipynb
│   ├── 02_model_training.ipynb
│   └── 03_feature_importance.ipynb
├── docker/
│   ├── Dockerfile              # صورة Docker
│   └── docker-compose.yml      # تكوين Docker
├── .github/workflows/
│   ├── tests.yml               # اختبارات CI/CD
│   └── deploy.yml              # نشر CI/CD
├── requirements.txt            # المكتبات المطلوبة
├── requirements-dev.txt        # مكتبات التطوير
├── .env.example                # مثال المتغيرات البيئية
├── setup.py                    # إعدادات الحزمة
├── README.md                   # هذا الملف
└── LICENSE                     # الترخيص
```

---

## ✨ الميزات الذكية

### 1. التنبؤ بنقاط اللاعب
**الهدف**: توقع عدد النقاط التي سيحصل عليها اللاعب في الجولة القادمة

**الخوارزمية**:
- XGBoost مع 50+ ميزة
- السلاسل الزمنية (LSTM)
- دمج النماذج (Ensemble)

**الميزات المستخدمة**:
- متوسط الأداء في آخر 5 جولات
- صعوبة المباراة المقبلة (Fixture Difficulty Ranking)
- الإصابات والغيابات
- الفريق الخصم
- موقع اللعب (ملعب أم خارج)
- حالة الفريق
- الوقت من الموسم

```python
from models.prediction_model import PlayerPointsPredictor

predictor = PlayerPointsPredictor()
predictions = predictor.predict_gameweek(gameweek=10)
# النتيجة: {'player_id': 123, 'predicted_points': 7.5, 'confidence': 0.85}
```

### 2. اختيار الفريق الأمثل
**الهدف**: اختيار أفضل 15 لاعب ضمن الميزانية (100 مليون)

**الخوارزمية**:
- البرمجة الخطية (Mixed-Integer Programming)
- الحد من الحد الأقصى من اللاعبين من نفس الفريق
- التوازن بين الأدوار (6 مدافعين، 5 وسط، 4 مهاجمين)

```python
from optimization.team_selector import OptimalTeamSelector

selector = OptimalTeamSelector()
best_team = selector.select_optimal_team(
    predictions=predictions,
    budget=100,
    max_per_team=3
)
# النتيجة: قائمة 15 لاعب بأفضل قيمة متوقعة
```

### 3. توصيات النقل
**الهدف**: اقتراح أفضل نقل في الجولة الحالية

**المعايير**:
- أعلى عائد متوقع
- تحسين الفريق الإجمالي
- تجنب نقل لاعب مصاب
- النظر في الإصابات والعودات

```python
from optimization.transfer_recommender import TransferRecommender

recommender = TransferRecommender()
suggestions = recommender.recommend_transfers(
    current_team=team,
    predictions=predictions,
    budget=5  # مليون للنقل
)
```

### 4. اختيار الكابتن
**الهدف**: من يجب أن يكون الكابتن (يحصل على نقاط مضاعفة)

**المعايير**:
- أعلى توقع نقاط
- أقل إصابة أو غياب
- الفريق في حالة جيدة
- المباراة سهلة

```python
from optimization.captain_suggester import CaptainSuggester

suggester = CaptainSuggester()
captain_suggestion = suggester.suggest_captain(
    team=team,
    predictions=predictions
)
```

### 5. تحليل الأخبار والإصابات
**الهدف**: تحديث تلقائي لحالات الإصابات من الأخبار

**التقنيات**:
- NLP مع Transformers
- كشف الكيانات (Named Entity Recognition)
- تحليل المشاعر

```python
from nlp.injury_detector import InjuryDetector

detector = InjuryDetector()
injuries = detector.extract_injuries_from_news()
# النتيجة: قائمة باللاعبين المصابين والمدة المتوقعة
```

### 6. تحليل الفريق والقالب
**الهدف**: تحديد أفضل قالب (Template) من الفريق

**القوالب الشهيرة**:
- 3-5-2
- 4-3-3
- 5-3-2
- 5-4-1

```python
from optimization.team_selector import TemplateAnalyzer

analyzer = TemplateAnalyzer()
templates = analyzer.analyze_top_templates(gameweek=10)
```

### 7. اكتشاف اللاعبين المختلفين
**الهدف**: إيجاد لاعبين بقيمة عالية لم ينتبه لهم الآخرون

**المعايير**:
- نسبة الامتلاك المنخفضة
- عائد متوقع عالي
- السعر منخفض

```python
from optimization.team_selector import DifferentialFinder

finder = DifferentialFinder()
differentials = finder.find_value_picks(gameweek=10, top_n=10)
```

---

## 📊 مصادر البيانات

### المصادر الرسمية
1. **الدوري السعودي الرسمي**
   - API: [saudi-pro-league.com](https://www.spl.com.sa)
   - البيانات: الترتيب، المباريات، الأهداف

2. **تطبيق الفانتازي الرسمي** (إن وجد)
   - البيانات الحية: الأسعار، الأداء، الإصابات

### مصادر ثالثة موثوقة
3. **ESPN**
   - `https://www.espn.com/soccer/`
   - بيانات شاملة عن المباريات والإحصائيات

4. **FlashScore**
   - `https://www.flashscore.com/`
   - بيانات فورية للمباريات

5. **Understat**
   - `https://understat.com/`
   - إحصائيات متقدمة (xG, xA, Expected Stats)

6. **Fotmob**
   - `https://www.fotmob.com/`
   - أخبار وإحصائيات وتشكيلات

7. **Kaggle Datasets**
   - مجموعات بيانات تاريخية للكرة
   - رابط: `https://www.kaggle.com/datasets`

### طرق جمع البيانات
```python
# 1. Web Scraping
from data_collection.scraper import FootballDataScraper
scraper = FootballDataScraper()
data = scraper.scrape_espn()

# 2. APIs
from data_collection.apis import UnderstatAPI
api = UnderstatAPI(api_key='your_key')
advanced_stats = api.get_player_stats(player_id=123)

# 3. ملفات CSV
import pandas as pd
df = pd.read_csv('data/raw/saudi_league_2023.csv')
```

---

## 🌐 النشر والتطبيق

### نشر Streamlit (الخيار الأسرع)
```bash
# 1. تثبيت Streamlit
pip install streamlit

# 2. تشغيل التطبيق محلياً
streamlit run app/main.py

# 3. نشر على Streamlit Cloud
# رفع على GitHub
git push origin main

# ثم زيارة: streamlit.io/cloud
# واختر المستودع
```

### نشر FastAPI (للـ API المتقدمة)
```bash
# 1. تثبيت FastAPI و Uvicorn
pip install fastapi uvicorn

# 2. تشغيل محلياً
uvicorn api.main:app --reload

# 3. نشر على Heroku
heroku login
heroku create fsl-api
git push heroku main
```

### نشر مع Docker
```bash
# 1. بناء الصورة
docker build -t fsl-app .

# 2. تشغيل الحاوية
docker run -p 8501:8501 fsl-app

# 3. نشر على AWS/GCP/Azure
# استخدم خدمات الحاويات الخاصة بهم
```

### نشر على AWS Lambda (المهام المجدولة)
```python
# تحديث البيانات تلقائياً كل يوم
import boto3
lambda_client = boto3.client('lambda')

lambda_client.create_function(
    FunctionName='fsl-daily-update',
    Runtime='python3.9',
    Handler='handler.main',
    Code={'ZipFile': code_bytes}
)
```

---

## 💡 أمثلة الكود

### مثال 1: التنبؤ البسيط
```python
import pandas as pd
from sklearn.ensemble import RandomForestRegressor

# تحميل البيانات
data = pd.read_csv('player_stats.csv')

# تقسيم البيانات
X = data[['goals', 'assists', 'minutes', 'form']]
y = data['points']

# تدريب النموذج
model = RandomForestRegressor(n_estimators=100)
model.fit(X, y)

# التنبؤ
predictions = model.predict(X_test)
print(f"التنبؤ: {predictions}")
```

### مثال 2: اختيار الفريق الأمثل
```python
from pulp import *

# المتغيرات
players = range(1, 501)  # 500 لاعب
price = {...}  # سعر كل لاعب
points = {...}  # النقاط المتوقعة

# المسألة
prob = LpProblem("FSL_Team", LpMaximize)

# المتغيرات الثنائية (لاعب مختار أم لا)
x = LpVariable.dicts("player", players, cat='Binary')

# الدالة الهدف (تعظيم النقاط)
prob += lpSum([points[i] * x[i] for i in players])

# القيود
prob += lpSum([price[i] * x[i] for i in players]) <= 100  # الميزانية
prob += lpSum([x[i] for i in players]) == 15  # 15 لاعب

# الحل
prob.solve()

# النتيجة
selected_players = [i for i in players if x[i].varValue == 1]
print(f"الفريق المختار: {selected_players}")
```

### مثال 3: تحليل الأخبار
```python
from transformers import pipeline

# تحميل نموذج تحليل المشاعر
sentiment_pipeline = pipeline('sentiment-analysis', 
                            model='bert-base-multilingual-uncased')

news = "محمد الشهري أصيب بإصابة في الكاحل"
result = sentiment_pipeline(news)
print(f"المشاعر: {result}")

# تحليل متقدم
from spacy import load
nlp = load("ar_core_news_sm")
doc = nlp(news)
for ent in doc.ents:
    print(f"الكيان: {ent.text}, النوع: {ent.label_}")
```

### مثال 4: لوحة تحكم Streamlit
```python
import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(page_title="FSL Dashboard", layout="wide")
st.title("🇸🇦 لوحة التحكم - الدوري السعودي الفانتازي")

# الشريط الجانبي
st.sidebar.header("الإعدادات")
gameweek = st.sidebar.slider("اختر الجولة", 1, 38, 1)

# تحميل البيانات
predictions = load_predictions(gameweek)
df = pd.DataFrame(predictions)

# عرض الجدول
st.subheader("📊 تنبؤات اللاعبين")
st.dataframe(df, use_container_width=True)

# الرسم البياني
fig = px.bar(df, x='player_name', y='predicted_points', 
             title='النقاط المتوقعة للاعبين')
st.plotly_chart(fig, use_container_width=True)

# توصيات
st.subheader("🎯 التوصيات")
col1, col2, col3 = st.columns(3)
with col1:
    st.metric("أفضل لاعب", df.iloc[0]['player_name'], 
             f"+{df.iloc[0]['predicted_points']}")
```

---

## 📈 خطوات التطوير التفصيلية

### الأسبوع 1-2: الإعداد والبيانات
- [ ] إعداد البيئة
- [ ] جمع البيانات التاريخية
- [ ] تنظيف البيانات الأولية
- [ ] استكشاف البيانات (EDA)

### الأسبوع 3-4: هندسة الميزات
- [ ] إنشاء ميزات الحالة والأداء
- [ ] ميزات السلاسل الزمنية
- [ ] ميزات الصعوبة والمنهك
- [ ] اختيار أهم الميزات

### الأسبوع 5-6: النمذجة
- [ ] نموذج XGBoost أساسي
- [ ] نموذج LightGBM
- [ ] نموذج LSTM
- [ ] دمج النماذج (Ensemble)

### الأسبوع 7-8: التحسين
- [ ] خوارزمية اختيار الفريق الأمثل
- [ ] توصيات النقل
- [ ] اختيار الكابتن
- [ ] تحليل القوالب

### الأسبوع 9-10: التطبيق والواجهة
- [ ] بناء تطبيق Streamlit
- [ ] بناء API مع FastAPI
- [ ] قاعدة البيانات
- [ ] نظام التسجيل

### الأسبوع 11-12: النشر والتطوير
- [ ] الاختبارات
- [ ] النشر
- [ ] المراقبة
- [ ] التحسينات المستمرة

---

## 🔧 أوامر مهمة

```bash
# التثبيت والتجهيز
git clone https://github.com/bbasssel-beep/FSL-Fantasy-Saudi-League.git
cd FSL-Fantasy-Saudi-League
python -m venv venv
source venv/bin/activate  # macOS/Linux
venv\Scripts\activate     # Windows
pip install -r requirements.txt

# التطوير
python -m pytest tests/  # الاختبارات
streamlit run app/main.py  # تشغيل التطبيق
black . && flake8 .  # تنسيق الكود

# النشر
git add .
git commit -m "رسالة"
git push origin main
```

---

## 📚 موارد إضافية

### دورات تعليمية
- [Kaggle Learn](https://www.kaggle.com/learn) - التعلم الآلي
- [Fast.ai](https://www.fast.ai/) - التعلم العميق
- [DataCamp](https://www.datacamp.com/) - علم البيانات

### مكتبات ومشاريع مشابهة
- [fpl-optimizer](https://github.com/amosbastian/fpl-optimizer)
- [Fantasy-Premier-League](https://github.com/vaastav/Fantasy-Premier-League)
- [understat-py](https://github.com/karlson612/understat)

### المجتمعات
- Reddit: r/FantasyPL
- Discord: Fantasy Football Communities
- Twitter: #FPL #FantasyFootball

---

## 🤝 المساهمة

نرحب بالمساهمات! يرجى:
1. Fork المستودع
2. إنشاء فرع جديد (`git checkout -b feature/amazing-feature`)
3. Commit التغييرات (`git commit -m 'Add amazing feature'`)
4. Push إلى الفرع (`git push origin feature/amazing-feature`)
5. فتح Pull Request

---

## 📝 الترخيص

هذا المشروع مرخص تحت MIT License - انظر ملف [LICENSE](LICENSE) للتفاصيل.

---

## 📞 التواصل

- **GitHub**: [@bbasssel-beep](https://github.com/bbasssel-beep)
- **البريد الإلكتروني**: your-email@example.com
- **Twitter**: [@FSLFantasy](https://twitter.com)

---

## ⭐ شكراً!

إذا أعجبك المشروع، يرجى إضافة ⭐ Star!

**آخر تحديث**: أغسطس 2026
**الإصدار**: 1.0.0
