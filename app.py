import streamlit as st
from resume_parser import extract_text
from ai_analyzer import analyze_resume

st.set_page_config(
    page_title="AI Resume Analyzer",
    page_icon="📄",
    layout="wide"
)

st.title("📄 AI Resume Analyzer")

st.markdown("### Upload your resume and get AI-powered feedback")

uploaded_file = st.file_uploader(
    "Choose your resume",
    type=["pdf", "docx"]
)

job_role = st.selectbox(
    "Select the job role",
    [
        "Data Analyst",
        "Software Engineer",
        "Business Analyst",
        "Graphic Designer",
        "Marketing",
        "Other"
    ]
)

if st.button("Analyze Resume"):
    if uploaded_file is None:
        st.warning("⚠️ Please upload a resume.")
    else:
        st.success("✅ Resume uploaded successfully!")

        # Extract text from resume
        resume_text = extract_text(uploaded_file)

        st.subheader("Extracted Resume Text")

        st.text_area(
            "Resume Content",
            resume_text,
            height=250
        )

        # AI Analysis
        with st.spinner("🤖 AI is analyzing your resume..."):
            analysis = analyze_resume(resume_text, job_role)

        st.subheader("📊 AI Resume Analysis")

        st.markdown(analysis)