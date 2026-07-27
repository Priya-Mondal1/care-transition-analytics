import streamlit as st
from utils.helpers import load_css, footer

st.set_page_config(
    page_title="Care Transition Analytics",
    page_icon="🏥",
    layout="wide",
    initial_sidebar_state="expanded"
)

load_css()

st.logo("assets/logo.png")

st.markdown(
"""
# 🏥 Care Transition Efficiency & Placement Outcome Analytics

Select a page from the sidebar to begin.
"""
)