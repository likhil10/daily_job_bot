import streamlit as st
from scraper import scrape_all_jobs
from ranker import rank_jobs
from ai_writer import generate_cover_letter

SKILLS = ["Java", "Spring", "AWS", "REST API", "SQL", "React", "JavaScript", "TypeScript", "Git"]

st.title("Daily AI-Powered Job Recommendations")

jobs = scrape_all_jobs()
ranked = rank_jobs(jobs, SKILLS)

for job in ranked:
    st.header(job['title'])
    st.write(f"[Apply here]({job['url']})")
    company = "Company"  # Placeholder
    if st.button(f"Generate Cover Letter for {job['title']}"):
        letter = generate_cover_letter(job['title'], company, SKILLS)
        st.text_area("Draft Cover Letter", letter, height=150)
    st.markdown("---")
