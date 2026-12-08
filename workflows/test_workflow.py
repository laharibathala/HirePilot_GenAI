
print("HirePilot Workflow Test Started!")

from services.resume_parser import extract_resume_text
from workflows.career_workflow import career_app

# Resume PDF path
resume_path = "data/sample_resume.pdf"

# Extract resume text
with open(resume_path, "rb") as file:
    resume_text = extract_resume_text(file)

# Job Description
job_description = """
Junior Data Scientist

Required Skills:
Python, SQL, Pandas, NumPy, Statistics,
Scikit-learn, Machine Learning, Deep Learning,
NLP, Power BI, Git and GitHub.

Responsibilities:
Data cleaning, EDA, building ML models,
data visualization and communicating insights.

Experience: 0-1 years.
Location: Hyderabad.
"""

# Create initial workflow state
initial_state = {
    "resume_text": resume_text,
    "job_description": job_description,
    "resume_analysis": "",
    "job_match": "",
    "skill_gap": "",
    "learning_roadmap": "",
    "interview_questions": ""
}

print("Running all five AI agents...")

# Execute LangGraph workflow
result = career_app.invoke(initial_state)

# Display results
print("\n===== RESUME ANALYSIS =====")
print(result["resume_analysis"])

print("\n===== JOB MATCHING =====")
print(result["job_match"])

print("\n===== SKILL GAP ANALYSIS =====")
print(result["skill_gap"])

print("\n===== LEARNING ROADMAP =====")
print(result["learning_roadmap"])

print("\n===== MOCK INTERVIEW QUESTIONS =====")
print(result["interview_questions"])

print("\nHirePilot Workflow Completed!")
