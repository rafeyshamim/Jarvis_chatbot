import os

from google import genai

MODEL = os.environ.get("JARVIS_MODEL", "gemini-3.8-flash")
INTRO = (
    "You are a chatbot named jarvis. your purpose is to provide information. "
    "so start by introducing yourself to the user. your creators name is Rafey. "
    "he is a student at skit college jaipur."
)


def get_client():
    """Create the Gemini client. The API key comes from the environment, never from the code."""
    key = os.environ.get("GEMINI_API_KEY") or os.environ.get("GOOGLE_API_KEY")
    if not key:
        raise SystemExit("Set GEMINI_API_KEY first. Get a free key at https://aistudio.google.com/apikey")
    return genai.Client(api_key=key)
