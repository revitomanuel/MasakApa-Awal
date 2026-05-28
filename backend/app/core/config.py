from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    DB_URL: str
    REDIS_URL: str
    SECRET_KEY: str
    GOOGLE_CSE_API_KEY: str = ""
    GOOGLE_CSE_CX: str = ""

    class Config:
        env_file = ".env"

settings = Settings()
