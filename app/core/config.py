from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    PROJECT_NAME: str = "Inventory API"
    VERSION: str = "1.0.0"
    DESCRIPTION: str = "Inventory management microservice built with FastAPI."

    DATABASE_URL: str = "postgresql+psycopg2://postgres:postgres@localhost:5432/inventory_db"

    class Config:
        env_file = ".env"


settings = Settings()
