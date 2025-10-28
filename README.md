# 🧠 AI Resume Screener

An intelligent tool that automatically evaluates and ranks resumes against a job description using **Natural Language Processing (NLP)** and **semantic similarity**.

This project demonstrates applied **AI + software engineering** — combining text parsing, machine learning, and a Streamlit web interface.

---

## 🚀 Features

- 📂 Upload multiple resumes (PDF, DOCX, or TXT)
- 🧾 Paste or upload a job description
- ⚙️ Choose between **TF-IDF** or **semantic embeddings (SBERT)** for matching
- 📊 Rank resumes by similarity to the job description
- 🧠 Extract and highlight key skills and experience
- 🌐 Simple, interactive **Streamlit** frontend

---

## 🧩 Tech Stack

| Layer | Technology |
|-------|-------------|
| Frontend | Streamlit |
| Backend | Python |
| NLP Engine | spaCy, scikit-learn |
| Embeddings | SentenceTransformers (SBERT) |
| File Parsing | pdfplumber, python-docx |
| Container (optional) | Docker |

---

## ⚙️ Installation & Setup

### 1️⃣ Clone the Repository
```bash
git clone https://github.com/YOUR-USERNAME/ai-resume-screener.git
cd ai-resume-screener
```

### 2️⃣ Create a Virtual Environment
```bash
python -m venv venv
```

Activate it:

**Windows (PowerShell):**
```bash
venv\Scripts\activate
```

**Mac/Linux:**
```bash
source venv/bin/activate
```

### 3️⃣ Install Dependencies
```bash
pip install -r requirements.txt
python -m spacy download en_core_web_sm
```

### 4️⃣ Run the App
```bash
streamlit run app/streamlit_app.py
```

Then open 👉 [http://localhost:8501](http://localhost:8501)

---

## 📂 Project Structure

```
ai_resume_screener/
│
├── app/
│   ├── parse_utils.py        # Extracts text, skills, and entities from resumes
│   ├── scoring.py            # Similarity computation using TF-IDF / embeddings
│   └── streamlit_app.py      # Main Streamlit UI
│
├── requirements.txt          # Dependencies
├── Dockerfile                # Optional container setup
└── README.md                 # Project documentation
```

---

## 🧠 How It Works

1. **Extract Text** → Reads and cleans resume text using `pdfplumber` or `python-docx`
2. **Preprocess** → Removes stopwords, punctuation, and normalizes text
3. **Vectorize** → Converts text into TF-IDF vectors or semantic embeddings
4. **Compare** → Computes cosine similarity between each resume and job description
5. **Rank** → Displays sorted results with similarity scores

---

## 🧰 Configuration Notes

- Modify `COMMON_SKILLS` in `parse_utils.py` to adapt to your domain.  
- Change the embedding model in `scoring.py` for higher accuracy (e.g. `all-mpnet-base-v2`).
- Adjust weighting between similarity and skill overlap in `streamlit_app.py`.

---

## 🧪 Testing

- Add sample resumes in a `sample_data/resumes/` folder.  
- Add a job description in `sample_data/job_description.txt`.  
- Use the Streamlit UI to upload and test ranking.  
- If the embedding model fails (no internet), switch to TF-IDF mode in the sidebar.

---

## 🐳 Optional: Run with Docker

Build:
```bash
docker build -t ai-resume-screener .
```

Run:
```bash
docker run -p 8501:8501 ai-resume-screener
```

Then open `http://localhost:8501`.

---

## 🪪 License

This project is licensed under the **MIT License**.  
Feel free to use, modify, and share it for learning or demo purposes.

---

## 👨‍💻 Author

**SHREYAS BS**  
AI | NLP | Software Developer  
🔗 [GitHub](https://github.com/Shreyas1860)
