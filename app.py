import streamlit as st
from src.matcher import compare_text
from src.document_reader import read_uploaded_file

st.set_page_config(page_title="AI Resume & Job Matcher", page_icon="🧩", layout="wide")
st.title("AI-Powered Resume & Job Matcher")
st.write("Compare resume content with a job description using NLP and skill matching.")
st.warning("Educational tool only. The score is not a hiring recommendation and does not measure actual ability.")
upload = st.file_uploader("Upload resume (TXT, PDF or DOCX)", type=["txt", "pdf", "docx"])
resume_default = ""
if upload:
    try:
        resume_default = read_uploaded_file(upload)
        if not resume_default.strip(): st.error("No readable text found. Scanned PDFs may require OCR.")
    except Exception as exc: st.error(f"Could not read file: {exc}")
resume = st.text_area("Resume text", value=resume_default, height=250)
job = st.text_area("Job description", height=250)
if st.button("Analyze match", type="primary", use_container_width=True):
    try:
        result = compare_text(resume, job)
        c1, c2 = st.columns(2)
        c1.metric("Text similarity", f"{result['similarity']:.1%}")
        c2.metric("Required skill coverage", f"{result['skill_coverage']:.1%}")
        left, right = st.columns(2)
        left.subheader("Matched skills")
        left.success(" · ".join(result["matched_skills"]) or "No matches detected")
        right.subheader("Missing listed skills")
        right.warning(" · ".join(result["missing_skills"]) or "No listed gaps detected")
        with st.expander("All detected skills"):
            st.write({"Resume": result["resume_skills"], "Job description": result["job_skills"]})
    except ValueError as exc: st.error(str(exc))
