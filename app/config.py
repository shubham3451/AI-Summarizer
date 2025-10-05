import os
from dotenv import load_dotenv

load_dotenv()

class Settings:
    GROK_API_KEY: str = os.getenv("GROQ_API_KEY")
    GROQ_API_URL: str = "https://api.groq.com/openai/v1/chat/completions"
    MODEL_NAME: str = "openai/gpt-oss-20b"


settings = Settings()