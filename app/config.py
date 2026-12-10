from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    SECRET_KEY: str
    DATABASE_URL: str
    ML_API_URL: str

    model_config = SettingsConfigDict(env_file=".env", extra="ignore")


settings = Settings()
