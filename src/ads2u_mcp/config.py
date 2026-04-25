from pydantic import Field
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    """Process settings loaded from environment / .env (ADS2U_* variables).

    Example:
        Settings(api_key="...", base_url="https://api.ads2u.space")
    """

    model_config = SettingsConfigDict(env_file=".env", env_prefix="", extra="ignore")

    api_key: str = Field(default="", validation_alias="ADS2U_API_KEY")
    base_url: str = Field(default="https://api.ads2u.space", validation_alias="ADS2U_BASE_URL")
    timeout_s: float = Field(default=20.0, validation_alias="ADS2U_TIMEOUT_S")
    log_level: str = Field(default="INFO", validation_alias="LOG_LEVEL")
