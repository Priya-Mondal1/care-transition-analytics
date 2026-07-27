import streamlit as st
import pandas as pd
import numpy as np
import joblib
import plotly.express as px

from utils.data_loader import load_data
from utils.helpers import load_css, footer

# =====================================================
# PAGE CONFIG
# =====================================================

st.set_page_config(
    page_title="Prediction",
    page_icon="🤖",
    layout="wide"
)

load_css()

# =====================================================
# LOAD DATA
# =====================================================

df = load_data()

# =====================================================
# LOAD MODEL
# =====================================================

MODEL_PATH = "models/Best_Care_Transition_Model.pkl"
model = joblib.load(MODEL_PATH)



# =====================================================
# HEADER
# =====================================================

st.title("🤖 Care Transition Prediction")

st.markdown("""
Predict the expected number of **Children discharged from HHS Care**
using the trained Random Forest model.
""")

st.divider()

# =====================================================
# TARGET
# =====================================================

TARGET = "Children discharged from HHS Care"

feature_columns = [
    "Children apprehended and placed in CBP custody*",
    "Children in CBP custody",
    "Children transferred out of CBP custody",
    "Children in HHS Care",
    "Transfer Efficiency Ratio",
    "Discharge Effectiveness Index",
    "Pipeline Throughput Rate",
    "Backlog Accumulation Rate",
    "Net Daily Flow"
]

numeric_features = feature_columns

st.subheader("Enter Feature Values")

input_data = {}

col1, col2 = st.columns(2)

for i, feature in enumerate(numeric_features):

    default = float(df[feature].median())

    if i % 2 == 0:

        with col1:

            input_data[feature] = st.number_input(

                feature,

                value=default,

                format="%.2f"

            )

    else:

        with col2:

            input_data[feature] = st.number_input(

                feature,

                value=default,

                format="%.2f"

            )

st.divider()




# =====================================================
# PREDICTION
# =====================================================

st.subheader("Prediction")

input_df = pd.DataFrame(
    [[input_data[col] for col in feature_columns]],
    columns=feature_columns
)

prediction = None

if st.button("Predict Discharged Children"):

    try:

        prediction = model.predict(input_df)[0]

        prediction = max(0, prediction)

        st.success(
            f"Predicted Children Discharged from HHS Care: {prediction:,.0f}"
        )

        st.divider()

        # ---------------------------------------------
        # COMPARISON WITH HISTORICAL DATA
        # ---------------------------------------------

        historical_mean = df[TARGET].mean()
        historical_max = df[TARGET].max()
        historical_min = df[TARGET].min()

        c1, c2, c3 = st.columns(3)

        c1.metric(
            "Predicted",
            f"{prediction:,.0f}"
        )

        c2.metric(
            "Historical Average",
            f"{historical_mean:,.0f}"
        )

        c3.metric(
            "Historical Maximum",
            f"{historical_max:,.0f}"
        )

        st.divider()

        # ---------------------------------------------
        # HISTORICAL COMPARISON CHART
        # ---------------------------------------------

        comparison = pd.DataFrame({

            "Category":[
                "Prediction",
                "Average",
                "Maximum",
                "Minimum"
            ],

            "Children":[
                prediction,
                historical_mean,
                historical_max,
                historical_min
            ]

        })

        fig = px.bar(

            comparison,

            x="Category",

            y="Children",

            color="Category",

            text="Children",

            template="plotly_white"

        )

        fig.update_layout(
            height=450
        )

        st.plotly_chart(
            fig,
            use_container_width=True
        )

        st.divider()

        # ---------------------------------------------
        # FEATURE IMPORTANCE
        # ---------------------------------------------

        if hasattr(model, "feature_importances_"):

            importance = pd.DataFrame({

                "Feature":input_df.columns,

                "Importance":model.feature_importances_

            })

            importance = importance.sort_values(

                "Importance",

                ascending=False

            )

            st.subheader("Feature Importance")

            fig = px.bar(

                importance.head(10),

                x="Importance",

                y="Feature",

                orientation="h",

                color="Importance",

                template="plotly_white"

            )

            fig.update_layout(
                height=500
            )

            st.plotly_chart(
                fig,
                use_container_width=True
            )

    except Exception as e:

        st.error(str(e))
        
        
        # =====================================================
# PREDICTION INSIGHTS
# =====================================================

        st.subheader("Prediction Insights")

        if prediction >= historical_mean:

            st.success(
                """
### Positive Forecast

The predicted number of children discharged is above the historical average.

This indicates improved care transition performance if operational
conditions remain consistent.
"""
            )

        else:

            st.warning(
                """
### Below Historical Average

The predicted discharge count is below the historical average.

Review the current pipeline stages and investigate possible delays
or bottlenecks.
"""
            )

        st.divider()

# =====================================================
# PERFORMANCE STATUS
# =====================================================

        st.subheader("Performance Indicator")

        if prediction >= historical_max * 0.95:

            st.success("🟢 Excellent Expected Performance")

        elif prediction >= historical_mean:

            st.info("🔵 Good Expected Performance")

        elif prediction >= historical_mean * 0.75:

            st.warning("🟠 Moderate Expected Performance")

        else:

            st.error("🔴 Performance Needs Attention")

        st.divider()

# =====================================================
# PREDICTION SUMMARY
# =====================================================

        st.subheader("Prediction Summary")

        summary = pd.DataFrame({

            "Metric":[

                "Predicted Value",

                "Historical Average",

                "Historical Minimum",

                "Historical Maximum"

            ],

            "Value":[

                round(prediction,2),

                round(historical_mean,2),

                round(historical_min,2),

                round(historical_max,2)

            ]

        })

        st.dataframe(

            summary,

            use_container_width=True

        )

        st.divider()

# =====================================================
# DOWNLOAD REPORT
# =====================================================

        st.subheader("Download Prediction Report")

        report = pd.DataFrame({

            "Prediction":[prediction],

            "Historical Average":[historical_mean],

            "Historical Minimum":[historical_min],

            "Historical Maximum":[historical_max]

        })

        csv = report.to_csv(index=False)

        st.download_button(

            label="Download Prediction Report",

            data=csv,

            file_name="Prediction_Report.csv",

            mime="text/csv"

        )

        st.divider()

footer()