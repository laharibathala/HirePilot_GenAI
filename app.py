
import streamlit as st
from dotenv import load_dotenv

# Resume parser
from services.resume_parser import extract_resume_text

# AI Agents
from agents.resume_agent import analyze_resume
from agents.job_matching_agent import match_resume_with_job
from agents.skill_gap_agent import analyze_skill_gaps
from agents.learning_roadmap_agent import generate_learning_roadmap
from agents.mock_interview_agent import generate_interview_questions
from agents.readiness_agent import evaluate_candidate_readiness

# LangGraph workflow
from workflows.career_workflow import career_app

# PDF Report
from services.report_generator import generate_career_report_pdf

from agents.mock_interview_agent import (
    generate_interview_questions,
    evaluate_interview_answer
)

load_dotenv()


# --------------------------------------------------
# PAGE CONFIGURATION
# --------------------------------------------------

st.set_page_config(
    page_title="HirePilot AI",
    page_icon="🚀",
    layout="wide"
)


# --------------------------------------------------
# CUSTOM CSS
# --------------------------------------------------

st.markdown(
    """
    <style>
    .block-container {
        padding-top: 2rem;
        padding-bottom: 2rem;
        max-width: 1200px;
    }

    h1, h2, h3 {
        font-weight: 700;
    }

    [data-testid="stSidebar"] {
        border-right: 1px solid rgba(128,128,128,0.2);
    }

    div.stButton > button {
        width: 100%;
        border-radius: 8px;
        font-weight: 600;
        padding: 0.55rem;
    }

    [data-testid="stMetric"] {
        background-color: rgba(128,128,128,0.08);
        padding: 15px;
        border-radius: 10px;
    }

    .footer {
        text-align: center;
        color: gray;
        font-size: 14px;
        padding: 15px;
    }
    </style>
    """,
    unsafe_allow_html=True
)


# --------------------------------------------------
# SESSION STATE
# --------------------------------------------------

if "career_results" not in st.session_state:
    st.session_state.career_results = None

if "readiness_report" not in st.session_state:
    st.session_state.readiness_report = None


# --------------------------------------------------
# COMMON FUNCTIONS
# --------------------------------------------------

def get_resume_text(uploaded_file):

    if uploaded_file is None:
        return None

    uploaded_file.seek(0)

    resume_text = extract_resume_text(uploaded_file)

    if not resume_text or not resume_text.strip():
        raise ValueError(
            "Could not extract text from the uploaded PDF."
        )

    return resume_text


def validate_inputs(uploaded_file, job_description=None):

    if uploaded_file is None:
        st.warning("Please upload your resume PDF.")
        return False

    if job_description is not None and not job_description.strip():
        st.warning("Please enter a Job Description.")
        return False

    return True


def run_independent_agent(
    uploaded_file,
    agent_function,
    button_label,
    job_description=None
):

    if not validate_inputs(uploaded_file, job_description):
        return

    try:

        with st.spinner("AI Agent is analyzing your information..."):

            resume_text = get_resume_text(uploaded_file)

            if job_description is not None:
                result = agent_function(
                    resume_text,
                    job_description
                )
            else:
                result = agent_function(resume_text)

        st.success(f"{button_label} completed successfully!")

        st.subheader("📊 AI Analysis Results")

        st.markdown(str(result))

    except Exception as e:
        st.error(f"Error: {str(e)}")


def display_report(title, content):

    with st.expander(title, expanded=True):

        if content:
            st.markdown(str(content))
        else:
            st.info("No report available.")


def display_pdf_upload(key):

    return st.file_uploader(
        "Upload Your Resume (PDF)",
        type=["pdf"],
        key=key
    )


def display_job_description(key):

    return st.text_area(
        "Enter Job Description (JD)",
        height=220,
        placeholder="Paste the complete job description here...",
        key=key
    )


# --------------------------------------------------
# SIDEBAR NAVIGATION
# --------------------------------------------------

with st.sidebar:

    st.title("🚀 HirePilot AI")

    st.caption("Agentic Career & Interview Copilot")

    st.divider()

    page = st.radio(
        "Navigation",
        [
            "Home",
            "Resume Analyzer",
            "Job Matching",
            "Skill Gap Analysis",
            "Learning Roadmap",
            "Mock Interview",
            "AI Career Copilot"
        ]
    )

    st.divider()

    st.caption("Powered by Generative AI")


# --------------------------------------------------
# HOME PAGE
# --------------------------------------------------

if page == "Home":

    st.title("🚀 HirePilot AI")

    st.subheader("Agentic Career & Interview Copilot")

    st.markdown("## Welcome to HirePilot AI 👋")

    st.write(
        """
        HirePilot AI is an intelligent career assistant designed
        to help candidates prepare for their dream jobs.

        Upload your resume and receive AI-powered career insights.
        """
    )

    st.divider()

    st.header("✨ Key Features")

    col1, col2 = st.columns(2)

    with col1:
        st.markdown(
            """
            - 📄 Resume Analyzer
            - 🎯 Job Matching
            - 📊 Skill Gap Analysis
            - 📚 Personalized Learning Roadmap
            """
        )

    with col2:
        st.markdown(
            """
            - 🎤 AI Mock Interview
            - 🤖 Multi-Agent AI Workflow
            - 📈 Candidate Readiness Score
            - 📥 Download Career Report
            """
        )

    st.divider()

    st.header("⚙️ How It Works")

    steps = [
        "Upload your resume PDF.",
        "Enter your target Job Description.",
        "AI Agents analyze your resume.",
        "Identify matching and missing skills.",
        "Generate a personalized learning roadmap.",
        "Prepare for technical interviews.",
        "Get your Candidate Readiness Score and report."
    ]

    for i, step in enumerate(steps, start=1):
        st.write(f"**{i}.** {step}")

    st.success(
        "Choose any feature from the sidebar to get started."
    )


# --------------------------------------------------
# RESUME ANALYZER
# --------------------------------------------------

elif page == "Resume Analyzer":

    st.title("📄 AI Resume Analyzer")

    st.write(
        "Upload your resume to extract its content "
        "and receive AI-powered feedback."
    )

    uploaded_file = display_pdf_upload("resume_analyzer_pdf")

    st.caption("200MB per file • PDF")

    if st.button("📄 Analyze My Resume"):

        run_independent_agent(
            uploaded_file,
            analyze_resume,
            "Resume Analysis"
        )


# --------------------------------------------------
# JOB MATCHING
# --------------------------------------------------

elif page == "Job Matching":

    st.title("🎯 AI Job Matching")

    st.write(
        "Compare your resume with a target job description."
    )

    st.write(
        "The Job Matching Agent identifies your matching skills, "
        "relevant experience and job suitability."
    )

    st.divider()

    uploaded_file = display_pdf_upload("job_matching_pdf")

    job_description = display_job_description("job_matching_jd")

    if st.button("🎯 Match My Resume"):

        run_independent_agent(
            uploaded_file,
            match_resume_with_job,
            "Job Matching",
            job_description
        )


# --------------------------------------------------
# SKILL GAP ANALYSIS
# --------------------------------------------------

elif page == "Skill Gap Analysis":

    st.title("📊 AI Skill Gap Analysis")

    st.write(
        "Identify the technical and professional skills "
        "you need to improve for your target job role."
    )

    st.write(
        "The Skill Gap Analysis Agent compares your existing "
        "skills with the requirements of your target job."
    )

    st.divider()

    uploaded_file = display_pdf_upload("skill_gap_pdf")

    job_description = display_job_description("skill_gap_jd")

    if st.button("📊 Analyze Skill Gaps"):

        run_independent_agent(
            uploaded_file,
            analyze_skill_gaps,
            "Skill Gap Analysis",
            job_description
        )


# --------------------------------------------------
# LEARNING ROADMAP
# --------------------------------------------------

elif page == "Learning Roadmap":

    st.title("📚 Personalized Learning Roadmap")

    st.write(
        "Get a structured learning plan based on your "
        "existing skills and the requirements of your target job."
    )

    st.write(
        "The Learning Roadmap Agent recommends topics "
        "and learning steps to help you prepare for your desired role."
    )

    st.divider()

    uploaded_file = display_pdf_upload("learning_roadmap_pdf")

    job_description = display_job_description("learning_roadmap_jd")

    if st.button("📚 Generate Learning Roadmap"):

        run_independent_agent(
            uploaded_file,
            generate_learning_roadmap,
            "Learning Roadmap",
            job_description
        )


# --------------------------------------------------
# MOCK INTERVIEW
# --------------------------------------------------

elif page == "Mock Interview":

    st.title("🎤 AI Mock Interview")

    st.write(
        "Prepare for technical interviews with AI-generated "
        "questions and get feedback on your answers."
    )

    st.divider()

    uploaded_file = display_pdf_upload("mock_interview_pdf")

    job_description = display_job_description("mock_interview_jd")

    interview_type = st.selectbox(
        "Select Interview Type",
        ["Technical", "HR", "Behavioral", "Project Based"],
        key="mock_interview_type"
    )

    if st.button("🎤 Generate Interview Questions"):

        if validate_inputs(uploaded_file, job_description):

            try:
                with st.spinner("Generating personalized interview questions..."):

                    resume_text = get_resume_text(uploaded_file)

                    result = generate_interview_questions(
                        resume_text,
                        job_description,
                        interview_type
                    )

                    st.session_state["mock_interview_questions"] = result
                    st.session_state["mock_interview_resume"] = resume_text
                    st.session_state["mock_interview_jd_value"] = job_description

                    st.session_state["mock_interview_feedback"] = None

                st.success("Interview questions generated successfully!")

            except Exception as e:
                st.error(f"Error: {e}")

    # Display generated questions
    if st.session_state.get("mock_interview_questions"):

        st.subheader("📋 Generated Interview Questions")

        st.markdown(
            st.session_state["mock_interview_questions"]
        )

        st.divider()

        st.subheader("✍️ Practice Your Answer")

        st.info(
            "Copy any generated question above and enter your answer below."
        )

        question = st.text_area(
            "Interview Question",
            placeholder="Paste your interview question here...",
            height=120,
            key="mock_interview_question_input"
        )

        candidate_answer = st.text_area(
            "Your Answer",
            placeholder="Type your answer here...",
            height=200,
            key="mock_interview_answer_input"
        )

        if st.button("📝 Evaluate My Answer"):

            if not question.strip():
                st.warning("Please enter an interview question.")

            elif not candidate_answer.strip():
                st.warning("Please enter your answer.")

            else:
                try:
                    with st.spinner("AI is evaluating your answer..."):

                        feedback = evaluate_interview_answer(
                            question,
                            candidate_answer,
                            st.session_state["mock_interview_jd_value"]
                        )

                        st.session_state["mock_interview_feedback"] = feedback

                except Exception as e:
                    st.error(f"Evaluation Error: {e}")

        # Display evaluation feedback
        if st.session_state.get("mock_interview_feedback"):

            st.divider()

            st.subheader("📊 AI Interview Evaluation")

            st.markdown(
                st.session_state["mock_interview_feedback"]
            )

    st.divider()

    st.markdown(
        "🚀 **HirePilot AI** | Agentic Career & Interview Copilot"
    )

    st.caption(
        "Powered by Generative AI, LangChain and LangGraph"
    )


# --------------------------------------------------
# AI CAREER COPILOT
# --------------------------------------------------

elif page == "AI Career Copilot":

    st.title("🚀 AI Career Copilot")

    st.write(
        """
        Your complete AI-powered career assistant.

        Analyze your resume, match job requirements,
        identify skill gaps, generate a learning roadmap
        and prepare for interviews using multiple AI agents.
        """
    )

    st.divider()

    uploaded_file = display_pdf_upload("copilot_resume_pdf")

    job_description = display_job_description("copilot_jd")

    if st.button(
        "🚀 Start Complete Career Analysis",
        use_container_width=True
    ):

        if validate_inputs(uploaded_file, job_description):

            try:

                resume_text = get_resume_text(uploaded_file)

                initial_state = {
                    "resume_text": resume_text,
                    "job_description": job_description,
                    "resume_analysis": "",
                    "job_match": "",
                    "skill_gap": "",
                    "learning_roadmap": "",
                    "interview_questions": ""
                }

                st.session_state.career_results = None
                st.session_state.readiness_report = None

                progress_bar = st.progress(0)

                status_text = st.empty()

                agent_names = {
                    "resume_analysis": "Resume Analyzer",
                    "job_matching": "Job Matching Agent",
                    "skill_gap": "Skill Gap Agent",
                    "learning_roadmap": "Learning Roadmap Agent",
                    "mock_interview": "Mock Interview Agent"
                }

                results = {}

                total_agents = len(agent_names)

                completed = 0

                for update in career_app.stream(
                    initial_state,
                    stream_mode="updates"
                ):

                    for node_name, output in update.items():

                        if node_name in agent_names:

                            results.update(output)

                            completed += 1

                            progress_bar.progress(
                                min(completed / total_agents, 1.0)
                            )

                            status_text.success(
                                f"Completed: {agent_names[node_name]}"
                            )

                st.session_state.career_results = results

                progress_bar.progress(1.0)

                status_text.success(
                    "All AI Agents completed successfully!"
                )

                with st.spinner(
                    "Calculating Candidate Readiness Score..."
                ):

                    readiness = evaluate_candidate_readiness(
                        results
                    )

                st.session_state.readiness_report = readiness

                st.success("Career Analysis Completed!")

            except Exception as e:

                st.error(
                    f"Career Analysis Error: {str(e)}"
                )

    # DISPLAY RESULTS

    if st.session_state.career_results:

        results = st.session_state.career_results

        st.divider()

        st.header("📊 Complete Career Analysis")

        display_report(
            "📄 Resume Analysis",
            results.get("resume_analysis")
        )

        display_report(
            "🎯 Job Matching Report",
            results.get("job_match")
        )

        display_report(
            "📊 Skill Gap Analysis",
            results.get("skill_gap")
        )

        display_report(
            "📚 Personalized Learning Roadmap",
            results.get("learning_roadmap")
        )

        display_report(
            "🎤 Mock Interview Questions",
            results.get("interview_questions")
        )

    # READINESS SCORE

    if st.session_state.readiness_report:

        readiness = st.session_state.readiness_report

        st.divider()

        st.header("🏆 Candidate Readiness Score")

        overall_score = readiness.get("overall_score", 0)

        readiness_level = readiness.get(
            "readiness_level",
            "Not Available"
        )

        col1, col2 = st.columns(2)

        with col1:
            st.metric(
                "Overall Readiness Score",
                f"{overall_score}/100"
            )

        with col2:
            st.metric(
                "Readiness Level",
                readiness_level
            )

        st.progress(
            max(0, min(float(overall_score) / 100, 1.0))
        )

        st.subheader("📈 Category Scores")

        scores = readiness.get("scores", {})

        explanations = readiness.get(
            "score_explanations",
            {}
        )

        category_names = {
            "resume_quality": "Resume Quality",
            "job_match": "Job Match",
            "technical_skills": "Technical Skills",
            "learning_readiness": "Learning Readiness",
            "interview_preparation": "Interview Preparation"
        }

        maximum_scores = {
            "resume_quality": 20,
            "job_match": 25,
            "technical_skills": 25,
            "learning_readiness": 15,
            "interview_preparation": 15
        }

        for key, label in category_names.items():

            score = scores.get(key, 0)

            maximum = maximum_scores[key]

            st.write(f"**{label}: {score}/{maximum}**")

            st.progress(
                max(0, min(float(score) / maximum, 1.0))
            )

            if key in explanations:
                st.caption(explanations[key])

        st.subheader("💪 Strengths")

        for item in readiness.get("strengths", []):
            st.write(f"✅ {item}")

        st.subheader("📌 Improvement Areas")

        for item in readiness.get("improvement_areas", []):
            st.write(f"🔹 {item}")

        st.subheader("🚀 Recommendations")

        for item in readiness.get("recommendations", []):
            st.write(f"💡 {item}")

        st.caption(
            "Note: This is an AI-generated indicative assessment, "
            "not a guarantee of hiring success."
        )

        # PDF DOWNLOAD

        st.divider()

        st.subheader("📥 Download Career Report")

        try:

            pdf_bytes = generate_career_report_pdf(
                st.session_state.career_results,
                readiness
            )

            st.download_button(
                label="📥 Download Complete Career Report",
                data=pdf_bytes,
                file_name="HirePilot_AI_Career_Report.pdf",
                mime="application/pdf",
                use_container_width=True
            )

        except Exception as e:

            st.error(
                f"Could not generate PDF report: {str(e)}"
            )


# --------------------------------------------------
# COMMON FOOTER
# --------------------------------------------------

st.divider()

st.markdown(
    """
    <div class="footer">
        🚀 <b>HirePilot AI</b> |
        Agentic Career & Interview Copilot
        <br>
        Powered by Generative AI, LangChain and LangGraph
    </div>
    """,
    unsafe_allow_html=True
)
