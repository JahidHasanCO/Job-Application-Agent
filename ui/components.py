"""Reusable UI components for Streamlit application."""
import streamlit as st
import pandas as pd


def render_page_header():
    """Render the main page header and configuration."""
    st.set_page_config(page_title="Job Application Assistant", page_icon="💼", layout="wide")
    st.title("💼 Job Application Assistant")


def render_input_section():
    """Render the input section with resume upload and job preferences."""
    c0, c1, c2 = st.columns([2, 1, 1])
    
    with c0:
        uploaded = st.file_uploader("Upload your resume (PDF/DOCX/TXT)", type=["pdf", "docx", "txt"])
    
    with c1:
        target_title = st.text_input("Target title", "Senior Machine Learning Engineer")
    
    with c2:
        target_location = st.text_input("Target location(s)", "Dhaka OR Remote")
    
    skills_hint = st.text_area(
        "Add/override skills (optional)",
        "",
        placeholder="Python, PyTorch, LLMs, RAG, Azure, vLLM, FastAPI",
    )
    
    return uploaded, target_title, target_location, skills_hint


def render_jobs_table(jobs_df):
    """
    Render the jobs results table with clickable links.
    
    Args:
        jobs_df: DataFrame containing job listings
    """
    st.header("Jobs")
    
    if jobs_df is None or jobs_df.empty:
        st.write("No jobs to show yet.")
        return
    
    df = jobs_df.copy()
    
    def as_link(u: str) -> str:
        u = u if isinstance(u, str) else ""
        return f'<a href="{u}" target="_blank">Apply</a>' if u else "—"
    
    if "link" in df.columns:
        df["link"] = df["link"].apply(as_link)
    
    cols = [c for c in ["company", "title", "location", "link", "Good Match"] if c in df.columns]
    df = df[cols]
    
    st.write(df.to_html(escape=False, index=False), unsafe_allow_html=True)


def render_download_section(cover_doc):
    """
    Render the download section for generated documents.
    
    Args:
        cover_doc: Binary content of cover letters DOCX file
    """
    st.header("Download")
    
    if cover_doc:
        st.download_button(
            "Download cover_letters.docx",
            data=cover_doc,
            file_name="cover_letters.docx",
            mime="application/vnd.openxmlformats-officedocument.wordprocessingml.document",
            key="dl_cover_letters",
        )
    else:
        st.caption("Cover letters not produced yet.")
