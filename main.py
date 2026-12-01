import streamlit as st
import pandas as pd
from resume_parser import ResumeParser
from skill_extractor import SkillExtractor
from matcher import ResumeMatcher
from scoring import ScoringSystem
from utils import extract_experience, extract_education

st.set_page_config(page_title="AI Resume Screening System", layout="wide")

st.title("🤖 AI Resume Screening System")
st.markdown("### Intelligent Resume Ranking using NLP & Machine Learning")

parser = ResumeParser()
extractor = SkillExtractor()
matcher = ResumeMatcher()
scorer = ScoringSystem()

uploaded_files = st.file_uploader(
    "Upload Resumes (PDF/DOCX)",
    type=["pdf", "docx"],
    accept_multiple_files=True
)
job_description = st.text_area("Enter Job Description")

if st.button("Analyze Resumes"):

    if uploaded_files and job_description:
        results = []

        for file in uploaded_files:
            text = parser.extract_text(file)
            skills = extractor.extract_skills(text)
            score = matcher.compute_similarity(text, job_description)
            experience = extract_experience(text)
            education = extract_education(text)

            results.append({
                "Candidate": file.name,
                "Score (%)": score,
                "Skills": ", ".join(skills),
                "Experience (Years)": experience,
                "Education": ", ".join(education)
            })

        ranked_df = scorer.rank_candidates(results)

        st.success("Analysis Completed ✅")
        st.dataframe(ranked_df)

        csv = ranked_df.to_csv(index=False)
        st.download_button(
            label="Download Results as CSV",
            data=csv,
            file_name="resume_ranking.csv",
            mime="text/csv"
        )

    else:
        st.warning("Please upload resumes and enter job description.")
