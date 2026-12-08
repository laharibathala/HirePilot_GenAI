
import os
from dotenv import load_dotenv
from langchain_groq import ChatGroq
from langchain_core.prompts import ChatPromptTemplate

from services.rag_service import get_career_context

load_dotenv()


def generate_interview_questions(resume_text, job_description, interview_type):

    api_key = os.getenv("GROQ_API_KEY")

    if not api_key:
        raise ValueError("GROQ_API_KEY not found in .env file")

    llm = ChatGroq(
        model="openai/gpt-oss-120b",
        temperature=0.4,
        api_key=api_key
    )

    rag_query = f"""
    Generate interview preparation knowledge for:
    Interview Type: {interview_type}
    Job Description: {job_description}
    Candidate Skills: {resume_text[:1500]}
    """

    career_context = get_career_context(rag_query, k=3)

    prompt = ChatPromptTemplate.from_template("""
    You are an experienced technical interviewer.

    Generate exactly 10 interview questions based on the
    candidate's actual resume and target job description.

    Interview Type: {interview_type}

    CAREER KNOWLEDGE:
    {career_context}

    IMPORTANT:
    - Do not invent candidate projects, internships or experience.
    - Ask questions suitable for a fresher.
    - Include technical, project-based and practical scenario questions.
    - Use the career knowledge only as supporting information.
    - Include easy, medium and challenging questions.
    - Number questions from 1 to 10.

    RESUME:
    {resume_text}

    JOB DESCRIPTION:
    {job_description}
    """)

    chain = prompt | llm

    response = chain.invoke({
        "resume_text": resume_text,
        "job_description": job_description,
        "interview_type": interview_type,
        "career_context": career_context
    })

    return response.content


def evaluate_interview_answer(question, candidate_answer, job_description):

    api_key = os.getenv("GROQ_API_KEY")

    if not api_key:
        raise ValueError("GROQ_API_KEY not found in .env file")

    llm = ChatGroq(
        model="openai/gpt-oss-120b",
        temperature=0.2,
        api_key=api_key
    )

    rag_query = f"""
    Interview Question: {question}
    Candidate Answer: {candidate_answer}
    Job Description: {job_description}
    """

    career_context = get_career_context(rag_query, k=3)

    prompt = ChatPromptTemplate.from_template("""
    You are an expert AI Interview Evaluator.

    Evaluate the candidate's answer for the target job role.

    CAREER KNOWLEDGE:
    {career_context}

    INTERVIEW QUESTION:
    {question}

    CANDIDATE ANSWER:
    {candidate_answer}

    JOB DESCRIPTION:
    {job_description}

    Evaluate using these sections:

    1. Score out of 10
    2. Answer Quality
    3. Technical Accuracy
    4. Strengths
    5. Missing Points
    6. Areas for Improvement
    7. Suggested Better Answer

    Instructions:
    - Be realistic, supportive and constructive.
    - Do not give high scores without evidence.
    - If the answer is empty or irrelevant, explain why.
    - Evaluate the answer, not the candidate's personality.
    - Do not assume skills or experience not demonstrated.
    """)

    chain = prompt | llm

    response = chain.invoke({
        "question": question,
        "candidate_answer": candidate_answer,
        "job_description": job_description,
        "career_context": career_context
    })

    return response.content
