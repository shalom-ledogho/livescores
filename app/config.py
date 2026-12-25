from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):

    SPORTMONKS_API_TOKEN: str
    DATABASE_URL: str

    class Config: SettingsConfigDict(env_file = ".env", extra = "ignore")
        


settings = Settings()