import pandas as pd
import streamlit as st


@st.cache_data
def load_data():

    import pandas as pd

    df = pd.read_csv(
        "data/Care_Transition_Feature_Engineered.csv"
    )

    df.columns = (
        df.columns
        .str.strip()
        .str.replace("\n"," ",regex=False)
    )

    if "Date" in df.columns:

        df["Date"] = pd.to_datetime(
            df["Date"],
            errors="coerce"
        )

    for col in df.columns:

        if col == "Date":
            continue

        if df[col].dtype == object:

            cleaned = (
                df[col]
                .astype(str)
                .str.replace(",","",regex=False)
            )

            converted = pd.to_numeric(
                cleaned,
                errors="coerce"
            )

            if converted.notna().sum() > len(df)*0.8:

                df[col]=converted

    return df