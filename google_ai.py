import google.generativeai as genai
import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Configure Gemini API
api_key = os.getenv("GEMINI_API_KEY")
if api_key:
    genai.configure(api_key=api_key)
else:
    raise ValueError(" GEMINI_API_KEY not found. Please set it in .env file!")

def summarize_text_gemini(text, short=True):
    model = genai.GenerativeModel("gemini-2.5-flash-preview-05-20")
    if short:
        prompt = f"Provide a very short summary (easy words, 2-3 sentences) for the topic:\n{text}"
    else:
        prompt = f"Provide a detailed explanation (200+ words) for the topic:\n{text}"
    response = model.generate_content(prompt)
    return response.text
