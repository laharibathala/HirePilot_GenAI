
import os
from dotenv import load_dotenv
from langchain_groq import ChatGroq
from langchain_core.prompts import ChatPromptTemplate

from services.rag_service import get_career_context

load_dotenv()


def match_resume_with_job(resume_text, job_description):

    api_key = os.getenv("GROQ_API_KEY")

    if not api_key:
        raise ValueError("GROQ_API_KEY not found in .env file")

    # Retrieve relevant career knowledge using RAG
    rag_query = f"""
    Compare a candidate's skills with this job description.
    Identify required skills, role expectations,
    relevant experience and skill gaps.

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
    You are an expert AI Job Matching Assistant.

    Compare the candidate's resume with the job description.

    Use the retrieved career knowledge as supporting
    reference material while performing the analysis.

    Analyze the following:

    1. Overall Match Score (0-100%)
    2. Matching Technical Skills
    3. Missing Technical Skills
    4. Relevant Experience Match
    5. Education Match
    6. Strengths for This Job
    7. Skill Gaps
    8. Recommendations to Improve Job Fit
    9. Final Hiring Readiness Assessment

    Important instructions:
    - Give an estimated match score based on available evidence.
    - Explain how the score was determined.
    - Do not invent candidate qualifications or experience.
    - Distinguish missing information from skills the candidate
      definitely does not have.
    - Be realistic and provide actionable recommendations.
    - Use career knowledge only as supporting context.
    - Prioritize the actual job description over general guidance.
    - Do not treat retrieved knowledge as proof of candidate skills.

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
