from pydantic_settings import BaseSettings
from pydantic import Field, AnyUrl, ValidationError
from typing import Literal
import sys


class Settings(BaseSettings):
    app_name: str = Field(default="FastAPI App")
    port: int = Field(default=8000, ge=1, le=65535)
    redis_url: AnyUrl = Field(...)  # REQUIRED
    env: Literal["development", "staging", "production"] = Field(...)
    debug: bool

    class Config:
        env_file = ".env"
        env_file_encoding = "utf-8"
        case_sensitive = False


def load_settings() -> Settings:
    try:
        return Settings()

    except ValidationError as e:
        # Format errors like Joi style
        readable_errors = []

        for err in e.errors():
            field = ".".join(str(loc) for loc in err["loc"])
            message = err["msg"]
            readable_errors.append(f"❌ ENV `{field}`: {message}")

        error_text = "\n".join(readable_errors)

        # Pretty startup error (Docker / logs friendly)
        print("\n🚨 Environment Configuration Error:\n")
        print(error_text)
        print("\n💡 Please check your .env file\n")

        # Stop app immediately (fail fast like Joi)
        sys.exit(1)


settings = load_settings()