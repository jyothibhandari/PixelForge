from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    OPENAI_API_KEY: str
    MONTHLY_BUDGET: float = 25.0
    DEFAULT_BRAND: str = "PixelForge"
    DATABASE_URL: str = "sqlite:///pixelforge.db"

    model_config = SettingsConfigDict(
        env_file=".env",
    )


settings = Settings()


# Generation pricing (USD)
PRICE_TABLE = {
    ("1024x1024", "auto"): 0.04,
    ("1024x1024", "hd"): 0.08,
    ("1024x1536", "auto"): 0.08,
    ("1024x1536", "hd"): 0.12,
    ("1536x1024", "auto"): 0.08,
    ("1536x1024", "hd"): 0.12,
}

# Default spending limit per brand (USD)
DEFAULT_BRAND_LIMIT = 25.00
