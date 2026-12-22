import streamlit as st


def header_home():
    st.markdown(
        """
        <div style="display:flex; flex-direction:column; align-items:center; justify-content:center; margin-bottom:30px; margin-top:30px">
            <h1 style="text-align:center; color:#E0E3FF; line-height:1.1;">ATTEND<span style="color:#8B93FF;">AI</span></h1>
            <p style="text-align:center; color:#AEB4D8;">AI-Powered Attendance Management</p>
        </div>
        """,
        unsafe_allow_html=True,
    )


def header_dashboard():
    st.markdown(
        """
        <div style="display:flex; align-items:center; justify-content:center; gap:10px; margin-bottom:1rem;">
            <h2 style="text-align:center; color:#5865F2;">ATTEND<span style="color:#8B93FF;">AI</span></h2>
        </div>
        """,
        unsafe_allow_html=True,
    )
