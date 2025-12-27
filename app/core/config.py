from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    model_config = {"env_file": ".env"}
    secret_key: str = "your-secret-key-change-this-in-production-use-env-variable"
    algorithm: str = "HS256"
    access_token_expire_minutes: int = 30
    database_url: str = "sqlite:///./todos.db"


settings = Settings()

