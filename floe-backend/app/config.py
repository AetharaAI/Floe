from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    # Core API Keys
    moonshot_api_key: str
    openrouter_api_key: str = ""

    # MiniMax Voice (Stream of consciousness)
    minimax_api_key: str = ""
    minimax_group_id: str = ""

    # Web Research
    tavily_api_key: str = ""
    serper_api_key: str = ""

    # Visual & Collaboration Tools
    miro_access_token: str = ""

    # AetherPro Agent URLs (for orchestration)
    aletheia_flux_url: str = ""
    miniflux_url: str = ""
    persi_url: str = ""

    # App Settings
    app_name: str = "Floe - Creative Brainstorm Agent"
    debug: bool = True
    enable_voice: bool = True
    enable_web_research: bool = True
    enable_agent_collaboration: bool = False

    class Config:
        env_file = ".env"

settings = Settings()
