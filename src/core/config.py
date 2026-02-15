from pydantic import ConfigDict, computed_field
from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    # app
    bank_api_url: str
    debug: bool = False

    # database
    postgres_db: str
    postgres_user: str
    postgres_password: str
    postgres_host: str
    postgres_port: int
    postgres_driver: str = "asyncpg"

    @computed_field
    @property
    def db_url(self) -> str:
        return (
            f"postgresql+{self.postgres_driver}://{self.postgres_user}:{self.postgres_password}"
            f"@{self.postgres_host}:{self.postgres_port}/{self.postgres_db}"
        )

    model_config = ConfigDict(env_file=".env", env_file_encoding="utf-8")


settings = Settings()
