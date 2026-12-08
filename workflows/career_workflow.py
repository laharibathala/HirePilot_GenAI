from typing import TypedDict

from langgraph.graph import StateGraph, END

from agents.resume_agent import analyze_resume
from agents.job_matching_agent import match_resume_with_job
from agents.skill_gap_agent import analyze_skill_gaps
from agents.learning_roadmap_agent import generate_learning_roadmap
from agents.mock_interview_agent import generate_interview_questions

class CareerState(TypedDict):
    resume_text: str
    job_description: str

    resume_analysis: str
    job_match: str
    skill_gap: str
    learning_roadmap: str
    interview_questions: str

def resume_analysis_node(state: CareerState):
    result = analyze_resume(state["resume_text"])

    return {
        "resume_analysis": result
    }

def job_matching_node(state: CareerState):
    result = match_resume_with_job(
        state["resume_text"],
        state["job_description"]
    )

    return {
        "job_match": result
    }

def skill_gap_node(state: CareerState):
    result = analyze_skill_gaps(
        state["resume_text"],
        state["job_description"]
    )

    return {
        "skill_gap": result
    }

def learning_roadmap_node(state: CareerState):
    result = generate_learning_roadmap(
        state["resume_text"],
        state["job_description"]
    )

    return {
        "learning_roadmap": result
    }

def mock_interview_node(state: CareerState):
    result = generate_interview_questions(
        state["resume_text"],
        state["job_description"],
        "Mixed"
    )

    return {
        "interview_questions": result
    }


# ------- WORKFLOWS------------

# Create workflow
workflow = StateGraph(CareerState)

# Add all five agents as nodes
workflow.add_node("resume_analysis", resume_analysis_node)
workflow.add_node("job_matching", job_matching_node)
workflow.add_node("skill_gap", skill_gap_node)
workflow.add_node("learning_roadmap", learning_roadmap_node)
workflow.add_node("mock_interview", mock_interview_node)

# Define workflow sequence
workflow.set_entry_point("resume_analysis")

workflow.add_edge("resume_analysis", "job_matching")
workflow.add_edge("job_matching", "skill_gap")
workflow.add_edge("skill_gap", "learning_roadmap")
workflow.add_edge("learning_roadmap", "mock_interview")
workflow.add_edge("mock_interview", END)

# Compile workflow
career_app = workflow.compile()