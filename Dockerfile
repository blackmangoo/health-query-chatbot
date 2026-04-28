# =============================================
# Dockerfile for Health Query Chatbot
# =============================================

FROM python:3.11-slim

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

EXPOSE 8501

HEALTHCHECK CMD curl --fail http://localhost:8501/_stcore/health || exit 1

# Note: You'll need to pass your GROQ_API_KEY as an environment variable
# when running: docker run -e GROQ_API_KEY=your_key_here -p 8501:8501 health-chatbot
CMD ["streamlit", "run", "app/streamlit_app.py", "--server.port=8501", "--server.address=0.0.0.0"]
