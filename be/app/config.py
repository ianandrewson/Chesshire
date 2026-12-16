from pydantic_settings import BaseSettings, SettingsConfigDict

class Settings(BaseSettings):
  model_config = SettingsConfigDict(env_file=".env", extra="ignore")

  database_url: str
  environment: str = "dev"
  max_primary_accounts: int = 3
  seed_user_email: str


settings = Settings() # type: ignore
