
import os
from dotenv import load_dotenv
from langchain_groq import ChatGroq
from langchain_core.prompts import ChatPromptTemplate

load_dotenv()


def analyze_resume(resume_text):

    api_key = os.getenv("GROQ_API_KEY")

    if not api_key:
        raise ValueError(
            "GROQ_API_KEY not found in .env file"
        )

    # Updated Groq model
    llm = ChatGroq(
        model="openai/gpt-oss-120b",
        temperature=0.2,
        api_key=api_key
    )

    prompt = ChatPromptTemplate.from_template("""
    You are an expert AI Resume Analyzer.

    Analyze the following resume carefully.

    Provide the analysis using these sections:

    1. Professional Summary
    2. Technical Skills
    3. Key Strengths
    4. Weaknesses and Missing Skills
    5. Project Evaluation
    6. Suggestions for Improvement
    7. Overall Resume Feedback

    Give clear, practical and honest feedback.
    Do not invent qualifications or experience.

    Resume Content:
    {resume_text}
    """)

    chain = prompt | llm

    response = chain.invoke({
        "resume_text": resume_text
    })

    return response.content
