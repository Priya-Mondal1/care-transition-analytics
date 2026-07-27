import streamlit as st
import plotly.express as px
import plotly.graph_objects as go

from utils.data_loader import load_data
from utils.helpers import load_css, footer

# ---------------------------------------------------
# PAGE CONFIG
# ---------------------------------------------------

st.set_page_config(
    page_title="KPI Analytics",
    page_icon="📈",
    layout="wide"
)

load_css()

df = load_data()



# Header
# --------------------------------------------------

col1, col2 = st.columns([1, 6])

with col1:
    st.image("assets/logo.png", width=95)

with col2:

    st.markdown("""
    <h1 style='color:#0B4F8C;
               margin-bottom:0px;'>
    Care Transition Efficiency &
    Placement Outcome Analytics
    </h1>

    <h4 style='color:gray;
               margin-top:0px;'>
    Department of Health & Human Services
    </h4>
    """, unsafe_allow_html=True)
    
    


st.divider()

# --------------------------------------------------
# Banner
# --------------------------------------------------

st.image(
    "assets/banner.png",
    use_container_width=True
)

st.markdown("<br>", unsafe_allow_html=True)


st.title("📈 KPI Analytics")
st.caption("Monitor the operational performance of the Care Transition Pipeline.")

st.divider()

# ---------------------------------------------------
# REQUIRED KPIs
# ---------------------------------------------------

required = [
    "Transfer Efficiency Ratio",
    "Pipeline Throughput Rate",
    "Discharge Effectiveness Index",
    "Outcome Stability Score",
    "Backlog Accumulation Rate",
    "Net Daily Flow"
]

available = [c for c in required if c in df.columns]

if len(available) == 0:
    st.error("No engineered KPI columns were found in your dataset.")
    st.stop()

# ---------------------------------------------------
# KPI CARDS
# ---------------------------------------------------

st.subheader("Current KPI Status")

cols = st.columns(3)

for i, col in enumerate(available):

    value = df[col].dropna()

    if len(value):
        latest = round(value.iloc[-1], 2)
    else:
        latest = "N/A"

    cols[i % 3].metric(col, latest)

st.divider()

# ---------------------------------------------------
# KPI TREND
# ---------------------------------------------------

st.subheader("KPI Trend")

metric = st.selectbox(
    "Select KPI",
    available
)

if "Date" in df.columns:

    fig = px.line(
        df,
        x="Date",
        y=metric,
        markers=True,
        template="plotly_white"
    )

    fig.update_layout(height=450)

    st.plotly_chart(fig, use_container_width=True)

st.divider()

# ---------------------------------------------------
# KPI COMPARISON
# ---------------------------------------------------

st.subheader("Latest KPI Comparison")

latest = []

for col in available:

    latest.append(df[col].dropna().iloc[-1])

comparison = px.bar(
    x=available,
    y=latest,
    color=latest,
    template="plotly_white"
)

comparison.update_layout(height=450)

st.plotly_chart(comparison, use_container_width=True)

st.divider()

# ---------------------------------------------------
# MONTHLY KPI
# ---------------------------------------------------

if "Date" in df.columns:

    st.subheader("Monthly KPI Performance")

    monthly = df.copy()

    monthly["Month"] = monthly["Date"].dt.to_period("M").astype(str)

    monthly = (
        monthly.groupby("Month")[available]
        .mean(numeric_only=True)
        .reset_index()
    )

    selected = st.selectbox(
        "Monthly KPI",
        available,
        key="monthly"
    )

    fig = px.bar(
        monthly,
        x="Month",
        y=selected,
        color=selected,
        template="plotly_white"
    )

    st.plotly_chart(fig, use_container_width=True)

st.divider()

# ---------------------------------------------------
# HEATMAP
# ---------------------------------------------------

st.subheader("KPI Correlation")

corr = df[available].corr()

fig = px.imshow(
    corr,
    text_auto=True,
    color_continuous_scale="Blues"
)

st.plotly_chart(fig, use_container_width=True)

st.divider()

# ---------------------------------------------------
# GAUGE CHART
# ---------------------------------------------------

st.subheader("Transfer Efficiency Gauge")

if "Transfer Efficiency Ratio" in df.columns:

    value = df["Transfer Efficiency Ratio"].dropna().iloc[-1]

    fig = go.Figure(go.Indicator(

        mode="gauge+number",

        value=value,

        title={"text":"Transfer Efficiency"},

        gauge={
            "axis":{"range":[0,100]},
            "bar":{"color":"royalblue"},
            "steps":[
                {"range":[0,40],"color":"#F8D7DA"},
                {"range":[40,70],"color":"#FFF3CD"},
                {"range":[70,100],"color":"#D4EDDA"},
            ]
        }
    ))

    fig.update_layout(height=400)

    st.plotly_chart(fig,use_container_width=True)

st.divider()

# ---------------------------------------------------
# INSIGHTS
# ---------------------------------------------------

st.subheader("Operational Insights")

c1,c2=st.columns(2)

highest = max(latest)
lowest = min(latest)

best = available[latest.index(highest)]
worst = available[latest.index(lowest)]

c1.success(
    f"""
Best Performing KPI

**{best}**

Current Value: **{highest:.2f}**
"""
)

c2.warning(
    f"""
Needs Attention

**{worst}**

Current Value: **{lowest:.2f}**
"""
)

st.divider()

# ---------------------------------------------------
# SUMMARY TABLE
# ---------------------------------------------------

st.subheader("KPI Summary")

summary = df[available].describe().T

st.dataframe(summary, use_container_width=True)

footer()