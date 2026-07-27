import streamlit as st
import pandas as pd
import plotly.express as px

from utils.data_loader import load_data
from utils.helpers import load_css, footer

# =====================================================
# PAGE CONFIG
# =====================================================

st.set_page_config(
    page_title="Dashboard",
    page_icon="🏠",
    layout="wide"
)

load_css()

# =====================================================
# LOAD DATA
# =====================================================

df = load_data()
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



# =====================================
# =====================================================
# HEADER
# =====================================================

st.title(" Care Transition Efficiency & Placement Outcome Analytics")

st.markdown("""
Welcome to the **Care Transition Efficiency & Placement Outcome Analytics Dashboard**.

This dashboard provides a comprehensive overview of care transition performance,
operational efficiency, and placement outcomes through interactive visualizations
and key performance indicators.
""")

st.divider()

# =====================================================
# DATE FILTER
# =====================================================

if "Date" in df.columns:

    min_date = df["Date"].min()
    max_date = df["Date"].max()

    start_date, end_date = st.sidebar.date_input(
        "Select Date Range",
        [min_date, max_date]
    )

    filtered_df = df[
        (df["Date"] >= pd.to_datetime(start_date)) &
        (df["Date"] <= pd.to_datetime(end_date))
    ]

else:

    filtered_df = df.copy()

# =====================================================
# KPI SECTION
# =====================================================

st.subheader(" Key Performance Indicators")

latest = filtered_df.iloc[-1]

total_children = latest["Children apprehended and placed in CBP custody*"]

current_hhs = latest["Children in HHS Care"]

discharged = latest["Children discharged from HHS Care"]

throughput = latest["Pipeline Throughput Rate"]

col1, col2, col3, col4 = st.columns(4)

col1.metric(
    "CBP Custody",
    f"{total_children:,.0f}"
)

col2.metric(
    "HHS Care",
    f"{current_hhs:,.0f}"
)

col3.metric(
    "Discharged",
    f"{discharged:,.0f}"
)

col4.metric(
    "Throughput Rate",
    f"{throughput:.2f}"
)

st.divider()

# =====================================================
# DATASET SUMMARY
# =====================================================

st.subheader("Dataset Overview")

c1, c2, c3 = st.columns(3)

c1.metric(
    "Rows",
    len(filtered_df)
)

c2.metric(
    "Columns",
    filtered_df.shape[1]
)

c3.metric(
    "Missing Values",
    int(filtered_df.isna().sum().sum())
)

st.dataframe(
    filtered_df.head(),
    use_container_width=True
)

st.divider()

# =====================================================
# MONTHLY TREND ANALYSIS
# =====================================================

if "Date" in filtered_df.columns:

    st.subheader("Care Transition Trends Over Time")

    trend_columns = [
        "Children apprehended and placed in CBP custody",
        "Children in HHS Care",
        "Children discharged from HHS Care"
    ]

    available_trends = [
        col for col in trend_columns
        if col in filtered_df.columns
    ]

    trend_fig = px.line(
        filtered_df,
        x="Date",
        y=available_trends,
        template="plotly_white",
        markers=True
    )

    trend_fig.update_layout(
        height=500,
        xaxis_title="Date",
        yaxis_title="Children",
        legend_title=""
    )

    st.plotly_chart(
        trend_fig,
        use_container_width=True
    )

st.divider()

# =====================================================
# CARE TRANSITION COMPARISON
# =====================================================

st.subheader("Current Care Transition Status")

comparison_columns = [
    "Children apprehended and placed in CBP custody*",
    "Children in CBP custody",
    "Children transferred out of CBP custody",
    "Children in HHS Care",
    "Children discharged from HHS Care"
]

available_compare = [
    col for col in comparison_columns
    if col in filtered_df.columns
]

comparison_df = pd.DataFrame({
    "Stage": available_compare,
    "Children": [latest[col] for col in available_compare]
})

bar_fig = px.bar(
    comparison_df,
    x="Stage",
    y="Children",
    color="Children",
    text="Children",
    template="plotly_white"
)

bar_fig.update_layout(
    height=500,
    xaxis_title="Pipeline Stage",
    yaxis_title="Children"
)

st.plotly_chart(
    bar_fig,
    use_container_width=True
)

st.divider()

# =====================================================
# PIPELINE METRICS
# =====================================================

st.subheader("Pipeline Performance Metrics")

metric_columns = [
    "Transfer Efficiency Ratio",
    "Discharge Effectiveness Index",
    "Pipeline Throughput Rate",
    "Backlog Accumulation Rate",
    "Net Daily Flow"
]

available_metrics = [
    col for col in metric_columns
    if col in filtered_df.columns
]

metric_df = pd.DataFrame({
    "Metric": available_metrics,
    "Value": [latest[col] for col in available_metrics]
})

metric_fig = px.bar(
    metric_df,
    x="Metric",
    y="Value",
    color="Value",
    text="Value",
    template="plotly_white"
)

metric_fig.update_layout(
    height=500,
    xaxis_title="Metric",
    yaxis_title="Value"
)

st.plotly_chart(
    metric_fig,
    use_container_width=True
)

st.divider()

# =====================================================
# DISTRIBUTION ANALYSIS
# =====================================================

st.subheader("Distribution of Discharges")

hist = px.histogram(
    filtered_df,
    x="Children discharged from HHS Care",
    nbins=25,
    template="plotly_white"
)

hist.update_layout(
    height=450
)

st.plotly_chart(
    hist,
    use_container_width=True
)

st.divider()

# =====================================================
# SCATTER ANALYSIS
# =====================================================

st.subheader("HHS Care vs Discharged Children")

scatter = px.scatter(
    filtered_df,
    x="Children in HHS Care",
    y="Children discharged from HHS Care",
    template="plotly_white"
)

scatter.update_layout(
    height=500
)

st.plotly_chart(
    scatter,
    use_container_width=True
)

st.divider()


# =====================================================
# RECENT DATA
# =====================================================

st.subheader("Recent Records")

st.dataframe(
    filtered_df.tail(10),
    use_container_width=True
)

st.divider()

# =====================================================
# OPERATIONAL INSIGHTS
# =====================================================

st.subheader("Operational Insights")

highest_stage = comparison_df.loc[
    comparison_df["Children"].idxmax(),
    "Stage"
]

lowest_stage = comparison_df.loc[
    comparison_df["Children"].idxmin(),
    "Stage"
]

avg_discharge = filtered_df[
    "Children discharged from HHS Care"
].mean()

current_discharge = latest[
    "Children discharged from HHS Care"
]

col1, col2 = st.columns(2)

with col1:

    st.success(f"""
### Highest Volume Stage

**{highest_stage}**

Current Count: **{comparison_df['Children'].max():,.0f}**
""")

    st.info(f"""
### Average Discharges

**{avg_discharge:,.0f}**
""")

with col2:

    st.warning(f"""
### Lowest Volume Stage

**{lowest_stage}**

Current Count: **{comparison_df['Children'].min():,.0f}**
""")

    if current_discharge >= avg_discharge:

        st.success(
            "Current discharge performance is above the historical average."
        )

    else:

        st.error(
            "Current discharge performance is below the historical average."
        )

st.divider()

# =====================================================
# PERFORMANCE STATUS
# =====================================================

st.subheader("Overall Performance")

throughput = latest["Pipeline Throughput Rate"]

transfer_efficiency = latest["Transfer Efficiency Ratio"]

discharge_efficiency = latest["Discharge Effectiveness Index"]

c1, c2, c3 = st.columns(3)

c1.metric(
    "Pipeline Throughput",
    f"{throughput:.2f}"
)

c2.metric(
    "Transfer Efficiency",
    f"{transfer_efficiency:.2f}"
)

c3.metric(
    "Discharge Effectiveness",
    f"{discharge_efficiency:.2f}"
)

if throughput >= filtered_df["Pipeline Throughput Rate"].mean():

    st.success("Overall pipeline performance is healthy.")

else:

    st.warning("Pipeline efficiency can be improved.")

st.divider()

# =====================================================
# DOWNLOAD DATA
# =====================================================

st.subheader("Export Filtered Dataset")

csv = filtered_df.to_csv(index=False)

st.download_button(
    label="Download Filtered Dataset",
    data=csv,
    file_name="Care_Transition_Filtered_Data.csv",
    mime="text/csv"
)

st.divider()

# =====================================================
# DASHBOARD SUMMARY
# =====================================================

st.subheader("Dashboard Summary")

st.info(
    """
This dashboard provides a comprehensive overview of the care transition
process by combining operational KPIs, interactive visualizations,
pipeline monitoring, and historical trends. It helps stakeholders
track performance, identify bottlenecks, and support informed
decision-making using data-driven insights.
"""
)

st.divider()

footer()