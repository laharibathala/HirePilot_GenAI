
import os
from dotenv import load_dotenv
from langchain_groq import ChatGroq
from langchain_core.prompts import ChatPromptTemplate

from services.rag_service import get_career_context

load_dotenv()


def generate_learning_roadmap(resume_text, job_description):

    api_key = os.getenv("GROQ_API_KEY")

    if not api_key:
        raise ValueError("GROQ_API_KEY not found in .env file")

    # Retrieve relevant learning knowledge using RAG
    rag_query = f"""
    Find learning topics, technical skills,
    practical exercises, and career preparation
    recommendations for this job role.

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
        temperature=0.3,
        api_key=api_key
    )

    prompt = ChatPromptTemplate.from_template("""
    You are an expert AI Career Learning Roadmap Agent.

    Create a personalized learning roadmap by comparing
    the candidate's resume with the target job description.

    Use retrieved career knowledge as supporting
    learning guidance.

    Include these sections:

    1. Candidate Skill Assessment
    2. Learning Goals
    3. Personalized Learning Roadmap

    Divide the roadmap into 4 weeks.

    For each week provide:
    - Topics to learn
    - Concepts to understand
    - Hands-on practice tasks
    - Mini project or assignment
    - Expected outcome

    4. Recommended Free Learning Resources
    5. Practical Portfolio Projects
    6. Daily Study Schedule (2 hours per day)
    7. Final Job Readiness Checklist

    Important Instructions:
    - Prioritize skills required by the job description.
    - Use resume evidence to assess existing skills.
    - Do not repeat skills already demonstrated
      unless they need improvement.
    - Do not assume the candidate knows a skill
      without evidence.
    - Use retrieved knowledge for learning guidance,
      not as proof of candidate proficiency.
    - Keep the roadmap realistic for a fresher.
    - Include practical assignments, not just theory.
    - Explain everything clearly.
    - Make the four-week plan achievable in 2 hours daily.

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
