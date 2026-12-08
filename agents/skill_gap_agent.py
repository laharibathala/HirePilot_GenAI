
import os
from dotenv import load_dotenv
from langchain_groq import ChatGroq
from langchain_core.prompts import ChatPromptTemplate

from services.rag_service import get_career_context

load_dotenv()


def analyze_skill_gaps(resume_text, job_description):

    api_key = os.getenv("GROQ_API_KEY")

    if not api_key:
        raise ValueError("GROQ_API_KEY not found in .env file")

    # Retrieve relevant career knowledge using RAG
    rag_query = f"""
    Identify the technical skills, proficiency levels,
    and competencies required for this job role.
    Find relevant skill development guidance.

    Job Description:
    {job_description}
    """

    career_context = get_career_context(
        query=rag_query,
        k=3
    )

    # Initialize Groq LLM
    llm = ChatGroq(
        model="openai/gpt-oss-120b",
        temperature=0.2,
        api_key=api_key
    )

    prompt = ChatPromptTemplate.from_template("""
    You are an expert AI Skill Gap Analysis Agent.

    Analyze the candidate's resume against the job description.

    Use retrieved career knowledge as supporting reference material.

    Provide the analysis in these sections:

    1. Existing Skills
    2. Skills That Need Improvement
    3. Missing Skills
    4. Skill Gap Analysis Table

    For each skill, mention:
    - Skill name
    - Current level (Beginner, Intermediate, Advanced, or Unknown)
    - Required level
    - Priority (High, Medium, Low)

    5. Top 5 Skills to Learn First
    6. Recommended Learning Resources
    7. Practical Projects to Improve Skills
    8. Overall Skill Gap Summary

    Important Instructions:
    - Use only evidence from the resume to assess existing skills.
    - Do not assume the candidate knows a skill.
    - Mark skills as Unknown if evidence is insufficient.
    - Use career knowledge to guide recommendations,
      not to invent candidate qualifications.
    - Prioritize the actual job description.
    - Give practical recommendations for a fresher.
    - Explain everything clearly.

    RETRIEVED CAREER KNOWLEDGE:
    {career_context}

    CANDIDATE RESUME:
    {resume_text}

    JOB DESCRIPTION:
    {job_description}
    """)

    chain = prompt | llm

    response = chain.invoke({
        "resume_text": resume_text,
        "job_description": job_description,
        "career_context": career_context
    })

    return response.content
