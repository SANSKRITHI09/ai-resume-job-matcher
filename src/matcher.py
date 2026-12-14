import re
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

SKILL_KEYWORDS = ["python", "c++", "java", "sql", "excel", "power bi", "tableau", "pandas", "numpy", "scikit-learn", "machine learning", "deep learning", "natural language processing", "nlp", "tensorflow", "pytorch", "html", "css", "javascript", "react", "node.js", "mongodb", "git", "github", "linux", "computer networks", "cybersecurity", "iot", "arduino", "esp32", "data analysis", "data visualization", "statistics", "communication", "problem solving"]

def extract_skills(text: str, keywords=None) -> list[str]:
    found = []
    for skill in (keywords or SKILL_KEYWORDS):
        pattern = r"(?<![a-z0-9])" + re.escape(skill.lower()) + r"(?![a-z0-9])"
        if re.search(pattern, text.lower()):
            found.append(skill)
    return sorted(set(found))

def compare_text(resume: str, job_description: str) -> dict:
    if not resume.strip() or not job_description.strip():
        raise ValueError("Both resume and job description must contain text.")
    vectorizer = TfidfVectorizer(stop_words="english", ngram_range=(1, 2))
    matrix = vectorizer.fit_transform([resume, job_description])
    similarity = float(cosine_similarity(matrix[0:1], matrix[1:2])[0, 0])
    resume_skills, job_skills = set(extract_skills(resume)), set(extract_skills(job_description))
    matched, missing = sorted(resume_skills & job_skills), sorted(job_skills - resume_skills)
    return {"similarity": similarity, "matched_skills": matched, "missing_skills": missing,
            "skill_coverage": len(matched) / len(job_skills) if job_skills else 0.0,
            "resume_skills": sorted(resume_skills), "job_skills": sorted(job_skills)}
