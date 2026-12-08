from pydantic_settings import BaseSettings, SettingsConfigDict
class Settings(BaseSettings):
    gemini_api_key: str | None = None
    gemini_model: str = "gemini-2.0-flash"
    fish_audio_api_key: str | None = None
    fish_audio_model: str | None = None
    firebase_project_id: str | None = None
    firebase_service_account_json: str | None = None
    cors_origins: str = "http://localhost:5173"
    demo_mode: bool = True
    model_config = SettingsConfigDict(env_file="../.env", extra="ignore")
settings = Settings()
