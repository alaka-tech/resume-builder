from reportlab.lib.pagesizes import A4
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer
from reportlab.lib.styles import getSampleStyleSheet

def build_resume(filename, details):
    # PDF setup
    doc = SimpleDocTemplate(filename, pagesize=A4)
    styles = getSampleStyleSheet()
    story = []

    # Title (Name)
    story.append(Paragraph(f"<b><font size=16>{details['name']}</font></b>", styles["Title"]))
    story.append(Paragraph(f"<font size=10>{details['email']} | {details['phone']} | {details['linkedin']}</font>", styles["Normal"]))
    story.append(Spacer(1, 12))

    # Education
    story.append(Paragraph("<b>Education</b>", styles["Heading2"]))
    for edu in details["education"]:
        story.append(Paragraph(f"{edu['degree']} - {edu['institute']} ({edu['year']})", styles["Normal"]))
    story.append(Spacer(1, 12))

    # Skills
    story.append(Paragraph("<b>Skills</b>", styles["Heading2"]))
    story.append(Paragraph(", ".join(details["skills"]), styles["Normal"]))
    story.append(Spacer(1, 12))

    # Experience
    story.append(Paragraph("<b>Experience</b>", styles["Heading2"]))
    for exp in details["experience"]:
        story.append(Paragraph(f"<b>{exp['role']}</b> at {exp['company']} ({exp['years']})", styles["Normal"]))
        story.append(Paragraph(f"{exp['desc']}", styles["Normal"]))
    story.append(Spacer(1, 12))

    # Projects
    story.append(Paragraph("<b>Projects</b>", styles["Heading2"]))
    for proj in details["projects"]:
        story.append(Paragraph(f"<b>{proj['title']}</b> - {proj['desc']}", styles["Normal"]))

    # Build PDF
    doc.build(story)
    print(f"✅ Resume generated: {filename}")

# Example usage
if __name__ == "__main__":
    user_details = {
        "name": "Alaka SR",
        "email": "alaka@example.com",
        "phone": "+91 9010101010",
        "linkedin": "linkedin.com/in/alaka",
        "education": [
            {"degree": "B.Tech CSE", "institute": "MCET College", "year": "2025"},
            {"degree": "12th Grade", "institute": "ABC School", "year": "2021"}
        ],
        "skills": ["Python", "OpenCV", "Machine Learning", "C++", "SQL"],
        "experience": [
            {"role": "Intern", "company": "TechCorp", "years": "2024", "desc": "Worked on AI-based chatbot using Python."}
        ],
        "projects": [
            {"title": "Driver Drowsiness Detection", "desc": "Built with OpenCV + Dlib to alert sleepy drivers."},
            {"title": "Invisibility Cloak", "desc": "Fun project using HSV masking in OpenCV."}
        ]
    }

    build_resume("resume.pdf", user_details)
