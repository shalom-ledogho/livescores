from pydantic_settings import BaseSettings, SettingsConfigDict
from pathlib import Path

BASE_DIR = Path(__file__).parent.resolve()

env_file_path = Path(BASE_DIR, "../", ".env")



class Settings(BaseSettings):

    SPORTMONKS_API_TOKEN: str
    DATABASE_URL: str
    REDIS_URL: str

    model_config = SettingsConfigDict(env_file=env_file_path, extra = "ignore")
        


settings = Settings()