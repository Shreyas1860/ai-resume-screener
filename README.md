# AI-Powered Resume Screener (Prototype)

## Quickstart
1. Create a virtualenv and install requirements:
python -m venv .venv
source .venv/bin/activate # or .venv\Scripts\activate on Windows
pip install -r requirements.txt
python -m spacy download en_core_web_sm
2. Run the Streamlit app:
streamlit run app/streamlit_app.py

markdown
Copy code

3. Open `http://localhost:8501` in your browser.

## Notes
- This is a prototype. The model `all-MiniLM-L6-v2` will be downloaded the first time embeddings are used.
- Resumes may contain sensitive PII. Do not upload real applicant data if you cannot ensure privacy.
- For production use: improve parsing, add authentication, use storage and database, add auditing & explainability.

## Files
- `app/parse_utils.py` — parsing helpers
- `app/scoring.py` — TF-IDF and SBERT scoring
- `app/streamlit_app.py` — Streamlit UI