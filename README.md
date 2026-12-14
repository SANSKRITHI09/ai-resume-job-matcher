# AI-Powered Resume and Job Description Matcher

A beginner-friendly NLP application that compares resume text with a job description and highlights matching and missing skills.

## Features
- Paste resume and job description text.
- Upload TXT, PDF or DOCX resumes.
- TF-IDF and cosine similarity for text comparison.
- Skill extraction from a configurable keyword list.
- Matched skills, missing skills and skill coverage.

## Stack
Python, scikit-learn, Streamlit, PyPDF, python-docx.

## Run on Windows
```cmd
python -m venv .venv
.venv\\Scripts\\activate
python -m pip install -r requirements.txt
python -m streamlit run app.py
```

The similarity score is a text-matching aid, not a hiring decision or a measure of candidate ability. It can miss synonyms and context. Review results manually.
