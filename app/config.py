from pydantic_settings import BaseSettings, SettingsConfigDict

class Settings(BaseSettings):
    mongodb_uri: str = "mongodb://localhost:27017"
    mongodb_db: str = "beginner_project"
    jwt_secret: str = "CHANGE_THIS_TO_A_LONG_RANDOM_SECRET"
    jwt_expire_minutes: int = 60
    ollama_url: str = "http://localhost:11434/api/generate"
    ollama_model: str = "qwen2.5:0.5b"

    model_config = SettingsConfigDict(env_file=".env", extra="ignore")

settings = Settings()
