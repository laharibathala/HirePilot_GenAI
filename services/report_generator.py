
from io import BytesIO
import re
import unicodedata
from xml.sax.saxutils import escape

from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import inch
from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Spacer,
    HRFlowable
)


def clean_text(text):

    text = str(text or "")

    # Normalize text for standard PDF fonts
    text = unicodedata.normalize("NFKD", text)
    text = text.encode("latin-1", "replace").decode("latin-1")

    return text


def format_report_text(story, report, styles):

    if not report:
        story.append(
            Paragraph("No report available.", styles["Normal"])
        )
        return

    lines = str(report).splitlines()

    for line in lines:

        line = line.strip()

        if not line:
            story.append(Spacer(1, 6))
            continue

        # Markdown headings
        if line.startswith("#"):

            heading = line.lstrip("#").strip()

            story.append(
                Paragraph(
                    escape(clean_text(heading)),
                    styles["Heading2"]
                )
            )

        # Bullet points
        elif line.startswith(("- ", "* ")):
            
            content = line[2:].strip()

            story.append(
                Paragraph(
                    "&#8226; " + escape(clean_text(content)),
                    styles["Normal"]
                )
            )

        # Numbered points
        elif re.match(r"^\d+[\.\)]\s+", line):

            content = re.sub(
                r"^\d+[\.\)]\s+",
                "",
                line
            )

            story.append(
                Paragraph(
                    escape(clean_text(line)),
                    styles["Normal"]
                )
            )

        else:

            story.append(
                Paragraph(
                    escape(clean_text(line)),
                    styles["Normal"]
                )
            )


def generate_career_report_pdf(results, readiness):

    buffer = BytesIO()

    document = SimpleDocTemplate(
        buffer,
        pagesize=A4,
        rightMargin=0.65 * inch,
        leftMargin=0.65 * inch,
        topMargin=0.65 * inch,
        bottomMargin=0.65 * inch
    )

    styles = getSampleStyleSheet()

    title_style = ParagraphStyle(
        "ReportTitle",
        parent=styles["Title"],
        alignment=TA_CENTER,
        textColor=colors.HexColor("#17365D"),
        fontSize=22,
        spaceAfter=10
    )

    subtitle_style = ParagraphStyle(
        "ReportSubtitle",
        parent=styles["Normal"],
        alignment=TA_CENTER,
        fontSize=11,
        textColor=colors.grey,
        spaceAfter=20
    )

    section_style = ParagraphStyle(
        "SectionHeading",
        parent=styles["Heading2"],
        textColor=colors.HexColor("#17365D"),
        spaceBefore=14,
        spaceAfter=8
    )

    story = []

    # REPORT TITLE

    story.append(
        Paragraph(
            "HirePilot AI",
            title_style
        )
    )

    story.append(
        Paragraph(
            "AI Career Analysis Report",
            subtitle_style
        )
    )

    story.append(HRFlowable(width="100%"))

    # READINESS SCORE

    story.append(
        Paragraph(
            "Candidate Readiness Dashboard",
            section_style
        )
    )

    overall_score = readiness.get("overall_score", 0)

    readiness_level = readiness.get(
        "readiness_level",
        "Not available"
    )

    story.append(
        Paragraph(
            f"<b>Overall Readiness Score:</b> "
            f"{overall_score}/100",
            styles["Normal"]
        )
    )

    story.append(
        Paragraph(
            f"<b>Readiness Level:</b> "
            f"{escape(clean_text(readiness_level))}",
            styles["Normal"]
        )
    )

    story.append(Spacer(1, 10))

    # INDIVIDUAL SCORES

    story.append(
        Paragraph(
            "Individual Assessment Scores",
            section_style
        )
    )

    score_labels = {
        "resume_quality": ("Resume Quality", 20),
        "job_match": ("Job Match", 25),
        "technical_skills": ("Technical Skills", 25),
        "learning_readiness": ("Learning Readiness", 15),
        "interview_preparation": ("Interview Preparation", 15)
    }

    scores = readiness.get("scores", {})
    explanations = readiness.get("score_explanations", {})

    for key, (label, maximum) in score_labels.items():

        score = scores.get(key, 0)

        story.append(
            Paragraph(
                f"<b>{label}:</b> {score}/{maximum}",
                styles["Normal"]
            )
        )

        explanation = explanations.get(key, "")

        if explanation:

            story.append(
                Paragraph(
                    escape(clean_text(explanation)),
                    styles["Normal"]
                )
            )

        story.append(Spacer(1, 5))

    # STRENGTHS

    story.append(
        Paragraph(
            "Candidate Strengths",
            section_style
        )
    )

    for item in readiness.get("strengths", []):

        story.append(
            Paragraph(
                "&#8226; " + escape(clean_text(item)),
                styles["Normal"]
            )
        )

    # IMPROVEMENT AREAS

    story.append(
        Paragraph(
            "Areas for Improvement",
            section_style
        )
    )

    for item in readiness.get("improvement_areas", []):

        story.append(
            Paragraph(
                "&#8226; " + escape(clean_text(item)),
                styles["Normal"]
            )
        )

    # RECOMMENDATIONS

    story.append(
        Paragraph(
            "Personalized Recommendations",
            section_style
        )
    )

    for index, item in enumerate(
        readiness.get("recommendations", []),
        start=1
    ):

        story.append(
            Paragraph(
                f"{index}. {escape(clean_text(item))}",
                styles["Normal"]
            )
        )

    # FIVE AGENT REPORTS

    agent_reports = [
        ("Resume Analyzer Report", "resume_analysis"),
        ("Job Matching Report", "job_match"),
        ("Skill Gap Analysis Report", "skill_gap"),
        ("Personalized Learning Roadmap", "learning_roadmap"),
        ("Mock Interview Questions", "interview_questions")
    ]

    for title, key in agent_reports:

        story.append(Spacer(1, 12))

        story.append(
            Paragraph(
                escape(title),
                section_style
            )
        )

        format_report_text(
            story,
            results.get(key, ""),
            styles
        )

    # DISCLAIMER

    story.append(Spacer(1, 20))

    story.append(HRFlowable(width="100%"))

    story.append(
        Paragraph(
            "<b>Disclaimer:</b> This AI-generated career "
            "readiness assessment is an indicative evaluation "
            "based on the provided resume and generated reports. "
            "It does not guarantee job selection.",
            styles["Italic"]
        )
    )

    document.build(story)

    pdf_bytes = buffer.getvalue()

    buffer.close()

    return pdf_bytes
