
from services.resume_parser import extract_resume_text

with open("sample_resume.pdf", "rb") as file:
    resume_text = extract_resume_text(file)

print("\n========== EXTRACTED RESUME TEXT ==========\n")
print(resume_text)
