import streamlit as st
import pandas as pd
import joblib


# =========================================================
# PAGE CONFIGURATION
# =========================================================

st.set_page_config(
    page_title="Student Performance Predictor",
    page_icon="🎓",
    layout="wide",
    initial_sidebar_state="collapsed"
)


# =========================================================
# CUSTOM CSS
# =========================================================

st.markdown("""
<style>

    /* Main background */
    .stApp {
        background:
            radial-gradient(circle at 10% 10%, rgba(99, 102, 241, 0.15), transparent 30%),
            radial-gradient(circle at 90% 20%, rgba(14, 165, 233, 0.12), transparent 30%),
            #0b1020;
        color: #f8fafc;
    }

    /* Main container */
    .block-container {
        max-width: 1100px;
        padding-top: 3rem;
        padding-bottom: 3rem;
    }

    /* Hero */
    .hero {
        text-align: center;
        padding: 30px 20px 35px 20px;
    }

    .hero-badge {
        display: inline-block;
        padding: 7px 15px;
        border-radius: 30px;
        background: rgba(99, 102, 241, 0.15);
        border: 1px solid rgba(129, 140, 248, 0.35);
        color: #a5b4fc;
        font-size: 14px;
        font-weight: 600;
        margin-bottom: 18px;
    }

    .hero-title {
        font-size: 48px;
        font-weight: 800;
        line-height: 1.1;
        margin: 0;
        background: linear-gradient(90deg, #ffffff, #a5b4fc, #67e8f9);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
    }

    .hero-subtitle {
        max-width: 720px;
        margin: 18px auto 0 auto;
        color: #94a3b8;
        font-size: 17px;
        line-height: 1.7;
    }

    /* Section title */
    .section-title {
        font-size: 25px;
        font-weight: 750;
        margin: 25px 0 8px 0;
        color: #f8fafc;
    }

    .section-description {
        color: #94a3b8;
        margin-bottom: 20px;
    }

    /* Cards */
    .info-card {
        background: rgba(15, 23, 42, 0.72);
        border: 1px solid rgba(148, 163, 184, 0.15);
        border-radius: 18px;
        padding: 22px;
        height: 100%;
        box-shadow: 0 15px 40px rgba(0, 0, 0, 0.18);
    }

    .card-icon {
        font-size: 28px;
        margin-bottom: 10px;
    }

    .card-title {
        font-size: 18px;
        font-weight: 700;
        color: #f8fafc;
        margin-bottom: 7px;
    }

    .card-text {
        color: #94a3b8;
        font-size: 14px;
        line-height: 1.6;
    }

    /* Prediction card */
    .prediction-card {
        text-align: center;
        padding: 32px 25px;
        margin-top: 25px;
        border-radius: 24px;
        background: linear-gradient(
            135deg,
            rgba(30, 41, 59, 0.95),
            rgba(15, 23, 42, 0.95)
        );
        border: 1px solid rgba(129, 140, 248, 0.25);
        box-shadow: 0 20px 60px rgba(0, 0, 0, 0.3);
    }

    .prediction-label {
        color: #94a3b8;
        font-size: 15px;
        margin-bottom: 8px;
    }

    .prediction-score {
        font-size: 58px;
        font-weight: 800;
        color: #67e8f9;
        margin: 0;
    }

    .prediction-category {
        display: inline-block;
        margin-top: 10px;
        padding: 8px 18px;
        border-radius: 30px;
        background: rgba(34, 197, 94, 0.12);
        color: #86efac;
        font-weight: 700;
    }

    /* Footer */
    .footer {
        text-align: center;
        color: #64748b;
        font-size: 13px;
        padding-top: 35px;
    }

    /* Buttons */
    .stButton > button {
        width: 100%;
        border-radius: 12px;
        height: 48px;
        border: 1px solid rgba(129, 140, 248, 0.35);
        background: linear-gradient(90deg, #6366f1, #0891b2);
        color: white;
        font-size: 16px;
        font-weight: 700;
        transition: 0.2s ease;
    }

    .stButton > button:hover {
        border-color: #a5b4fc;
        transform: translateY(-2px);
        box-shadow: 0 10px 25px rgba(99, 102, 241, 0.25);
    }

    /* Slider text */
    label {
        color: #cbd5e1 !important;
        font-weight: 600 !important;
    }

    /* Divider */
    hr {
        border-color: rgba(148, 163, 184, 0.12);
    }

</style>
""", unsafe_allow_html=True)


# =========================================================
# LOAD MODEL
# =========================================================

model = joblib.load("student_model.pkl")


# =========================================================
# HERO SECTION
# =========================================================

st.markdown("""
<div class="hero">

<div class="hero-badge">
🤖 Machine Learning Application
</div>

<h1 class="hero-title">
Student Performance Predictor
</h1>

<p class="hero-subtitle">
Predict a student's expected academic performance using
machine learning based on study habits, attendance,
previous scores, assignments and sleep patterns.
</p>

</div>
""", unsafe_allow_html=True)
# =========================================================
# INPUT SECTION
# =========================================================

st.markdown(
    '<div class="section-title">📊 Student Information</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="section-description">'
    'Adjust the values below to generate a personalized prediction.'
    '</div>',
    unsafe_allow_html=True
)


col1, col2 = st.columns(2)


with col1:

    study_hours = st.slider(
        "📚 Study Hours per Day",
        min_value=1.0,
        max_value=10.0,
        value=5.0,
        step=0.5
    )

    attendance = st.slider(
        "📝 Attendance (%)",
        min_value=50.0,
        max_value=100.0,
        value=75.0,
        step=1.0
    )

    previous_score = st.slider(
        "📈 Previous Exam Score",
        min_value=40.0,
        max_value=95.0,
        value=65.0,
        step=1.0
    )


with col2:

    assignments_completed = st.slider(
        "📋 Assignments Completed",
        min_value=2,
        max_value=10,
        value=7,
        step=1
    )

    sleep_hours = st.slider(
        "😴 Sleep Hours per Day",
        min_value=4.0,
        max_value=9.0,
        value=7.0,
        step=0.5
    )


st.write("")


# =========================================================
# PREDICTION
# =========================================================

if st.button("🔮 Predict Final Score"):

    input_data = pd.DataFrame({
        "study_hours": [study_hours],
        "attendance": [attendance],
        "previous_score": [previous_score],
        "assignments_completed": [assignments_completed],
        "sleep_hours": [sleep_hours]
    })

    prediction = model.predict(input_data)[0]

    prediction = max(0, min(100, prediction))

    # Determine category
    if prediction >= 85:
        category = "🌟 Excellent Performance"
        recommendation = (
            "Excellent academic indicators. Keep maintaining "
            "consistent study habits and attendance."
        )

    elif prediction >= 70:
        category = "👍 Good Performance"
        recommendation = (
            "You're on a good track. Increasing study consistency "
            "and maintaining attendance can improve your score."
        )

    elif prediction >= 50:
        category = "📚 Average Performance"
        recommendation = (
            "There is room for improvement. Focus on study hours, "
            "assignments and regular attendance."
        )

    else:
        category = "⚠️ Needs Improvement"
        recommendation = (
            "Consider increasing study time, improving attendance "
            "and completing more assignments."
        )


    # =====================================================
    # RESULT
    # =====================================================

    st.markdown(
        '<div class="prediction-card">'
        '<div class="prediction-label">Predicted Final Score</div>'
        f'<div class="prediction-score">{prediction:.2f}%</div>'
        f'<div class="prediction-category">{category}</div>'
        '</div>',
        unsafe_allow_html=True
    )


    st.write("")

    st.info(f"💡 **Recommendation:** {recommendation}")


# =========================================================
# HOW IT WORKS
# =========================================================

st.divider()

st.markdown(
    '<div class="section-title">⚙️ How It Works</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="section-description">'
    'The application follows a simple machine learning pipeline.'
    '</div>',
    unsafe_allow_html=True
)


c1, c2, c3 = st.columns(3)


with c1:
    st.markdown("""
    <div class="info-card">
        <div class="card-icon">📥</div>
        <div class="card-title">1. Input Data</div>
        <div class="card-text">
            Student academic and lifestyle information is
            collected through interactive controls.
        </div>
    </div>
    """, unsafe_allow_html=True)


with c2:
    st.markdown("""
    <div class="info-card">
        <div class="card-icon">🧠</div>
        <div class="card-title">2. ML Prediction</div>
        <div class="card-text">
            A Linear Regression model processes the input
            features and predicts the expected final score.
        </div>
    </div>
    """, unsafe_allow_html=True)


with c3:
    st.markdown("""
    <div class="info-card">
        <div class="card-icon">🎯</div>
        <div class="card-title">3. Result</div>
        <div class="card-text">
            The predicted score is displayed along with a
            performance category and recommendation.
        </div>
    </div>
    """, unsafe_allow_html=True)


# =========================================================
# MODEL INFORMATION
# =========================================================

st.write("")
st.divider()

st.markdown(
    '<div class="section-title">📌 Model Information</div>',
    unsafe_allow_html=True
)

m1, m2, m3 = st.columns(3)

with m1:
    st.metric("Algorithm", "Linear Regression")

with m2:
    st.metric("Training Records", "500")

with m3:
    st.metric("R² Score", "0.91")


# =========================================================
# FOOTER
# =========================================================

st.markdown("""
<div class="footer">
    Student Performance Predictor • Built with Python,
    Scikit-learn & Streamlit
</div>
""", unsafe_allow_html=True)