import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go

from utils.data_loader import load_data
from utils.helpers import load_css, footer

# =====================================================
# PAGE CONFIG
# =====================================================

st.set_page_config(
    page_title="Pipeline Analysis",
    page_icon="🔄",
    layout="wide"
)

load_css()

df = load_data()

# =====================================================
# HEADER
# =====================================================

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



st.title("🔄 Care Transition Pipeline Analysis")

st.markdown("""
Analyze the movement of children through each stage of the care transition pipeline.
Identify bottlenecks, monitor throughput, and evaluate operational performance.
""")

st.divider()

# =====================================================
# PIPELINE STAGES
# =====================================================

pipeline_cols = [
    "Children apprehended and placed in CBP custody*",
    "Children referred to ORR",
    "Children in HHS Care",
    "Children discharged from HHS Care"
]

available_cols = [c for c in pipeline_cols if c in df.columns]

if len(available_cols) < 2:
    st.error("Pipeline columns not found in the dataset.")
    st.stop()

latest = {}

for col in available_cols:
    latest[col] = df[col].dropna().iloc[-1]

# =====================================================
# KPI CARDS
# =====================================================

st.subheader("Current Pipeline Status")

cols = st.columns(len(available_cols))

for i, col in enumerate(available_cols):

    cols[i].metric(
        col,
        f"{latest[col]:,.0f}"
    )

st.divider()

# =====================================================
# PIPELINE OVERVIEW
# =====================================================

pipeline_df = pd.DataFrame({

    "Stage": available_cols,

    "Children": [latest[c] for c in available_cols]

})

st.subheader("Pipeline Overview")

fig = px.bar(

    pipeline_df,

    x="Stage",

    y="Children",

    color="Children",

    text="Children",

    template="plotly_white"

)

fig.update_layout(

    height=500,

    xaxis_title="Pipeline Stage",

    yaxis_title="Children"

)

st.plotly_chart(

    fig,

    use_container_width=True

)

st.divider()

# =====================================================
# FUNNEL ANALYSIS
# =====================================================

st.subheader("Pipeline Funnel")

fig = px.funnel(

    pipeline_df,

    x="Children",

    y="Stage",

    template="plotly_white"

)

fig.update_layout(height=600)

st.plotly_chart(

    fig,

    use_container_width=True

)

st.divider()

# =====================================================
# STAGE PERCENTAGE
# =====================================================

st.subheader("Stage Distribution")

fig = px.pie(

    pipeline_df,

    values="Children",

    names="Stage",

    hole=0.5

)

fig.update_layout(height=550)

st.plotly_chart(

    fig,

    use_container_width=True

)

st.divider()



# =====================================================
# MONTHLY PIPELINE TREND
# =====================================================

if "Date" in df.columns:

    st.subheader("Monthly Pipeline Trend")

    monthly_df = df.copy()

    monthly_df["Month"] = (
        monthly_df["Date"]
        .dt.to_period("M")
        .astype(str)
    )

    metric = st.selectbox(
        "Select Pipeline Metric",
        available_cols
    )

    monthly_summary = (
        monthly_df
        .groupby("Month")[metric]
        .mean()
        .reset_index()
    )

    fig = px.line(
        monthly_summary,
        x="Month",
        y=metric,
        markers=True,
        template="plotly_white"
    )

    fig.update_layout(height=500)

    st.plotly_chart(fig, use_container_width=True)

st.divider()

# =====================================================
# SANKEY DIAGRAM
# =====================================================

st.subheader("Pipeline Flow")

source = list(range(len(available_cols)-1))
target = list(range(1, len(available_cols)))

values = []

for i in range(len(available_cols)-1):

    values.append(
        min(
            latest[available_cols[i]],
            latest[available_cols[i+1]]
        )
    )

fig = go.Figure(go.Sankey(

    arrangement="snap",

    node=dict(

        pad=20,

        thickness=25,

        line=dict(color="gray", width=1),

        label=available_cols,

        color="#2563EB"

    ),

    link=dict(

        source=source,

        target=target,

        value=values,

        color="rgba(37,99,235,0.35)"

    )

))

fig.update_layout(height=600)

st.plotly_chart(fig, use_container_width=True)

st.divider()

# =====================================================
# STAGE TRANSITION ANALYSIS
# =====================================================

st.subheader("Stage Transition Analysis")

transition = []

for i in range(len(available_cols)-1):

    current = latest[available_cols[i]]
    nxt = latest[available_cols[i+1]]

    percentage = (nxt/current)*100 if current else 0

    transition.append({

        "From":available_cols[i],

        "To":available_cols[i+1],

        "Retention (%)":round(percentage,2),

        "Loss":current-nxt

    })

transition_df = pd.DataFrame(transition)

st.dataframe(
    transition_df,
    use_container_width=True
)

st.divider()

# =====================================================
# BOTTLENECK ANALYSIS
# =====================================================

st.subheader("Bottleneck Detection")

largest_loss = transition_df["Loss"].max()

bottleneck = transition_df.loc[
    transition_df["Loss"].idxmax()
]

c1,c2 = st.columns(2)

with c1:

    st.warning(f"""

### Highest Drop

**{bottleneck['From']}**

↓

**{bottleneck['To']}**

Loss of **{largest_loss:,.0f}** children.

""")

with c2:

    fig = px.bar(

        transition_df,

        x="From",

        y="Loss",

        color="Loss",

        template="plotly_white"

    )

    fig.update_layout(height=350)

    st.plotly_chart(
        fig,
        use_container_width=True
    )

st.divider()

# =====================================================
# PIPELINE HEALTH
# =====================================================

st.subheader("Pipeline Health Indicators")

health = []

for row in transition:

    if row["Retention (%)"] >= 90:
        status = "Excellent"

    elif row["Retention (%)"] >= 75:
        status = "Good"

    elif row["Retention (%)"] >= 60:
        status = "Moderate"

    else:
        status = "Needs Attention"

    health.append(status)

health_df = transition_df.copy()

health_df["Status"] = health

st.dataframe(
    health_df,
    use_container_width=True
)

st.divider()


# =====================================================
# PIPELINE PERFORMANCE SCORECARD
# =====================================================

st.subheader("📊 Pipeline Performance Scorecard")

scorecard = []

for i in range(len(available_cols)):

    values = df[available_cols[i]].dropna()

    scorecard.append({
        "Stage": available_cols[i],
        "Current": values.iloc[-1],
        "Average": round(values.mean(), 2),
        "Minimum": values.min(),
        "Maximum": values.max(),
        "Std Dev": round(values.std(), 2)
    })

scorecard_df = pd.DataFrame(scorecard)

st.dataframe(
    scorecard_df,
    use_container_width=True
)

st.divider()

# =====================================================
# INTERACTIVE STAGE COMPARISON
# =====================================================

st.subheader("📈 Stage Performance Comparison")

compare_stage = st.multiselect(
    "Select Pipeline Stages",
    available_cols,
    default=available_cols
)

if compare_stage:

    compare_df = (
        df[compare_stage]
        .mean()
        .sort_values(ascending=False)
        .reset_index()
    )

    compare_df.columns = [
        "Pipeline Stage",
        "Average Children"
    ]

    fig = px.bar(
        compare_df,
        x="Pipeline Stage",
        y="Average Children",
        color="Average Children",
        template="plotly_white",
        text="Average Children"
    )

    fig.update_layout(height=500)

    st.plotly_chart(
        fig,
        use_container_width=True
    )

st.divider()

# =====================================================
# PIPELINE EFFICIENCY
# =====================================================

st.subheader("📉 Pipeline Efficiency")

efficiency = []

for i in range(len(available_cols)-1):

    start = latest[available_cols[i]]
    end = latest[available_cols[i+1]]

    value = (end/start)*100 if start else 0

    efficiency.append(value)

overall_efficiency = sum(efficiency)/len(efficiency)

gauge = go.Figure(go.Indicator(

    mode="gauge+number",

    value=overall_efficiency,

    title={"text":"Overall Pipeline Efficiency (%)"},

    gauge={
        "axis":{"range":[0,100]},
        "bar":{"color":"#2563EB"},
        "steps":[
            {"range":[0,50],"color":"#FECACA"},
            {"range":[50,75],"color":"#FDE68A"},
            {"range":[75,100],"color":"#BBF7D0"}
        ]
    }

))

gauge.update_layout(height=450)

st.plotly_chart(
    gauge,
    use_container_width=True
)

st.divider()

# =====================================================
# EXECUTIVE INSIGHTS
# =====================================================

st.subheader("💡 Executive Insights")

highest_stage = max(latest, key=latest.get)
lowest_stage = min(latest, key=latest.get)

col1, col2 = st.columns(2)

with col1:

    st.success(f"""
### Highest Volume Stage

**{highest_stage}**

Current Count:

**{latest[highest_stage]:,.0f}**
""")

    st.info(f"""
### Average Pipeline Efficiency

**{overall_efficiency:.2f}%**
""")

with col2:

    st.warning(f"""
### Lowest Volume Stage

**{lowest_stage}**

Current Count:

**{latest[lowest_stage]:,.0f}**
""")

    if overall_efficiency >= 90:

        st.success("Pipeline performance is Excellent.")

    elif overall_efficiency >= 75:

        st.info("Pipeline performance is Good.")

    elif overall_efficiency >= 60:

        st.warning("Pipeline performance is Moderate.")

    else:

        st.error("Pipeline requires attention.")

st.divider()

# =====================================================
# RECOMMENDATIONS
# =====================================================

st.subheader("📋 Operational Recommendations")

recommendations = []

for row in transition:

    if row["Retention (%)"] < 75:

        recommendations.append(
            f"Improve transition from **{row['From']}** to **{row['To']}** "
            f"(Retention: {row['Retention (%)']}%)."
        )

if recommendations:

    for rec in recommendations:

        st.warning(rec)

else:

    st.success(
        "All pipeline transitions are performing within the expected range."
    )

st.divider()

# =====================================================
# DOWNLOAD REPORT
# =====================================================

st.subheader("📥 Export Pipeline Report")

csv = scorecard_df.to_csv(index=False)

st.download_button(
    "Download Pipeline Report",
    csv,
    "Pipeline_Analysis_Report.csv",
    "text/csv"
)

st.divider()



footer()