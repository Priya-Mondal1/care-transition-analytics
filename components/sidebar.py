import streamlit as st

with st.sidebar:

    

    st.markdown("""
    <h2 style="text-align:center;color:white;">
    Care Transition
    </h2>
    """, unsafe_allow_html=True)

    st.caption("Outcome Analytics System")

    st.divider()

    st.success("Dataset Connected")

    st.success("Random Forest Loaded")

    st.info("Version 1.0")

    st.divider()

    st.markdown(
    """
    #### Navigation

    Use the menu above to explore
    analytics, KPIs and prediction.
    """
    )
    
    st.markdown("---")

st.markdown("""
<div style="text-align:center;
            color:gray;
            font-size:15px;">

© 2026 Care Transition Efficiency &
Placement Outcome Analytics

Department of Health & Human Services

</div>
""", unsafe_allow_html=True)