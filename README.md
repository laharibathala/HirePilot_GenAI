# 🚀 HirePilot AI – Agentic Career & Interview Copilot

An AI-powered career assistance platform that helps freshers and job seekers analyze resumes, match job descriptions, identify skill gaps, generate personalized learning roadmaps, and prepare for technical interviews.

Built using **Python, Streamlit, LangChain, LangGraph, Groq LLM, and Retrieval-Augmented Generation (RAG).**

---

## 🌐 Live Demo

🚀 **Live Application:** [Open HirePilot AI](https://hirepilotgenai-zktfvah9wvsvzgfkfa7rtj.streamlit.app/)

📂 **GitHub Repository:** [HirePilot_GenAI](https://github.com/laharibathala/HirePilot_GenAI

---

## 📌 Project Overview

Finding the right job and preparing for interviews can be challenging for freshers. HirePilot AI simplifies this process by bringing multiple AI-powered career assistance features into a single platform.

The application uses specialized AI agents to perform different career-related tasks and provides personalized recommendations based on resume content and job descriptions.

## ✨ Key Features

### 1. 📄 AI Resume Analyzer
- Upload and analyze resumes in PDF format.
- Extract important information from resume content.
- Evaluate technical skills and professional experience.
- Generate resume scores and improvement suggestions.

### 2. 🎯 AI Job Matching
- Compare resumes with target job descriptions.
- Calculate an overall candidate match score.
- Identify matching skills and missing requirements.
- Evaluate candidate suitability for a target role.

### 3. 📊 AI Skill Gap Analysis
- Identify skills required for a specific job role.
- Compare existing skills with job requirements.
- Highlight technical knowledge gaps.
- Recommend areas that need improvement.

### 4. 📚 AI Learning Roadmap
- Generate personalized learning roadmaps.
- Recommend important topics and technical skills.
- Provide structured learning recommendations.
- Help candidates prepare for their target careers.

### 5. 🎤 AI Mock Interview
- Generate role-specific interview questions.
- Create questions based on resumes and job descriptions.
- Support technical interview preparation.
- Help candidates improve their interview readiness.

---

## 🧠 Technology Stack

| Category | Technologies |
|---|---|
| Programming Language | Python |
| Frontend | Streamlit |
| LLM | Groq |
| AI Framework | LangChain |
| Agentic Architecture | LangGraph |
| Embedding Model | HuggingFace Sentence Transformers |
| Vector Database | ChromaDB |
| RAG | Retrieval-Augmented Generation |
| Document Processing | PDF Processing |
| Environment Management | Python-dotenv |
| Deployment | Streamlit Community Cloud |
| Version Control | Git and GitHub |

---

## 🏗️ System Architecture

HirePilot AI follows a modular multi-agent architecture in which each agent performs a specialized career-related task.

| Agent | Responsibility |
|---|---|
| Resume Agent | Analyzes uploaded resumes and provides feedback |
| Job Matching Agent | Compares resumes with job descriptions |
| Skill Gap Agent | Identifies missing skills and skill gaps |
| Learning Roadmap Agent | Generates personalized learning plans |
| Mock Interview Agent | Generates interview questions |

The agents use the configured Groq LLM to generate AI-powered responses.

---

## 🔍 Retrieval-Augmented Generation (RAG)

HirePilot AI integrates RAG to retrieve relevant career-related information from a knowledge base.

### RAG Workflow

1. **Document Loading:** Loads career knowledge PDF documents.
2. **Text Splitting:** Splits documents into smaller chunks.
3. **Embedding Generation:** Converts text chunks into vector embeddings using HuggingFace.
4. **Vector Storage:** Stores embeddings in ChromaDB.
5. **Similarity Search:** Retrieves relevant document chunks based on user queries.
6. **Context Generation:** Combines retrieved information into relevant context.
7. **LLM Response:** Uses the retrieved context to support AI-generated responses.

### Knowledge Base

The RAG knowledge base contains:

- Job Roles
- Technical Skills
- Interview Preparation

---

## 📁 Project Structure

```text
HirePilot_AI/
│
├── agents/
│   ├── resume_agent.py
│   ├── job_matching_agent.py
│   ├── skill_gap_agent.py
│   ├── learning_roadmap_agent.py
│   └── mock_interview_agent.py
│
├── rag/
│   ├── document_loader.py
│   ├── embeddings.py
│   ├── vector_store.py
│   └── retriever.py
│
├── services/
│   └── rag_service.py
│
├── data/
│   └── career_knowledge/
│       ├── job_roles.pdf
│       ├── technical_skills.pdf
│       └── interview_preparation.pdf
│
├── app.py
├── requirements.txt
├── .env
├── .gitignore
└── README.md
```

---

## ⚙️ Installation and Setup

Follow these steps to run HirePilot AI locally.

### Step 1: Clone the Repository

```bash
git clone https://github.com/laharibathala/HirePilot_GenAI.git
```

### Step 2: Navigate to the Project Directory

```bash
cd HirePilot_GenAI
```

### Step 3: Create a Virtual Environment

```bash
python -m venv venv
```

### Step 4: Activate the Virtual Environment

For Windows:

```bash
venv\Scripts\activate
```

### Step 5: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 6: Configure Environment Variables

Create a `.env` file in the root directory and add your Groq API key:

```env
GROQ_API_KEY=your_groq_api_key
```

**Important:** Never upload your actual API key or `.env` file to GitHub.

### Step 7: Run the Application

```bash
streamlit run app.py
```

The application will open in your browser.

---

## ☁️ Deployment

HirePilot AI is deployed using **Streamlit Community Cloud**.

- Source Code: GitHub
- Deployment Platform: Streamlit Community Cloud
- LLM Provider: Groq
- API Configuration: Streamlit Cloud Secrets

**Live Application:** [HirePilot AI – Open App](PASTE_YOUR_STREAMLIT_DEPLOYMENT_URL_HERE)

---

## 🎯 Project Objectives

- Automate resume analysis using Generative AI.
- Improve job matching through resume and JD comparison.
- Identify skill gaps for target job roles.
- Generate personalized learning roadmaps.
- Help candidates prepare for technical interviews.
- Demonstrate multi-agent AI application development.
- Integrate RAG for knowledge-based AI responses.

---

## 🔮 Future Enhancements

- Add more specialized career assistance agents.
- Improve resume evaluation and job matching accuracy.
- Expand the career knowledge base.
- Enhance interview feedback and evaluation.
- Introduce additional career recommendation features.

---

## 👩‍💻 Developer

**B. Lahari**

GitHub: [laharibathala](https://github.com/laharibathala)

Project Repository: [HirePilot_GenAI](https://github.com/laharibathala/HirePilot_GenAI)

---

⭐ If you find this project useful, consider giving the repository a star!

**Built with Python, Generative AI, LangChain, LangGraph, and Streamlit.**
