import streamlit as st


def footer_home():
    st.markdown(
        """
        <div style="margin-top:2rem; display:flex; justify-content:center;">
            <p style="font-weight:bold; color:white;">Developed by Pranav Kharad</p>
        </div>
        """,
        unsafe_allow_html=True,
    )


def footer_dashboard():
    st.markdown(
        """
        <div style="margin-top:2rem; display:flex; justify-content:center;">
            <p style="font-weight:bold; color:black;">Developed by Pranav Kharad</p>
        </div>
        """,
        unsafe_allow_html=True,
    )
