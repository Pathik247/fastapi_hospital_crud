import os
from dotenv import load_dotenv

load_dotenv()
#or nhi to kya
class Settings:
    DATABASE_URL = os.getenv("DATABASE_URL", "postgresql://postgres:postgres@localhost:5432/hospital_db")
    DATABASE_HOST = os.getenv("DATABASE_HOST", "localhost")
    DATABASE_PORT = int(os.getenv("DATABASE_PORT", 5432))
    DATABASE_NAME = os.getenv("DATABASE_NAME", "hospital_db")
    DATABASE_USER = os.getenv("DATABASE_USER", "postgres")
    DATABASE_PASSWORD = os.getenv("DATABASE_PASSWORD", "postgres")
    
    API_TITLE = "Doctors Management API"
    API_VERSION = "1.0.0"
    API_DESCRIPTION = "A FastAPI application for managing doctors information"

settings = Settings()
