import streamlit as st
import pandas as pd
import plotly.express as px

from utils.data_loader import load_data
from utils.helpers import load_css, footer

# =====================================================
# PAGE CONFIG
# =====================================================

st.set_page_config(
    page_title="Exploratory Data Analysis",
    page_icon="📊",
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



# =====================================================
# PAGE TITLE
# =====================================================

st.title("📊 Exploratory Data Analysis")

st.markdown(
"""
Explore the Care Transition dataset using interactive filters,
descriptive statistics, and visual analytics.
"""
)

st.divider()

# =====================================================
# SIDEBAR
# =====================================================

st.sidebar.header("EDA Filters")

filtered_df = df.copy()

# ---------------- Date Filter ----------------

if "Date" in filtered_df.columns:

    min_date = filtered_df["Date"].min().date()
    max_date = filtered_df["Date"].max().date()

    date_range = st.sidebar.date_input(
        "Select Date Range",
        value=(min_date, max_date),
        min_value=min_date,
        max_value=max_date
    )

    if len(date_range) == 2:

        start_date, end_date = date_range

        filtered_df = filtered_df[
            (filtered_df["Date"] >= pd.Timestamp(start_date))
            &
            (filtered_df["Date"] <= pd.Timestamp(end_date))
        ]

# ---------------- Numeric Columns ----------------

numeric_cols = filtered_df.select_dtypes(include="number").columns.tolist()

# Remove Date if it accidentally appears
if "Date" in numeric_cols:
    numeric_cols.remove("Date")

# ---------------- Feature Filter ----------------

selected_features = st.sidebar.multiselect(
    "Select Features",
    options=numeric_cols,
    default=numeric_cols[:min(6, len(numeric_cols))]
)

# =====================================================
# OVERVIEW CARDS
# =====================================================

st.subheader("Dataset Overview")

missing_values = int(filtered_df.isna().sum().sum())

duplicates = int(filtered_df.duplicated().sum())

c1, c2, c3, c4 = st.columns(4)

c1.metric(
    "Records",
    f"{len(filtered_df):,}"
)

c2.metric(
    "Features",
    len(filtered_df.columns)
)

c3.metric(
    "Numeric Features",
    len(numeric_cols)
)

c4.metric(
    "Missing Values",
    missing_values
)

st.divider()

# =====================================================
# DATASET INFORMATION
# =====================================================

left, right = st.columns([2,1])

with left:

    st.subheader("Dataset Information")

    info = pd.DataFrame({
        "Column": filtered_df.columns,
        "Data Type": filtered_df.dtypes.astype(str),
        "Missing": filtered_df.isna().sum().values
    })

    st.dataframe(
        info,
        use_container_width=True,
        height=400
    )

with right:

    st.subheader("Quick Summary")

    st.info(
f"""
**Rows:** {len(filtered_df):,}

**Columns:** {len(filtered_df.columns)}

**Numeric Columns:** {len(numeric_cols)}

**Duplicate Rows:** {duplicates}

**Missing Values:** {missing_values}
"""
    )

st.divider()

# =====================================================
# DATA PREVIEW
# =====================================================

st.subheader("Dataset Preview")

search = st.text_input(
    "Search any value in the dataset"
)

preview = filtered_df.copy()

if search:

    preview = preview[
        preview.astype(str)
        .apply(
            lambda x:
            x.str.contains(
                search,
                case=False,
                na=False
            )
        )
        .any(axis=1)
    ]

st.dataframe(
    preview,
    use_container_width=True,
    height=450
)

st.download_button(
    "Download Filtered Dataset",
    data=preview.to_csv(index=False),
    file_name="Filtered_Care_Transition_Data.csv",
    mime="text/csv"
)

st.divider()

# =====================================================
# DESCRIPTIVE STATISTICS
# =====================================================

st.subheader("Descriptive Statistics")

if selected_features:

    st.dataframe(
        filtered_df[selected_features]
        .describe()
        .T,
        use_container_width=True
    )

else:

    st.warning(
        "Please select at least one numeric feature from the sidebar."
    )

st.divider()

# =====================================================
# MISSING VALUE ANALYSIS
# =====================================================

st.subheader("Missing Value Analysis")

missing_df = pd.DataFrame({
    "Feature": filtered_df.columns,
    "Missing Values": filtered_df.isnull().sum().values
})

missing_df["Missing Percentage"] = (
    missing_df["Missing Values"] / len(filtered_df) * 100
).round(2)

left, right = st.columns([2, 1])

with left:

    fig = px.bar(
        missing_df,
        x="Feature",
        y="Missing Values",
        color="Missing Percentage",
        template="plotly_white",
        color_continuous_scale="Blues"
    )

    fig.update_layout(
        height=450,
        xaxis_title="",
        yaxis_title="Missing Values"
    )

    st.plotly_chart(fig, use_container_width=True)

with right:

    st.dataframe(
        missing_df,
        use_container_width=True,
        height=450
    )

st.divider()

# =====================================================
# CORRELATION HEATMAP
# =====================================================

st.subheader("Correlation Heatmap")

if len(selected_features) >= 2:

    corr = filtered_df[selected_features].corr()

    fig = px.imshow(
        corr,
        text_auto=".2f",
        color_continuous_scale="RdBu_r",
        aspect="auto"
    )

    fig.update_layout(height=650)

    st.plotly_chart(
        fig,
        use_container_width=True
    )

else:

    st.info(
        "Select at least two numeric features from the sidebar."
    )

st.divider()

# =====================================================
# FEATURE DISTRIBUTION
# =====================================================

st.subheader("Feature Distribution")

distribution_feature = st.selectbox(
    "Select Feature",
    selected_features,
    key="distribution"
)

left, right = st.columns(2)

with left:

    hist = px.histogram(
        filtered_df,
        x=distribution_feature,
        nbins=30,
        marginal="box",
        template="plotly_white"
    )

    hist.update_layout(height=450)

    st.plotly_chart(
        hist,
        use_container_width=True
    )

with right:

    violin = px.violin(
        filtered_df,
        y=distribution_feature,
        box=True,
        points="outliers",
        template="plotly_white"
    )

    violin.update_layout(height=450)

    st.plotly_chart(
        violin,
        use_container_width=True
    )

st.divider()

# =====================================================
# BOXPLOT
# =====================================================

st.subheader("Outlier Detection")

box_feature = st.selectbox(
    "Select Feature",
    selected_features,
    key="box"
)

box = px.box(
    filtered_df,
    y=box_feature,
    points="outliers",
    template="plotly_white"
)

box.update_layout(height=500)

st.plotly_chart(
    box,
    use_container_width=True
)

# IQR Calculation

Q1 = filtered_df[box_feature].quantile(0.25)
Q3 = filtered_df[box_feature].quantile(0.75)

IQR = Q3 - Q1

lower = Q1 - 1.5 * IQR
upper = Q3 + 1.5 * IQR

outliers = filtered_df[
    (filtered_df[box_feature] < lower)
    |
    (filtered_df[box_feature] > upper)
]

st.info(
    f"Detected **{len(outliers)}** outliers in **{box_feature}** using the IQR method."
)

st.divider()

# =====================================================
# FEATURE RELATIONSHIP
# =====================================================

st.subheader("Relationship Between Features")

col1, col2 = st.columns(2)

x_feature = col1.selectbox(
    "X Axis",
    selected_features,
    key="x_axis"
)

y_options = [c for c in selected_features if c != x_feature]

if y_options:

    y_feature = col2.selectbox(
        "Y Axis",
        y_options,
        key="y_axis"
    )

    scatter = px.scatter(
    filtered_df,
    x=x_feature,
    y=y_feature,
    opacity=0.7,
    template="plotly_white"
)
    scatter.update_layout(height=500)

    st.plotly_chart(
        scatter,
        use_container_width=True
    )

    correlation = filtered_df[[x_feature, y_feature]].corr().iloc[0, 1]

    if pd.notna(correlation):
        st.success(
            f"Correlation between **{x_feature}** and **{y_feature}** is **{correlation:.3f}**"
        )

st.divider()

# =====================================================
# FEATURE COMPARISON
# =====================================================

st.subheader("Average Feature Comparison")

comparison = (
    filtered_df[selected_features]
    .mean()
    .sort_values(ascending=False)
    .reset_index()
)

comparison.columns = [
    "Feature",
    "Average"
]

fig = px.bar(
    comparison,
    x="Feature",
    y="Average",
    color="Average",
    template="plotly_white"
)

fig.update_layout(height=500)

st.plotly_chart(
    fig,
    use_container_width=True
)

st.divider()



# =====================================================
# TIME SERIES ANALYSIS
# =====================================================

if "Date" in filtered_df.columns:

    st.subheader("Time Series Analysis")

    ts_feature = st.selectbox(
        "Select Feature for Time Series",
        selected_features,
        key="ts_feature"
    )

    ts_df = filtered_df.sort_values("Date")

    fig = px.line(
        ts_df,
        x="Date",
        y=ts_feature,
        markers=True,
        template="plotly_white"
    )

    fig.update_layout(
        height=500,
        xaxis_title="Date",
        yaxis_title=ts_feature
    )

    st.plotly_chart(fig, use_container_width=True)

st.divider()

# =====================================================
# MONTHLY TREND ANALYSIS
# =====================================================

if "Date" in filtered_df.columns:

    st.subheader("Monthly Trend Analysis")

    monthly_df = filtered_df.copy()

    monthly_df["Month"] = (
        monthly_df["Date"]
        .dt.to_period("M")
        .astype(str)
    )

    monthly_feature = st.selectbox(
        "Select Feature",
        selected_features,
        key="monthly_feature"
    )

    monthly_summary = (
        monthly_df
        .groupby("Month")[monthly_feature]
        .mean()
        .reset_index()
    )

    fig = px.bar(
        monthly_summary,
        x="Month",
        y=monthly_feature,
        color=monthly_feature,
        template="plotly_white"
    )

    fig.update_layout(height=500)

    st.plotly_chart(fig, use_container_width=True)

st.divider()

# =====================================================
# TOP FEATURE SUMMARY
# =====================================================

st.subheader("Feature Performance Summary")

summary_df = pd.DataFrame({
    "Feature": selected_features,
    "Mean": filtered_df[selected_features].mean().values,
    "Median": filtered_df[selected_features].median().values,
    "Minimum": filtered_df[selected_features].min().values,
    "Maximum": filtered_df[selected_features].max().values,
    "Std Dev": filtered_df[selected_features].std().values
})

st.dataframe(
    summary_df.round(2),
    use_container_width=True
)

st.divider()

# =====================================================
# TOP FEATURES
# =====================================================

st.subheader("Top Features by Average Value")

top_features = (
    filtered_df[selected_features]
    .mean()
    .sort_values(ascending=False)
    .reset_index()
)

top_features.columns = [
    "Feature",
    "Average Value"
]

fig = px.bar(
    top_features,
    x="Feature",
    y="Average Value",
    color="Average Value",
    template="plotly_white"
)

fig.update_layout(height=500)

st.plotly_chart(
    fig,
    use_container_width=True
)

st.divider()

# =====================================================
# AUTOMATIC INSIGHTS
# =====================================================

st.subheader("Automatic Insights")

highest_mean = filtered_df[selected_features].mean().idxmax()
lowest_mean = filtered_df[selected_features].mean().idxmin()

highest_std = filtered_df[selected_features].std().idxmax()
lowest_std = filtered_df[selected_features].std().idxmin()

c1, c2 = st.columns(2)

with c1:

    st.success(f"""
### Highest Average

**{highest_mean}**

Average Value:
**{filtered_df[highest_mean].mean():,.2f}**
""")

    st.info(f"""
### Most Stable Feature

**{lowest_std}**

Standard Deviation:
**{filtered_df[lowest_std].std():,.2f}**
""")

with c2:

    st.warning(f"""
### Lowest Average

**{lowest_mean}**

Average Value:
**{filtered_df[lowest_mean].mean():,.2f}**
""")

    st.error(f"""
### Most Variable Feature

**{highest_std}**

Standard Deviation:
**{filtered_df[highest_std].std():,.2f}**
""")

st.divider()

# =====================================================
# DATA QUALITY REPORT
# =====================================================

st.subheader("Data Quality Report")

quality = pd.DataFrame({
    "Metric": [
        "Rows",
        "Columns",
        "Numeric Features",
        "Missing Values",
        "Duplicate Rows"
    ],
    "Value": [
        len(filtered_df),
        len(filtered_df.columns),
        len(numeric_cols),
        int(filtered_df.isna().sum().sum()),
        int(filtered_df.duplicated().sum())
    ]
})

st.dataframe(
    quality,
    use_container_width=True
)

st.divider()

# =====================================================
# DOWNLOAD REPORT
# =====================================================

st.subheader("Download Processed Dataset")

csv = filtered_df.to_csv(index=False)

st.download_button(
    label="Download CSV Report",
    data=csv,
    file_name="EDA_Processed_Data.csv",
    mime="text/csv"
)

st.divider()

footer()