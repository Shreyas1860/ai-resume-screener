# app/parse_utils.py
"""
Utilities for extracting text and simple fields from resumes and job descriptions.
Supports PDF, DOCX, and plain text files.
"""

from pathlib import Path
import pdfplumber
import docx
import re
import spacy

# Load spaCy model (ensure en_core_web_sm is installed)
try:
    nlp = spacy.load("en_core_web_sm")
except Exception:
    # If running first time, fallback to None and let user install model
    nlp = None

COMMON_SKILLS = [
    "python","java","sql","docker","aws","azure","gcp","tensorflow","pytorch",
    "nlp","nlp","react","git","spring","flask","streamlit","javascript",
    "html","css","kubernetes","redis","mongodb","postgresql","mysql"
]

def extract_text_from_pdf(path):
    text_parts = []
    with pdfplumber.open(path) as pdf:
        for page in pdf.pages:
            page_text = page.extract_text()
            if page_text:
                text_parts.append(page_text)
    return "\n".join(text_parts)

def extract_text_from_docx(path):
    doc = docx.Document(path)
    paragraphs = [p.text for p in doc.paragraphs if p.text and p.text.strip()]
    return "\n".join(paragraphs)

def extract_text(path):
    """
    Accepts a string path to a file. Returns extracted textual content.
    """
    p = Path(path)
    suffix = p.suffix.lower()
    if suffix == ".pdf":
        return extract_text_from_pdf(path)
    elif suffix in (".doc", ".docx"):
        return extract_text_from_docx(path)
    else:
        # treat as plain text
        try:
            return p.read_text(encoding="utf-8", errors="ignore")
        except Exception:
            return ""

def extract_skills(text, skill_list=None):
    """
    Simple keyword matching for skills. Returns sorted list of detected skills.
    """
    if not text:
        return []
    skills = skill_list or COMMON_SKILLS
    text_lower = text.lower()
    found = set()
    for s in skills:
        # word boundary match
        if re.search(r"\b" + re.escape(s.lower()) + r"\b", text_lower):
            found.add(s)
    return sorted(found)

def extract_entities(text):
    """
    Basic NER using spaCy for ORGANIZATION, PERSON, GPE, DATE.
    Returns dict with lists for keys.
    """
    if nlp is None or not text:
        return {"ORG": [], "PERSON": [], "GPE": [], "DATE": []}
    doc = nlp(text)
    entities = {"ORG": [], "PERSON": [], "GPE": [], "DATE": []}
    for ent in doc.ents:
        if ent.label_ in entities:
            entities[ent.label_].append(ent.text)
    # deduplicate while preserving order
    for k in entities:
        seen = set()
        uniq = []
        for x in entities[k]:
            if x not in seen:
                uniq.append(x)
                seen.add(x)
        entities[k] = uniq
    return entities

def parse_resume(path):
    """
    Returns a dict with keys: path, text, skills, entities.
    """
    text = extract_text(path)
    skills = extract_skills(text)
    entities = extract_entities(text)
    return {"path": str(path), "text": text, "skills": skills, "entities": entities}
