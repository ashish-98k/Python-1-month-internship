import pdfplumber
import docx
import spacy
import re

nlp = spacy.load("en_core_web_sm")

def extract_text(file_path):
    if file_path.endswith(".pdf"):
        with pdfplumber.open(file_path) as pdf:
            return "\n".join(page.extract_text() for page in pdf.pages)
    elif file_path.endswith(".docx"):
        doc = docx.Document(file_path)
        return "\n".join(paragraph.text for paragraph in doc.paragraphs)

def extract_details(text):
    doc = nlp(text)

    # Extract name (simple approach)
    name = ""
    for ent in doc.ents:
        if ent.label_ == "PERSON":
            name = ent.text
            break

    # Extract email
    email = re.search(r"[a-zA-Z0-9._+-]+@[a-zA-Z0-9.-]+", text)
    email = email.group() if email else ""

    # Extract phone
    phone = re.search(r"\+?\d[\d -]{8,12}\d", text)
    phone = phone.group() if phone else ""

    # Simple skill extraction
    skills_list = ["Python", "Java", "SQL", "Flask", "Django", "ML", "NLP"]
    found_skills = [skill for skill in skills_list if skill.lower() in text.lower()]

    return {
        "name": name,
        "email": email,
        "phone": phone,
        "skills": ", ".join(found_skills)
    }
