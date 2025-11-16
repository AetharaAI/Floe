from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    # API Keys
    moonshot_api_key: str
    openrouter_api_key: str = ""

    # Optional Tools
    miro_access_token: str = ""
    serper_api_key: str = ""

    # App Settings
    app_name: str = "Floe - Creative Brainstorm Agent"
    debug: bool = True

    class Config:
        env_file = ".env"

settings = Settings()
