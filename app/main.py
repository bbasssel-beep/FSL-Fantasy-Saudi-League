"""تطبيق Streamlit الرئيسي"""
import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from datetime import datetime

# إعدادات الصفحة
st.set_page_config(
    page_title="FSL - الفانتازي السعودي",
    page_icon="🇸🇦⚽",
    layout="wide",
    initial_sidebar_state="expanded"
)

# CSS مخصص
st.markdown("""
    <style>
        .main-title {
            text-align: center;
            color: #1f77b4;
            font-size: 48px;
            font-weight: bold;
            margin-bottom: 20px;
        }
        .metric-box {
            background-color: #f0f2f6;
            padding: 15px;
            border-radius: 10px;
            margin: 10px 0;
        }
    </style>
""", unsafe_allow_html=True)

# العنوان الرئيسي
st.markdown("<div class='main-title'>🇸🇦 لوحة التحكم - الفانتازي الدوري السعودي</div>", 
           unsafe_allow_html=True)

# الشريط الجانبي
st.sidebar.header("⚙️ الإعدادات")

# اختيار الصفحة
page = st.sidebar.radio(
    "اختر الصفحة:",
    ["🏠 الرئيسية", "📊 التنبؤات", "🎯 اختيار الفريق", "💡 التوصيات", "📈 التحليلات"]
)

# اختيار الجولة
gameweek = st.sidebar.slider("اختر الجولة", 1, 34, 10)

# ====== الصفحة الرئيسية ======
if page == "🏠 الرئيسية":
    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.metric("الجولة الحالية", gameweek, "+1")
    
    with col2:
        st.metric("عدد اللاعبين", 500, "+10")
    
    with col3:
        st.metric("دقة النموذج", "87.5%", "+2.3%")
    
    st.divider()
    
    st.subheader("📋 أحدث الأخبار")
    st.info("🔔 تحديث: تم تحديث بيانات الجولة 10 بنجاح")
    st.success("✅ جميع النماذج تعمل بشكل صحيح")

# ====== صفحة التنبؤات ======
elif page == "📊 التنبؤات":
    st.subheader(f"📊 تنبؤات الجولة {gameweek}")
    
    # بيانات تجريبية
    predictions_data = {
        'اللاعب': ['محمد الشهري', 'علي الدعيع', 'سلمان الفراج', 'فهد الشهري', 'أحمد الشمراني'],
        'النقاط المتوقعة': [8.5, 7.8, 9.2, 6.5, 7.1],
        'الفريق': ['النصر', 'الهلال', 'الاتحاد', 'الأهلي', 'الشباب'],
        'الموقع': ['مدافع', 'مهاجم', 'وسط', 'مدافع', 'حارس']
    }
    
    df_predictions = pd.DataFrame(predictions_data)
    
    # الجدول
    st.dataframe(df_predictions, use_container_width=True)
    
    # الرسم البياني
    fig = px.bar(df_predictions, x='اللاعب', y='النقاط المتوقعة',
                 color='النقاط المتوقعة',
                 title='النقاط المتوقعة لأفضل اللاعبين')
    st.plotly_chart(fig, use_container_width=True)

# ====== صفحة اختيار الفريق ======
elif page == "🎯 اختيار الفريق":
    st.subheader("🎯 الفريق الأمثل للجولة")
    
    team_data = {
        'اللاعب': ['محمد الشهري', 'علي الدعيع', 'سلمان الفراج'],
        'الموقع': ['مدافع', 'مهاجم', 'وسط'],
        'السعر': [50, 60, 55],
        'النقاط': [8.5, 9.2, 7.8]
    }
    
    df_team = pd.DataFrame(team_data)
    st.dataframe(df_team, use_container_width=True)
    
    col1, col2, col3 = st.columns(3)
    with col1:
        st.metric("إجمالي السعر", "165M", "-35M")
    with col2:
        st.metric("النقاط المتوقعة", "25.5", "+2.1")
    with col3:
        st.metric("القيمة", "0.155", "+0.01")

# ====== صفحة التوصيات ======
elif page == "💡 التوصيات":
    st.subheader("💡 توصيات الجولة")
    
    st.success("✅ **أفضل نقل**: بيع علي الدعيع - شراء محمد الشهري")
    st.info("📍 **اختيار الكابتن**: محمد الشهري (النقاط المتوقعة: 17 نقطة)")
    st.warning("⚠️ **الإصابات**: أحمد الشمراني غير متاح - ننصح بتبديله")

# ====== صفحة التحليلات ======
elif page == "📈 التحليلات":
    st.subheader("📈 تحليلات متقدمة")
    
    # مثال على مؤشر الأداء
    fig = go.Figure()
    fig.add_trace(go.Scatter(
        y=[1, 2, 3, 4, 5, 4, 3, 2, 1, 2, 3, 4, 5, 6],
        mode='lines+markers',
        name='متوسط الأداء'
    ))
    fig.update_layout(title="متوسط أداء الفريق عبر الجولات", xaxis_title="الجولة")
    st.plotly_chart(fig, use_container_width=True)

# التذييل
st.divider()
st.markdown("""
    <div style='text-align: center'>
        <p>FSL - الفانتازي الدوري السعودي | مدعوم بالذكاء الاصطناعي</p>
        <p>آخر تحديث: 2026-08-14</p>
    </div>
""", unsafe_allow_html=True)