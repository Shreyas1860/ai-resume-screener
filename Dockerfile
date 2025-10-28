# Dockerfile
FROM python:3.10-slim

WORKDIR /app

# system deps for pdfplumber and sentence-transformers (ffmpeg not required here)
RUN apt-get update && apt-get install -y build-essential libpoppler-cpp-dev pkg-config python3-dev && rm -rf /var/lib/apt/lists/*

COPY requirements.txt /app/requirements.txt
RUN pip install --no-cache-dir -r /app/requirements.txt

# copy app
COPY app /app/app
WORKDIR /app/app

# expose streamlit port
EXPOSE 8501

CMD ["streamlit", "run", "streamlit_app.py", "--server.port=8501", "--server.address=0.0.0.0"]
