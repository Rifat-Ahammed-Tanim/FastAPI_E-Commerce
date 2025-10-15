from pydantic_settings import BaseSettings


class Settings:
    PROJECT_NAME: str = "FastAPI E-commerce"
    DATABASE_USER: str = "postgres"
    DATABASE_PASSWORD: str = "tanim"
    DATABASE_HOST: str = "localhost"
    DATABASE_PORT: str = "5432"
    DATABASE_NAME: str = "ecommerce_db"

    @property
    def DATABASE_URL(self):
        return (
            f"postgresql+psycopg2://{self.DATABASE_USER}:{self.DATABASE_PASSWORD}"
            f"@{self.DATABASE_HOST}:{self.DATABASE_PORT}/{self.DATABASE_NAME}"
        )

settings = Settings()

