import os
from dotenv import load_dotenv

load_dotenv()


class Settings:
    # API Keys
    OPENAI_API_KEY: str = os.environ.get("OPENAI_API_KEY", "")
    OPENAI_MODEL: str = os.environ.get("OPENAI_MODEL", "gpt-4o-mini")
    TAVILY_API_KEY: str = os.environ.get("TAVILY_API_KEY", "")
    
    # Application settings
    LLM_TEMPERATURE: float = 0.2
    MAX_JOBS: int = 5
    MAX_RESUME_LENGTH: int = 8000
    MAX_COVER_LETTER_WORDS: int = 150
    
    # Supported file types
    SUPPORTED_FILE_TYPES: list = ["pdf", "docx", "txt"]

settings = Settings()
