# app/streamlit_app.py
"""
Streamlit UI for uploading resumes and a job description, scoring, and ranking candidates.
"""

import streamlit as st
from pathlib import Path
import tempfile
import os
import pandas as pd

from parse_utils import parse_resume, extract_skills
from scoring import tfidf_rank, embed_rank, skill_overlap_score, combined_score

st.set_page_config(page_title="AI Resume Screener", layout="wide")
st.title("AI-Powered Resume Screener — Prototype")

st.markdown(
    "Upload multiple resumes (PDF/DOCX/TXT) and either paste or upload a job description. "
    "Choose embedding or TF-IDF matching. This is a prototype — see README for notes."
)

# Sidebar controls
st.sidebar.header("Options")
model_choice = st.sidebar.selectbox("Representation", ["Embeddings (semantic)", "TF-IDF (baseline)"])
w_text = st.sidebar.slider("Weight: Text similarity", 0.0, 1.0, 0.7, 0.05)
w_skill = round(1.0 - w_text, 2)
st.sidebar.markdown(f"Weight: skill overlap = {w_skill} (auto computed as 1 - text weight)")

uploaded_jd = st.sidebar.file_uploader("Upload job description (optional, txt/pdf/docx)", type=["txt", "pdf", "docx"])
jd_text = ""
if uploaded_jd:
    # write to temp file and read using parse utils if needed
    tmp_jd = tempfile.NamedTemporaryFile(delete=False, suffix=Path(uploaded_jd.name).suffix)
    tmp_jd.write(uploaded_jd.getvalue())
    tmp_jd.flush()
    tmp_jd.close()
    jd_text = Path(tmp_jd.name).read_text(encoding="utf-8", errors="ignore")
else:
    jd_text = st.sidebar.text_area("Or paste job description here", height=200)

required_skills_input = st.sidebar.text_input("Comma-separated required skills (optional)")
required_skills = [s.strip().lower() for s in required_skills_input.split(",") if s.strip()]

uploaded_resumes = st.file_uploader("Upload resumes (PDF/DOCX/TXT). You can select multiple.", type=["pdf", "docx", "txt"], accept_multiple_files=True)

run_button = st.button("Score resumes")

if run_button:
    if not uploaded_resumes:
        st.warning("Please upload at least one resume.")
    else:
        st.info("Parsing resumes... (temporary files created in current working dir)")
        parsed = []
        temp_paths = []
        for f in uploaded_resumes:
            suffix = Path(f.name).suffix
            tmp = tempfile.NamedTemporaryFile(delete=False, suffix=suffix)
            tmp.write(f.getvalue())
            tmp.flush()
            tmp.close()
            temp_paths.append(tmp.name)
            parsed.append(parse_resume(tmp.name))

        resumes_texts = [p["text"] for p in parsed]
        st.write(f"Job description length: {len(jd_text or '')} characters")
        # compute text similarity scores
        try:
            if model_choice.startswith("Embeddings"):
                scores = embed_rank(resumes_texts, jd_text or "")
            else:
                scores = tfidf_rank(resumes_texts, jd_text or "")
        except Exception as e:
            st.error(f"Error computing embeddings: {e}")
            scores = tfidf_rank(resumes_texts, jd_text or "")

        # compute skill overlap
        jd_skills = required_skills or extract_skills(jd_text or "")
        skill_scores = [skill_overlap_score(jd_skills, p["skills"]) for p in parsed]

        combined = [combined_score(float(t), float(s), w_text=w_text, w_skill=w_skill) for t, s in zip(scores, skill_scores)]

        df = pd.DataFrame({
            "candidate": [Path(p["path"]).name for p in parsed],
            "text_score": scores,
            "skill_score": skill_scores,
            "combined_score": combined
        })
        df = df.sort_values("combined_score", ascending=False).reset_index(drop=True)
        st.subheader("Ranked candidates")
        st.dataframe(df.style.format({"text_score":"{:.3f}", "skill_score":"{:.2f}", "combined_score":"{:.3f}"}))

        # show details for each candidate (expanders)
        st.subheader("Candidate details")
        for idx, row in df.iterrows():
            candidate_name = row["candidate"]
            p = next(x for x in parsed if Path(x["path"]).name == candidate_name)
            with st.expander(f"{idx+1}. {candidate_name} — combined {row['combined_score']:.3f}"):
                st.markdown(f"**Detected skills:** {', '.join(p['skills']) if p['skills'] else '—'}")
                st.markdown("**Top resume text (preview)**")
                st.text_area("preview", p["text"][:800], height=200)
                st.markdown("**Entities (NER)**")
                st.json(p.get("entities", {}))

        # cleanup temp files if desired (commented out by default for debugging)
        # for tp in temp_paths:
        #     try: os.remove(tp)
        #     except: pass

        st.success("Scoring complete.")
