import streamlit as st


def initialize_session_state():
    """Initialize all required session state variables."""
    if "jobs_df" not in st.session_state:
        st.session_state.jobs_df = None
    
    if "cover_doc" not in st.session_state:
        st.session_state.cover_doc = None
    
    if "last_error" not in st.session_state:
        st.session_state.last_error = ""
    
    if "raw_final" not in st.session_state:
        st.session_state.raw_final = ""
