from pydantic_settings import (
    BaseSettings,
)  # Import from pydantic_settings instead of pydantic  ; download pydantic-settings in env


class Settings(BaseSettings):
    database_hostname: str
    database_port: str
    database_password: str
    database_name: str
    database_username: str
    secret_key: str
    algorithm: str = "HS256"
    access_token_expire_minutes: int = 60

    model_config = {"env_file": ".env"}


settings = Settings()
