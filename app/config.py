from pydantic_settings import BaseSettings, SettingsConfigDict

class Settings(BaseSettings):
    app_name: str = "VERIFY X Humanizer"
    host: str = "127.0.0.1"
    port: int = 8000
    max_upload_mb: int = 12
    crossref_mailto: str | None = None
    writing_provider: str | None = None
    writing_api_key: str | None = None
    writing_model: str | None = None
    writing_api_base_url: str = "https://api.openai.com/v1"
    model_config = SettingsConfigDict(env_file=".env", extra="ignore")

settings = Settings()
