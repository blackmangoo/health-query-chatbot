import os
from dotenv import load_dotenv
from groq import Groq

# Load environment variables from .env file
load_dotenv()

# Initialize Groq client
api_key = os.getenv("GROQ_API_KEY")

if not api_key or api_key == "your_groq_api_key_here":
    raise ValueError("GROQ_API_KEY is missing or invalid. Please check your .env file.")

client = Groq(api_key=api_key)

# Default Model Configuration
MODEL_NAME = "llama-3.3-70b-versatile"
TEMPERATURE = 0.5  # Lower temperature for more factual, clinical answers
MAX_TOKENS = 1024
