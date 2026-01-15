"""
Job Application Assistant - Main Streamlit Application

This is the entry point for the Job Application Assistant application.
It orchestrates the UI components and core functionality.
"""
import streamlit as st
from config.settings import settings
from core.agent import build_agent
from core.prompts import get_task_prompt
from services.document_processor import extract_text
from services.job_parser import extract_jobs_from_text, normalize_jobs
from services.document_generator import md_to_docx
from ui.state import initialize_session_state
from ui.components import (
    render_page_header,
    render_input_section,
    render_jobs_table,
    render_download_section,
)


def main():
    """Main application function."""
    # Initialize session state
    initialize_session_state()
    
    # Render page header and setup
    render_page_header()
    
    # Render input section and get user inputs
    uploaded, target_title, target_location, skills_hint = render_input_section()
    
    # Run button
    run_clicked = st.button("Run", type="primary", disabled=not uploaded)
    
    if run_clicked:
        st.session_state.last_error = ""
        st.session_state.raw_final = ""
        
        try:
            # Validate API keys
            if not settings.OPENAI_API_KEY:
                st.error("OPENAI_API_KEY not set. Please add it to your environment variables.")
                st.stop()
            
            if not settings.TAVILY_API_KEY:
                st.error("TAVILY_API_KEY not set. Please add it to your environment variables.")
                st.stop()
            
            # Extract resume text
            resume_text = extract_text(uploaded)
            
            # Build agent
            agent = build_agent()
            
            # Create task prompt
            task = get_task_prompt(
                resume_text,
                skills_hint,
                target_title,
                target_location,
                max_resume_length=settings.MAX_RESUME_LENGTH
            )
            
            # Prepare agent state
            state = {
                "messages": [{"role": "user", "content": task}],
                "files": {"cover_letters.md": ""},
            }
            
            # Run agent
            with st.spinner("Finding jobs and drafting cover letters..."):
                result = agent.invoke(state)
            
            # Extract results
            final_msgs = result.get("messages", [])
            final_text = (final_msgs[-1].content if final_msgs else "") or ""
            st.session_state.raw_final = final_text
            
            # Process cover letters
            files = result.get("files", {}) or {}
            cover_md = (files.get("cover_letters.md") or "").strip()
            st.session_state.cover_doc = md_to_docx(cover_md) if cover_md else None
            
            # Process jobs
            raw_jobs = extract_jobs_from_text(final_text)
            jobs_list = normalize_jobs(raw_jobs)
            st.session_state.jobs_df = pd.DataFrame(jobs_list) if jobs_list else None
            
            st.success("✅ Done. Results generated and saved.")
        
        except Exception as e:
            st.session_state.last_error = str(e)
            st.error(f"❌ Error: {e}")
    
    # Render results sections
    render_jobs_table(st.session_state.jobs_df)
    render_download_section(st.session_state.cover_doc)


if __name__ == "__main__":
    import pandas as pd
    main()
