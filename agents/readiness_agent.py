
import os
import json
import re

from dotenv import load_dotenv
from langchain_groq import ChatGroq
from langchain_core.prompts import ChatPromptTemplate

load_dotenv()


def evaluate_candidate_readiness(
    resume_analysis,
    job_match,
    skill_gap,
    learning_roadmap,
    interview_questions
):

    api_key = os.getenv("GROQ_API_KEY")

    if not api_key:
        raise ValueError("GROQ_API_KEY not found in .env file")

    llm = ChatGroq(
        model="openai/gpt-oss-120b",
        temperature=0.2,
        api_key=api_key
    )

    prompt = ChatPromptTemplate.from_template("""
You are an expert AI Career Readiness Evaluator.

Evaluate the candidate using the five AI-generated reports below.

SCORING RUBRIC:

1. Resume Quality: 0 to 20 points
   Evaluate resume structure, clarity, skills, projects and strengths.

2. Job Match: 0 to 25 points
   Evaluate how closely the resume matches the job requirements.

3. Technical Skills: 0 to 25 points
   Evaluate the candidate's demonstrated technical skills and
   the severity of identified skill gaps.

4. Learning Readiness: 0 to 15 points
   Evaluate the quality, relevance and actionability of the
   personalized learning roadmap.
   Do not assume the candidate has completed the roadmap.

5. Interview Preparation: 0 to 15 points
   Evaluate the relevance and coverage of the generated
   interview questions.
   Do not assume the candidate has answered them correctly.

IMPORTANT RULES:
- Give honest and evidence-based scores.
- Do not invent candidate qualifications or experience.
- Do not give full marks without sufficient evidence.
- Consider the target job requirements.
- Explain each score briefly.
- Overall score must be the sum of all five category scores.

Return ONLY valid JSON. Do not use Markdown or code fences.

Use exactly this JSON structure:

{{
    "scores": {{
        "resume_quality": 0,
        "job_match": 0,
        "technical_skills": 0,
        "learning_readiness": 0,
        "interview_preparation": 0
    }},
    "score_explanations": {{
        "resume_quality": "Explanation",
        "job_match": "Explanation",
        "technical_skills": "Explanation",
        "learning_readiness": "Explanation",
        "interview_preparation": "Explanation"
    }},
    "strengths": [
        "Strength 1",
        "Strength 2"
    ],
    "improvement_areas": [
        "Improvement area 1",
        "Improvement area 2"
    ],
    "recommendations": [
        "Recommendation 1",
        "Recommendation 2",
        "Recommendation 3"
    ]
}}

RESUME ANALYSIS REPORT:
{resume_analysis}

JOB MATCHING REPORT:
{job_match}

SKILL GAP REPORT:
{skill_gap}

LEARNING ROADMAP REPORT:
{learning_roadmap}

MOCK INTERVIEW REPORT:
{interview_questions}
""")

    chain = prompt | llm

    response = chain.invoke({
        "resume_analysis": resume_analysis,
        "job_match": job_match,
        "skill_gap": skill_gap,
        "learning_roadmap": learning_roadmap,
        "interview_questions": interview_questions
    })

    content = response.content

    if not isinstance(content, str):
        content = str(content)

    # Extract JSON if the model includes extra text
    content = content.strip()

    content = re.sub(
        r"^```(?:json)?\s*",
        "",
        content,
        flags=re.IGNORECASE
    )

    content = re.sub(r"\s*```$", "", content)

    json_match = re.search(r"\{.*\}", content, re.DOTALL)

    if not json_match:
        raise ValueError("AI evaluator did not return valid JSON.")

    data = json.loads(json_match.group())

    score_limits = {
        "resume_quality": 20,
        "job_match": 25,
        "technical_skills": 25,
        "learning_readiness": 15,
        "interview_preparation": 15
    }

    scores = data.get("scores", {})

    # Validate and normalize all category scores
    for category, maximum in score_limits.items():

        value = float(scores.get(category, 0))

        scores[category] = max(
            0,
            min(maximum, round(value))
        )

    # Calculate overall score from the five categories
    overall_score = sum(scores.values())

    data["scores"] = scores
    data["overall_score"] = overall_score

    # Determine readiness level using fixed thresholds
    if overall_score >= 85:
        readiness_level = "Excellent Readiness"
    elif overall_score >= 70:
        readiness_level = "Good Readiness"
    elif overall_score >= 50:
        readiness_level = "Moderate Readiness"
    else:
        readiness_level = "Needs Improvement"

    data["readiness_level"] = readiness_level

    # Ensure optional sections are lists
    for key in [
        "strengths",
        "improvement_areas",
        "recommendations"
    ]:
        if not isinstance(data.get(key), list):
            data[key] = []

    if not isinstance(data.get("score_explanations"), dict):
        data["score_explanations"] = {}

    return data
