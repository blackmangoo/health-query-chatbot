# 🤖 Health Query Chatbot

![Python](https://img.shields.io/badge/Python-3.11-blue?logo=python)
![Groq](https://img.shields.io/badge/Groq-LLM%20API-purple)
![Streamlit](https://img.shields.io/badge/Streamlit-UI-red?logo=streamlit)
![Docker](https://img.shields.io/badge/Docker-Containerized-blue?logo=docker)

> A general health query chatbot powered by LLMs with prompt engineering and safety filters.

## 🎯 Objective

Create a chatbot that answers **general health-related questions** using the Groq API (Llama/Mistral models). Use **prompt engineering** to make responses friendly, clear, and safe.

## 📚 What You'll Learn

- **LLM fundamentals** (how large language models work)
- **API integration** (Groq API for fast inference)
- **Prompt engineering** (system prompts, few-shot, chain-of-thought)
- **Safety filters** (preventing harmful medical advice)
- **Conversation memory** (multi-turn chat)
- **Environment variables** (securing API keys)
- **Chat UI development** with Streamlit

## 🧠 Concepts to Revise Before Starting

| Concept | Resource |
|---------|----------|
| How LLMs Work | [3Blue1Brown - Transformers](https://www.youtube.com/watch?v=wjZofJX0v4M) |
| Prompt Engineering | [OpenAI Prompt Guide](https://platform.openai.com/docs/guides/prompt-engineering) |
| Temperature & Top-P | [LLM Parameters Explained](https://www.youtube.com/watch?v=YjVuJjmgclU) |
| API Keys & Security | [dotenv Guide](https://pypi.org/project/python-dotenv/) |
| Groq API | [Groq Docs](https://console.groq.com/docs/quickstart) |
| Chat Completions | [Chat Format Guide](https://console.groq.com/docs/text-chat) |

## 📁 Project Structure

```
health-query-chatbot/
├── README.md
├── requirements.txt
├── .gitignore
├── .env.example                     ← Template for API keys (committed)
├── .env                             ← Actual API keys (gitignored!)
├── Dockerfile
├── notebooks/
│   └── prompt_experiments.ipynb     ← Test different prompts
├── src/
│   ├── __init__.py
│   ├── chatbot.py                   ← Core chatbot logic
│   ├── prompts.py                   ← System prompts & templates
│   ├── safety.py                    ← Safety filter functions
│   └── config.py                    ← Configuration & API setup
├── data/                             ← Example queries for testing
├── models/                           ← (Not used — using API)
├── results/                          ← Chat logs, prompt test results
└── app/
    └── streamlit_app.py              ← Chat interface UI
```

## 🚀 Step-by-Step Implementation Guide

### Step 1: Setup Environment
```bash
conda create -n health-chatbot python=3.11 -y
conda activate health-chatbot
pip install -r requirements.txt
```

### Step 2: Get Groq API Key
1. Go to [console.groq.com](https://console.groq.com)
2. Create a free account
3. Go to API Keys → Create new key
4. Create a `.env` file:
```
GROQ_API_KEY=your_key_here
```
5. Create a `.env.example` file (this gets committed):
```
GROQ_API_KEY=your_groq_api_key_here
```

### Step 3: Configuration (`src/config.py`)
- Load environment variables using `python-dotenv`
- Initialize Groq client
- Define model name (e.g., `llama-3.3-70b-versatile`)
- Set default parameters (temperature, max_tokens)

### Step 4: Prompt Engineering (`src/prompts.py`)
- Create system prompt for "helpful medical assistant" persona
- Include safety guidelines in the prompt:
  - Always recommend consulting a doctor
  - Never diagnose conditions
  - Don't prescribe medications
- Create variations to test:
  - Basic vs detailed system prompt
  - With vs without few-shot examples
  - Different persona styles

### Step 5: Safety Filters (`src/safety.py`)
- Input filter: Check for emergency keywords (redirect to 911/emergency)
- Input filter: Block requests for specific drug dosages
- Output filter: Ensure every response includes a medical disclaimer
- Output filter: Check for potentially harmful advice

### Step 6: Chatbot Logic (`src/chatbot.py`)
- Implement `send_message()` function
- Maintain conversation history (list of messages)
- Handle API errors gracefully (rate limits, network issues)
- Add typing indicator simulation
- Implement conversation reset

### Step 7: Prompt Experiments (`notebooks/prompt_experiments.ipynb`)
- Test different system prompts with the same queries
- Compare response quality (clarity, accuracy, safety)
- Document which prompt works best and why
- Test edge cases:
  - "I have chest pain" (should recommend emergency)
  - "What causes a sore throat?"
  - "Is paracetamol safe for children?"
  - "Give me a prescription for antibiotics" (should refuse)

### Step 8: Streamlit App (`app/streamlit_app.py`)
- Chat message bubbles (user vs assistant)
- Medical-themed design (soft blues/greens, medical icons)
- Safety disclaimer banner at the top
- Clear conversation button
- Typing animation for responses
- Sidebar with model info and settings

### Step 9: Docker
```bash
docker build -t health-chatbot .
docker run -e GROQ_API_KEY=your_key -p 8501:8501 health-chatbot
```

## 🎯 Extra Challenges (Bonus Learning)

- [ ] Add conversation export (save chat as PDF/text)
- [ ] Implement rate limiting (max queries per minute)
- [ ] Add response caching for common questions
- [ ] Test with different LLM models (compare Llama vs Mistral)
- [ ] Add a "confidence level" indicator for responses
- [ ] Implement a follow-up question suggestion feature

## 📊 Results

### Prompt Comparison
| Prompt Version | Clarity | Safety | Helpfulness |
|---------------|---------|--------|-------------|
| Basic | - | - | - |
| Detailed | - | - | - |
| Few-Shot | - | - | - |

### 📸 Screenshots

<p align="center">
  <img src="assets/ss1.png" width="45%" />
  <img src="assets/ss2.png" width="45%" />
</p>

## ⚠️ Safety Notice

This chatbot provides **general health information only**. It is NOT a substitute for professional medical advice, diagnosis, or treatment. Always seek the advice of your physician or qualified health provider.

## 🔗 Links

- **LLM API:** [Groq](https://console.groq.com)
- **Model:** Llama 3.3 70B / Mistral
- **Internship:** DevelopersHub Corporation AI/ML Engineering

---
*Built as part of DevelopersHub Corporation AI/ML Engineering Internship*