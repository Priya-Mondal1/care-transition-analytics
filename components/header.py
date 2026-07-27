import streamlit as st

def show_header():

    col1, col2 = st.columns([1,6])

    with col1:
        st.image("assets/logo.png", width=120)

    with col2:
        st.markdown("""
        <div style="padding-top:10px;">
            <h1 style="color:#0B4F8C;
                       margin-bottom:0;">
                Care Transition Efficiency &
                Placement Outcome Analytics
            </h1>

            <h4 style="color:#5A5A5A;
                       margin-top:0;">
                Department of Health & Human Services
            </h4>
        </div>
        """, unsafe_allow_html=True)

    st.image(
        "assets/banner.png",
        use_container_width=True
    )

    st.markdown("<br>", unsafe_allow_html=True)