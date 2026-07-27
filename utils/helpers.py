import streamlit as st


def load_css():

    with open("assets/style.css") as f:

        st.markdown(
            f"<style>{f.read()}</style>",
            unsafe_allow_html=True
        )


def section(title):

    st.markdown(f"## {title}")


def footer():

    st.markdown(
        """
        <div class="footer">

        © 2026 Care Transition Efficiency & Placement Outcome Analytics

        </div>
        """,
        unsafe_allow_html=True
    )