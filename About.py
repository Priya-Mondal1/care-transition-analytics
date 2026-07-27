import streamlit as st

from utils.helpers import load_css, footer

# =====================================================
# PAGE CONFIG
# =====================================================

st.set_page_config(
    page_title="About",
    page_icon="ℹ️",
    layout="wide"
)

load_css()

# =====================================================
# HEADER
# =====================================================

st.title("ℹ️ About the Project")

st.markdown("""
This dashboard provides a comprehensive analysis of the **Care Transition Efficiency & Placement Outcomes**
using interactive visualizations, key performance indicators, and machine learning-based prediction.
""")

st.divider()

# =====================================================
# PROJECT OVERVIEW
# =====================================================

st.header("📌 Project Overview")

st.write("""
The project focuses on analyzing the flow of children through different stages of the care transition process.
It helps monitor operational performance, identify bottlenecks, evaluate pipeline efficiency, and predict future discharge outcomes using machine learning.
""")

st.divider()

# =====================================================
# PROBLEM STATEMENT
# =====================================================

st.header("🎯 Problem Statement")

st.write("""
Organizations responsible for child care transitions require accurate monitoring of operational performance.
Traditional reporting methods make it difficult to identify inefficiencies and forecast future placement outcomes.
This dashboard provides data-driven insights that support informed decision-making.
""")

st.divider()

# =====================================================
# OBJECTIVES
# =====================================================

st.header("🎯 Project Objectives")

col1, col2 = st.columns(2)

with col1:

    st.markdown("""
- Analyze historical care transition data
- Monitor operational KPIs
- Detect bottlenecks in the transition pipeline
- Improve decision-making through analytics
""")

with col2:

    st.markdown("""
- Predict future discharge outcomes
- Visualize trends using interactive charts
- Provide actionable operational insights
- Support evidence-based planning
""")

st.divider()

# =====================================================
# MACHINE LEARNING
# =====================================================

st.header("🤖 Machine Learning Model")

st.write("""
The prediction module uses a **Random Forest Regressor** trained on historical care transition data.
The model estimates the expected number of children discharged from HHS Care based on operational indicators.
""")

st.divider()

# =====================================================
# DASHBOARD FEATURES
# =====================================================

st.header("📊 Dashboard Modules")

features = {
    "Dashboard": "Project overview and key metrics",
    "EDA": "Exploratory data analysis and visualization",
    "KPI Analytics": "Performance indicators and trend analysis",
    "Pipeline Analysis": "Care transition pipeline monitoring",
    "Prediction": "Machine learning-based forecasting",
    "About": "Project documentation and information"
}

for module, description in features.items():

    st.markdown(f"**{module}** — {description}")

st.divider()

# =====================================================
# TECHNOLOGIES
# =====================================================

st.header("🛠️ Technologies Used")

tech1, tech2, tech3 = st.columns(3)

with tech1:

    st.markdown("""
**Programming**
- Python
- Pandas
- NumPy
""")

with tech2:

    st.markdown("""
**Visualization**
- Streamlit
- Plotly
""")

with tech3:

    st.markdown("""
**Machine Learning**
- Scikit-learn
- Random Forest Regressor
- Joblib
""")

st.divider()

# =====================================================
# DATASET
# =====================================================

st.header("📂 Dataset")

st.write("""
The dataset contains operational metrics related to the care transition process,
including custody, transfers, care population, discharge outcomes, and engineered performance indicators.
""")

st.divider()

# =====================================================
# CONCLUSION
# =====================================================

st.header("✅ Conclusion")

st.write("""
This dashboard demonstrates how data analytics and machine learning can support operational decision-making.
By combining interactive visualizations with predictive analytics, stakeholders can better monitor performance,
identify areas for improvement, and make informed planning decisions.
""")

st.divider()

footer()