from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    app_name: str = "AskHR — Agentic HR Assistant Platform"
    app_env: str = "local"
    bedrock_enabled: bool = False
    aws_region: str = "ap-south-1"
    bedrock_model_id: str = ""
    hr_demo_employee_id: str = "E1001"
    database_url: str = "postgresql://hrapp:hrapp@localhost:5432/hragent"
    model_config = SettingsConfigDict(env_file=".env", extra="ignore")

settings = Settings()
