from pydantic_settings import BaseSettings, SettingsConfigDict

class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env",)

    SQLALCHEMY_DATABASE_URI: str = ""
    REDIS_URL: str = ""

    @property
    def CELERY_BROKER_URL(self) -> str:
        return self.REDIS_URL

settings = Settings()