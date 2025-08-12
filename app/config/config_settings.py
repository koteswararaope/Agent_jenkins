import os
from dotenv import load_dotenv
load_dotenv()

class ConfigSettings:
    def __init__(self):
        self.GROQ_API_KEY = os.getenv("GROQ_API_KEY")
        self.TAVILY_API_KEY = os.getenv("TAVILY_API_KEY")
        self.ALLOWED_MODELS =["llama-3.1-8b-instant","llama-3.3-70b-versatile"]